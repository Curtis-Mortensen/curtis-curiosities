# Why this file exists: step 4. It downloads the real documents and turns them into plain text,
# so Haiku reads the actual words and not somebody's summary. No AI, so no tokens.
# Long documents are trimmed to the parts that mention the question's key words most.
# Saves cache/text/<question>.json, a list of documents with their text.
import html, re
from concurrent.futures import ThreadPoolExecutor
from paths import CACHE, load, save
from web import download, get_json, pdf_to_text

DOCUMENTS = 9       # how many documents to read per question
LETTERS = 40_000    # how much of each document to keep (about 10,000 tokens)
PIECE = 3_000       # long documents are cut into pieces this size and the best pieces kept

def to_text(url):
    """Download one document and return its words."""
    if url.endswith("embed=bitstreams"):  # WHO: this is a list of files, so find the PDF in it
        bundles = get_json(url).get("_embedded", {}).get("bundles", [])
        files = [b for x in bundles if x["name"] == "ORIGINAL" for b in x["_embedded"]["bitstreams"]["_embedded"]["bitstreams"]]
        if not files:
            return ""
        url = files[0]["_links"]["content"]["href"]
    url = url.replace("http://", "https://")  # only secure addresses get through from here
    # PubMed Central web pages block scripts, but Europe PMC officially serves the same papers.
    paper = re.search(r"ncbi\.nlm\.nih\.gov/.*?(PMC\d+)", url)
    if paper:
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{paper[1]}/fullTextXML"
    raw = download(url) or b""
    if raw[:4] == b"%PDF":
        return pdf_to_text(raw)
    page = re.sub(r"(?is)<(script|style|ref-list|nav|footer).*?</\1>", " ", raw.decode("utf8", "ignore"))
    page = re.sub(r"</(td|th)>", " | ", page)
    page = re.sub(r"</(p|tr|li|h\d|title|div)>|<br ?/?>", "\n", page)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", html.unescape(re.sub(r"<[^>]+>", " ", page))))

def best_parts(text, terms):
    """Keep the start of the document plus the pieces that use the key words most."""
    text = re.sub(r" {3,}", "  ", text)
    pieces = [text[i:i + PIECE] for i in range(0, len(text), PIECE)]
    if len(text) <= LETTERS:
        return text
    def value(i):  # variety of key words matters more than repeats of one word
        low = pieces[i].lower()
        return sum(min(low.count(t.lower()), 4) for t in terms) + 3 * sum(t.lower() in low for t in terms)
    ranked = sorted(range(1, len(pieces)), key=value, reverse=True)[:LETTERS // PIECE - 1]
    return "\n[...]\n".join(pieces[i] for i in [0] + sorted(ranked))

def fetch(question):
    done = CACHE / "text" / f"{question['id']}.json"
    if done.exists():
        return
    pages = [{"title": p["title"], "link": p["url"], "fulltext": p["url"], "source": "web search", "licence": ""}
             for p in load(CACHE / "pages" / f"{question['id']}.json")]
    papers = [r for r in load(CACHE / "screened" / f"{question['id']}.json") if r["score"] == "2" and r["fulltext"]]
    # Try a few more than we need, because some downloads fail or turn out to be scans.
    sources = list({s["fulltext"]: s for s in pages + papers}.values())[:DOCUMENTS + 7]
    with ThreadPoolExecutor(5) as pool:
        texts = list(pool.map(lambda s: to_text(s["fulltext"]), sources))
    # Shorter than 1,500 letters is an error page or a scan with no text in it.
    documents = [{**{k: s[k] for k in ("title", "link", "source", "licence")}, "text": best_parts(text, question["terms"])}
                 for s, text in zip(sources, texts) if len(text) > 1500][:DOCUMENTS]
    save(done, documents)
    print(f"  {question['id']}: {len(documents)} documents ready from {len(sources)} tried", flush=True)

def run(questions):
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(fetch, questions))
