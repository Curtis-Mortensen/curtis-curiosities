# Why this file exists: it runs the deep probes. A probe is a small, complete piece of research on one
# question, done to test something we assume, and to leave a finished card behind.
#   1. pick    For each "arm" (a kind of source, such as handbooks or papers) a script gathers up to
#              40 candidates and Haiku picks the best few, so every kind gets the same fair chance.
#   2. read    Every picked document goes through the same double check as before (deepen.py).
#   3. rate    A fresh Haiku scores each fact for usefulness without knowing where it came from.
#   4. write   probe_card.py turns the best facts into a card with a decision fork and a test sheet.
# Which probes to run is listed in probe_plans.py.
# Saves index/facts/<probe>.json and adds a line per arm to atlas/probes/arms.csv.
import csv, random, re, sys
from concurrent.futures import ThreadPoolExecutor
import gather
from catalogs import CATALOGS, groups, openalex
from deepen import read_and_check
from haiku import ask
from handbooks import fetch, page_of, text_address
from harvesters import europepmc
from paths import ATLAS, CACHE, INDEX, load, save
from probe_plans import PROBES

gather.PIECES = 10  # about 7,500 tokens of the best passages from each document
PICKS = {"type": "object", "required": ["best"], "properties": {"best": {"type": "array", "items": {"type": "integer"}, "description": "numbers of the chosen works, best first"}}}
RATED = {"type": "object", "required": ["scores"], "properties": {"scores": {"type": "array", "items": {"type": "object", "required": ["n", "score"], "properties": {"n": {"type": "integer"}, "score": {"type": "integer", "enum": [0, 1, 2, 3]}}}}}}

