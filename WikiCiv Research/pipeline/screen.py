# Why this file exists: step 2. Haiku reads the 200 titles and summaries for a question and
# gives each a score: 2 = helps answer it, 1 = related, 0 = no use.
# Records go in batches of 100. Big batches are cheaper, but at 200 in one message Haiku
# skipped nearly all of them in our first pilot. Any it still skips are asked about once more.
# In those tests Haiku was a generous judge, so a 2 means "worth reading", not "proven good".
# Saves index/screened-records.csv (titles and links only; summaries stay in the cache).
import csv, re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import CACHE, INDEX, load, save

BATCH = 100

def screen(question):
    done = CACHE / "screened" / f"{question['id']}.json"
    if done.exists():
        return
    records = load(CACHE / "harvest" / f"{question['id']}.json")
    scores = {}
    for attempt in range(2):
        waiting = [n for n in range(1, len(records) + 1) if n not in scores]
        for i in range(0, len(waiting), BATCH):
            scores.update(score(question, records, waiting[i:i + BATCH]))
    for n, r in enumerate(records, 1):
        r["score"] = scores.get(n, "missing")
    save(done, records)

def score(question, records, numbers):
    """Send one batch to Haiku and return {record number: score}."""
    listing = "\n".join(f"#{n} {records[n - 1]['title'][:250]} | {records[n - 1]['abstract'][:450]}" for n in numbers)
    answer = ask("screen", f"{question['id']}/{numbers[0]}", f"""We are building a practical index for people restarting farming, medicine and industry after a global catastrophe.
Question: {question['question']}
Score every numbered record:
2 = likely contains measured values, a test method or instructions that directly help answer it
1 = related background only
0 = not useful
Judge usefulness, not fame. Titles may be in any language. Reply with exactly one line per record, in order, "number,score", and nothing else. Do not skip any, including the zeros. Stop after the last record.

{listing}""")
    # In a pilot Haiku kept counting past the end of its list, so only numbers we sent are accepted.
    return {int(n): s for n, s in re.findall(r"(\d+)\s*,\s*([012])\b", answer) if int(n) in numbers}

def write_table(questions):
    with open(INDEX / "screened-records.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["question", "score", "source", "title", "year", "link", "licence", "full_text_available"])
        for q in questions:
            path = CACHE / "screened" / f"{q['id']}.json"
            for r in load(path) if path.exists() else []:
                writer.writerow([q["id"], r["score"], r["source"], r["title"], r["year"], r["link"], r["licence"], bool(r["fulltext"])])

def run(questions):
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(screen, questions))
    write_table(questions)
