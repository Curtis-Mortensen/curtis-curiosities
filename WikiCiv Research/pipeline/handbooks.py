# Why this file exists: old books and manuals have no summary to screen, so searching catalogs
# undersells them. Here a script finds manuals for every topic and downloads them, but the AI only
# reads the table of contents and one page from the middle. That maps a 400-page book for a tenth of
# the cost of reading it. The result says which book covers which topic, and how good it looks.
# Saves atlas/handbooks.csv. The downloaded text stays in the cache, ready for the deep probes.
import csv, re, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from fetch_text import to_text
from haiku import ask
from harvesters.record import record
from paths import ATLAS, CACHE, load, save
from web import get_json, link

PER_TOPIC = 3
TEXT = {"type": "string"}
MAPPED = {"type": "object", "required": ["books"], "properties": {"books": {"type": "array", "items": {"type": "object",
    "required": ["n", "real_title", "practical", "scan", "pictures", "topics", "also_covers", "warning"], "properties": {
        "n": {"type": "integer"}, "real_title": {**TEXT, "description": "title and author as printed, short"},
        "practical": {"type": "integer", "enum": [0, 1, 2, 3], "description": "3 = steps and numbers a person with hand tools can use; 0 = no practical content"},
        "scan": {"enum": ["clean", "some errors", "bad"]}, "pictures": {"enum": ["not needed", "helpful", "essential", "cannot tell"], "description": "how much the text leans on drawings"},
        "topics": {"type": "array", "items": TEXT, "description": "ids of the listed topics it really covers with a chapter or section, best first, up to 8"},
        "also_covers": {**TEXT, "description": "useful subjects it covers that are not in the topic list, under 15 words, or empty"},
        "warning": {**TEXT, "description": "dangerous or outdated advice visible here, under 15 words, or empty"}}}}}}

def manuals_for(topic):
    """Ask the Internet Archive for books whose title says they teach the thing. No AI."""
    path = CACHE / "manuals" / f"{topic['id']}.json"
    if not path.exists():
        queries = " OR ".join("(" + " AND ".join(f"(title:{w} OR subject:{w})" for w in re.findall(r"\w+", s)) + ")" for s in topic["searches"])
        found = get_json("https://archive.org/advancedsearch.php?" + "&".join("fl[]=" + f for f in ("identifier", "title", "year", "access-restricted-item")) + "&" + link("",
            q=f"({queries}) AND mediatype:texts AND title:(handbook OR manual OR practical OR guide OR treatise OR how OR making OR principles OR training OR course OR methods) AND language:(eng OR English)",
            rows=12, output="json", **{"sort[]": "downloads desc"})[1:]).get("response", {}).get("docs", [])
        save(path, [record("Internet Archive", d["title"], "", d.get("year"), "https://archive.org/details/" + d["identifier"],
                           f"https://archive.org/download/{d['identifier']}/{d['identifier']}_djvu.txt") for d in found if not d.get("access-restricted-item")][:PER_TOPIC])
    return [{**r, "topic": topic["id"], "branch": topic["branch"]} for r in load(path)]

def name_of(address):
    return re.sub(r"\W+", "-", address)[-110:] + ".txt"

def text_address(page):
    """Where the plain text of a book sits, for the two libraries our series lists come from."""
    item = page.split("/")[-1]
    return f"https://www.gutenberg.org/cache/epub/{item}/pg{item}.txt" if "gutenberg" in page else f"https://archive.org/download/{item}/{item}_djvu.txt"

def page_of(address):
    """The page a person can open, for the address our script downloads from."""
    parts = address.split("/")
    if "archive.org/download" in address:
        return "https://archive.org/details/" + parts[4]
    if "gutenberg.org/cache" in address:
        return "https://www.gutenberg.org/ebooks/" + parts[5]
    if "/core/items/" in address:
        return f"https://{parts[2]}/items/{parts[7]}"
    if "appropedia" in address:
        return "https://www.appropedia.org/" + urllib.parse.unquote_plus(address.split("page=")[1].split("&")[0]).replace(" ", "_")
    return address

def archive_text(address):
    """Most Archive books name their text file after the book. When not, ask the Archive for its real name."""
    item = address.split("/")[4]
    text = to_text(address)
    if len(text) < 500:
        names = [f["name"] for f in get_json("https://archive.org/metadata/" + item).get("files", []) if f["name"].endswith("_djvu.txt")]
        text = to_text(f"https://archive.org/download/{item}/{urllib.parse.quote(names[0])}") if names else ""
    return text

def fetch(book):
    """Keep the whole text on disk so later steps never download it twice."""
    path = CACHE / "books" / name_of(book["fulltext"])
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text((archive_text if "archive.org/download" in book["fulltext"] else to_text)(book["fulltext"]))
    return path.read_text()

