# Why this file exists: it searches DOAJ, a directory of open-access journals from many
# countries, including small farming journals the bigger catalogs rank low.
import urllib.parse
from web import get_json
from harvesters.record import record

def search(query, rows=25):
    query = " AND ".join(query.split())  # without AND, one matching word is enough
    found = get_json(f"https://doaj.org/api/search/articles/{urllib.parse.quote(query)}?pageSize={rows}")
    out = []
    for r in found.get("results", []):
        paper = r["bibjson"]
        links = [l["url"] for l in paper.get("link", []) if l.get("url")]
        out.append(record("DOAJ", paper.get("title"), paper.get("abstract"), paper.get("year"), links[0] if links else ""))
    return out
