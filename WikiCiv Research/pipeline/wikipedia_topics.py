# Why this file exists: it finds the Wikipedia articles for every topic. Haiku suggests titles from
# memory, which could be wrong, so wikipedia.py looks each one up in Wikipedia's own index and
# drops any that do not exist. Then the article texts are fetched, ready for pages.py.
# Saves atlas/wikipedia.csv, and the texts in the cache.
import csv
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
    places = wikipedia.find([title for _, title in wanted])
    real = {t.lower(): t for t in places}
    print(len({t for _, t in wanted}), "titles suggested,", len(places), "exist", flush=True)
    with ThreadPoolExecutor(4) as pool:  # a gentle number, because this is a free public service
        words = dict(zip(places, pool.map(fetch, places.items())))
    with open(ATLAS / "wikipedia.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["topic", "article", "words", "link"])
        for topic, title in wanted:
            found = real.get(title.lower())
            if found and words[found] > 150:  # very short ones only point to another article
                out.writerow([topic, found, words[found], "https://en.wikipedia.org/wiki/" + found.replace(" ", "_")])