def books(probe, wanted):
    """Handbooks whose contents page showed they cover one of the probe's topics."""
    with open(ATLAS / "handbooks.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if set(r["topics"].split()) & set(probe["topics"]) and r["practical"] in "23" and r["scan"] != "bad"]
    found = [{**r, "title": r["real_title"]} for r in rows]
    with open(ATLAS / "series.csv", newline="") as f:  # booklets known only by title, from series.py and bulletins.py
        found += [{**r, "source": r["series"], "fulltext": text_address(r["link"])} for r in csv.DictReader(f) if r["topic"] in probe["topics"]]
    return [r for r in found if wanted(int(r["year"][:4]) if r["year"][:4].isdigit() else 0)]

def mapped(probe, *libraries):
    with open(ATLAS / "records.csv", newline="") as f:
        return [{"title": r["title"], "year": r["year"], "link": r["link"], "fulltext": r["full_text_address"], "source": r["library"]} for r in csv.DictReader(f)
                if r["topic"] in probe["topics"] and r["library"] in libraries and r["useful_0_to_2"] in "12" and r["full_text_address"]]

def papers(probe, language="en"):
    found = sum((openalex([s], 0, 25, language)[1] for s in (probe["searches"] if language == "en" else [probe["translated"][language]])), [])
    if language == "en":
        found += sum((europepmc.search(" AND ".join(s.split())) for s in probe["searches"]), [])
    return [r for r in found if r["fulltext"]]

def candidates(probe, arm):
    if isinstance(probe["arms"][arm], list):  # a hand-picked shelf
        return [{"title": t, "year": "", "link": page_of(u), "fulltext": u, "source": "hand-picked"} for u, t in probe["arms"][arm]]
    if arm == "old books":
        return books(probe, lambda year: 0 < year < 1945)
    if arm == "handbooks":
        return books(probe, lambda year: year >= 1945) + mapped(probe, "WHO IRIS", "CGSpace", "ERIC")
    if arm == "papers":
        return papers(probe)
    if arm == "reports":
        return mapped(probe, "OSTI", "NASA NTRS")
    if arm == "wikis":
        return sum((CATALOGS[w]([s], 0, 8)[1] for w in ("Appropedia", "Energypedia", "WikiCiv") for s in probe["searches"]), [])
    return papers(probe, arm)  # a language code

def pick(probe, arm, count):
    path = CACHE / "picks" / probe["id"] / f"{arm}.json"
    if not path.exists():
        found = list({c["fulltext"]: c for c in candidates(probe, arm)}.values())
        random.Random(1).shuffle(found)
        found = found[:40]
        chosen = found
        if len(found) > count:
            listing = "\n".join(f"{n}. {c['title'][:150]} ({c['year']}) {c.get('abstract', '')[:200]}" for n, c in enumerate(found, 1))
            order = ask("probe: pick", f"{probe['id']} {arm}", f"Choose the {count + 3} works most likely to hold steps, numbers, tests or cases that answer this question for a community with few tools. Best first.\nQUESTION: {probe['question']}\nPARTS: {'; '.join(p for p, _ in probe['parts'])}\n\n{listing}", PICKS)["best"]
            chosen = [found[n - 1] for n in order if 0 < n <= len(found)]
        kept = []
        with ThreadPoolExecutor(8) as pool:  # many publishers turn scripts away, and waiting for each in turn takes ages
            texts = list(pool.map(fetch, chosen))
        for work, text in zip(chosen, texts):  # some files are missing or empty, so go down the list until there are enough
            text = text if len(kept) < count else ""
            if len(text) > 3000:
                kept.append({"title": work["title"], "link": work["link"], "source": work["source"], "arm": arm, "text": gather.best_pieces(text, probe["parts"])})
        save(path, kept)
    return load(path)

def rate(probe, facts):
    path = CACHE / "rated" / f"{probe['id']}.json"
    if not path.exists():
        order = list(range(len(facts)))
        random.Random(5).shuffle(order)
        scores = {}
        for i in range(0, len(order), 60):
            part = order[i:i + 60]
            listing = "\n".join(f"{n}. {facts[f]['claim']}" for n, f in enumerate(part, 1))
            for s in ask("probe: rate", f"{probe['id']} {i}", f"Score how much each fact would help someone with few tools act on this question: {probe['question']}\n3 = a clear step, number or test they need. 2 = helps. 1 = background. 0 = no help. Score every number from 1 to {len(part)}.\n\n{listing}", RATED)["scores"]:
                if 0 < s["n"] <= len(part):
                    scores[str(part[s["n"] - 1])] = s["score"]
        save(path, scores)
    return load(path)

def run(probe):
    done = INDEX / "facts" / f"{probe['id']}.json"
    if done.exists():
        return
    with ThreadPoolExecutor(6) as pool:
        documents = sum(pool.map(lambda arm: pick(probe, arm, probe["each"]), probe["arms"]), [])
        results = list(pool.map(lambda pair: read_and_check(probe, *pair), enumerate(documents, 1)))
    book = {"question": probe["question"], "parts": [p for p, _ in probe["parts"]], "sources": [], "facts": [], "quotes_not_found": 0, "rejected_by_checker": []}
    for n, (document, result) in enumerate(zip(documents, results), 1):
        book["sources"].append({"id": f"S{n}", "title": document["title"], "link": document["link"], "found_through": document["source"], "arm": document["arm"], "licence": result["licence"], "facts_kept": len(result["facts"])})
        book["quotes_not_found"] += result["bad_quotes"]
        book["rejected_by_checker"] += [{**r, "id": f"S{n}/{r['id']}"} for r in result["rejected"]]
        book["facts"] += [{"source": f"S{n}", "arm": document["arm"], **f} for f in result["facts"]]
    scores = rate(probe, book["facts"])
    for n, fact in enumerate(book["facts"]):
        fact.update(id=f"F{n + 1}", usefulness=scores.get(str(n), 0))
    save(done, book)
    print(f"  {probe['id']}: {len(book['facts'])} facts from {len(documents)} documents", flush=True)

def write_arms():
    """One line per kind of source per probe, so the kinds can be compared fairly."""
    with open(ATLAS / "probes" / "arms.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["probe", "arm", "documents", "facts", "facts_scored_3", "instructions", "tests", "data", "hazards", "rejected"])
        for probe in PROBES:
            path = INDEX / "facts" / f"{probe['id']}.json"
            book = load(path) if path.exists() else {"sources": []}
            for arm in dict.fromkeys(s["arm"] for s in book["sources"]):
                ids = [s["id"] for s in book["sources"] if s["arm"] == arm]
                facts = [x for x in book["facts"] if x["arm"] == arm]
                kind = lambda k: sum(x["kind"] == k for x in facts)
                out.writerow([probe["id"], arm, len(ids), len(facts), sum(x["usefulness"] == 3 for x in facts), kind("instructions"), kind("test method"), kind("data"), kind("hazard"), sum(r["id"].split("/")[0] in ids for r in book["rejected_by_checker"])])

if __name__ == "__main__":
    wanted = [p for p in PROBES if len(sys.argv) == 1 or p["id"][:2] in sys.argv[1:]]
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(run, wanted))
    write_arms()
