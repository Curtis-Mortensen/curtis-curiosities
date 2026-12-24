# Why this file exists: it finds the Wikipedia articles for every topic. Haiku suggests titles from
# memory, which could be wrong, so wikipedia.py looks each one up in Wikipedia's own index and
# drops any that do not exist. Then the article texts are fetched, ready for pages.py.
# Saves atlas/wikipedia.csv, and the texts in the cache.
import csv, re
from concurrent.futures import ThreadPoolExecutor
import wikipedia
from haiku import ask
from paths import ATLAS, CACHE, load, save

TITLES = {"type": "object", "required": ["topics"], "properties": {"topics": {"type": "array", "items": {"type": "object", "required": ["id", "titles"], "properties": {"id": {"type": "string"}, "titles": {"type": "array", "items": {"type": "string"}, "description": "3 to 5 exact English Wikipedia article titles, most practical first"}}}}}}

def suggest(group):
    path = CACHE / "wiki-titles" / f"{group[0]['id']}.json"
    if not path.exists():
        listing = "\n".join(f"{t['id']} {t['name']}: {t['decision']}" for t in group)
        save(path, ask("wikipedia titles", group[0]["id"], "For each topic give the exact titles of English Wikipedia articles that hold the most useful facts or methods for it. Choose specific articles (Slow sand filter), not broad ones (Water).\n\n" + listing, TITLES)["topics"])
    return load(path)

def fetch(pair):
    title, place = pair
    path = CACHE / "wiki" / (title.replace("/", "-") + ".txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(wikipedia.read(title, place))
    return len(path.read_text().split())

if __name__ == "__main__":
    topics = [t for t in load(ATLAS / "topics.json") if not t["same_as"]]
    with ThreadPoolExecutor(12) as pool:
        wanted = [(t["id"], title) for g in pool.map(suggest, [topics[i:i + 40] for i in range(0, len(topics), 40)]) for t in g for title in t["titles"]]
    # Many titles only forward to another article, so look up where they lead and fetch those too.
    words, leads_to = {}, {}
    look_for = {title for _, title in wanted}
    for round_ in range(2):
        places = wikipedia.find(look_for)
        with ThreadPoolExecutor(4) as pool:  # a gentle number, because this is a free public service
            words |= dict(zip(places, pool.map(fetch, places.items())))
        for title in places:
            forward = re.match(r"\s*#redirect:?\s*\[*([^\]\n#|]+)", (CACHE / "wiki" / (title.replace("/", "-") + ".txt")).read_text(), re.I)
            if forward:
                leads_to[title] = re.split(r"\s{2,}", forward[1].strip())[0]
        look_for = set(leads_to.values()) - set(words)
    exact = {t.lower(): t for t in words if words[t] <= 150} | {t.lower(): t for t in words if words[t] > 150}  # of two spellings, keep the real article
    print(len(words), "titles read,", len(leads_to), "of them forward to another", flush=True)
    with open(ATLAS / "wikipedia.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["topic", "article", "words", "link"])
        for topic, title in wanted:
            found = exact.get(title.lower())
            found = leads_to.get(found, found)
            if found and words.get(found, 0) > 150:  # very short ones only point to another article
                out.writerow([topic, found, words[found], "https://en.wikipedia.org/wiki/" + found.replace(" ", "_")])
