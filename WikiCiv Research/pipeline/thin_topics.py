# Why this file exists: after the first pass, many topics had hardly any practical handbook. Often the
# books exist but under other names: horse shoeing is "farriery", spinning is a "domestic industry".
# For each thin topic Haiku thinks of words that real book titles use, now and a hundred years ago,
# and the script searches the Internet Archive again. handbooks.py then reads the contents pages of
# whatever is new.
#   python3 thin_topics.py && python3 handbooks.py
import csv
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from harvesters.record import record
from paths import ATLAS, CACHE, load, save
from web import get_json, link

WORDS = {"type": "object", "required": ["topics"], "properties": {"topics": {"type": "array", "items": {"type": "object", "required": ["id", "titles"], "properties": {"id": {"type": "string"},
    "titles": {"type": "array", "items": {"type": "string"}, "description": "5 searches of 1 to 3 words that would appear in the TITLE of a manual covering this"}}}}}}


def words_for(group):
    path = CACHE / "thin-words" / f"{group[0]['id']}.json"
    if not path.exists():
        listing = "\n".join(f"{t['id']} {t['name']}: {t['decision']}" for t in group)
        save(path, ask("thin topics: words", group[0]["id"], "We found few handbooks on these topics, probably because we used the wrong words. For each, give 5 different title searches for whole manuals that contain it: the old trade word (farriery, wheelwright, materia medica), an army or navy manual, a trade school or agricultural college course, a manual for aid workers or village health workers, and a wider subject whose handbook has a chapter on it. Plain words only, no punctuation.\n\n" + listing, WORDS)["topics"])
    return load(path)

def search(topic_id, titles):
    """Take the most downloaded open book for each search, so the five ideas all get a chance."""
    path = CACHE / "manuals-thin" / f"{topic_id}.json"
    if path.exists():
        return
    found = {}
    for title in titles:
        docs = get_json("https://archive.org/advancedsearch.php?fl[]=identifier&fl[]=title&fl[]=year&fl[]=access-restricted-item&" + link("",
            q="(" + " AND ".join(f"title:{w}" for w in title.replace('"', "").split()) + ") AND mediatype:texts AND language:(eng OR English)", rows=8, output="json", **{"sort[]": "downloads desc"})[1:]).get("response", {}).get("docs", [])
        for d in [d for d in docs if not d.get("access-restricted-item")][:2]:
            found[d["identifier"]] = d
    save(path, [record("Internet Archive", d["title"], "", d.get("year"), "https://archive.org/details/" + d["identifier"], f"https://archive.org/download/{d['identifier']}/{d['identifier']}_djvu.txt") for d in found.values()])

if __name__ == "__main__":
    with open(ATLAS / "cost-map.csv", newline="") as f:
        thin = {r["topic"] for r in csv.DictReader(f) if r["handbook_cover"] == "thin"}
    topics = [t for t in load(ATLAS / "topics.json") if t["id"] in thin]
    with ThreadPoolExecutor(12) as pool:
        words = sum(pool.map(words_for, [topics[i:i + 25] for i in range(0, len(topics), 25)]), [])
        list(pool.map(lambda w: search(w["id"], w["titles"]), words))
    print(len(words), "thin topics searched again")
