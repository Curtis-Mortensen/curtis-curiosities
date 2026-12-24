# Why this file exists: round 2's replacement for harvest, screen and find_pages. It collects
# about seven good documents for a question: first the hand-picked shelf (free), then a few
# more that Haiku finds by searching the web for the handbooks named in briefs.py.
# From each document it keeps the passages that match each PART of the question, so a
# 900-page manual gives up the right pages. Saves cache/text2/<question>.json.
import re
from concurrent.futures import ThreadPoolExecutor
from fetch_text import PIECE, to_text
from find_pages import SCHEMA, SITES
from haiku import ask
from paths import CACHE, load, save
from shelf import SHELF
from web import get_json, link

DOCUMENTS = 7
PIECES = 14  # pieces of 3,000 letters kept per document
MORE_SITES = ["cdn.who.int", "stacks.cdc.gov", "nvlpubs.nist.gov", "ars.usda.gov", "nrcs.usda.gov", "epa.gov", "nrc.gov",
              "pubs.usgs.gov", "docs.nrel.gov", "gutenberg.org", "cgspace.cgiar.org"]

def from_shelf(entry):
    """Turn a shelf entry into a title, a page people can open, and an address to download."""
    kind, _, number = entry.partition(":")
    if kind == "book":
        page = f"https://www.gutenberg.org/ebooks/{number}"
        return {"title": "", "link": page, "source": "hand-picked", "fulltext": f"https://www.gutenberg.org/cache/epub/{number}/pg{number}.txt"}
    if kind == "who":
        item = get_json(link("https://iris.who.int/server/api/pid/find", id=number))
        return {"title": item["name"], "link": f"https://iris.who.int/handle/{number}", "source": "hand-picked",
                "fulltext": f"https://iris.who.int/server/api/core/items/{item['uuid']}/bundles?embed=bitstreams"}
    url, _, title = entry.partition(" | ")
    return {"title": title, "link": url, "source": "hand-picked", "fulltext": url}

def search_web(question, searches):
    path = CACHE / "pages2" / f"{question['id']}.json"
    if not path.exists():
        parts = "\n".join(f"- {name}" for name, _ in question["parts"])
        save(path, ask("find pages", question["id"] + " r2", f"""Find up to 9 pages or PDFs that answer this for people with very few resources: {question['question']}
Parts to cover:
{parts}
Try to find these handbooks, or chapters of them: {'; '.join(question['look_for'])}.
Use web search at most {searches} times, in standard mode, and always pass allowed_domains with some of: {', '.join(SITES + MORE_SITES)}.
Prefer the chapter or PDF that holds the actual numbers and steps. Avoid news, landing pages and abstracts.
Return only addresses that appeared in your search results, copied exactly.""", SCHEMA, search=True)["pages"])
    return [{"title": p["title"], "link": p["url"], "source": "web search", "fulltext": p["url"]} for p in load(path)]

def best_pieces(text, parts):
    """Keep the opening of the document, then take turns picking the best piece for each part."""
    text = re.sub(r" {3,}", "  ", text)
    pieces = [text[i:i + PIECE] for i in range(0, len(text), PIECE)]
    if len(pieces) <= PIECES:
        return text
    low = [p.lower() for p in pieces]
    # A piece scores well for a part when it holds many different key words, and some numbers.
    def value(i, terms):
        return sum(3 + min(low[i].count(t.lower()), 4) for t in terms if t.lower() in low[i]) + min(len(re.findall(r"\d", low[i])), 60) / 30
    ranked = [sorted(range(1, len(pieces)), key=lambda i: value(i, terms), reverse=True) for _, terms in parts]
    chosen = {0}
    while len(chosen) < PIECES:
        for order in ranked:
            if len(chosen) < PIECES:
                chosen.add(next(i for i in order if i not in chosen))
    return "\n[...]\n".join(pieces[i] for i in sorted(chosen))

def gather(question):
    path = CACHE / "text2" / f"{question['id']}.json"
    if path.exists():
        return
    picked = [from_shelf(e) for e in SHELF.get(question["id"], [])]
    # A full shelf needs no searching. A web search costs as much as reading a whole document.
    found = search_web(question, 3 if len(picked) < 3 else 2) if len(picked) < 5 else []
    old = {s["link"] for s in question["base"]["sources"]}
    sources = [s for s in {s["link"]: s for s in picked + found}.values() if s["link"] not in old]
    with ThreadPoolExecutor(5) as pool:
        texts = list(pool.map(lambda s: to_text(s["fulltext"]), sources))
    documents = []
    for source, text in zip(sources, texts):
        if len(text) > 1500 and len(documents) < DOCUMENTS:
            # Gutenberg books state their title on the first lines.
            title = source["title"] or (re.search(r"Title:\s*(.+)", text[:3000]) or [0, source["link"].split("/")[-1]])[1].strip()
            documents.append({"title": title, "link": source["link"], "source": source["source"], "text": best_pieces(text, question["parts"])})
    save(path, documents)
    print(f"  {question['id']}: {len(documents)} documents from {len(sources)} tried", flush=True)

def run(questions):
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(gather, questions))
