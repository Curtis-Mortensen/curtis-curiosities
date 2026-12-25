# Why this file exists: the broad map. It asks OpenAlex to count works, and counting is free.
# It answers four questions about the subjects world_topics.py chose:
#   1. In which languages is each subject written about?      -> atlas/world/languages.csv
#   2. Which countries do the authors work in?                -> atlas/world/countries.csv
#   3. Which colleges and institutes write about it?          -> atlas/world/colleges.csv
#   4. Which online archives keep the "grey" works: theses and reports that no journal
#      published, so ordinary searches miss them?             -> atlas/world/archives.csv
# Only works that are free to read are counted. A count says where to look, not how good it is.
import csv, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from paths import ATLAS, CACHE, load, save
from web import get_json, link

WORLD = ATLAS / "world"
# Data sets are left out: millions of them are single museum specimens, which would drown the rest.
FREE = "open_access.is_oa:true,type:article|dissertation|report|book|book-chapter|conference-paper"
GREY = "open_access.is_oa:true,type:dissertation|report"

def table(name):
    with open(WORLD / f"{name}.csv", newline="") as f:
        return list(csv.DictReader(f))

def write(name, header, rows):
    with open(WORLD / f"{name}.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(header)
        out.writerows(rows)

def count(job):
    """One question to OpenAlex: of the works matching this filter, how many fall in each group?"""
    key, which, by = job
    done = CACHE / "world" / "counts" / f"{key}.json"
    if not done.exists():
        found = get_json(link("https://api.openalex.org/works", filter=which, group_by=by, **{"per-page": 200}))
        if "group_by" in found:  # a failed download is not saved, so running this again fills the hole
            save(done, [[g["key"].split("/")[-1], g["key_display_name"], g["count"]] for g in found["group_by"]])
    return key, load(done) if done.exists() else []

def ask_all(jobs):
    with ThreadPoolExecutor(20) as pool:
        return dict(pool.map(count, jobs))

def details(kind, ids, fields):
    """Look up names and places for many colleges or archives, 100 at a time."""
    asks = [ids[n:n + 100] for n in range(0, len(ids), 100)]
    with ThreadPoolExecutor(10) as pool:
        pages = pool.map(lambda some: get_json(link(f"https://api.openalex.org/{kind}", filter="ids.openalex:" + "|".join(some), select=fields, **{"per-page": 100})), asks)
        return {x["id"].split("/")[-1]: x for p in pages for x in p.get("results", [])}

def bundles(subjects):
    """OpenAlex asks scripts to put at most 10 subjects in one question, so each branch is cut into tens."""
    ids = defaultdict(list)
    for s in subjects:
        ids[s["branch"]].append(s["subject"])
    return [(b, n, "|".join(i[n:n + 10])) for b, i in ids.items() for n in range(0, len(i), 10)]

if __name__ == "__main__":
    subjects = table("subjects")
    # 1 and 2: languages and countries, one subject at a time, for all free works and for grey ones
    kinds = {"free": FREE, "grey": GREY}
    ways = {"language": "language", "country": "authorships.countries"}
    got = ask_all([(f"{s['subject']}-{k}-{w}", f"{f},primary_topic.id:{s['subject']}", by) for s in subjects for k, f in kinds.items() for w, by in ways.items()])
    for way, name in (("language", "languages"), ("country", "countries")):
        rows = []
        for s in subjects:
            grey = {g[0]: g[2] for g in got[f"{s['subject']}-grey-{way}"]}
            rows += [[s["subject"], s["branch"], s["name"], code, label, n, grey.get(code, 0)] for code, label, n in got[f"{s['subject']}-free-{way}"] if code != "unknown"]
        write(name, ["subject", "branch", "name", "code", way, "free_works", "of_which_theses_and_reports"], rows)
        print(name, len(rows), flush=True)
    # 3: colleges, country by country, so that small countries are not hidden behind big ones
    codes = sorted({r["code"] for r in table("countries")})
    places = {r["code"]: r["country"] for r in table("countries")}
    parts = bundles(subjects)
    got = ask_all([(f"college-{c}-{b}-{n}", f"{FREE},authorships.countries:{c},primary_topic.id:{ids}", "authorships.institutions.id") for c in codes for b, n, ids in parts])
    totals = defaultdict(Counter)
    for key, groups in got.items():
        for i, _, n in groups:
            totals[i][key.split("-")[2]] += n
    # Under 15 works is mostly visitors and mistakes.
    about = details("institutions", [i for i, t in totals.items() if t.total() >= 15 and i.startswith("I")], "id,display_name,type,country_code,geo,homepage_url,works_count")
    rows = [[places.get(a["country_code"], a["country_code"]), a["display_name"], a["type"], a["geo"]["city"], a["geo"]["region"], totals[i].total(), a["works_count"], totals[i].most_common(1)[0][0],
             "; ".join(f"{b} {n}" for b, n in totals[i].most_common(4)), a["homepage_url"], i] for i, a in about.items()]
    write("colleges", ["country", "college", "type", "city", "region", "practical_free_works", "all_works", "main_branch", "branches", "home_page", "openalex"], sorted(rows, key=lambda r: (r[0] or "", -r[5])))
    print("colleges", len(rows), flush=True)
    # 4: archives of theses and reports, language by language
    spoken = Counter()
    for r in table("languages"):
        spoken[r["code"]] += int(r["of_which_theses_and_reports"])
    got = ask_all([(f"archive-{l}-{b}-{n}", f"{GREY},language:{l},primary_topic.id:{ids}", "primary_location.source.id") for l, k in spoken.items() if k >= 30 for b, n, ids in parts])
    totals, tongues = defaultdict(Counter), defaultdict(Counter)
    for key, groups in got.items():
        _, tongue, branch, _ = key.split("-")
        for i, _, n in groups:
            totals[i][branch] += n
            tongues[i][tongue] += n
    about = details("sources", [i for i, t in totals.items() if t.total() >= 15 and i.startswith("S")], "id,display_name,type,country_code,homepage_url,host_organization_name")
    rows = [[a["display_name"], a["type"], a["host_organization_name"], places.get(a["country_code"], a["country_code"]), "; ".join(f"{t} {n}" for t, n in tongues[i].most_common(4)), totals[i].total(),
             "; ".join(f"{b} {n}" for b, n in totals[i].most_common(4)), a["homepage_url"], i] for i, a in about.items()]
    write("archives", ["archive", "type", "kept_by", "country", "languages", "theses_and_reports", "branches", "home_page", "openalex"], sorted(rows, key=lambda r: -r[5]))
    print("archives", len(rows))
