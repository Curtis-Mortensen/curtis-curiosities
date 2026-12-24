# Why this file exists: every library describes its papers differently. This turns them all
# into the same simple shape, so later steps never need to know which library one came from.
#   link     = page a person can open
#   fulltext = address a script can download the whole document from, or "" if there is none
import html, re

def clean(text):
    """Remove web page tags and tidy the spaces."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(str(text or "")))).strip()

def record(source, title, abstract="", year="", link="", fulltext="", licence=""):
    return {"source": source, "title": clean(title), "abstract": clean(abstract)[:600],
            "year": str(year or "")[:4], "link": link or "", "fulltext": fulltext or "", "licence": licence or ""}
