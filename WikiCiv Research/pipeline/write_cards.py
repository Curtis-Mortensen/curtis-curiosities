# Why this file exists: it turns the checked facts for one question into an answer card.
# Haiku writes, using only those facts, and tags each statement with fact numbers like [F12].
# Then come two checks. Plain code removes lines whose tags are missing or do not exist.
# After that a fresh Haiku compares every remaining line with the quotes behind it, and lines
# that say more than their quotes are corrected or removed. Saves index/cards/<question>.md and
# lists what the last check changed in index/audited-lines.csv.
import csv, re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import CACHE, INDEX, load

def write(question):
    card = INDEX / "cards" / f"{question['id']}.md"
    if card.exists():
        return
    found = load(INDEX / "facts" / f"{question['id']}.json")
    parts = found.get("parts", [])
    listing = "\n".join(f"{f['id']} ({f['source']}, {f['kind']}{', part ' + str(f['part']) if 'part' in f else ''}) {f['claim']} [limits: {f['limits']}]" for f in found["facts"])
    middle = "one section per part, in this order, each with a short plain heading: " + "; ".join(parts) if parts else '"## What to do" and/or "## The data"'
    draft = ask("write cards", question["id"], f"""Write a practical answer card in Markdown for: {found['question']}
The reader has few tools, no internet, and must act on this. Use ONLY the facts below, no outside knowledge.
Sections: "## Short answer" (3-5 bullets that directly answer the question with the most useful numbers or steps); "## Dangers" (only dangers the reader could meet, skip if none); then {middle}; last "## Still unknown" (up to 4 bullets on what the reader would still need).
Rules:
- Every bullet, numbered step and table row ends with its fact ids, like [F3] or [F3, F8]. Lines under "Still unknown" need none.
- Write instructions and facts, never remarks about sources, documents or what the facts lack. Leave out facts that do not help.
- No line may combine facts into a conclusion neither supports. Keep units, materials, crops and conditions. If facts disagree, show both.
- Use tables for numbers to compare. Under 900 words. No title and no closing remarks.

{listing}""", effort="medium")
    real = {f["id"] for f in found["facts"]}
    kept, removed, section = [], 0, ""
    lines = draft.splitlines()
    for line, below in zip(lines, lines[1:] + [""]):
        if line.startswith("#"):
            section = line
        is_statement = re.match(r"\s*([-*]|\d+\.)\s", line) or (line.startswith("|") and re.search(r"\d", line) and not below.startswith("|--"))  # a table's heading row needs no tag
        tags = set(re.findall(r"F\d+", line))
        if is_statement and "Still unknown" not in section and (not tags or not tags <= real):
            removed += 1
        else:
            kept.append(line)
    kept, wrong = audit(question, found, kept)
    publish(question["id"], found, kept)
    print(f"  {question['id']}: card written, {removed} untagged and {wrong} unsupported lines removed", flush=True)

def publish(question_id, found, kept, reviewed=True):
    """Save the card, listing only the sources and quotes that its lines really use."""
    kept = [line for n, line in enumerate(kept) if line or not (kept[n + 1:] and kept[n + 1].startswith("|--"))]  # no gap inside a table
    used = {f["source"] for f in found["facts"] if f["id"] in set(re.findall(r"F\d+", "\n".join(kept)))}
    rows = "\n".join(f"| {s['id']} | [{s['title'].replace('|', '/')}]({s['link']}) | {s['licence'].replace('|', '/')[:120]} |" for s in found["sources"] if s["id"] in used)
    quotes = "\n".join(f"- **{f['id']}** ({f['source']}): \"{' '.join(f['quote'].split())}\"" for f in found["facts"] if f["id"] in "\n".join(kept).replace(",", " ").replace("]", " ").replace("[", " ").split())
    screened = CACHE / "screened" / f"{question_id}.json"  # only round 1 questions have one
    unread = [r for r in (load(screened) if screened.exists() else []) if r["score"] == "2" and not r["fulltext"]][:15]
    more = unread and "\n## Worth reading next\n\nScored useful from the title or summary, but the full text was not available here.\n\n" + "\n".join(f"- [{r['title']}]({r['link']}) ({r['source']}, {r['year']})" for r in unread)
    (INDEX / "cards" / f"{question_id}.md").write_text(f"""# {found['question']}

> Written by a small AI model from {len(used)} sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. {"A larger AI model then read the whole card and corrected it." if reviewed else "No larger model has reviewed the whole card yet."}
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

{chr(10).join(kept).strip()}

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
{rows}

## Quotes behind each fact

{quotes}
{more or ""}
""")

AUDIT = {"type": "object", "required": ["problems"], "properties": {"problems": {"type": "array", "items": {
    "type": "object", "required": ["id", "why", "corrected_line"], "properties": {"id": {"type": "string"}, "why": {"type": "string"},
        "corrected_line": {"type": "string", "description": "the full line rewritten to say only what its facts support, same format and tags; empty if it cannot be saved"}}}}}}

def audit(question, found, lines, note=""):
    """Ask a fresh Haiku to compare each tagged line with its quotes, and fix or drop the bad ones."""
    facts = {f["id"]: f for f in found["facts"]}
    tagged = {n: line for n, line in enumerate(lines) if re.search(r"F\d+", line)}
    items = "\n\n".join(f"{n} LINE: {line}\n" + "\n".join(f"  {i}: {facts[i]['claim']} (applies to: {facts[i]['limits']}) QUOTE: \"{facts[i]['quote']}\"" for i in re.findall(r"F\d+", line) if i in facts)
                        for n, line in tagged.items())
    problems = ask("audit cards", question["id"], f"""Someone may stake their life on this card: {found['question']}
For each LINE, compare it with the facts and quotes under it. Report the line if a number, unit, material, crop or direction differs from them, if it states something they do not, if it joins separate facts into a new conclusion, or if it drops a condition or warning that changes whether following it is safe. Short wording is fine. For each problem line give a reason under 20 words, and a corrected line that keeps the useful supported part. Leave corrected_line empty when nothing useful is left. Do not list lines that are fine.

{items}""", AUDIT, effort="medium")["problems"]
    fixed = 0
    lines = list(lines)
    with open(INDEX / "audited-lines.csv", "a", newline="") as f:
        for problem in problems:
            n = int(re.sub(r"\D", "", problem["id"]))
            if n in tagged:
                # A correction is only accepted when it cites facts the line already had.
                tags, new = set(re.findall(r"F\d+", tagged[n])), problem["corrected_line"].strip()
                new = new if set(re.findall(r"F\d+", new)) and set(re.findall(r"F\d+", new)) <= tags else ""
                csv.writer(f).writerow([question["id"], tagged[n], new or "(removed)", (note + ": " if note else "") + problem["why"]])
                lines[n] = new or None
                fixed += bool(new)
    return [line for line in lines if line is not None], f"{fixed} corrected, {len(problems) - fixed}"

def run(questions):
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(write, questions))
