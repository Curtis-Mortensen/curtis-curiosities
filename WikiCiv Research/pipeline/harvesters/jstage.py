# Why this file exists: it searches J-STAGE, Japan's library of science journals.
# Searches are in Japanese. J-STAGE sends titles only, so there are no abstracts to screen.
import xml.etree.ElementTree as ET
from web import download, link
from harvesters.record import record

ATOM = "{http://www.w3.org/2005/Atom}"

def search(query, rows=25):
    raw = download(link("https://api.jstage.jst.go.jp/searchapi/do", service=3, text=query, count=rows))
    out = []
    for entry in ET.fromstring(raw).iter(ATOM + "entry") if raw else []:
        # Prefer the English title when the journal gives one.
        first = lambda tag: next((e.text for e in entry.find(ATOM + tag) or [] if e.text), "")
        out.append(record("J-STAGE", first("article_title"), "", entry.findtext(ATOM + "pubyear"), first("article_link")))
    return out
