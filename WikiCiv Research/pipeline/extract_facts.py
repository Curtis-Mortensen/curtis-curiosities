# Why this file exists: step 5. Haiku reads each document and pulls out useful facts. For every
# fact it must copy the exact sentence or table row it came from. Then plain code, not AI,
# looks for that quote in the document. No match means the fact is thrown away. That stops
# made-up numbers. A second Haiku helper then checks that each quote really says what the
# fact claims, looking at the words around it as well. Saves index/facts/<question>.json.
import re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import CACHE, INDEX, load, save

FACTS = {"type": "object", "required": ["licence", "facts"], "properties": {
    "licence": {"type": "string", "description": "licence or copyright statement seen in the text, else 'not stated'"},
    "facts": {"type": "array", "items": {"type": "object", "required": ["claim", "quote", "context_quote", "kind", "limits"], "properties": {
        "claim": {"type": "string"}, "quote": {"type": "string"},
        "context_quote": {"type": "string", "description": "for table rows: the table title, column headings and units, copied exactly; else empty"},
        "kind": {"enum": ["data", "test method", "instructions", "hazard"]},
        "limits": {"type": "string", "description": "place, crop, material or conditions it applies to"}}}}}}
VERDICTS = {"type": "object", "required": ["rejected"], "properties": {"rejected": {"type": "array", "items": {
    "type": "object", "required": ["id", "why"], "properties": {"id": {"type": "string"}, "why": {"type": "string"}}}}}}

def squash(text):
    """Keep only letters and digits, so spacing, line breaks and dashes cannot spoil a match."""
    return re.sub(r"[\W_]+", "", text.lower())

def surroundings(text, quote, before, after):
    """Return the real text at a quote, plus some characters before and after it."""
    letters = [i for i, c in enumerate(text) if squash(c)]  # where each letter or digit sits
    start = "".join(squash(text[i]) for i in letters).find(squash(quote))
    first, last = letters[start], letters[min(start + len(squash(quote)), len(letters)) - 1]
    return " ".join(text[max(0, first - before):last + after].split())

def read_document(question, number, document):
    # Each answer is kept as soon as it arrives, so a stopped run never pays for it twice.
    saved = CACHE / "read" / question["id"] / f"{number}.json"
    if not saved.exists():
        save(saved, ask_about(question, number, document))
    answer = load(saved)
    haystack = squash(document["text"])
    kept = [f for f in answer["facts"] if len(squash(f["quote"])) > 15 and squash(f["quote"]) in haystack]
    for fact in kept:
        fact["passage"] = surroundings(document["text"], fact["quote"], 500, 500)
        # Haiku glues table headings together from several lines, so they rarely match exactly.
        # We find any piece of the heading in the document and show the checker the real text there.
        pieces = [p for p in re.split(r"[|;:.()\[\]]", fact["context_quote"]) if len(squash(p)) > 15 and squash(p) in haystack]
        fact["table_top"] = surroundings(document["text"], pieces[0], 0, 900) if pieces else "none"
    return answer["licence"], kept, len(answer["facts"]) - len(kept)

def ask_about(question, number, document):
    return ask("extract facts", f"{question['id']}/{number}", f"""Question: {question['question']}

From the document below, pull out up to 12 facts that directly help answer the question for people with few resources: measured values with units, test methods, instructions, hazards.
- claim: one plain sentence that makes sense by itself, keeping units and conditions.
- quote: copied character for character from ONE continuous place in the document, 6 to 40 words. It must contain the numbers used in the claim. For a table, copy the row, and put the table title, headings and units in context_quote.
- limits: where or when it applies.
Return an empty list if nothing helps. Do not use outside knowledge.

DOCUMENT: {document['title']}
<<<
{document['text']}
>>>""", FACTS)

def extract(question):
    done = INDEX / "facts" / f"{question['id']}.json"
    if done.exists():
        return
    documents = load(CACHE / "text" / f"{question['id']}.json")
    with ThreadPoolExecutor(5) as pool:
        results = list(pool.map(lambda pair: read_document(question, *pair), enumerate(documents, 1)))
    sources, facts, bad_quotes = [], [], 0
    for number, (document, (licence, kept, dropped)) in enumerate(zip(documents, results), 1):
        sources.append({"id": f"S{number}", "title": document["title"], "link": document["link"], "found_through": document["source"],
                        "licence": document["licence"] or licence, "facts_kept": len(kept)})
        bad_quotes += dropped
        for fact in kept:
            facts.append({"id": f"F{len(facts) + 1}", "source": f"S{number}", **fact})
    titles = {s["id"]: s["title"] for s in sources}
    listing = "\n\n".join(f"{f['id']} from \"{titles[f['source']]}\"\nCLAIM: {f['claim']}\nQUOTE: {f['quote']}\nTABLE TOP: {f.pop('table_top')}\nPASSAGE: {f.pop('passage')}" for f in facts)
    rejected = ask("check facts", question["id"], f"""For each item, decide whether the CLAIM is supported by the QUOTE read together with its TABLE TOP, PASSAGE and document title. Reject it if a number, unit, crop, material, direction or condition differs from them, if a table value is matched to the wrong column, or if the claim says more than they do. If you cannot tell which column a number belongs to, reject it. List only the rejected ids, with a reason under 20 words.

{listing}""", VERDICTS, effort="medium")["rejected"]
    gone = {r["id"] for r in rejected}
    save(done, {"question": question["question"], "quotes_not_found": bad_quotes, "rejected_by_checker": rejected,
                "sources": sources, "facts": [f for f in facts if f["id"] not in gone]})
    print(f"  {question['id']}: {len(facts) - len(gone)} facts kept, {bad_quotes} bad quotes, {len(gone)} rejected", flush=True)

def run(questions):
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(extract, questions))
