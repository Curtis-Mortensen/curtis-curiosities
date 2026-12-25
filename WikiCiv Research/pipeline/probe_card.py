# Why this file exists: it turns a probe's facts into an answer card. It works like write_cards.py
# but checks every line against the page around its quote (danger_check.py), and asks for two extra sections Curtis wanted for the companion:
#   the fork   "if you see this, do that", the raw material of the decision tree
#   the test   a sheet for finding out the answer in your own place, with a form to write it down on
# The form lines come from the AI, not from a source, so they need no fact number.
import re, sys
import danger_check
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import CACHE, INDEX, load, save
from probe_plans import PROBES
from write_cards import publish

FREE = ("Still unknown", "Write down")  # sections whose lines need no fact number
MOST = 110  # facts shown to the writer, most useful first

def write(probe):
    card = INDEX / "cards" / f"{probe['id']}.md"
    if card.exists() or not (INDEX / "facts" / f"{probe['id']}.json").exists():
        return
    found = load(INDEX / "facts" / f"{probe['id']}.json")
    best = sorted(found["facts"], key=lambda f: -f["usefulness"])[:MOST]
    listing = "\n".join(f"{f['id']} ({f['source']}, {f['kind']}, part {f['part']}) {f['claim']} [limits: {f['limits']}]" for f in best)
    years = "; ".join(f"{s['id']} {s['arm']}" for s in found["sources"])
    saved = CACHE / "drafts" / f"{probe['id']}.json"  # kept on disk, so a stopped program never loses a paid draft
    if not saved.exists():
        save(saved, ask("write cards", probe["id"], f"""Write a practical answer card in Markdown for: {found['question']}
The reader has few tools, no internet, and must act on this. Use ONLY the facts below, no outside knowledge.
Sections, in this order:
"## Short answer" 3-5 bullets with the most useful numbers or steps.
"## Dangers" only dangers the reader could meet. Skip if none.
"## The fork" a table: If you see or measure this | Do this | Facts. 3-7 rows, each a real choice where the action changes. Skip a row if no fact supports it.
One section per part, each with a short plain heading: {'; '.join(found['parts'])}.
"## Test it yourself" one or two tests from the facts that settle the most important choice: tools, numbered steps, how to read the result, how often it is wrong if a fact says so.
"## Write down" up to 6 short blanks to record for that test, such as "Date and place:". These need no fact ids.
"## Still unknown" up to 4 bullets on what the reader would still need. No fact ids.
Rules:
- Every other bullet, numbered step and table row ends with its fact ids, like [F3] or [F3, F8].
- Write instructions and facts, never remarks about sources or documents. Leave out facts that do not help.
- No line may combine facts into a conclusion neither supports. Keep units, materials, crops and conditions. If facts disagree, show both. When an old book and a modern source disagree on safety, give the modern rule.
- Under 1,100 words. No title and no closing remarks.
Kind of each source: {years}

{listing}""", effort="medium"))
    draft = load(saved)
    real = {f["id"] for f in found["facts"]}
    kept, removed, section, lines = [], 0, "", draft.splitlines()
    for line, below in zip(lines, lines[1:] + [""]):
        section = line if line.startswith("#") else section
        statement = re.match(r"\s*([-*]|\d+\.)\s", line) or (line.startswith("|") and not re.match(r"\|[\s:|-]+$", line) and not below.startswith(("|--", "| --", "|:")))
        tags = set(re.findall(r"F\d+", line))
        if statement and not any(name in section for name in FREE) and (not tags or not tags <= real):
            removed += 1
        else:
            kept.append(line)
    kept, changed = danger_check.check(probe["id"], found, kept, danger_check.tagged)
    publish(probe["id"], found, kept, reviewed=False)
    print(f"  {probe['id']}: card written, {removed} untagged lines removed, {changed} changed by the danger check", flush=True)

if __name__ == "__main__":
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(write, [p for p in PROBES if len(sys.argv) == 1 or p["id"][:2] in sys.argv[1:]]))
