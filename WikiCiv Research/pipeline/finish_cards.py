# Why this file exists: the last step for the cards. It adds the reviewer's facts and changes
# (review_notes.py), has a fresh Haiku check the reviewer's new lines against their quotes, just
# like Haiku's own lines, and rebuilds each card's list of sources and quotes.
#   python3 finish_cards.py            python3 finish_cards.py nocheck   (skips the Haiku check)
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from fetch_text import to_text
from gather import from_shelf
from paths import CACHE, INDEX, load, save
from review_notes import EDITS, FACTS
from web import download
from write_cards import audit, publish
from extract_facts import squash

def words_of(address):
    """A document's words, read both ways: line by line, and column by column for two-column pages."""
    entry = "who:" + address.split("handle/")[1] if "iris.who.int" in address else "book:" + address.split("/")[-1] if "gutenberg" in address else address
    url = from_shelf(entry)["fulltext"]
    text = to_text(url)
    raw = b"" if "iris.who.int" in address else download(url) or b""
    if raw[:4] == b"%PDF":
        text += subprocess.run(["pdftotext", "-", "-"], input=raw, capture_output=True).stdout.decode("utf8", "ignore")
    return squash(text)

addresses = list({f[2] for f in FACTS})
with ThreadPoolExecutor(5) as pool:
    words = dict(zip(addresses, pool.map(words_of, addresses)))
for card, number, address, claim, quote, limits in FACTS:
    path = next((INDEX / "facts").glob(card + "*"))
    book = load(path)
    if squash(quote) not in words[address]:
        print("QUOTE NOT FOUND", card, number, quote[:60])
    elif number not in [f["id"] for f in book["facts"]]:
        source = next(s["id"] for s in reversed(book["sources"]) if s["link"] == address)
        book["facts"].append({"id": number, "source": source, "claim": claim, "quote": quote, "context_quote": "", "limits": limits, "kind": "found by reviewer"})
        save(path, book)

def finish(path):
    card = path.name[:2]
    book = load(INDEX / "facts" / f"{path.stem}.json")
    body = path.read_text().split("\n## Sources\n")[0].split("anything dangerous.\n", 1)[1].strip().splitlines()
    done = CACHE / "finished" / f"{path.stem}.json"
    if card in EDITS and not done.exists():
        fresh = []
        for start, new in EDITS[card]:
            spots = [n for n, line in enumerate(body) if line.startswith(start)]
            if len(spots) != 1:
                print("EDIT NOT PLACED", card, len(spots), start)
                continue
            n = spots[0]
            added = (new or "").removeprefix("+").splitlines()
            body[n:n + 1] = ([body[n]] if (new or "").startswith("+") else []) + added
            fresh += added
        # Only the new lines go to Haiku. What it says is printed, and the reviewer decides.
        if any("[F" in line for line in fresh) and "nocheck" not in sys.argv:
            audit({"id": f"{path.stem}"}, book, fresh, note="reviewer line")
        save(done, "yes")
    publish(path.stem, book, body)

with ThreadPoolExecutor(4) as pool:
    list(pool.map(finish, sorted((INDEX / "cards").glob("*.md"))))
