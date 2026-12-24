# Why this file exists: it finds the works that experts in each subject lean on most.
# For each of our five subjects it takes the 200 most cited papers, looks at what THEY cite,
# and counts which older works keep coming up. No AI, so no tokens.
# It uses the searches in data/pools.json. Saves index/citation-map.csv.
# Remember: being cited a lot shows academic attention, not that something is useful.
import csv, json
from collections import Counter
from paths import HERE, INDEX
from web import get_json, link

API = "https://api.openalex.org/works"

def run():
    with open(INDEX / "citation-map.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["domain", "rank", "cited_by_how_many_of_top_200", "total_citations", "year", "title", "link"])
        for domain, pool in json.loads((HERE.parent / "data/pools.json").read_text()).items():
            top = get_json(link(API, **{"filter": "title_and_abstract.search:" + pool["query"], "sort": "cited_by_count:desc",
                                        "per-page": 200, "select": "id,referenced_works"}))["results"]
            counts = Counter(ref.split("/")[-1] for work in top for ref in work["referenced_works"]).most_common(25)
            details = get_json(link(API, **{"filter": "openalex:" + "|".join(i for i, _ in counts), "per-page": 25,
                                            "select": "id,doi,title,publication_year,cited_by_count"}))["results"]
            by_id = {w["id"].split("/")[-1]: w for w in details}
            for rank, (work_id, count) in enumerate(counts, 1):
                w = by_id.get(work_id)
                if w:
                    writer.writerow([domain, rank, count, w["cited_by_count"], w["publication_year"], w["title"], w["doi"] or w["id"]])
            print(domain, len(top), "papers,", len(by_id), "shared references")

if __name__ == "__main__":
    run()
