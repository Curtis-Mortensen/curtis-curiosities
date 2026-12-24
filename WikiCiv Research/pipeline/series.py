# Why this file exists: the most practical books often come in long series, such as the USDA Farmers'
# Bulletins, Peace Corps manuals or Navy training courses. Their titles say exactly what they teach,
# so nobody needs to open them to know where they belong. The script collects every title in a series
# for free, and Haiku only sorts titles into topics. That is about 40 times cheaper than reading a
# contents page. Being listed here means "the title fits", not "somebody checked the book".
# Saves atlas/series.csv.
import csv, io, re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import ATLAS, CACHE, load, save
from web import download, get_json, link

ARCHIVE = {
"USDA Farmers' Bulletins": 'title:("farmers bulletin" OR "farmers\' bulletin")', "Extension bulletins": 'title:("extension circular" OR "extension bulletin" OR "extension leaflet")',
"US Army technical manuals": 'title:("technical manual") AND NOT title:(rifle OR gun OR missile OR ammunition OR tank OR radar OR aliens OR hitman)', "US Navy training courses": 'title:(navpers OR "rate training manual" OR "navy training")',
"Peace Corps manuals": '(title:("peace corps") OR creator:("peace corps")) AND NOT title:(language OR course OR grammar OR dictionary OR lessons)', "Appropriate technology": 'subject:("appropriate technology") OR title:("appropriate technology") OR cd3wd',
"Hesperian and village health": 'title:("where there is no" OR "village health" OR "community health worker" OR "barefoot doctor") OR creator:hesperian', "International Correspondence Schools": 'creator:("international correspondence schools")',
"FAO on the Internet Archive": 'creator:(FAO OR "food and agriculture organization") AND NOT title:(bibliography OR statistics OR conference)', "Blacksmithing": 'subject:(blacksmithing)', "Household manuals": 'title:("home economics" OR household) AND title:(manual OR bulletin)', "Merit badge booklets": 'title:("merit badge")',
"Workshop, farm and garden books": 'collection:(folkscanomy_gardening OR folkscanomy_farming OR folkscanomy_woodworking OR folkscanomy_mechanics)', "Homesteading": 'subject:(homesteading OR "self-sufficiency" OR "self sufficiency")', "Trades": 'subject:(carpentry OR masonry OR plumbing OR foundry OR "machine-shop practice" OR tanning OR weaving OR pottery OR beekeeping OR veterinary) AND title:(practical OR manual OR handbook OR treatise OR guide)'}
SORTED = {"type": "object", "required": ["fits"], "properties": {"fits": {"type": "array", "description": "only the titles that fit a topic", "items": {"type": "object", "required": ["n", "topic"], "properties": {"n": {"type": "integer"}, "topic": {"type": "string", "description": "one topic id"}}}}}}

def from_archive(name):
    found = []
    for page in range(1, 4):
        docs = get_json("https://archive.org/advancedsearch.php?fl[]=identifier&fl[]=title&fl[]=year&fl[]=language&" + link("", q=f"({ARCHIVE[name]}) AND mediatype:texts", rows=1000, page=page, output="json", **{"sort[]": "downloads desc"})[1:]).get("response", {}).get("docs", [])
        found += [{"series": name, "title": str(d["title"])[:140], "year": str(d.get("year", ""))[:4], "link": "https://archive.org/details/" + d["identifier"]} for d in docs if str(d.get("language", "eng"))[:3].lower() == "eng"]
        if len(docs) < 1000:
            break
    return found

def from_gutenberg():
    """Gutenberg gives its whole catalog away as one table. Shelves S, T and R are farming, technology and medicine."""
    table = csv.DictReader(io.StringIO(download("https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv").decode("utf8")))
    return [{"series": "Project Gutenberg", "title": " ".join(b["Title"].split())[:140], "year": "", "link": "https://www.gutenberg.org/ebooks/" + b["Text#"]}
            for b in table if b["Type"] == "Text" and b["Language"] == "en" and re.search(r"\b(S|T|R)[A-Z]?\b", b["LoCC"])]

def sort_titles(group):
    path = CACHE / "series" / (re.sub(r"\W+", "-", group[0]["link"])[-90:] + ".json")
    if not path.exists():
        listing = "\n".join(f"{n}. {b['title']}" for n, b in enumerate(group, 1))
        save(path, ask("series titles", group[0]["series"][:30].replace(",", ""), f"""Sort book titles into topics for a community rebuilding with salvage and hand tools. Return a title only when it clearly teaches something about one of the TOPICS; pick the single best topic. Leave out everything else: weapons, laboratory science, office work, stories, catalogues, vague titles.

TOPICS: {NAMES}

TITLES ({group[0]['series']}):
{listing}""", SORTED)["fits"])
    return [{**group[f["n"] - 1], "topic": f["topic"][:4]} for f in load(path) if 0 < f["n"] <= len(group) and f["topic"][:4] in IDS]

if __name__ == "__main__":
    topics = [t for t in load(ATLAS / "topics.json") if not t["same_as"]]
    NAMES, IDS = "; ".join(f"{t['id']} {t['name']}" for t in topics), {t["id"] for t in topics}
    if not (CACHE / "series.json").exists():
        with ThreadPoolExecutor(5) as pool:
            books = sum(pool.map(from_archive, ARCHIVE), []) + from_gutenberg()
        save(CACHE / "series.json", list({(b["series"], re.sub(r"\W+", "", b["title"].lower())): b for b in reversed(books)}.values())[::-1])
    books = load(CACHE / "series.json")
    print(len(books), "titles", flush=True)
    shelves = [[b for b in books if b["series"] == name] for name in dict.fromkeys(b["series"] for b in books)]
    groups = [shelf[i:i + 150] for shelf in shelves for i in range(0, len(shelf), 150)]
    with ThreadPoolExecutor(14) as pool:
        rows = sum(pool.map(sort_titles, groups), [])
    with open(ATLAS / "series.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, ["topic", "series", "title", "year", "link"])
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r["topic"], r["series"])))
    print(len(rows), "titles fit a topic")
