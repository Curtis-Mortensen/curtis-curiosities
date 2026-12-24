# Why this file exists: it grows the "index of indexes" (the list of libraries and databases)
# from 92 to 150 and re-checks the shaky entries. It has two steps:
#   1. Haiku searches the web for good sources we are missing, one subject at a time.
#   2. Haiku looks up the old entries whose page nobody managed to open last time.
# One web search costs about 22,000 tokens, so entries opened for the first report are kept
# as they were instead of being checked again. Everything here comes from search results.
# A check means "the web agrees this exists", not "we opened and tested it".
# Saves index/source-catalog.csv.
import csv
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
from haiku import ask
from paths import CACHE, HERE, INDEX, load, save

GOAL = 150
GAPS = ["farming in Africa, South Asia and Latin America: extension bulletins, field trials, soil test manuals",
        "seed banks and crop variety trial databases in cold countries (Canada, Nordic, Baltic, Mongolia)",
        "metals, foundry, welding and heat treatment handbooks and open property data",
        "guidance on hazardous scrap, radioactive sources, and radioecology data",
        "safe water, sanitation, low-resource medicine, pharmacopoeias and drug stability",
        "steam, water, wind and small engine manuals, and electronics or electric motor repair manuals",
        "Chinese, Japanese, Russian and French open farming and engineering libraries"]
TEXT = {"type": "string"}
NEW = {"type": "object", "required": ["sources"], "properties": {"sources": {"type": "array", "items": {"type": "object",
    "required": ["name", "country", "domain", "type", "language", "url", "why_it_matters", "access", "licence"],
    "properties": {"name": TEXT, "country": TEXT, "domain": TEXT, "type": {"enum": ["literature", "data", "manuals", "patents", "standards", "meta-index"]},
                   "language": TEXT, "url": TEXT, "why_it_matters": TEXT, "licence": TEXT,
                   "access": {"enum": ["api", "bulk", "web", "registration", "paywall", "unknown"]}}}}}}
CHECK = {"type": "object", "required": ["checks"], "properties": {"checks": {"type": "array", "items": {"type": "object",
    "required": ["number", "status", "access", "licence", "evidence_url", "note"],
    "properties": {"number": {"type": "integer"}, "status": {"enum": ["confirmed", "moved or closed", "no evidence found"]},
                   "access": {"enum": ["api", "bulk", "web", "registration", "paywall", "unknown"]},
                   "licence": TEXT, "evidence_url": TEXT, "note": TEXT}}}}}

def site(url):
    return urlparse(url).netloc.lower().removeprefix("www.")

def find_new(gap, known):
    path = CACHE / "catalog" / f"new-{GAPS.index(gap)}.json"
    if not path.exists():
        save(path, ask("catalog: find", gap[:40].replace(",", ""), f"""Find up to 11 online libraries, databases or manual collections about: {gap}.
They should help people rebuild basic farming, industry or medicine. Each must be a collection, not a single paper or book. Use web search at most 3 times in standard mode. Give only home pages that appeared in search results. Domain must be one of: farming, materials, medicine, machines power, electronics.
access: how people get the content (web = free to read). licence: what search results state. Write "unknown" when results do not say; do not use memory.
Skip these sites, which we have: {known}""", NEW, search=True)["sources"])
    return load(path)

def check(numbers, rows):
    path = CACHE / "catalog" / f"check-{numbers[0]}.json"
    if not path.exists():
        listing = "\n".join(f"{n}. {rows[n]['name']} ({rows[n]['country']}) {rows[n]['url']}" for n in numbers)
        save(path, ask("catalog: check", f"from {numbers[0]}", f"""For each source below, check that it exists at that address and how people get its content. Use web search (standard mode) at most 4 times in total; one search can cover two sources.
access: api = documented API; bulk = whole-collection download; web = free to read on the site; registration; paywall; unknown.
licence: what search results state, else "unknown". evidence_url: a page from the results that supports the access label, else "". Use "unknown" or "no evidence found" when results do not settle it; do not fill in from memory. Notes under 15 words. Keep the numbers as given.

{listing}""", CHECK, search=True)["checks"])
    return load(path)

def run():
    with open(HERE.parent / "report/index-of-indexes.csv", newline="") as f:
        rows = [{**r, "added": "first report"} for r in csv.DictReader(f)]
    known = ", ".join(sorted({site(r["url"]) for r in rows}))
    with ThreadPoolExecutor(6) as pool:
        found = list(pool.map(lambda gap: find_new(gap, known), GAPS))
    # Take turns between subjects until we reach the goal, skipping sites we already have.
    seen = {site(r["url"]) for r in rows}
    for turn in range(11):
        for group in found:
            if turn < len(group) and len(rows) < GOAL and site(group[turn]["url"]) not in seen:
                seen.add(site(group[turn]["url"]))
                rows.append({**group[turn], "added": "5M run"})
    unsure = [i for i, r in enumerate(rows) if r.get("page_opened") == "no"]
    with ThreadPoolExecutor(6) as pool:
        groups = pool.map(lambda numbers: check(numbers, rows), [unsure[i:i + 6] for i in range(0, len(unsure), 6)])
        checks = {c["number"]: c for group in groups for c in group}
    columns = ["name", "country", "domain", "type", "language", "url", "why_it_matters", "added"]
    with open(INDEX / "source-catalog.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns + ["access", "licence", "how_checked", "evidence_url", "note"])
        for i, r in enumerate(rows):
            c = checks.get(i)
            if c:
                basis = "re-checked by search: " + c["status"]
            elif i in unsure:
                basis = "not checked"
            else:
                basis = "found by search, not opened" if r["added"] == "5M run" else "page opened for first report"
            writer.writerow([r[k] for k in columns] + [(c or r)["access"], (c or {}).get("licence") or r.get("licence") or r.get("license_note", ""),
                            basis, (c or {}).get("evidence_url", ""), (c or {}).get("note", "")])
    print(f"{len(rows)} sources, {len(checks)} of {len(unsure)} shaky entries re-checked")

if __name__ == "__main__":
    run()
