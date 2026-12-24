# Why this file exists: it searches the Internet Archive for old handbooks and manuals,
# which research catalogs mostly miss. We record where they are but cannot read them in
# full: the files sit on ever-changing server names that this environment does not allow.
from web import get_json, link
from harvesters.record import record

def search(query, rows=15):
    found = get_json("https://archive.org/advancedsearch.php?fl[]=identifier&fl[]=title&fl[]=description&fl[]=year&fl[]=licenseurl&"
        + link("", q=f"title:({query}) AND mediatype:texts", rows=rows, output="json", **{"sort[]": "downloads desc"})[1:])
    return [record("Internet Archive", d["title"], d.get("description"), d.get("year"),
                   "https://archive.org/details/" + d["identifier"], "", d.get("licenseurl"))
            for d in found.get("response", {}).get("docs", [])]
