# Why this file exists: this is the heart of the atlas. For every topic in atlas/topics.json it
# asks each library in catalogs.py how many works it has, then takes two small handfuls:
#   top    = the first few results, which is what a person searching would see
#   random = works drawn from anywhere in the results, which tells us what the whole pile is like
# Haiku reads the titles and summaries and marks each one useful, maybe or no, and what kind of
# knowledge it holds. From the random handful we can estimate how many useful works exist.
# Saves atlas/counts.csv (every library x topic) and atlas/records.csv (every work judged).
import csv, random, re, sys
from concurrent.futures import ThreadPoolExecutor
from catalogs import CATALOGS, openalex
from haiku import ask
from paths import ATLAS, CACHE, load, save

TOP, RANDOM = 3, 4
ONLY = {"WHO IRIS": ("Health",), "CGSpace": ("Agriculture", "Livestock"), "NASA NTRS": ("Buildings", "Transport", "Tools and materials", "Power and electricity"),
        "OSTI": ("Buildings", "Transport", "Tools and materials", "Power and electricity", "Health")}  # special libraries are only asked about their own subjects
LANGUAGES = ("es", "pt", "fr", "de", "ru", "zh")
MARKS = {"type": "object", "required": ["records"], "properties": {"records": {"type": "array", "items": {"type": "object", "required": ["n", "use", "kind"], "properties": {
    "n": {"type": "integer"}, "use": {"type": "integer", "enum": [0, 1, 2]}, "kind": {"type": "string", "enum": ["instructions", "data", "tests", "history", "theory", "other"]}}}}}}

def reach(topic, name):
    """How far into the results we can page. Archives refuse to page past 10,000."""
    look, random_place = CATALOGS[name], random.Random(topic["id"] + name)
    total, top = look(topic["searches"], 0, TOP)
    if total <= TOP or name == "DataCite data sets":  # DataCite takes 20 seconds per search, so it is asked once
        return total, top, []
    if name == "OpenAlex":
        return total, top, openalex(topic["searches"], 0, RANDOM * 2, lucky_dip=True)[1]
    pages = min(total, 9000) // RANDOM
    return total, top, look(topic["searches"], random_place.randrange(pages) * RANDOM, RANDOM)[1] if pages else []

def ask_library(pair):
    """One dead library must not cost us the topic, so its count is simply left blank."""
    topic, name = pair
    try:
        return name, *reach(topic, name)
    except Exception as error:
        print("  no answer:", topic["id"], name, str(error)[:80], flush=True)
        return name, "", [], []

def look_everywhere(topic):
    """No AI here: ask all the libraries at the same moment and keep both handfuls."""
    path = CACHE / "map" / f"{topic['id']}.json"
    if path.exists():
        return
    counts, records = {}, []
    names = [n for n in CATALOGS if topic["branch"] in ONLY.get(n, (topic["branch"],))]
    with ThreadPoolExecutor(len(names)) as pool:
        for name, total, top, dip in pool.map(ask_library, [(topic, n) for n in names]):
            counts[name] = total
            seen = {r["link"] for r in top}
            records += [{**r, "how": "top"} for r in top] + [{**r, "how": "random"} for r in dip if r["link"] not in seen]
    for code in LANGUAGES:
        total, dip = openalex([re.sub(r"[()\":,|]", " ", topic["translated"][code])], 0, 2, code)
        counts["OpenAlex " + code] = total
        records += [{**r, "source": "OpenAlex " + code, "how": "top"} for r in dip]
    save(path, {"counts": counts, "records": records})

def judge(batch):
    """Three topics go to one helper, so the fixed cost of starting it is shared."""
    path = CACHE / "judged" / f"{batch[0]['id']}.json"
    if path.exists():
        return
    listed, blocks = [], []
    for topic in batch:
        blocks.append(f"\nTOPIC: {topic['name']} ({topic['branch']}: {topic['subject']})\nQUESTION: {topic['decision']}")
        for r in load(CACHE / "map" / f"{topic['id']}.json")["records"]:
            listed.append((topic["id"], r))
            blocks.append(f"[{len(listed)}] {r['title'][:160]} ({r['year']}) {r['abstract'][:260]}")
    marks = ask("judge records", batch[0]["id"], f"""We are mapping where practical knowledge is kept, for a community rebuilding with salvage and hand tools. Mark every numbered record below, judging it against the TOPIC above it.
use: 2 = the work itself very likely contains steps, numbers, tests or cases that would help answer the question with simple means. 1 = related, might help. 0 = off topic, industrial or laboratory only, an advert, or no practical content. A title alone is enough when it is clearly a manual or handbook on the topic. Be strict: most records are 0 or 1.
kind: what the work mostly offers.
Return one entry for every number from 1 to {len(listed)}.
""" + "\n".join(blocks), MARKS)["records"]
    marks = {m["n"]: m for m in marks}
    save(path, [{"topic": t, "use": marks.get(n, {}).get("use", ""), "kind": marks.get(n, {}).get("kind", ""), **r} for n, (t, r) in enumerate(listed, 1)])

def write_tables(topics):
    names = list(CATALOGS) + ["OpenAlex " + c for c in LANGUAGES]
    with open(ATLAS / "counts.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["topic", "branch", "name", *names])
        for t in topics:
            counts = load(CACHE / "map" / f"{t['id']}.json")["counts"]
            out.writerow([t["id"], t["branch"], t["name"], *(counts.get(n, "") for n in names)])
    with open(ATLAS / "records.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["topic", "library", "how_found", "useful_0_to_2", "kind", "year", "title", "link", "full_text_address", "licence"])
        for path in sorted((CACHE / "judged").glob("*.json")):  # summaries belong to their publishers, so they stay out
            for r in load(path):
                out.writerow([r["topic"], r["source"], r["how"], r["use"], r["kind"], r["year"], r["title"], r["link"], r["fulltext"], r["licence"]])

if __name__ == "__main__":
    topics = [t for t in load(ATLAS / "topics.json") if not t["same_as"]]
    topics = topics[:int(sys.argv[1])] if len(sys.argv) > 1 else topics
    with ThreadPoolExecutor(18) as pool:
        list(pool.map(look_everywhere, topics))
    print("libraries counted", flush=True)
    with ThreadPoolExecutor(16) as pool:
        list(pool.map(judge, [topics[i:i + 3] for i in range(0, len(topics), 3)]))
    write_tables(topics)
