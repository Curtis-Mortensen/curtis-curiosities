# Why this file exists: it is the start button. It runs the answer-card steps in order.
#   python3 run.py            all ten questions
#   python3 run.py 01 04      only those questions
# Steps that already finished are skipped, so it is safe to start again after a stop.
import sys
import harvest, screen, find_pages, fetch_text, extract_facts, write_cards
from haiku import spent
from paths import CACHE, QUESTIONS

chosen = [q for q in QUESTIONS if not sys.argv[1:] or q["id"][:2] in sys.argv[1:]]
harvest.run([q for q in chosen if not (CACHE / "harvest" / f"{q['id']}.json").exists()])
for step in (screen, find_pages, fetch_text, extract_facts, write_cards):
    print(step.__name__, flush=True)
    step.run(chosen)
print(f"Finished. {spent():,} tokens used in total.")
