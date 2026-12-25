# Why this file exists: the report page (index.html) shows hundreds of topics and countries.
# Typing them in by hand would take days and cause mistakes, so this script reads the tables and
# pages we already have, and writes them out in a form the web page can load.
#   Reads:  ../../atlas/ (topics, branch pages, world map), ../../index/ (cards, token list), ../../pages/
#   Writes: topics.js, world.js and numbers.js, next to this file
#   Run:    python3 build_data.py        (free, no AI is called)
# shapes.js holds the country outlines. It was made once and does not need to be made again.
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
HOME = HERE.parent.parent
ATLAS = HOME / "atlas"
sys.path.append(str(HOME / "pipeline"))
from world_map import named  # decides whether a work is about a country

# Which topics each answer card helps with. The larger AI model matched these by hand, from the
# card's question and headings. Cards 10 and 7 have no topic of their own, so they sit with the nearest one.
CARD_TOPICS = {
    1: "240 241 242 243 253", 2: "244 565 649", 3: "224 227", 4: "230", 5: "148 149 156", 6: "150 192",
    7: "224", 8: "484 485 486 476", 9: "523 558 554", 10: "156", 11: "159 160 205 206 207 208 165",
    12: "157 162 168 172 184 185 186 187", 13: "479 487 488 493 502 570", 14: "426 507 509 512 517 518",
    15: "153 154 155 640", 16: "252 342", 17: "199 256 257 260 261 262 263 264", 18: "356 357 358",
    19: "345 346 347", 20: "024 320 321 322 324", 21: "497 498 499 501 638", 22: "240 241 242 243 256",
    23: "633", 24: "212", 25: "011 012 014 015 042", 26: "167 168 169", 27: "148 149 157 159 486",
    28: "056 057 604", 29: "400 404 405 666", 30: "091 092 093 094 095", 31: "395 663", 32: "036 037 647 649",
    33: "101 102 103 104 105 593", 34: "137 138 140 645", 35: "669", 36: "554 555 676", 37: "188 190 482",
    38: "638", 39: "354 384", 40: "652 073 066", 41: "310 435 437 470 675", 42: "270 655 673", 43: "250 251 254",
    44: "116 296 297 299 300", 45: "212", 46: "056 057 604", 47: "633", 48: "426 517 518", 49: "425 426 520 521",
    50: "507 508 509 514", 51: "510", 52: "511", 53: "525 523", 54: "503 504", 55: "512", 56: "628 629",
    57: "625", 58: "188 338 482", 59: "189 416 485 486 564", 60: "033 034 055 567", 61: "212", 62: "121 131 210 211",
    63: "159 208 568", 64: "219 599", 65: "497 498 499 501", 66: "236", 67: "088 089 090", 68: "386 387 388 609",
    69: "072 377 378 379", 70: "624 632", 71: "073 361 610", 72: "573 625 052",
    73: "086", 74: "062 063 064", 75: "079 080 653", 76: "307 309", 77: "216", 78: "328", 79: "623 540 428",
    80: "620 618", 81: "627 679", 82: "631", 83: "607 545", 84: "471", 85: "330 331 334", 86: "442",
}
# The crop cards have names instead of numbers. Fruit without a topic of its own goes under planting orchards.
CROP_TOPICS = {
    "rice": "635", "wheat": "633", "barley": "633", "maize": "634", "sorghum": "636", "millet": "636", "potato": "637", "cassava": "599",
    "bean": "167 169", "pea": "167 169", "cowpea": "167 169", "mung-bean": "167 169", "soybean": "167 171", "groundnut": "167 171",
    "yam": "599", "taro": "599", "rye": "633", "sesame": "171", "sunflower": "171", "olive": "171 178", "coconut": "171 178", "tomato": "176", "chilli": "176", "pepper": "176", "lettuce": "176",
    "apple": "178 180", "mango": "178", "banana": "178", "date-palm": "178",
}
CLIMATES = ["wet-tropics", "seasonal-tropics", "dry", "mild", "cold", "highland"]


