# Why this file exists: step 1. For each question it asks all nine libraries for possible
# sources and keeps 200 of them. No AI, so no tokens.
# It takes turns between libraries so one giant catalog cannot crowd out the small ones.
# Saves cache/harvest/<question>.json. Next step: screen.py.
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
from harvesters import datacite, doaj, europepmc, internet_archive, jstage, ntrs, openalex, osti, who
from paths import CACHE, save

KEEP = 200

def harvest(question):
    # A "job" is one search in one library. WHO's library is about health and returns something
    # for any search, so for farming and metals we ask it only once.
    english = question["queries"]
    who_queries = english if question["domain"] == "medicine" else english[:1]
    jobs = [(library, q, {}) for library in (openalex, europepmc, doaj, datacite, ntrs) for q in english]
    jobs += [(who, q, {}) for q in who_queries] + [(osti, q, {}) for q in question["osti"]]
    jobs += [(internet_archive, question["archive"], {}), (jstage, question["ja"], {}),
             (openalex, question["zh"], {"language": "zh"}), (openalex, question["ja"], {"language": "ja"})]
    with ThreadPoolExecutor(6) as pool:  # six searches at once
        results = list(pool.map(lambda job: job[0].search(job[1], **job[2]), jobs))
    # Take the 1st result of every search, then the 2nd of every search, and so on.
    chosen, seen = [], set()
    for one_round in zip_longest(*results):
        for record in one_round:
            if record:
                key = re.sub(r"\W+", "", record["title"].lower())
                if key and key not in seen:
                    seen.add(key)
                    chosen.append(record)
    chosen = chosen[:KEEP]
    save(CACHE / "harvest" / f"{question['id']}.json", chosen)
    print(f"  {question['id']}: {len(seen)} found, {len(chosen)} kept", flush=True)

def run(questions):
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(harvest, questions))
