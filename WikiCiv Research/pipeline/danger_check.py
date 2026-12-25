# Why this file exists: one card told readers to can beans in boiling water. The TIME was quoted
# correctly from a book, but the METHOD was made up while writing, and both older checks missed it,
# because they only saw the short quote. This check shows the AI the page around each quote, and asks
# one thing: does the page really say everything this line tells people to do?
# It looks at every line with a number, and at every line under Dangers and The fork.
#   python3 danger_check.py 24 45     check finished cards (probe_card.py calls it for new ones)
import csv, hashlib, re, sys
from concurrent.futures import ThreadPoolExecutor
from extract_facts import squash, surroundings
from haiku import ask
from paths import CACHE, INDEX, load, save
from write_cards import AUDIT

def pages_of(found, card):
    """The text each source was read from, by source number. It sits in the cache since the reading step."""
    texts = {}
    # Cards 01 to 21 were read in two rounds, so their pages are kept in two other folders.
    old = [CACHE / "text" / f"{card}.json", CACHE / "text2" / f"{card}.json"]
    for path in [*(CACHE / "picks" / card).glob("*.json"), *filter(lambda p: p.exists(), old)]:
        texts |= {(d["title"], d["link"]): d["text"] for d in load(path)}
    return {s["id"]: texts.get((s["title"], s["link"]), "") for s in found["sources"]}

def around(fact, page):
    """The page text on both sides of a quote. A few pages from the first two rounds were not kept."""
    if squash(fact["quote"]) in squash(page):
        return surroundings(page, fact["quote"], 600, 250)
    return f"(page not kept, so judge by the quote alone) {fact['context_quote']}"

def risky(lines):
    """Pick the lines that could hurt someone if a word in them were wrong."""
    section, chosen = "", {}
    for n, line in enumerate(lines):
        section = line if line.startswith("#") else section
        said = re.sub(r"\[?F\d+[\],]*", "", line)
        if re.search(r"F\d+", line) and (re.search(r"\d", said) or "Danger" in section or "fork" in section):
            chosen[n] = line
    return chosen

def tagged(lines):
    """Pick every line that has a fact number."""
    return {n: line for n, line in enumerate(lines) if re.search(r"F\d+", line)}

def check(card, found, lines, choose, again=False):
    """Returns the lines with wrong ones corrected or removed, and writes down what changed.
    In a test, one check missed the bean mistake one time in three, so the larger model must still read every card."""
    facts, pages, lines = {f["id"]: f for f in found["facts"]}, pages_of(found, card), list(lines)
    chosen = list(choose(lines).items())
    changed = 0
    for start in range(0, len(chosen), 26):
        group = dict(chosen[start:start + 26])
        # Several lines often lean on the same fact, so each page is shown only once.
        used = [i for i in dict.fromkeys(re.findall(r"F\d+", " ".join(group.values()))) if i in facts]
        shown = "\n".join(f"{i} (applies to: {facts[i]['limits']}) QUOTE: \"{facts[i]['quote']}\"\n   PAGE AROUND IT: {around(facts[i], pages[facts[i]['source']])}" for i in used)
        items = "\n".join(f"{n} LINE: {line}" for n, line in group.items())
        # Each answer is kept on disk, so a stopped program can go on where it was.
        path = CACHE / "danger" / f"{card}-{hashlib.md5(items.encode()).hexdigest()[:10]}.json"
        if path.exists():
            answer = load(path)
        else:
            try:
                answer = ask("danger check", f"{card} {start}", f"""People will stake their lives on this card: {found['question']}
A LINE may contain details that nobody ever read in the source. Go through each LINE word by word. For every method, tool, material, food, medicine, strength, body part, age, time, amount, unit, place and direction in it, find where the QUOTE or the PAGE AROUND IT of its facts says so. Report the line when:
- a number, unit, material or direction differs from its quote,
- it names a method, tool or condition that the page does not state (for example the page gives only a time, and the line says how to cook it),
- it attaches a number to the wrong thing, joins separate facts into a new conclusion, or gives a rule for one case as a rule for all,
- the page holds a warning or condition that changes whether following the line is safe, and the line leaves it out.
Do not report harmless shortening or ordinary rewording. For each problem give a reason under 25 words, and a corrected line in the same format with the same fact ids that says only what the page supports. If a warning or condition is missing, add it to the line: never remove a useful line for that. Leave corrected_line empty only when nothing in the line is supported.

LINES:
{items}

FACTS BEHIND THEM:
{shown}""", AUDIT, effort="medium")["problems"]
            except RuntimeError:
                # Haiku's safety filter sometimes refuses a group, for example about poisons. We do not work
                # around it. Lines that nobody could check do not belong on a card, so they are left out.
                # On a second look the lines were already checked once, so then they may stay.
                answer = [] if again else [{"id": str(n), "why": "the checker refused to read this group", "corrected_line": ""} for n in group]
            save(path, answer)
        with open(INDEX / "audited-lines.csv", "a", newline="") as f:
            for p in answer:
                n = int(re.sub(r"\D", "", p["id"]) or -1)
                if n in group and not (again and not p["corrected_line"].strip()):  # a second look may mend lines but never delete them: it once took out boiling and antibiotic doses
                    tags, new = set(re.findall(r"F\d+", group[n])), re.sub(r"^\d+ LINE:\s*", "", p["corrected_line"].strip())
                    new = new if set(re.findall(r"F\d+", new)) and set(re.findall(r"F\d+", new)) <= tags else ""
                    csv.writer(f).writerow([card, group[n], new or "(removed)", "danger check: " + p["why"]])
                    lines[n] = new or None
                    changed += 1
    return [line for line in lines if line is not None], changed

def recheck(path):
    """For a finished card: change only the lines the check objects to, and leave the rest alone."""
    before = path.read_text()
    body, rest = before.split("\n## Sources\n", 1)
    card = str(path.relative_to(INDEX / "cards").with_suffix(""))  # crop cards sit in a folder of their own
    lines, changed = check(card, load(INDEX / "facts" / f"{card}.json"), body.split("\n"), risky, again=True)
    path.write_text("\n".join(lines) + "\n## Sources\n" + rest)
    print(f"  {path.stem}: {changed} lines changed", flush=True)

if __name__ == "__main__":
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(recheck, [p for p in sorted((INDEX / "cards").rglob("*.md")) if p.name[:2] in sys.argv[1:] or p.parent.name in sys.argv[1:]]))
