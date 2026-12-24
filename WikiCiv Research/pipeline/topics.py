# Why this file exists: step 1 of the atlas. It grows the topic tree. Haiku splits each subject
# in subjects.py into small topics, and says for each one what kind of knowledge it needs and what
# words to search for. A second set of helpers then looks at each whole branch for missing topics.
# No sources are read here, so the tree is a list of questions, not of facts.
# Saves atlas/topics.json.
import re
from concurrent.futures import ThreadPoolExecutor
from haiku import ask
from paths import ATLAS, CACHE, load, save
from subjects import ADDED, SUBJECTS

TEXT, LIST = {"type": "string"}, {"type": "array", "items": {"type": "string"}}
TOPICS = {"type": "object", "required": ["topics"], "properties": {"topics": {"type": "array", "items": {"type": "object",
    "required": ["name", "decision", "needs", "searches", "translated", "first_needs"], "properties": {
        "name": {**TEXT, "description": "2 to 7 plain words"},
        "decision": {**TEXT, "description": "one question, under 20 words, that a community must answer or measure here"},
        "needs": {"type": "array", "items": {"type": "string", "enum": ["instructions", "data", "tests", "history"]}},
        "searches": {**LIST, "description": "exactly 2 library searches of 2 or 3 English words each, specific enough that most hits are on this topic"},
        "translated": {"type": "object", "required": ["es", "pt", "fr", "de", "ru", "zh"], "properties": {k: {**TEXT, "description": "the first search, translated as an expert would write it"} for k in ("es", "pt", "fr", "de", "ru", "zh")}},
        "first_needs": {**LIST, "description": "up to 3 things that must exist first, a few words each, such as charcoal or a lathe"}}}}}}
RULES = """Topics are for a community of 50 to 5,000 people rebuilding after a global catastrophe, with salvage, hand tools and little outside help.
Each topic should be narrow enough for one or two answer pages, and practical: something people do, choose, measure or test. No overlap between topics. Leave out how to make weapons or explosives.
Searches must work in a library catalog: plain nouns, no question words, with a word that rules out other meanings (for example "horse harness", not "harness")."""

def grow(pair):
    branch, subject = pair
    path = CACHE / "topics" / (re.sub(r"\W+", "-", subject)[:60] + ".json")
    if not path.exists():
        save(path, ask("topic tree", subject[:40], f"Split the subject \"{subject}\" (part of: {branch}) into the 4 to 6 most important topics.\n{RULES}", TOPICS)["topics"])
    return [{"branch": branch, "subject": subject, **t} for t in load(path)]

def find_missing(branch, topics):
    path = CACHE / "topics" / f"missing-{branch}.json"
    if not path.exists():
        have = "\n".join(f"- {t['subject']}: {t['name']}" for t in topics if t["branch"] == branch)
        save(path, ask("topic tree", f"missing in {branch}", f"""This is the "{branch}" branch of a topic tree. Find up to 8 important topics that are missing. Think of the first week, the first year and the tenth year, of hot, cold, wet and dry places, of women, children, old and disabled people, and of dull but vital things that planners forget. Return none that is already covered under another name.
{RULES}

HAVE:
{have}""", TOPICS, effort="medium")["topics"])
    return [{"branch": branch, "subject": "found by the gap check", **t} for t in load(path)]

def describe(branch):
    """The supervisor named these topics. Haiku only fills in the question and the search words."""
    path = CACHE / "topics" / f"added-{branch}.json"
    if not path.exists():
        names = "\n".join(f"- {n}" for n in ADDED[branch])
        save(path, ask("topic tree", f"added to {branch}", f"Fill in one topic entry for each line below, in the same order, for the {branch} branch of a topic tree. Do not split or merge lines.\n{RULES}\n\n{names}", TOPICS)["topics"])
    return [{"branch": branch, "subject": "added by the supervisor", **t} for t in load(path)]

REPEATS = {"type": "object", "required": ["repeats"], "properties": {"repeats": {"type": "array", "items": {"type": "object", "required": ["id", "same_as"], "properties": {"id": TEXT, "same_as": {**TEXT, "description": "id of the earlier topic"}}}}}}

def mark_repeats(topics):
    """Two subjects often grow the same topic. Repeats stay in the list, but point to the first one."""
    path = CACHE / "topics" / "repeats.json"
    if not path.exists():
        names = "\n".join(f"{t['id']} {t['name']}" for t in topics)
        save(path, ask("topic tree", "repeats", "Find topics in this list that are really the same topic as an earlier one: one answer page would serve both. Related topics are not repeats. Return the later id and the earlier id.\n\n" + names, REPEATS, effort="medium")["repeats"])
    first = {r["id"]: r["same_as"] for r in load(path) if r["same_as"] < r["id"]}
    for topic in topics:
        topic["same_as"] = first.get(topic["id"], "")

if __name__ == "__main__":
    with ThreadPoolExecutor(14) as pool:
        topics = sum(pool.map(grow, [(b, s) for b, subjects in SUBJECTS.items() for s in subjects]), [])
        topics += sum(pool.map(lambda b: find_missing(b, topics), SUBJECTS), [])
        topics += sum(pool.map(describe, ADDED), [])
    for number, topic in enumerate(topics, 1):
        topic["id"] = f"T{number:03}"
    mark_repeats(topics)
    save(ATLAS / "topics.json", topics)
    print(len(topics), "topics")
