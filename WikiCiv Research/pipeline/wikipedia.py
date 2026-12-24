# Why this file exists: Wikipedia limits how fast scripts may search it, but it also gives the whole
# encyclopedia away as one 27 GB file, plus an index saying where each article sits inside that file.
# So we download only the index, find the titles we want, and fetch just the small slices holding
# them. This is the route Wikipedia asks scripts to use. No AI, no tokens.
import bz2, re, urllib.request
from paths import CACHE

DUMP = "https://dumps.wikimedia.org/enwiki/latest/enwiki-latest-pages-articles-multistream"
INDEX_FILE = CACHE / "wikipedia-index.txt.bz2"

def get(url, start=None, end=None):
    headers = {"User-Agent": "Mozilla/5.0 (research index script)"} | ({"Range": f"bytes={start}-{end}"} if start is not None else {})
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=600).read()

def find(titles):
    """Return {title: (where its slice starts, where the next slice starts)} for the titles that exist."""
    if not INDEX_FILE.exists():
        INDEX_FILE.write_bytes(get(DUMP + "-index.txt.bz2"))
    wanted, places, waiting, last = {t.lower() for t in titles}, {}, [], 0
    with bz2.open(INDEX_FILE, "rt") as f:
        for line in f:  # each line is "start:page number:title"
            start, _, title = line.rstrip("\n").split(":", 2)
            start = int(start)
            if start != last:  # a new slice begins, so now we know where the old one ended
                for t in waiting:
                    places[t] = (last, start - 1)
                waiting, last = [], start
            if title.lower() in wanted:
                waiting.append(title)
    return places

def read(title, place):
    """Return the article's text with most of the wiki markup taken out."""
    slice_ = bz2.decompress(get(DUMP + ".xml.bz2", *place)).decode("utf8")
    page = slice_.split(f"<title>{title.replace('&', '&amp;')}</title>", 1)[1].split("</page>", 1)[0]
    text = page.split("<text", 1)[1].split(">", 1)[1].split("</text>")[0]
    text = text.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&amp;", "&")
    text = re.sub(r"(?s)<ref[^>/]*/>|<ref.*?</ref>|<!--.*?-->", "", text)
    for _ in range(4):  # templates sit inside each other like boxes, so peel from the inside out
        text = re.sub(r"\{\{[^{}]*\}\}", "", text)
    text = re.sub(r"\[\[(?:File|Image|Category):[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]", "", text)
    return re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", text).replace("'''", "").replace("''", "")
