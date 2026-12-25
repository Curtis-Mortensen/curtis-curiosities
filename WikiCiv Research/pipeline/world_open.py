# Why this file exists: a title is only worth something if the work behind it can be opened. This
# file tries 40 links for each language, exactly as our reading step would, and counts how many
# give real text. No AI, no tokens.
# Saves atlas/world/can-we-open-them.csv. The papers themselves are not kept.
import csv, random, re, subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from world_counts import WORLD, table, write

def attempt(work):
    """Download one paper. Answers: opened, scan (pictures of pages, needs letter reading), or not opened."""
    got = subprocess.run(["curl", "-sL", "-m", "25", "--max-filesize", "30000000", "-A", "Mozilla/5.0 (research index script)", work["pdf"]], capture_output=True).stdout
    if got[:4] != b"%PDF":
        return "not a paper"  # a login page, a robot check or a dead link
    text = subprocess.run(["pdftotext", "-l", "8", "-", "-"], input=got, capture_output=True).stdout.decode("utf8", "ignore")
    return "opened" if len(re.sub(r"\s", "", text)) > 1500 else "scan"

if __name__ == "__main__":
    works = defaultdict(list)
    for path in sorted((WORLD / "works").glob("*.csv")):
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                works[r["language"]].append(r)
    names = {r["code"]: r["language"] for r in table("languages")}
    pick = random.Random(12)
    chosen = {l: pick.sample(w, min(40, len(w))) for l, w in works.items() if len(w) >= 40}
    # Shuffled, so that no single college gets many requests at the same moment.
    jobs = [(l, r) for l, some in chosen.items() for r in some if r["pdf"].startswith("http")]
    pick.shuffle(jobs)
    results = defaultdict(list)
    with ThreadPoolExecutor(40) as pool:
        for (l, _), answer in zip(jobs, pool.map(lambda job: attempt(job[1]), jobs)):
            results[l].append(answer)
    rows = [[names.get(l, l), len(works[l]), len(some), len(results[l]), results[l].count("opened"), results[l].count("scan"), round(100 * (len(results[l]) - results[l].count("not a paper")) / len(some))] for l, some in chosen.items()]
    write("can-we-open-them", ["language", "useful_titles", "tried", "had_a_pdf_link", "opened_with_text", "opened_as_scan", "percent_we_can_get"], sorted(rows, key=lambda r: -r[1]))
    for r in sorted(rows, key=lambda r: -r[1]):
        print(r)
