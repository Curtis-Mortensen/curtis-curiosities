# Why this file exists: it builds the reading pages. A page holds nothing but extracts from real
# sources and where they came from. Sonnet, a stronger AI, never types a sentence of advice. It is
# shown numbered paragraphs and answers with numbers: "take 14 to 17 from book 2". This script then
# copies those paragraphs. Only the short section headings are the AI's own words.
# Because this repository is public, extracts come only from works that are free to copy:
# old enough to be in the public domain, made by the US government, or openly licensed.
# Useful works that are not free to copy are listed as "read next", with a link and no text.
#   python3 pages.py T214 T237     build these topics
#   python3 pages.py 40            build the 40 best-covered topics that have no page yet
import csv, re, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import gather
from haiku import ask
from handbooks import fetch, text_address
from paths import ATLAS, CACHE, HERE, load, save

PAGES = HERE.parent / "pages"
WORKS = 7
gather.PIECES = 7  # about 5,000 tokens of the best passages from each work
CHOICE = {"type": "object", "required": ["sections"], "properties": {"sections": {"type": "array", "items": {"type": "object", "required": ["heading", "extracts"], "properties": {
    "heading": {"type": "string", "description": "2 to 7 plain words naming the subject, never advice"},
    "extracts": {"type": "array", "items": {"type": "object", "required": ["work", "first", "last"], "properties": {"work": {"type": "string"}, "first": {"type": "integer"}, "last": {"type": "integer"}}}}}}}}}
REVIEW = {"type": "object", "required": ["drop"], "properties": {"drop": {"type": "array", "items": {"type": "object", "required": ["extract", "why"], "properties": {"extract": {"type": "string"}, "why": {"type": "string", "description": "under 20 words"}}}}}}

def rights(text, year, licence):
    """Say why we may copy this work, or return nothing if we are not sure."""
    start = text[:9000] + text[-3000:]
    if re.search(r"by-nc-nd|by-nd|NoDeriv|No Deriv", start + str(licence), re.I):
        return ""  # these may be passed on whole, but not cut into extracts
    if re.search(r"creativecommons\.org|Creative Commons|CC[ -]BY", start + str(licence), re.I):
        return "Creative Commons, see the source for the exact licence"
    if year.isdigit() and 1500 < int(year) < 1930:
        return "public domain in the United States (published before 1930)"
    if re.search(r"government printing office|U\. ?S\. Department of|Headquarters,? Department of the Army|Department of the Navy", start, re.I) and not re.search(r"copyright|©", start, re.I):
        return "US government publication"
    return ""

def paragraphs(text):
    """Cut a text into numbered paragraphs. Lines broken by the page width are joined again."""
    out = []
    for block in re.split(r"\n\s*\n|\n\[\.\.\.\]\n|(?=\n=+ )", text):
        block = " ".join(re.sub(r"(\w)-\n\s*([a-z])", r"\1\2", block).split())
        while len(block) > 560:  # scans often lose their blank lines, so cut long runs at a sentence end
            cut = block.rfind(". ", 180, 560) + 1 or 560
            out.append(block[:cut])
            block = block[cut:].strip()
        out.append(block)
    return [b for b in out if len(b) > 25]

