# Why this file exists: it turns the free shelves from crop_shelves.py into answer cards, one for each
# crop in each climate. The steps are the ones that made the life cards: Haiku picks the best works from
# a shelf, reads them, a second Haiku checks every fact against its quote (probe.py), a card is written,
# and every line is checked against the page around its quote (probe_card.py and danger_check.py).
#   python3 crop_cards.py                      all shelves, staple foods first
#   python3 crop_cards.py rice-dry maize-cold  only these
# Everything paid for is kept in the cache, so a stopped run goes on where it was.
# Saves index/facts/crops/<name>.json and index/cards/crops/<name>.md.
import re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import gather, probe, probe_card
from crop_books import BOOKS
from crop_shelves import CROPS, is_about
from handbooks import fetch, page_of
from haiku import ask
from paths import CACHE, INDEX, load, save

WEATHER = {"wet-tropics": "the wet tropics (hot, with rain most of the year)", "seasonal-tropics": "tropical places with a dry season", "dry": "dry places",
           "mild": "places with mild winters", "cold": "places with cold winters", "highland": "high mountain country in the tropics"}
# The key words help the script find the right pages in long theses. They are word beginnings in English, Spanish and
# Portuguese, French, German and Dutch, Indonesian, Turkish, Russian and Ukrainian.
PARTS = [
    ("When to sow or plant, and how much seed", ["sowing", "planting date", "seed rate", "siembra", "semeadura", "semis", "aussaat", "zaai", "tanam", "ekim", "посев", "сівб", "высев"]),
    ("Spacing and depth", ["spacing", "depth", "plants per", "distancia", "espaçamento", "densité", "abstand", "jarak", "sıra", "густот", "глубин", "глибин"]),
    ("Feeding the soil with manure, compost, ash and legumes", ["manure", "compost", "nitrogen", "estiércol", "esterco", "abono", "fumier", "dünger", "mest", "pupuk", "gübre", "навоз", "гній", "удобр", "добрив"]),
    ("Water: when it matters most, and how much", ["irrigation", "water", "rainfall", "riego", "irrigação", "eau", "wasser", "air", "sulama", "полив", "зрош", "влаг"]),
    ("Weeds, pests and disease: signs, losses, and control by hand", ["weed", "pest", "disease", "maleza", "plaga", "praga", "doença", "maladie", "unkraut", "krankheit", "hama", "penyakit", "gulma", "hastalık", "yabancı ot", "сорняк", "бур'ян", "болезн", "хвороб"]),
    ("Yields to expect with poor and good care, and which varieties did best", ["yield", "t/ha", "kg/ha", "variety", "rendimiento", "produtividade", "rendement", "ertrag", "opbrengst", "hasil", "varietas", "verim", "çeşit", "урожа", "врожа", "сорт"]),
    ("Harvesting, drying and storing", ["harvest", "drying", "storage", "moisture", "cosecha", "colheita", "récolte", "ernte", "oogst", "panen", "hasat", "depolama", "убор", "збиран", "хранен"]),
]
TOPICS = {"rice": "T635", "wheat": "T633", "barley": "T633", "maize": "T634", "sorghum": "T636", "millet": "T636", "potato": "T637 T162 T163 T164 T165", "cassava": "T599", "bean": "T167 T168 T169",
          "pea": "T167 T168", "cowpea": "T167 T168", "soybean": "T167 T171", "groundnut": "T171 T167", "sesame": "T171", "sunflower": "T171", "apple": "T177 T178 T179 T180", "tomato": "T172 T174 T176"}
LANGUAGE = {"en": "English", "es": "Spanish", "pt": "Portuguese", "fr": "French", "de": "German", "nl": "Dutch", "id": "Indonesian", "ms": "Malay", "tr": "Turkish", "ru": "Russian", "uk": "Ukrainian", "uz": "Uzbek", "kk": "Kazakh",
            "pl": "Polish", "ja": "Japanese", "ko": "Korean", "zh": "Chinese", "th": "Thai", "vi": "Vietnamese", "ar": "Arabic", "fa": "Persian", "it": "Italian", "hr": "Croatian", "da": "Danish", "sv": "Swedish", "hu": "Hungarian", "ro": "Romanian", "el": "Greek"}

def plan(name):
    """Describe one card in the way probe.py expects."""
    climate = next(c for c in WEATHER if name.endswith("-" + c))
    crop = name.removesuffix("-" + climate)
    return {"id": f"crops/{name}", "crop": crop, "question": f"How do we grow {crop.replace('-', ' ')} by hand in {WEATHER[climate]}, and how much will we get?",
            "parts": PARTS, "topics": TOPICS.get(crop, "").split(), "arms": {"field trials": [], "handbooks": []}, "each": 6}

