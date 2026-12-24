# Why this file exists: it searches OpenAlex, a free catalog of about 300 million research works.
# It is also how we find Chinese and Japanese papers, by asking for one language at a time.
from web import get_json, link
from harvesters.record import record

def search(query, rows=25, language=None):
    wanted = "title_and_abstract.search:" + query + (f",language:{language}" if language else "")
    found = get_json(link("https://api.openalex.org/works", **{"filter": wanted, "per-page": rows,
        "select": "id,ids,title,abstract_inverted_index,publication_year,best_oa_location"}))
    out = []
    for work in found.get("results", []):
        # OpenAlex stores an abstract as "word: positions", so we put the words back in order.
        places = sorted((i, word) for word, spots in (work["abstract_inverted_index"] or {}).items() for i in spots)
        # A paper that is also in PubMed Central can be read in full through Europe PMC.
        pmcid = (work["ids"].get("pmcid") or "").rstrip("/").split("/")[-1]
        pmcid = pmcid if pmcid.startswith("PMC") or not pmcid else "PMC" + pmcid
        out.append(record("OpenAlex", work["title"], " ".join(w for _, w in places), work["publication_year"],
            work["ids"].get("doi") or work["id"],
            f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML" if pmcid else "",
            (work["best_oa_location"] or {}).get("license")))
    return out
