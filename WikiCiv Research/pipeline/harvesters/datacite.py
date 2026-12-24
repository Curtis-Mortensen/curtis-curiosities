# Why this file exists: it searches DataCite, a catalog of research datasets (tables of
# measurements, not papers). It gives us pointers to data. We do not download the data itself.
from web import get_json, link
from harvesters.record import record

def search(query, rows=25):
    found = get_json(link("https://api.datacite.org/dois", **{"query": query, "page[size]": rows, "resource-type-id": "dataset"}))
    out = []
    for d in found.get("data", []):
        a = d["attributes"]
        out.append(record("DataCite", a["titles"][0]["title"] if a["titles"] else "",
            a["descriptions"][0].get("description") if a["descriptions"] else "", a["publicationYear"],
            "https://doi.org/" + a["doi"], "", a["rightsList"][0].get("rightsIdentifier") if a["rightsList"] else ""))
    return out