def works_for(topic):
    """Everything we know about the topic, split into works we may copy and works we may only point to."""
    copy, point = [], []
    words = [(topic["name"], [w for w in re.findall(r"[a-z]{4,}", (topic["name"] + " " + " ".join(topic["searches"]) + " " + topic["decision"]).lower()) if w not in ("which", "with", "from", "that", "what", "this", "will", "and", "must", "each", "many", "much")])]
    for b in sorted(HANDBOOKS[topic["id"]], key=lambda b: (b["scan"] != "clean", -int(b["practical"]))):
        text = fetch(b)
        why = rights(text, b["year"], b["licence"])
        (copy if why else point).append({"title": b["real_title"], "year": b["year"], "link": b["link"], "why": why, "text": text})
    for r in RECORDS[topic["id"]]:
        text = fetch(r) if r["fulltext"] else ""
        why = rights(text, r["year"], r["licence"]) if len(text) > 3000 else ""
        (copy if why else point).append({"title": r["title"], "year": r["year"], "link": r["link"], "why": why, "text": text})
    for r in SERIES[topic["id"]][:4]:
        text = fetch({"fulltext": text_address(r["link"])})
        why = "public domain in the United States, from Project Gutenberg" if "gutenberg" in r["link"] else rights(text, r["year"], "")
        (copy if why and len(text) > 3000 else point).append({"title": r["title"], "year": r["year"] or "1929 or earlier", "link": r["link"], "why": why, "text": text})
    encyclopedia = []
    for w in WIKI[topic["id"]]:
        path = CACHE / "wiki" / (w["article"].replace("/", "-") + ".txt")
        encyclopedia.append({"title": f"Wikipedia: {w['article']}", "year": "2026", "link": w["link"], "why": "Creative Commons BY-SA 4.0", "text": path.read_text()})
    # Mix the kinds: manuals first, but always leave room for modern works, because old advice can be out
    # of date. Wikipedia fills the rest, at least two articles, since it explains but seldom instructs.
    old = [w for w in copy if w["year"] < "1945"][:3]
    new = [w for w in copy if w["year"] >= "1945"][:WORKS - 2 - len(old)]
    chosen = (old + new + encyclopedia)[:WORKS]
    for letter, w in zip("ABCDEFGHIJ", chosen):
        w["letter"], w["parts"] = letter, paragraphs(gather.best_pieces(w["text"], words))[:95]
    return chosen, point[:8]

