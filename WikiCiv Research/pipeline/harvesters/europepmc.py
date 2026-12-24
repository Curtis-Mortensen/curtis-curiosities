# Why this file exists: it searches Europe PMC, a free library of medical and life-science papers.
# We only ask for open-access papers, because those can be downloaded and read in full.
from web import get_json, link
from harvesters.record import record

BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/"

def search(query, rows=25):
    found = get_json(link(BASE + "search", query=f"({query}) AND OPEN_ACCESS:y AND IN_EPMC:y",
                          format="json", pageSize=rows, resultType="core"))
    return [record("Europe PMC", p["title"], p.get("abstractText"), p.get("pubYear"),
                   f"https://europepmc.org/article/PMC/{p['pmcid']}", f"{BASE}{p['pmcid']}/fullTextXML", p.get("license"))
            for p in found.get("resultList", {}).get("result", []) if "pmcid" in p]  # book chapters have no paper number
