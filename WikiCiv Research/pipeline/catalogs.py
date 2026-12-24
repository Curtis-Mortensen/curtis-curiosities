# Why this file exists: the atlas has to ask many libraries the same two things: "how many works
# do you have on this topic?" and "show me a few, starting from number N". Every library speaks a
# slightly different language, so each gets a small translator here. No AI, so no tokens.
# Each translator takes the topic's searches (a list of short phrases), a starting place and how
# many to show, and returns (total, records). map_topics.py uses them.
# Not here: the FAO library, HathiTrust and the USDA library turn scripts away, and Wikipedia
# limits them. We respect that, so the atlas has to describe those four by other means.
import json, urllib.request
from harvesters.record import clean, record
from web import get_json, link

def groups(searches):
    """["horse harness", "draft collar"] becomes (horse AND harness) OR (draft AND collar)."""
    return " OR ".join("(" + " AND ".join(s.split()) + ")" for s in searches)

def openalex(searches, start, rows, language="en", lucky_dip=False):
    """With lucky_dip, OpenAlex itself draws the works at random from every match."""
    chosen = {"sample": rows, "seed": 11} if lucky_dip else {"page": start // rows + 1}
    found = get_json(link("https://api.openalex.org/works", **{"filter": f"title_and_abstract.search:{groups(searches)},language:{language}",
        "per-page": rows, **chosen, "select": "id,ids,title,abstract_inverted_index,publication_year,best_oa_location,cited_by_count"}))
    out = []
    for w in found.get("results", []):
        words = sorted((i, word) for word, spots in (w["abstract_inverted_index"] or {}).items() for i in spots)
        pmcid = (w["ids"].get("pmcid") or "").rstrip("/").split("/")[-1].replace("PMC", "")
        place = w["best_oa_location"] or {}
        full = f"https://www.ebi.ac.uk/europepmc/webservices/rest/PMC{pmcid}/fullTextXML" if pmcid else place.get("pdf_url") or ""
        out.append(record("OpenAlex", w["title"], " ".join(x for _, x in words), w["publication_year"], w["ids"].get("doi") or w["id"], full, place.get("license")))
    return found.get("meta", {}).get("count", 0), out

def archive(searches, start, rows):
    fields = "&".join("fl[]=" + f for f in ("identifier", "title", "description", "year", "language", "imagecount", "access-restricted-item"))
    query = " OR ".join("(" + " AND ".join(f"(title:{w} OR subject:{w})" for w in s.split()) + ")" for s in searches)
    found = get_json("https://archive.org/advancedsearch.php?" + fields + "&" + link("", q=f"({query}) AND mediatype:texts", rows=rows, page=start // rows + 1, output="json", **{"sort[]": "downloads desc"})[1:]).get("response", {})
    # Books that can only be borrowed have no public text, so they get no download address.
    return found.get("numFound", 0), [record("Internet Archive", d["title"], d.get("description"), d.get("year"), "https://archive.org/details/" + d["identifier"],
        "" if d.get("access-restricted-item") else f"https://archive.org/download/{d['identifier']}/{d['identifier']}_djvu.txt") for d in found.get("docs", [])]

def dspace(name, host):
    """Several big libraries run the same software, so one translator serves them all."""
    def look(searches, start, rows):
        found = get_json(link(f"https://{host}/server/api/discover/search/objects", query=groups(searches), dsoType="item", size=rows, page=start // rows))
        result, out = found.get("_embedded", {}).get("searchResult", {}), []
        for hit in result.get("_embedded", {}).get("objects", []):
            item = hit["_embedded"]["indexableObject"]
            first = lambda key: (item["metadata"].get(key) or [{"value": ""}])[0]["value"]
            out.append(record(name, item["name"], first("dc.description.abstract") or first("dcterms.abstract") or first("dc.subject.mesh"), first("dc.date.issued") or first("dcterms.issued"),
                f"https://{host}/handle/{item['handle']}", f"https://{host}/server/api/core/items/{item['uuid']}/bundles?embed=bitstreams"))
        return result.get("page", {}).get("totalElements", 0), out
    return look

def wiki(name, api, page):
    def look(searches, start, rows):
        found = get_json(link(api, action="query", list="search", srsearch=searches[0], sroffset=start, srlimit=rows, format="json")).get("query", {})
        return found.get("searchinfo", {}).get("totalhits", 0), [record(name, d["title"], d["snippet"], "", page + d["title"].replace(" ", "_"), link(api, action="parse", page=d["title"], prop="text", formatversion=2, format="json"), "CC BY-SA") for d in found.get("search", [])]
    return look

def osti(searches, start, rows):
    request = urllib.request.Request(link("https://www.osti.gov/api/v1/records", title=searches[0], has_fulltext="true", rows=rows, page=start // rows + 1), headers={"User-Agent": "Mozilla/5.0"})
    reply = urllib.request.urlopen(request, timeout=45)
    works = json.loads(reply.read().strip() or b"[]")  # OSTI answers "nothing found" with a blank page
    return int(reply.headers.get("X-Total-Count") or 0), [record("OSTI", d["title"], d.get("description"), d.get("publication_date"), f"https://www.osti.gov/biblio/{d['osti_id']}", f"https://www.osti.gov/servlets/purl/{d['osti_id']}") for d in works]

def ntrs(searches, start, rows):
    found = get_json(link("https://ntrs.nasa.gov/api/citations/search", q=searches[0], **{"page.size": rows, "page.from": start}))
    return found.get("stats", {}).get("total", 0), [record("NASA NTRS", d["title"], d.get("abstract"), (d.get("publications") or [{}])[0].get("publicationDate"), f"https://ntrs.nasa.gov/citations/{d['id']}",
        "https://ntrs.nasa.gov" + d["downloads"][0]["links"]["original"] if d.get("downloads") else "") for d in found.get("results", [])]

def eric(searches, start, rows):
    found = get_json(link("https://api.ies.ed.gov/eric/", search=groups(searches), format="json", start=start, rows=rows, fields="id,title,description,publicationdateyear,e_fulltextauth")).get("response", {})
    return found.get("numFound", 0), [record("ERIC", d["title"], d.get("description"), d.get("publicationdateyear"), "https://eric.ed.gov/?id=" + d["id"], f"https://files.eric.ed.gov/fulltext/{d['id']}.pdf" if d.get("e_fulltextauth") else "") for d in found.get("docs", [])]

def openlibrary(searches, start, rows):
    found = get_json(link("https://openlibrary.org/search.json", q=searches[0], offset=start, limit=rows, fields="key,title,subtitle,subject,first_publish_year,ia,public_scan_b"))
    return found.get("numFound", 0), [record("Open Library", d["title"] + " " + d.get("subtitle", ""), "; ".join(d.get("subject", [])[:8]), d.get("first_publish_year"), "https://openlibrary.org" + d["key"],
        f"https://archive.org/download/{d['ia'][0]}/{d['ia'][0]}_djvu.txt" if d.get("public_scan_b") and d.get("ia") else "") for d in found.get("docs", [])]

def datacite(searches, start, rows):
    found = get_json(link("https://api.datacite.org/dois", query=" OR ".join("(" + " AND ".join(f"titles.title:{w}" for w in s.split()) + ")" for s in searches), **{"resource-type-id": "dataset", "page[size]": rows, "page[number]": start // rows + 1}))
    return found.get("meta", {}).get("total", 0), [record("DataCite data sets", d["attributes"]["titles"][0]["title"], (d["attributes"]["descriptions"] or [{}])[0].get("description"), d["attributes"]["publicationYear"], "https://doi.org/" + d["id"]) for d in found.get("data", []) if d["attributes"]["titles"]]

CATALOGS = {
    "OpenAlex": openalex, "Internet Archive": archive, "Open Library": openlibrary,
    "WHO IRIS": dspace("WHO IRIS", "iris.who.int"), "CGSpace": dspace("CGSpace", "cgspace.cgiar.org"),
    "OSTI": osti, "NASA NTRS": ntrs, "ERIC": eric, "DataCite data sets": datacite,
    "Appropedia": wiki("Appropedia", "https://www.appropedia.org/w/api.php", "https://www.appropedia.org/"),
    "Energypedia": wiki("Energypedia", "https://energypedia.info/api.php", "https://energypedia.info/wiki/"),
    "WikiCiv": wiki("WikiCiv", "https://wikiciv.org/api.php", "https://wikiciv.org/wiki/"),
}