def front_matter(text):
    """Find the table of contents: the stretch of the first part with the most lines ending in a page number."""
    lines = [l.strip() for l in text[:max(60_000, len(text) // 12)].splitlines() if l.strip()]
    is_entry = [bool(re.search(r"[A-Za-z]{3}.*\W\d{1,3}$", l)) for l in lines]
    start = max(range(len(lines)), key=lambda i: sum(is_entry[i:i + 70])) if lines else 0
    contents = "\n".join(lines[start:start + 130])[:3800] if sum(is_entry[start:start + 70]) > 8 else "(no contents page found) " + " ".join(lines[40:120])[:2500]
    return f"TITLE PAGES: {' '.join(lines[:25])[:500]}\nCONTENTS: {contents}\nMIDDLE PAGE: {' '.join(text[len(text) // 2:len(text) // 2 + 1300].split())}"

def read_contents(group):
    path = CACHE / "contents" / (name_of(group[0]["fulltext"]) + ".json")
    if path.exists():
        return
    texts = [fetch(b) for b in group]
    kept = [(b, t) for b, t in zip(group, texts) if len(t) > 8000]
    if not kept:
        return save(path, {"tried": [b["fulltext"] for b in group], "books": []})
    listing = "\n\n".join(f"BOOK {n}: {b['title'][:120]} ({b['year']})\n{front_matter(t)}" for n, (b, t) in enumerate(kept, 1))
    topics = "; ".join(f"{t['id']} {t['name']}" for t in TOPICS if t["branch"] == group[0]["branch"])
    answer = ask("handbook contents", f"{group[0]['branch'][:9]} {group[0]['topic']}", f"""We are mapping which handbooks cover which topics for a community rebuilding with salvage and hand tools. For each BOOK, use its contents and sample page to fill in the form. Only list a topic when a chapter or section really treats it. A book that is off subject, a catalogue, a novel or a theory text gets practical 0 or 1 and usually no topics.

TOPICS: {topics}

{listing}""", MAPPED)["books"]
    save(path, {"tried": [b["fulltext"] for b in group], "books": [{**kept[m["n"] - 1][0], **m, "words": len(kept[m["n"] - 1][1].split())} for m in answer if 0 < m["n"] <= len(kept)]})

def candidates():
    with ThreadPoolExecutor(10) as pool:
        books = sum(pool.map(manuals_for, TOPICS), [])
    branch = {t["id"]: t["branch"] for t in TOPICS}
    for path in sorted((CACHE / "manuals-thin").glob("*.json")):  # second hunt, from thin_topics.py
        if branch[path.stem] not in ("Health", "Organization", "Agriculture"):  # a first taste of Health gave only 17% practical books, so the hunt keeps to the trades
            books += [{**r, "topic": path.stem, "branch": branch[path.stem]} for r in load(path)[::3]]
    with open(ATLAS / "records.csv", newline="") as f:  # works the map already marked useful, if they can be downloaded and are books or manuals
        for r in csv.DictReader(f):
            if r["useful_0_to_2"] == "2" and r["full_text_address"] and r["library"] in ("Internet Archive", "WHO IRIS", "CGSpace", "ERIC", "Open Library", "OSTI", "NASA NTRS"):
                books.append({"source": r["library"], "title": r["title"], "year": r["year"], "link": r["link"], "fulltext": r["full_text_address"], "licence": r["licence"], "topic": r["topic"], "branch": branch[r["topic"]]})
    if (ATLAS / "series.csv").exists():  # books from series.py, those for thinly covered topics first; bulletins are too short to need mapping
        with open(ATLAS / "cost-map.csv", newline="") as f:
            mapped = {r["topic"]: int(r["handbooks_mapped"]) for r in csv.DictReader(f)}
        with open(ATLAS / "series.csv", newline="") as f:
            found = [r for r in csv.DictReader(f) if "ulletin" not in r["series"]]
        for r in sorted(found, key=lambda r: mapped.get(r["topic"], 0)):
            books.append({**r, "source": r["series"], "fulltext": text_address(r["link"]), "licence": "", "branch": branch[r["topic"]]})
    return list({b["fulltext"]: b for b in books}.values())

if __name__ == "__main__":
    TOPICS = [t for t in load(ATLAS / "topics.json") if not t["same_as"]]
    books = candidates()
    print(len(books), "candidate books", flush=True)
    if "count" in sys.argv:
        raise SystemExit
    tried = {u for p in (CACHE / "contents").glob("*.json") for u in load(p)["tried"]}
    books = [b for b in books if b["fulltext"] not in tried]  # running this again only reads what is new
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(books)
    groups = [g[i:i + 5] for b in dict.fromkeys(b["branch"] for b in books) for g in [[x for x in books[:limit] if x["branch"] == b]] for i in range(0, len(g), 5)]
    with ThreadPoolExecutor(18) as pool:  # each helper waits for its own five downloads
        list(pool.map(read_contents, groups))
    rows = sum((load(p)["books"] for p in sorted((CACHE / "contents").glob("*.json"))), [])
    columns = ["real_title", "year", "source", "link", "fulltext", "words", "practical", "scan", "pictures", "topics", "also_covers", "warning", "branch", "licence"]
    with open(ATLAS / "handbooks.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(columns)
        for r in rows:
            out.writerow([" ".join(re.findall(r"T\d{3}", " ".join(r[c]))) if c == "topics" else r[c] for c in columns])
    print(len(rows), "books mapped")
