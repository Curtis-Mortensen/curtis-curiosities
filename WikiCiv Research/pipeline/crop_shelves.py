# Why this file exists: a rice farmer in Java and one in Japan need different advice. This file makes one
# shelf of papers for each crop in each climate, out of the titles collected for the world map.
# It costs nothing: it only downloads papers and keeps the ones a script can really read.
# crop_cards.py then reads the shelves and writes the cards.
# Saves cache/crops/shelves.json. The papers stay in the cache, because their publishers may own them.
import csv, random, re, subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from paths import ATLAS, CACHE, load, save
from crop_books import BOOKS
from world_map import CROPS, OTHER_NAMES
from web import has_two_columns

CLIMATES = ["wet tropics", "seasonal tropics", "dry", "mild", "cold", "highland"]
# Food first. Coffee, cotton, tobacco and the like can wait.
SKIP = "tobacco vanilla coffee cacao tea cotton oil_palm mulberry clover alfalfa bamboo grape jute sisal flax hemp turmeric ginger orange".split()

def enough(crop):
    """A shelf with too few readable works makes a poor card. A growing manual of its own counts as one work."""
    return max(2, 5 - len(BOOKS[crop])) if crop in BOOKS else 6

# Haiku guessed the climate from the title, and put about 1 title in 70 from these countries in the tropics.
NOT_TROPICAL = re.compile(r"Turkey|Ukraine|Poland|Germany|Netherlands|Russia|Sweden|Norway|Hungary|Romania|Croatia|Serbia|Italy|Spain|France|Japan|Korea|Uzbekistan|Kazakhstan|Iran|Bulgaria|Austria|Switzerland|Portugal")

def climate_fits(work, climate):
    return climate in ("dry", "mild", "cold") or not NOT_TROPICAL.search(work["place"])

def is_about(crop, title):
    name = OTHER_NAMES.get(crop, crop.replace("_", " ") + "(s|es)?")
    title = re.sub(r"sweet[ -]?potato(es)?", "sweetroot", title, flags=re.I) if crop == "potato" else title
    if crop == "bean":  # these are other plants, and mung bean has cards of its own
        title = re.sub(r"(mung|soy|soya|faba|fava|broad|cocoa|cacao|coffee|castor|velvet|vanilla|jack|winged|yam|lablab|locust|adzuki|guar|cluster|yardlong|stink|black-?eyed)[ -]*beans?|cacao.*|cocoa.*", "", title, flags=re.I)
    return re.search(rf"\b({name})\b", title, re.I)

def readable(work):
    """Download one paper once. Keep its text if it is a real PDF with letters in it, not only pictures."""
    path = CACHE / "crops" / "text" / (re.sub(r"\W+", "-", work["pdf"])[-150:] + ".txt")
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        got = subprocess.run(["curl", "-sL", "-m", "40", "--max-filesize", "40000000", "-A", "Mozilla/5.0 (research index script)", work["pdf"]], capture_output=True).stdout
        text = ""
        if got[:4] == b"%PDF":
            read = lambda *how: subprocess.run(["pdftotext", *how, "-", "-"], input=got, capture_output=True).stdout.decode("utf8", "ignore")
            text = read("-layout")
            text = read() if has_two_columns(text) else text
        path.write_text(text)
    return str(path) if len(re.sub(r"\s", "", path.read_text())) > 5000 else ""

if __name__ == "__main__":
    with open(ATLAS / "world" / "works" / "agriculture.csv", newline="") as f:
        works = [w for w in csv.DictReader(f) if w["climate"] and w["pdf"].startswith("http") and w["kind"] != "history or case"]
    shelves = {}
    for crop in (c for c in CROPS if c not in SKIP):
        for climate in CLIMATES:
            found = [w for w in works if w["climate"] == climate and climate_fits(w, climate) and is_about(crop, w["english"])]
            # Directly usable works first, then guides and trials before plain measurements.
            found.sort(key=lambda w: (w["score"] != "2", w["kind"] == "measured facts"))
            if len(found) >= enough(crop):
                shelves[f"{crop.replace('_', '-')}-{climate.replace(' ', '-')}"] = found[:45]
    jobs = list({w["pdf"]: w for shelf in shelves.values() for w in shelf}.values())
    random.Random(3).shuffle(jobs)  # so that no single college gets many requests at once
    print(len(shelves), "shelves to try,", len(jobs), "papers", flush=True)
    with ThreadPoolExecutor(40) as pool:
        text_of = dict(zip([w["pdf"] for w in jobs], pool.map(readable, jobs)))
    kept = {name: [w | {"text": text_of[w["pdf"]]} for w in shelf if text_of[w["pdf"]]] for name, shelf in shelves.items()}
    kept = {name: shelf for name, shelf in kept.items() if len(shelf) >= enough(next(c for c in CROPS if name.startswith(c.replace("_", "-") + "-")))}
    save(CACHE / "crops" / "shelves.json", kept)
    print(sum(map(bool, text_of.values())), "papers opened,", len(kept), "shelves are full enough")
    for name, shelf in kept.items():
        print(f"{name}: {len(shelf)} {dict(Counter(w['language'] for w in shelf))}")
