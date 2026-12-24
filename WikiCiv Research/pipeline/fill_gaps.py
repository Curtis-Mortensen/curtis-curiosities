# Why this file exists: it fills the holes listed in gaps.py. For each one it opens the whole
# document, cuts out only the pages around the answer, and gives them to the same double check
# as before (deepen.py: one Haiku picks facts, code finds the quotes, a second Haiku judges them).
# Good facts are added to index/facts/. The cards are then edited by hand and finish_cards.py
# rebuilds their source lists.
#   python3 fill_gaps.py        python3 fill_gaps.py look   (only shows what was found, costs nothing)
import re, sys
from concurrent.futures import ThreadPoolExecutor
from deepen import read_and_check
from fetch_text import to_text
from gaps import GAPS
from gather import from_shelf
from haiku import spent
from paths import CACHE, INDEX, load, save

def passages(text, words):
    """Join up the stretches of text that lie around each place the words appear."""
    text = re.sub(r" {3,}", "  ", text)
    spans = []
    for hit in re.finditer(words, text, flags=re.I):
        start, end = max(0, hit.start() - 900), hit.end() + 2200
        if spans and start < spans[-1][1]:
            spans[-1][1] = end
        elif len(spans) < 6:
            spans.append([start, end])
    return "\n[...]\n".join(text[a:b] for a, b in spans)[:18_000]

def open_gap(gap):
    card, part, entry, words, ask_for = gap
    document = from_shelf(entry)
    text = to_text(document["fulltext"])
    title = document["title"] or re.search(r"Title:\s*(.+)", text)[1].strip()  # old books name themselves on page one
    return {**document, "title": title, "text": passages(text, words)}

with ThreadPoolExecutor(6) as pool:
    documents = list(pool.map(open_gap, GAPS))
for gap, document in zip(GAPS, documents):
    print(gap[0], len(document["text"]), "letters from", document["title"][:70], flush=True)
if sys.argv[1:] == ["look"]:
    sys.exit()

def answer(pair):
    number, ((card, part, _, _, ask_for), document) = pair
    book = load(next((INDEX / "facts").glob(card + "*")))
    question = {"id": f"gap-{card}", "question": f"{book['question']} In particular: {ask_for}", "parts": [(p, None) for p in book["parts"]]}
    return read_and_check(question, number, document) if document["text"] else {"licence": "", "facts": [], "rejected": [], "bad_quotes": 0}

with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(answer, enumerate(zip(GAPS, documents))))
done = CACHE / "gaps-added.json"
if not done.exists():
    for (card, *_), document, result in zip(GAPS, documents, results):
        path = next((INDEX / "facts").glob(card + "*"))
        book = load(path)
        source = f"S{len(book['sources']) + 1}"
        next_fact = max(int(f["id"][1:]) for f in book["facts"]) + 1
        book["sources"].append({"id": source, "title": document["title"], "link": document["link"], "found_through": "gap filling", "licence": result["licence"], "facts_kept": len(result["facts"])})
        book["quotes_not_found"] += result["bad_quotes"]
        book["rejected_by_checker"] += [{**r, "id": f"{source}/{r['id']}"} for r in result["rejected"]]
        print(f"\n{card} {source} {document['title'][:60]}  (rejected: {[r['why'] for r in result['rejected']] if result['rejected'] else 0})")
        for n, fact in enumerate(result["facts"], next_fact):
            book["facts"].append({"id": f"F{n}", "source": source, **fact})
            print(f"  F{n} {fact['claim']} [{fact['limits']}]")
        save(path, book)
    save(done, "yes")
print(f"{spent():,} tokens used in total.")