def build(topic):
    page = PAGES / re.sub(r"\W+", "-", topic["branch"].lower()) / (topic["id"] + "-" + re.sub(r"\W+", "-", topic["name"].lower()).strip("-")[:60] + ".md")
    if page.exists():
        return
    works, point = works_for(topic)
    if len(works) < 2:
        return print("  too little to copy for", topic["id"], topic["name"], flush=True)
    listing = "\n\n".join(f"WORK {w['letter']}: {w['title'][:120]} ({w['year']})\n" + "\n".join(f"{w['letter']}{n} {p}" for n, p in enumerate(w["parts"], 1)) for w in works)
    sections = ask("pages: choose", topic["id"], f"""Build a reading page on "{topic['name']}" for a community with hand tools, salvage and no internet. The question behind it: {topic['decision']}
You do not write the page. You choose which numbered paragraphs go on it, and a script copies them.
- Choose passages that teach: steps, amounts, sizes, times, tests, signs, warnings. Skip history, adverts, references, badly garbled scans and general remarks.
- An extract is one unbroken run of paragraphs from one work. Start early enough and end late enough that it makes sense alone and keeps every warning or condition that belongs to it.
- Cover every part of the page title that the works allow. Prefer manuals and guidelines to the encyclopedia when both teach the same thing.
- Make 3 to 7 sections in the order a reader needs them, dangers early. When works disagree, put their extracts next to each other. Do not take the same point twice.
- When old advice is known today to be dangerous, leave it out.
- Take 700 to 1,800 words in total. If the works hold little of use, take less.

{listing}""", CHOICE, model="sonnet")["sections"]
    parts = {w["letter"]: w for w in works}
    out, extracts = [], {}
    for s in sections:
        out.append(f"## {s['heading']}")
        for e in s["extracts"]:
            w = parts.get(e["work"][:1])
            text = w["parts"][e["first"] - 1:e["last"]] if w and 0 < e["first"] <= e["last"] else []
            if text:
                key = f"E{len(extracts) + 1}"
                extracts[key] = (w, text)
                out.append(key)
    # A second reader, who did not choose them, looks for extracts that could hurt someone.
    shown = "\n\n".join(f"{k} from {w['title'][:80]} ({w['year']}):\n" + "\n".join(t) for k, (w, t) in extracts.items())
    dropped = {d["extract"]: d["why"] for d in ask("pages: review", topic["id"], f"""These extracts will be printed on a page called "{topic['name']}", for people who may stake their safety on them. List any extract that should be dropped because it gives advice now known to be dangerous, breaks off before a warning or step it depends on, is too garbled to trust its numbers, or has nothing to do with the page. Leave good ones unlisted. Most should be good.

{shown}""", REVIEW, model="sonnet")["drop"]}
    body = []
    for line in out:
        if line not in extracts:
            body.append(line)
        elif line not in dropped:
            w, text = extracts[line]
            age = f" **Printed in {w['year']}: check against a modern source.**" if w["year"] < "1945" else ""
            body.append("\n>\n".join("> " + p for p in text) + f"\n>\n> *[{w['title']}]({w['link']}), {w['year']}.*{age}")
    body = [b for i, b in enumerate(body) if not (b.startswith("## ") and (i + 1 == len(body) or body[i + 1].startswith("## ")))]  # no empty sections
    used = [w for w in works if any(e[0] is w for k, e in extracts.items() if k not in dropped)]
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(f"# {topic['name']}\n\n> Every passage below was copied by a script from the source named under it. An AI chose the passages and wrote only the headings.\n> No human expert has checked the choice. Scanned books can contain misread letters and numbers.\n\n" + "\n\n".join(body)
        + "\n\n## Where this came from\n\n| Source | Year | Why it may be copied |\n|---|---|---|\n" + "\n".join(f"| [{w['title'].replace('|', '/')}]({w['link']}) | {w['year']} | {w['why']} |" for w in used)
        + ("\n\n## Read next\n\nUseful works that are not clearly free to copy.\n\n" + "\n".join(f"- [{p['title']}]({p['link']}), {p['year']}" for p in point) if point else "") + "\n")
    save(CACHE / "page-notes" / f"{topic['id']}.json", {"topic": topic["id"], "page": str(page.relative_to(HERE.parent)), "extracts": len(extracts), "dropped": dropped, "works": len(used)})
    print(f"  page {topic['id']} {topic['name']}: {len(extracts) - len(dropped)} extracts from {len(used)} works, {len(dropped)} dropped", flush=True)

if __name__ == "__main__":
    HANDBOOKS, WIKI, RECORDS, SERIES = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    with open(ATLAS / "handbooks.csv", newline="") as f:
        for b in csv.DictReader(f):
            for t in b["topics"].split() if b["practical"] in "23" and b["scan"] != "bad" else []:
                HANDBOOKS[t].append(b)
    with open(ATLAS / "wikipedia.csv", newline="") as f:
        for w in csv.DictReader(f):
            WIKI[w["topic"]].append(w)
    with open(ATLAS / "records.csv", newline="") as f:
        for r in csv.DictReader(f):
            if r["useful_0_to_2"] == "2" and r["library"] not in ("Internet Archive", "Open Library"):  # those two are in the handbook list
                RECORDS[r["topic"]].append({**r, "fulltext": r["full_text_address"]})
    with open(ATLAS / "series.csv", newline="") as f:
        for r in sorted(csv.DictReader(f), key=lambda r: "gutenberg" not in r["link"]):  # clean, copyright-free texts first
            SERIES[r["topic"]].append(r)
    topics = [t for t in load(ATLAS / "topics.json") if not t["same_as"]]
    if sys.argv[1].startswith("T"):
        chosen = [t for t in topics if t["id"] in sys.argv[1:]]
    else:
        have = {p.name[:4] for p in PAGES.glob("*/*.md")}
        rest = sorted((t for t in topics if t["id"] not in have), key=lambda t: -(2 * len(HANDBOOKS[t["id"]]) + 2 * len(SERIES[t["id"]]) + len(RECORDS[t["id"]])))
        chosen = rest[:int(sys.argv[1])]
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(build, chosen))
