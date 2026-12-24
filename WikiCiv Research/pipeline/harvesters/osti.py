# Why this file exists: it searches OSTI, the U.S. Department of Energy's report library.
# Good for metals, boilers and radiation. Many reports can be downloaded in full.
# OSTI sorts by newest, not by best match, so we search titles for short phrases instead
# (the "osti" list in questions.json).
from web import get_json, link
from harvesters.record import record

def search(query, rows=25):
    out = []
    for r in get_json(link("https://www.osti.gov/api/v1/records", title=query, rows=rows)) or []:
        links = {l["rel"]: l["href"] for l in r["links"]}
        out.append(record("OSTI", r["title"], r.get("description"), r.get("publication_date"),
                          links.get("citation"), links.get("fulltext")))
    return out
