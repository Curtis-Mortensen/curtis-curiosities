# Why this file exists: it searches NTRS, NASA's library of technical reports.
# Good for aircraft metals. Only results with a downloadable file get a full-text address.
from web import get_json, link
from harvesters.record import record

HOME = "https://ntrs.nasa.gov"

def search(query, rows=25):
    out = []
    for r in get_json(link(HOME + "/api/citations/search", **{"q": query, "page.size": rows})).get("results", []):
        files = r.get("downloads") or []
        out.append(record("NASA NTRS", r["title"], r.get("abstract"), r.get("distributionDate"),
                          f"{HOME}/citations/{r['id']}", HOME + files[0]["links"]["original"] if files else ""))
    return out
