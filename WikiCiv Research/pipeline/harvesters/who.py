# Why this file exists: it searches WHO IRIS, the World Health Organization's document library.
# Good for safe water and essential medicines. A document's files sit one step further in,
# so "fulltext" points at its list of files and fetch_text.py picks out the PDF.
from web import get_json, link
from harvesters.record import record

HOME = "https://iris.who.int"

def search(query, rows=25):
    found = get_json(link(HOME + "/server/api/discover/search/objects", query=query, size=rows, dsoType="item"))
    out = []
    for hit in found.get("_embedded", {}).get("searchResult", {}).get("_embedded", {}).get("objects", []):
        item = hit["_embedded"]["indexableObject"]
        first = lambda name: (item["metadata"].get(name) or [{"value": ""}])[0]["value"]
        out.append(record("WHO IRIS", item["name"], first("dc.description.abstract") or first("dc.description"),
            first("dc.date.issued"), f"{HOME}/handle/{item['handle']}",
            f"{HOME}/server/api/core/items/{item['uuid']}/bundles?embed=bitstreams", first("dc.rights")))
    return out