def choose(card, arm, works, count):
    """Haiku picks the works that together cover the parts. Titles only, so this step is cheap."""
    if len(works) <= count:
        return works
    listing = "\n".join(f"{n}. {w['title'][:200]}" for n, w in enumerate(works, 1))
    order = ask("crop cards: pick", f"{card['id']} {arm}", f"""Choose exactly {count} works that together best answer the question for people with hand tools, no factory fertilizer and no chemicals. Best first.
Prefer guides and field trials on sowing, spacing, manure, water, weeds, pests, yields, harvest and storage. Spread them over the parts, and do not take two works on the same narrow point. Avoid genetics, factory processing and economics.
QUESTION: {card['question']}
PARTS: {'; '.join(p for p, _ in PARTS)}

{listing}""", probe.PICKS)["best"]
    return [works[n - 1] for n in dict.fromkeys(order) if 0 < n <= len(works)][:count]

def crop_pages(crop, text):
    """Some manuals cover ten crops. Keep only the stretches that name ours."""
    name = crop.replace("-", "_")
    return "\n".join(piece for piece in (text[i:i + 3000] for i in range(0, len(text), 3000)) if is_about(name, piece))

def fill_shelf(card, shelf):
    """Put the chosen texts where probe.py looks for them."""
    folder = CACHE / "picks" / card["id"]
    cut = lambda text: gather.best_pieces(text, PARTS)
    if not (folder / "field trials.json").exists():
        works = [{"title": f"{w['english']} ({', '.join(filter(None, [w['place'], w['year'], 'in ' + LANGUAGE.get(w['language'], w['language'])]))})", "link": w["link"], "text": w["text"]} for w in shelf]
        save(folder / "field trials.json", [{"title": w["title"], "link": w["link"], "source": "world map", "arm": "field trials", "text": cut(Path(w["text"]).read_text())} for w in choose(card, "field trials", works, 6)])
    if not (folder / "handbooks.json").exists():
        # A handbook gives the ordinary steps that a trial takes for granted.
        # The staples have manuals chosen by hand. For the other crops the script looks in our own lists.
        books = [{"title": t, "fulltext": u, "source": "hand-picked"} for u, t in BOOKS.get(card["crop"], [])]
        books = books or [b for b in probe.books(card, lambda year: True) if is_about(card["crop"].replace("-", "_"), b["title"])] if card["topics"] else []
        kept = [(b, fetch(b)) for b in choose(card, "handbooks", list({b["fulltext"]: b for b in books}.values()), 2)]
        save(folder / "handbooks.json", [{"title": b["title"], "link": page_of(b["fulltext"]), "source": b["source"], "arm": "handbooks", "text": cut(crop_pages(card["crop"], t))} for b, t in kept if len(t) > 3000])

# Many trials count in local land units. A reader far away needs them turned into hectares.
UNITS = [
    (r"kg/da\b|/da\b|decare", "1 decare (da) is 1,000 square metres, so 100 kg/da is 1 tonne per hectare."),
    (r"\brai\b", "1 Thai rai is 1,600 square metres, so 160 kg per rai is 1 tonne per hectare."),
    (r"\bdunum|\bdonum", "A dunum is 2,500 square metres in Iraq, but 1,000 in most neighbouring countries."),
    (r"\blbs?\b|pounds?\b|\bacres?\b", "1 acre is 0.4 hectare, and 1 pound per acre is about 1.1 kg per hectare."),
    (r"\bbushels?\b", "1 US bushel is about 35 litres: roughly 27 kg of wheat, 25 kg of shelled maize or 20 kg of rice in the husk."),
    (r"\bquintals?\b|\bq/ha\b", "1 metric quintal is 100 kg."),
    (r"\bcentners?\b|\bs/ha\b|\bc/ha\b|\bhwt", "1 centner (also written s/ha, c/ha or hwt) is 100 kg in these sources."),
    (r"\bhm2\b|\bhm²", "1 hm² is 1 hectare."),
    (r"\bt/ha\b|kg/ha\b", "1 tonne per hectare is 100 grams per square metre."),
]

def add_units(name):
    """Put a short list of the units a card really uses above its sources. No model is needed for this."""
    path = INDEX / "cards" / "crops" / f"{name}.md"
    text = re.sub(r"## Units on this card\n.*?\n\n(?=## Sources)", "", path.read_text(), flags=re.S)  # start fresh when run again
    used = [line for pattern, line in UNITS if re.search(pattern, text.split("## Sources")[0], re.I)]
    if used:
        path.write_text(text.replace("## Sources\n", "## Units on this card\n" + "\n".join(f"- {line}" for line in used) + "\n\n## Sources\n", 1))

def make(name):
    card = plan(name)
    fill_shelf(card, load(CACHE / "crops" / "shelves.json")[name])
    probe.run(card)
    probe_card.write(card)
    add_units(name)

if __name__ == "__main__":
    (INDEX / "cards" / "crops").mkdir(exist_ok=True)
    order = [c.replace("_", "-") for c in CROPS]
    names = sys.argv[1:] or sorted(load(CACHE / "crops" / "shelves.json"), key=lambda n: order.index(plan(n)["crop"]))
    with ThreadPoolExecutor(6) as pool:
        for name, job in [(n, pool.submit(make, n)) for n in names]:
            # One bad shelf must not stop the others.
            if job.exception():
                print(f"  {name} stopped: {job.exception()}", flush=True)
