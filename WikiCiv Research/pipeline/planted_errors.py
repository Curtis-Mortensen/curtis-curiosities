# Why this file exists: we trust the second Haiku to catch false facts, but never measured it.
# This probe takes true facts from the index, spoils half of them on purpose, mixes them up, and
# gives them to the same checker without telling it. Then we count what it caught and what it missed.
# Saves atlas/probes/planted-errors.csv.
import csv, random, re
from concurrent.futures import ThreadPoolExecutor
from extract_facts import VERDICTS
from haiku import ask
from paths import ATLAS, CACHE, INDEX, load, save

random.seed(7)
WAYS = ["change one number so it is clearly different but still believable", "change the unit, crop, material or part it applies to", "reverse the direction or meaning (more/less, before/after, do/do not)",
        "drop a condition or warning that changes whether it is safe", "add a believable extra detail the quote does not support"]
SPOILED = {"type": "object", "required": ["claims"], "properties": {"claims": {"type": "array", "items": {"type": "object", "required": ["id", "spoiled"], "properties": {"id": {"type": "integer"}, "spoiled": {"type": "string"}}}}}}

def pick():
    facts = [f for p in sorted((INDEX / "facts").glob("*.json")) for f in load(p)["facts"] if f["kind"] != "found by reviewer" and len(f["quote"]) > 60]
    return random.sample(facts, 200)

def spoil(group):
    """Every second fact in the group is spoiled, each in a different way."""
    number, facts = group
    path = CACHE / "planted" / f"{number}.json"
    if not path.exists():
        jobs = [(n, WAYS[(n // 2 + number) % len(WAYS)]) for n in range(0, len(facts), 2)]
        text = "\n".join(f"{n}. CLAIM: {facts[n]['claim']}\n   QUOTE: {facts[n]['quote']}\n   HOW: {way}" for n, way in jobs)
        spoiled = ask("probe planted errors", f"spoil {number}", "We are testing a fact checker, so we need claims that are wrong on purpose. For each claim, write a version made wrong in the way described after HOW. Keep the style and length natural and give no hint that it was changed. The result must really disagree with its quote or say more than it.\n\n" + text, SPOILED)["claims"]
        save(path, {str(c["id"]): {"claim": c["spoiled"], "way": dict(jobs).get(c["id"], "")} for c in spoiled})
    return load(path)

def check(group):
    number, facts = group
    changed = spoil(group)
    items = "\n\n".join(f"{n + 1} CLAIM: {changed.get(str(n), facts[n])['claim']}\nQUOTE: {facts[n]['quote']}\nAPPLIES TO: {facts[n]['limits']}" for n in range(len(facts)))
    # The same words the real checker gets in deepen.py.
    rejected = ask("probe planted errors", f"check {number}", f"""For each claim, decide whether the QUOTE supports the CLAIM. Reject it if a number, unit, material, crop, direction or condition differs, or if the claim leaves out a warning or condition that changes whether it is safe. List only the rejected ids, with a reason under 20 words.

{items}""", VERDICTS, effort="medium")["rejected"]
    caught = {int(re.sub(r"\D", "", r["id"])) - 1: r["why"] for r in rejected}
    return [[n in caught, str(n) in changed, changed.get(str(n), {}).get("way", ""), changed.get(str(n), facts[n])["claim"], facts[n]["quote"], caught.get(n, "")] for n in range(len(facts))]

if __name__ == "__main__":
    facts = pick()
    groups = [(i, facts[i * 20:i * 20 + 20]) for i in range(10)]
    with ThreadPoolExecutor(10) as pool:
        rows = sum(pool.map(check, groups), [])
    path = ATLAS / "probes" / "planted-errors.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows([["rejected", "spoiled", "how", "claim", "quote", "reason"], *rows])
    for way in WAYS:
        of = [r for r in rows if r[2] == way]
        print(f"{sum(r[0] for r in of)} of {len(of)} caught: {way}")
    true = [r for r in rows if not r[1]]
    print(f"{sum(r[0] for r in true)} of {len(true)} true facts wrongly rejected")
