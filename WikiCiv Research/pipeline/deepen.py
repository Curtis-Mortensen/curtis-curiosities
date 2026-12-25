# Why this file exists: round 2's reading step. It uses the same double check as
# extract_facts.py (code finds the quote, then a second Haiku judges the claim), with two
# improvements: the reader is told which PART of the question each fact should serve, and the
# checker works on one document at a time, so it can take more care.
# New facts are added to the round 1 facts. Saves index/facts/<question>.json.
import copy, re
from concurrent.futures import ThreadPoolExecutor
from extract_facts import FACTS, VERDICTS, squash, surroundings
from haiku import ask
from paths import CACHE, INDEX, load, save

PART_FACTS = copy.deepcopy(FACTS)
one_fact = PART_FACTS["properties"]["facts"]["items"]
one_fact["properties"]["part"] = {"type": "integer", "description": "number of the part this fact answers"}
one_fact["required"].append("part")

def read_and_check(question, number, document):
    path = CACHE / "read2" / question["id"] / f"{number}.json"
    if path.exists():
        return load(path)
    parts = "\n".join(f"{n}. {name}" for n, (name, _) in enumerate(question["parts"], 1))
    answer = ask("extract facts", f"{question['id']}/{number} r2", f"""Question: {question['question']}
Parts of the question:
{parts}

From the document below, pull out up to 16 facts a person with few tools could act on: amounts, temperatures, times, sizes, steps, signs to look for, dangers. Skip history, policy and general remarks. Prefer facts that give a number or a clear step, and spread them over the parts the document covers.
- claim: one plain sentence in English that makes sense by itself, keeping units and conditions. Say what to do or what is true, not what the document discusses.
- quote: copied character for character from ONE continuous place in the document, 6 to 45 words. It must contain the numbers used in the claim. For a table, copy the row, and put the table title, headings and units in context_quote.
- limits: where or when it applies. When a time, dose or amount depends on a method, tool, strength, age or body weight, name it here, exactly as the document gives it. If the document text does not show which one it is, leave the fact out.
Return an empty list if nothing helps. Do not use outside knowledge.

DOCUMENT: {document['title']}
<<<
{document['text']}
>>>""", PART_FACTS)
    haystack = squash(document["text"])
    facts = [f for f in answer["facts"] if len(squash(f["quote"])) > 15 and squash(f["quote"]) in haystack]
    result = {"licence": answer["licence"], "facts": facts, "bad_quotes": len(answer["facts"]) - len(facts), "rejected": []}
    if facts:
        items = []
        for n, f in enumerate(facts, 1):
            tops = [p for p in re.split(r"[|;:.()\[\]]", f["context_quote"]) if len(squash(p)) > 15 and squash(p) in haystack]
            items.append(f"{n} CLAIM: {f['claim']}\nQUOTE: {f['quote']}\nPASSAGE: {surroundings(document['text'], f['quote'], 400, 400)}"
                         + (f"\nTABLE TOP: {surroundings(document['text'], tops[0], 0, 700)}" if tops else ""))
        result["rejected"] = ask("check facts", f"{question['id']}/{number} r2", f"""These claims were taken from "{document['title']}". For each, decide whether the QUOTE, read with its PASSAGE and TABLE TOP, supports the CLAIM. Reject it if a number, unit, material, crop, direction or condition differs, if a table value is matched to the wrong column or you cannot tell which column it belongs to, if scanning errors make the number doubtful, or if the claim leaves out a warning or condition that changes whether it is safe: look near the quote for words like only, unless, except, after, do not. List only the rejected ids, with a reason under 20 words.

""" + "\n\n".join(items), VERDICTS, effort="medium")["rejected"]
        gone = {re.sub(r"\D", "", r["id"]) for r in result["rejected"]}
        result["facts"] = [f for n, f in enumerate(facts, 1) if str(n) not in gone]
    save(path, result)
    return result

def deepen(question):
    done = CACHE / "deepened" / f"{question['id']}.json"
    if done.exists():
        return
    documents = load(CACHE / "text2" / f"{question['id']}.json")
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda pair: read_and_check(question, *pair), enumerate(documents, 1)))
    book = question["base"]
    book["question"] = question["question"]
    book["parts"] = [name for name, _ in question["parts"]]
    next_fact = max([int(f["id"][1:]) for f in book["facts"]], default=0) + 1
    for document, result in zip(documents, results):
        source_id = f"S{len(book['sources']) + 1}"
        book["sources"].append({"id": source_id, "title": document["title"], "link": document["link"], "found_through": document["source"],
                                "licence": result["licence"], "facts_kept": len(result["facts"])})
        book["quotes_not_found"] += result["bad_quotes"]
        book["rejected_by_checker"] += [{**r, "id": f"{source_id}/{r['id']}"} for r in result["rejected"]]
        for fact in result["facts"]:
            book["facts"].append({"id": f"F{next_fact}", "source": source_id, **fact})
            next_fact += 1
    save(INDEX / "facts" / f"{question['id']}.json", book)
    save(done, "yes")
    print(f"  {question['id']}: {len(book['facts'])} facts in total, {sum(len(r['facts']) for r in results)} new", flush=True)

def run(questions):
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(deepen, questions))
