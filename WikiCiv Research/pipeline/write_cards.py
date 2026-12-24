# Why this file exists: step 6. Haiku turns the checked facts for one question into a short
# answer card. It may only use those facts and must tag each statement with fact numbers,
# like [F12]. Plain code then removes any line whose tags are missing or do not exist.
# Saves index/cards/<question>.md.
import re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import CACHE, INDEX, load

def write(question):
    card = INDEX / "cards" / f"{question['id']}.md"
    if card.exists():
        return
    found = load(INDEX / "facts" / f"{question['id']}.json")
    listing = "\n".join(f"{f['id']} ({f['source']}, {f['kind']}) {f['claim']} [limits: {f['limits']}]" for f in found["facts"])
    draft = ask("write cards", question["id"], f"""Write an answer card in Markdown for: {question['question']}
Readers have few tools and no internet. Use ONLY the facts below, no outside knowledge.
Sections, in this order: "## Short answer" (2-4 bullets that answer the question directly), "## Hazards" (skip if no facts), "## What to do" or "## The data" (use whichever fits, or both; tables allowed), "## Not answered" (up to 4 bullets on what a reader would still need to know; do not mention tables or facts by number).
Rules: every bullet and table row ends with its fact ids, like [F3] or [F3, F8]. No line may combine facts into a conclusion neither supports. Keep units, crops and conditions. If facts disagree, show both. Lines under "Not answered" need no ids. Under 600 words. No title and no closing remarks.

{listing}""", effort="medium")
    real = {f["id"] for f in found["facts"]}
    kept, removed, section = [], 0, ""
    for line in draft.splitlines():
        if line.startswith("#"):
            section = line
        is_statement = re.match(r"\s*([-*]|\d+\.)\s", line) or (line.startswith("|") and re.search(r"\d", line))
        tags = set(re.findall(r"F\d+", line))
        if is_statement and "Not answered" not in section and (not tags or not tags <= real):
            removed += 1
        else:
            kept.append(line)
    used = {f["source"] for f in found["facts"] if f["id"] in set(re.findall(r"F\d+", "\n".join(kept)))}
    rows = "\n".join(f"| {s['id']} | [{s['title'].replace('|', '/')}]({s['link']}) | {s['licence'].replace('|', '/')[:120]} |" for s in found["sources"] if s["id"] in used)
    quotes = "\n".join(f"- **{f['id']}** ({f['source']}): \"{' '.join(f['quote'].split())}\"" for f in found["facts"] if f["id"] in "\n".join(kept).replace(",", " ").replace("]", " ").replace("[", " ").split())
    unread = [r for r in load(CACHE / "screened" / f"{question['id']}.json") if r["score"] == "2" and not r["fulltext"]][:15]
    more = "\n".join(f"- [{r['title']}]({r['link']}) ({r['source']}, {r['year']})" for r in unread)
    card.write_text(f"""# {question['question']}

> Written by a small AI model from {len(used)} sources. A script confirmed every quote appears in its source.
> That does not prove the source is right or that a method works. Have an expert check anything dangerous.

{chr(10).join(kept).strip()}

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
{rows}

## Quotes behind each fact

{quotes}

## Worth reading next

Scored useful from the title or summary, but the full text was not available here.

{more}
""")
    print(f"  {question['id']}: card written, {removed} untagged lines removed", flush=True)

def run(questions):
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(write, questions))
