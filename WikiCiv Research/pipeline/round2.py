# Why this file exists: the start button for round 2, which goes deeper than run.py did.
#   python3 round2.py           every question in briefs.py, most important first
#   python3 round2.py 01 17     only those questions
# Questions run in small groups, so if the budget runs out the important ones are finished.
import sys
import deepen, gather, write_cards
from briefs import BRIEFS
from haiku import spent
from paths import INDEX, load

def prepare(question_id):
    """Join the brief for a question with whatever round 1 already found."""
    question, parts, look_for = BRIEFS[question_id]
    old = INDEX / "facts" / f"{question_id}.json"
    base = load(old) if old.exists() else {"question": question, "quotes_not_found": 0, "rejected_by_checker": [], "sources": [], "facts": []}
    return {"id": question_id, "question": question, "parts": parts, "look_for": look_for, "base": base}

chosen = [prepare(i) for i in BRIEFS if not sys.argv[1:] or i[:2] in sys.argv[1:]]
for start in range(0, len(chosen), 4):
    group = chosen[start:start + 4]
    print("Group:", ", ".join(q["id"] for q in group), flush=True)
    for step in (gather, deepen, write_cards):
        step.run(group)
print(f"Round 2 finished. {spent():,} tokens used in total.")