def rows(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def write(name, about, parts):
    """Save each list with one record per line, so people can still read and compare the file."""
    text = [f"// {about} Made by build_data.py. Do not edit by hand."]
    for key, value in parts.items():
        if isinstance(value, list):
            text.append(f"const {key}=[\n" + ",\n".join(json.dumps(v, ensure_ascii=False, separators=(",", ":")) for v in value) + "\n];")
        else:
            text.append(f"const {key}={json.dumps(value, ensure_ascii=False)};")
    (HERE / name).write_text("\n".join(text) + "\n", encoding="utf-8")


# ---- Topics: each branch page already lists the best books for each topic, so we read them there ----
cards = [{"n": int(p.name[:2]), "file": p.name, "title": p.read_text(encoding="utf-8").split("\n")[0][2:]}
         for p in sorted((HOME / "index" / "cards").glob("*.md"))]
cards_for = defaultdict(list)
crops = defaultdict(dict)  # crop, then climate, then the name of the card
for p in sorted((HOME / "index" / "cards" / "crops").glob("*.md")):
    climate = next(c for c in CLIMATES if p.stem.endswith("-" + c))
    crop = p.stem.removesuffix("-" + climate)
    crops[crop][climate] = p.stem
    cards.append({"n": p.stem, "file": f"crops/{p.name}", "title": p.read_text(encoding="utf-8").split("\n")[0][2:]})
    for topic in CROP_TOPICS.get(crop, "").split():
        cards_for["T" + topic].append(p.stem)
for card, topics in CARD_TOPICS.items():
    for topic in topics.split():
        cards_for["T" + topic].append(card)
page_for = {p.name[:4]: f"{p.parent.name}/{p.name}" for p in (HOME / "pages").glob("*/T*.md")}
# Two groups in the topic tree are named after how they were found. These names say more to a reader.
PLAIN = {"found by the gap check": "more topics, found by looking for gaps", "added by the supervisor": "more topics, added by the larger AI model"}
subject_of = {t["id"]: PLAIN.get(t["subject"], t["subject"]) for t in json.load(open(ATLAS / "topics.json", encoding="utf-8"))}
articles = defaultdict(list)
for r in rows(ATLAS / "wikipedia.csv"):
    articles[r["topic"]].append([r["article"], r["link"]])

books_for = {}
for page in (ATLAS / "branches").glob("*.md"):
    for block in re.split(r"^## ", page.read_text(encoding="utf-8"), flags=re.M)[1:]:
        # A line looks like: - [Title](link), 1909. Leans on its drawings. Careful: old remedies.
        books = []
        for line in re.findall(r"^- \[(.*)$", block, re.M):
            title, link, year, rest = re.match(r"(.*)\]\((\S+)\), (\d{4}|no year)(.*)$", line).groups()
            careful = rest.split("Careful: ")[1] if "Careful: " in rest else ""
            books.append([title, link, year if year != "no year" else "", int("Leans on its drawings" in rest), careful])
        unread = re.search(r"nobody has opened these yet:\*\* (.*)", block)
        books_for[block[:4]] = books, re.findall(r"\[(.*?)\]\((\S+)\)(?:; |$)", unread[1]) if unread else []

topics = []
for r in rows(ATLAS / "cost-map.csv"):
    books, unread = books_for[r["topic"]]
    topics.append({"id": r["topic"], "branch": r["branch"], "subject": subject_of[r["topic"]], "name": r["name"], "ask": r["question"],
                   "first": r["needs_first"], "cover": r["handbook_cover"], "mapped": int(r["handbooks_mapped"]), "found": int(r["works_found"]),
                   "low": int(r["useful_low"]), "high": int(r["useful_high"]), "cards": cards_for[r["topic"]], "page": page_for.get(r["topic"], ""),
                   "books": books, "unread": unread, "wiki": articles[r["topic"]][:4]})
write("topics.js", "The 662 topics with their cards, extract pages and best sources.", {"CARDS": cards, "CROPS": crops, "TOPICS": topics})

# ---- The world map: counts come from the tables, the lists of places from the region pages ----
works = [r | {"branch": p.stem} for p in sorted((ATLAS / "world" / "works").glob("*.csv")) for r in rows(p)]
free, country_name, language_free, theses, language_name = Counter(), {}, Counter(), Counter(), {}
for r in rows(ATLAS / "world" / "countries.csv"):
    free[r["code"]] += int(r["free_works"])
    country_name[r["code"]] = r["country"]
for r in rows(ATLAS / "world" / "languages.csv"):
    language_free[r["code"]] += int(r["free_works"])
    theses[r["code"]] += int(r["of_which_theses_and_reports"])
    language_name[r["code"]] = re.sub(r" \(.*", "", r["language"])
colleges = Counter(r["country"] for r in rows(ATLAS / "world" / "colleges.csv"))
opens = {re.sub(r" \(.*", "", r["language"]): int(r["percent_we_can_get"]) for r in rows(ATLAS / "world" / "can-we-open-them.csv")}


def picks(some, how_many, country=""):
    """Choose a few examples: directly usable ones about the country itself, practical kinds first, spread over subjects."""
    order = {"how-to": 0, "local practice": 1, "trial": 2, "test method": 3}
    good = sorted((w for w in some if w["score"] == "2"), key=lambda w: (bool(country) and not named(w["place"], country), order.get(w["kind"], 9), not w["pdf"]))
    seen, first, later = set(), [], []
    for w in good:
        (later if w["subject"] in seen else first).append(w)
        seen.add(w["subject"])
    return [[w["english"], w["title"] if w["language"] != "en" else "", w["pdf"] or w["link"], language_name.get(w["language"], w["language"]), w["kind"], w["year"], w["college"]]
            for w in (first + later)[:how_many]]


by_language = defaultdict(list)
for w in works:
    by_language[w["language"]].append(w)

region_text = {}
for page in (ATLAS / "world").glob("*.md"):
    if page.name != "README.md":
        for block in re.split(r"^## ", page.read_text(encoding="utf-8"), flags=re.M)[1:]:
            region_text[block.split("\n")[0]] = page.stem, block


def places(text):
    """Turn "[Name](link) (Town); Name (Town)" into a list of name, link and town."""
    found = []
    for part in text.split("; "):
        linked = re.match(r"\[(.*?)\]\((\S+)\)(.*)", part)
        found.append([linked[1], linked[2], linked[3].strip()] if linked else [part, "", ""])
    return found


countries = []
for code, name in sorted(country_name.items(), key=lambda x: x[1]):
    region, text = region_text.get(name, ("", ""))
    line = lambda label: (re.search(rf"\*\*{label}:\*\* (.*)", text) or [0, ""])[1]
    keepers = [[t, u, len(stars), about] for stars, t, u, about in re.findall(r"^  - (★*) ?\[(.*?)\]\((\S+)\): (.*)$", text, re.M)]
    # The same rule as the region pages: written at a college there, or about that place.
    mine = [w for w in works if w["country"] == code or named(w["place"], name)]
    countries.append({"code": code, "name": name, "region": region, "free": free[code], "titles": len(mine), "usable": sum(w["score"] == "2" for w in mine),
                      "colleges": colleges[name], "langs": dict(Counter(w["language"] for w in mine).most_common()), "strong": line("Strong in"),
                      "big": places(line("Biggest colleges and institutes")) if line("Biggest colleges and institutes") else [],
                      "small": places(line("Smaller and practical")) if line("Smaller and practical") else [], "keepers": keepers, "picks": picks(mine, 6, name)})

readme = (ATLAS / "world" / "README.md").read_text(encoding="utf-8")
strong_in = {re.sub(r" \(.*", "", n): s for n, s in re.findall(r"^\| ([^|]+?) \| [\d,]+ \| [\d,]+ \| ([^|]+) \|", readme, re.M)}
languages = [{"code": c, "name": language_name.get(c, c), "free": language_free[c], "theses": theses[c], "titles": len(some), "usable": sum(w["score"] == "2" for w in some),
              "opens": opens.get(language_name.get(c, c)), "strong": strong_in.get(language_name.get(c, c), ""), "picks": picks(some, 10)}
             for c, some in sorted(by_language.items(), key=lambda x: -len(x[1]))]
write("world.js", "The world map by country and language.", {"COUNTRIES": countries, "LANGUAGES": languages})

# ---- Tokens: every AI call is one line in the ledger ----
ledger = rows(HOME / "index" / "token-ledger.csv")
tokens = lambda keep: sum(int(r["counted_tokens"]) for r in ledger if keep(r))
JOBS = [  # what the tokens bought, and which ledger stages belong to it
    ("Judging titles from around the world", "world titles|world subjects"),
    ("Reading documents and double-checking facts", "extract facts|check facts|nz trials"),
    ("Searching the local web, country by country", "world hunts|world hunts: profile"),
    ("Writing cards and checking them for danger", "write cards|audit cards|danger check|crop cards: pick"),
    ("Mapping handbooks by their contents pages", "handbook contents"),
    ("Building pages of copied extracts", "pages: choose|pages: review"),
    ("Judging papers and reports for the 662 topics", "judge records|screen"),
    ("Finding and describing libraries", "source atlas: hunt|source atlas: profile"),
    ("Matching old bulletins to topics", "series titles"),
    ("Everything else: finding pages, topic tree, tests", ""),
]
named = {s for _, stages in JOBS for s in stages.split("|")}
jobs = [[name, tokens(lambda r: r["stage"] in stages.split("|") if stages else r["stage"] not in named)] for name, stages in JOBS]
sonnet = lambda r: r["stage"].startswith("pages:")
world = lambda r: "2026-12-25T02" <= r["time_utc"] < "2026-12-25T03:15"
last = lambda r: r["time_utc"] >= "2026-12-25T03:15"
life = lambda r: "2026-12-25T01:20" <= r["time_utc"] < "2026-12-25T02"
first = lambda r: r["time_utc"] < "2026-12-24T21"
rounds = [  # name, millions approved, tokens used
    ["First 21 cards", 10, tokens(first)],
    ["Topic atlas and 26 test cards", 30, tokens(lambda r: not (sonnet(r) or world(r) or life(r) or first(r) or last(r)))],
    ["Extract pages (Sonnet)", 5, tokens(sonnet)],
    ["25 life cards", 6.5, tokens(life)],
    ["World map and danger check", 30, tokens(world)],
    ["Crop cards, thin topics, more titles", None, tokens(last)],  # approved as a share of the week, not in tokens
]
facts = sources = 0
for p in (HOME / "index" / "facts").rglob("*.json"):
    d = json.load(open(p, encoding="utf-8"))
    facts += len(d["facts"])
    sources += len(d["sources"])
totals = {"tokens": tokens(lambda r: True), "calls": len(ledger), "price": round(sum(float(r["list_price_usd"] or 0) for r in ledger), 2),
          "facts": facts, "documents": sources, "titles": len(works), "usable": sum(w["score"] == "2" for w in works),
          "foreign": sum(w["language"] != "en" for w in works), "languages": len(by_language), "without_country": sum(not w["country"] for w in works)}
write("numbers.js", "Token spending and totals.", {"JOBS": jobs, "ROUNDS": rounds, "TOTALS": totals})

print(totals, jobs, rounds, sep="\n")
print("topics", len(topics), "with card", sum(bool(t["cards"]) for t in topics), "with page", sum(bool(t["page"]) for t in topics),
      "with a source", sum(bool(t["books"]) for t in topics), "with none at all", sum(not (t["books"] or t["unread"] or t["cards"] or t["page"]) for t in topics))
print("countries", len(countries), "languages", [(l["name"], l["titles"]) for l in languages][:50])
