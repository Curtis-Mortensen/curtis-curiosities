# Why this file exists: over a thousand farm bulletins sit on the Internet Archive under names like
# "Farmers' Bulletin 1927-02: Iss 1525", which hides what they teach. A script opens each one and
# keeps its first words, where the real title is printed. Haiku then says what the title is and
# which topic it fits. The results are added to atlas/series.csv, so run series.py first.
import csv, re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from handbooks import archive_text
from paths import ATLAS, CACHE, load, save

TITLED = {"type": "object", "required": ["fits"], "properties": {"fits": {"type": "array", "description": "only the bulletins that fit a topic", "items": {"type": "object", "required": ["n", "title", "topic"], "properties": {"n": {"type": "integer"}, "title": {"type": "string", "description": "the printed title, scan errors corrected"}, "topic": {"type": "string", "description": "one topic id"}}}}}}

def first_words(book):
    path = CACHE / "bulletins" / (book["link"].split("/")[-1][:120] + ".txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        item = book["link"].split("/")[-1]
        text = " ".join(archive_text(f"https://archive.org/download/{item}/{item}_djvu.txt")[:9000].split())
        path.write_text(re.sub(r"(?i)historic,? archive document|do not assume content reflects.{0,90}|digitized by.{0,120}", " ", text)[:420])
    return path.read_text()

def sort_out(group):
    path = CACHE / "bulletins-sorted" / (group[0]["link"].split("/")[-1][:100] + ".json")
    if not path.exists():
        listing = "\n".join(f"{n}. {first_words(b)}" for n, b in enumerate(group, 1))
        save(path, ask("series titles", "bulletins", f"""These are the first words of old farm bulletins, read by a machine from scans. For each one that teaches something about one of the TOPICS, give its printed title and the single best topic. Most will fit one. Leave out reports, lists of publications and unreadable ones.

TOPICS: {NAMES}

BULLETINS:
{listing}""", TITLED)["fits"])
    return [{"topic": f["topic"][:4], "series": group[f["n"] - 1]["series"], "title": f["title"][:140], "year": (re.search(r"\b(1[89]\d\d|20\d\d)\b", group[f["n"] - 1]["title"]) or [group[f["n"] - 1]["year"]])[0], "link": group[f["n"] - 1]["link"]}
            for f in load(path) if 0 < f["n"] <= len(group) and f["topic"][:4] in IDS]

if __name__ == "__main__":
    topics = [t for t in load(ATLAS / "topics.json") if not t["same_as"] and t["branch"] not in ("Organization",)]
    NAMES, IDS = "; ".join(f"{t['id']} {t['name']}" for t in topics), {t["id"] for t in topics}
    with open(ATLAS / "series.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    known = {r["link"] for r in rows}
    books = [b for b in load(CACHE / "series.json") if b["series"] in ("USDA Farmers' Bulletins", "Extension bulletins") and b["link"] not in known]
    with ThreadPoolExecutor(14) as pool:
        list(pool.map(first_words, books))
    books = [b for b in books if len(first_words(b)) > 80]
    print(len(books), "bulletins opened", flush=True)
    with ThreadPoolExecutor(12) as pool:
        rows += sum(pool.map(sort_out, [books[i:i + 60] for i in range(0, len(books), 60)]), [])
    with open(ATLAS / "series.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r["topic"], r["series"])))
    print(len(rows), "titles in the series list now")
