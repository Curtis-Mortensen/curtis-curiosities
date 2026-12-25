# Why this file exists: the world map starts here. OpenAlex, a free index of about 400 million
# papers, theses and reports, sorts every work into one of 4,516 subjects, whatever language it is
# written in. So once we know which subjects matter for rebuilding, we can count and collect works
# in Indonesian or Portuguese without translating a single search.
# Haiku reads the 4,516 subject names and keeps the practical ones, and says which of our eight
# branches each belongs to. Saves atlas/world/subjects.csv.
# Next steps: world_counts.py (where the works are) and world_titles.py (which ones look useful).
import csv, re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import ATLAS, CACHE, load, save
from web import get_json, link

BRANCHES = ["Agriculture", "Livestock", "Health", "Buildings", "Tools and materials", "Power and electricity", "Transport", "Organization"]

def all_subjects():
    done = CACHE / "world" / "openalex-topics.json"
    if not done.exists():
        pages = [get_json(link("https://api.openalex.org/topics", **{"per-page": 200, "page": n})) for n in range(1, 24)]
        save(done, [{"id": t["id"].split("/")[-1], "name": t["display_name"], "about": t["description"], "field": t["field"]["display_name"]} for p in pages for t in p["results"]])
    return load(done)

def choose(batch):
    """One batch of 300 subjects. Haiku answers one line for each subject worth keeping."""
    done = CACHE / "world" / "choose" / f"{batch[0]['id']}.json"
    if not done.exists():
        listing = "\n".join(f"{t['id']} | {t['name']} | {t['about'][:160]}" for t in batch)
        save(done, ask("world subjects", batch[0]["id"], f"""We are mapping where practical knowledge is kept, for people who must feed, house, heal and organise themselves after a global catastrophe, by hand or with simple machines, in any climate.
Below are research subjects. For each one that would hold knowledge such people could use, write one line: id,score,branch number
Score 2 = much of the work is directly usable (growing, breeding, storing, building, treating, making, repairing, measuring, organising). Score 1 = some of it is.
Leave out subjects that need advanced laboratories, computers or molecular biology, and pure theory.
Branches: {", ".join(f"{n}={b}" for n, b in enumerate(BRANCHES, 1))}
Write only those lines and nothing else.

{listing}"""))
    return re.findall(r"(T\d+)\s*,\s*([12])\s*,\s*([1-8])", load(done))

if __name__ == "__main__":
    subjects = all_subjects()
    with ThreadPoolExecutor(8) as pool:
        kept = {i: (s, b) for answer in pool.map(choose, [subjects[n:n + 300] for n in range(0, len(subjects), 300)]) for i, s, b in answer}
    (ATLAS / "world").mkdir(exist_ok=True)
    with open(ATLAS / "world" / "subjects.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["subject", "useful_1_to_2", "branch", "name", "field"])
        out.writerows([t["id"], kept[t["id"]][0], BRANCHES[int(kept[t["id"]][1]) - 1], t["name"], t["field"]] for t in subjects if t["id"] in kept)
    print(len(kept), "subjects kept of", len(subjects))
