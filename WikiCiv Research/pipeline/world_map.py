# Why this file exists: it turns the big world tables into pages a person can read. No AI, no tokens.
#   atlas/world/README.md      what each language is strong in, and where the grey works are
#   atlas/world/<region>.md    one short entry per country: strong subjects, colleges, local keepers
# "Strong in" compares shares. If 3% of the works in Turkish are about olives but only 0.5% of all
# the works are, Turkish is strong in olives, even though English has more in total.
import csv, re
from collections import Counter, defaultdict
from paths import ATLAS, CACHE, load, save
from web import get_json
from world_counts import WORLD, table

HUNT_WORDS = {  # how the hunt list names some countries that OpenAlex calls something else
    "United States": "United States of America|United States", "Turkey": "Turkey|Türkiye", "Ivory Coast": "Ivory Coast|Côte d'Ivoire",
}

HANDS_ON = ["Agriculture", "Livestock", "Buildings", "Tools and materials", "Power and electricity"]
CROPS = """rice wheat maize sorghum millet teff barley oat rye buckwheat quinoa amaranth potato sweet_potato cassava yam taro enset banana plantain bean cowpea chickpea lentil pea pigeon_pea
faba_bean mung_bean soybean groundnut sesame sunflower rapeseed olive coconut oil_palm sugarcane sugar_beet cotton flax hemp jute sisal tomato onion shallot garlic cabbage carrot chilli pepper eggplant okra cucumber
pumpkin watermelon melon lettuce spinach moringa mango citrus orange apple grape date_palm fig avocado papaya pineapple guava cacao coffee tea tobacco ginger turmeric vanilla mushroom alfalfa clover bamboo mulberry""".split()
OTHER_NAMES = {"maize": "maize|corn", "groundnut": "groundnuts?|peanuts?", "chilli": "chill?i(es)?|chilies", "date_palm": "date palms?", "cacao": "cacao|cocoa", "cassava": "cassava|manioc", "rapeseed": "rapeseed|canola", "alfalfa": "alfalfa|lucerne"}

def region_of():
    """Ask OpenAlex which continent every country is on."""
    done = CACHE / "world" / "continents.json"
    if not done.exists():
        save(done, {c["id"].split("/")[-1]: g["display_name"] for g in get_json("https://api.openalex.org/continents")["results"] for c in g["countries"]})
    return load(done)

def strengths(rows, key, least):
    """For every language or country: the subjects that take an unusually big share of its works."""
    everywhere, group, cell = Counter(), Counter(), defaultdict(Counter)
    for r in rows:
        n = int(r["free_works"])
        everywhere[r["name"]] += n
        group[r[key]] += n
        cell[r[key]][r["name"]] = n
    total = everywhere.total()
    lift = lambda g, s, n: (n / group[g]) / (everywhere[s] / total)
    return group, {g: sorted(((lift(g, s, n), s, n) for s, n in subjects.items() if n >= max(least, group[g] / 400)), reverse=True) for g, subjects in cell.items()}

def named(place, country):
    return re.search(rf"\b({HUNT_WORDS.get(country, re.escape(country))})\b", place)

def crop_trials(works):
    """Which crops have useful titles in which climate? Counts crop names in the English titles."""
    climates = ["wet tropics", "seasonal tropics", "dry", "mild", "cold", "highland"]
    rows = []
    for crop in CROPS:
        name = OTHER_NAMES.get(crop, crop.replace("_", " ") + "(s|es)?")
        found = [w for w in works if re.search(rf"\b({name})\b", w["english"], re.I)]
        # "sweet potato" and "sugar beet" must not be counted as potato or beet
        found = [w for w in found if crop != "potato" or not re.search(r"sweet[ -]?potato", w["english"], re.I)]
        by = Counter(w["climate"] for w in found)
        best = {c: next((w["link"] for w in found if w["climate"] == c and w["score"] == "2"), "") for c in climates}
        rows.append([crop.replace("_", " "), len(found), sum(w["score"] == "2" for w in found), *[by[c] for c in climates], *best.values()])
    with open(ATLAS / "crops" / "trials-by-climate.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["crop", "useful_titles", "directly_usable", *climates, *[f"example, {c}" for c in climates]])
        out.writerows(sorted(rows, key=lambda r: -r[1]))

def cell(text):
    return " ".join(str(text).split()).replace("|", "/")

if __name__ == "__main__":
    languages, countries, keepers = table("languages"), table("countries"), table("keepers")
    kept = defaultdict(list)
    for path in sorted((WORLD / "works").glob("*.csv")):
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                kept[r["language"]].append({**r, "branch": path.stem})
    colleges = defaultdict(list)
    for r in table("colleges"):
        colleges[r["country"]].append(r)
    everything = [r for works in kept.values() for r in works]
    crop_trials([r for r in everything if r["branch"] == "agriculture"])
    best = {r["subject"] for r in table("subjects") if r["useful_1_to_2"] == "2"}

    # --- the front page, by language ---
    group, strong = strengths([r for r in languages if r["code"] != "en" and r["subject"] in best], "language", 15)
    grey = Counter()
    codes = {r["language"]: r["code"] for r in languages}
    for r in languages:
        grey[r["language"]] += int(r["of_which_theses_and_reports"])
    lines = ["| Language | Free practical works | Theses and reports | Unusually strong in | Useful titles we collected | A script can open |", "|---|---|---|---|---|---|"]
    group = Counter()
    for r in languages:
        group[r["language"]] += int(r["free_works"]) * (r["code"] != "en")
    could = {r["language"]: r["percent_we_can_get"] + "%" for r in table("can-we-open-them")}
    for language, n in group.most_common(45):
        if language and codes[language] in kept:
            mine = kept[codes[language]]
            lines.append(f"| {language} | {n:,} | {grey[language]:,} | {'; '.join(s for _, s, _ in strong.get(language, [])[:5])} | {len(mine):,} ({sum(r['score'] == '2' for r in mine):,} look directly usable) | {could.get(language, 'not tried')} |")
    page = (WORLD / "README.md").read_text().split("<!-- languages -->")
    (WORLD / "README.md").write_text(page[0] + "<!-- languages -->\n" + "\n".join(lines) + "\n<!-- languages -->" + page[2])

    # --- one page per region ---
    _, strong = strengths([r for r in countries if r["subject"] in best], "country", 5)
    group = Counter()
    for r in countries:
        group[r["country"]] += int(r["free_works"])
    where, code_of = region_of(), {r["country"]: r["code"] for r in countries}
    regions = defaultdict(list)
    for country in group:
        regions[where.get(code_of[country], "Other places")].append(country)
    for region, members in regions.items():
        out = [f"# {region}: who knows what", "", "> Made by a script from counts and front pages. \"Strong in\" means an unusually big share, among our most practical subjects.",
               "> The first college list is the biggest. The second is smaller places that work mostly on practical subjects.", "> Local keepers were found by a small AI model. Stars show how practical they look: 3 is best.", ""]
        for country in sorted(members):
            if group[country] < 100:
                continue
            ours = colleges[country]
            small = sorted([c for c in ours if c["main_branch"] in HANDS_ON and int(c["all_works"]) < 30000 and int(c["practical_free_works"]) >= 25 and c not in ours[:5]], key=lambda c: -int(c["practical_free_works"]) / max(int(c["all_works"]), 1))[:6]
            show = lambda some: "; ".join(f"[{cell(c['college'])}]({c['home_page']})" + (f" ({c['city']})" if c["city"] else "") if c["home_page"] else cell(c["college"]) for c in some)
            out += [f"## {country}", "", f"- **Free practical works:** {group[country]:,}. **Useful titles we collected:** {sum(r['country'] == code_of[country] or bool(named(r['place'], country)) for r in everything):,}", f"- **Strong in:** {'; '.join(s for _, s, _ in strong.get(country, [])[:6]) or 'too few works to say'}"]
            out += [f"- **Biggest colleges and institutes:** {show(ours[:5])}"] if ours else []
            out += [f"- **Smaller and practical:** {show(small)}"] if small else []
            local = sorted([k for k in keepers if k["practical"] in ("1", "2", "3") and named(k["place"], country)], key=lambda k: -int(k["practical"]))[:12]
            out += ["- **Local keepers:**"] + [f"  - {'★' * int(k['practical'])} [{cell(k['name'])}]({k['url']}): {cell(k['holds'])}" for k in local] if local else []
            out.append("")
        (WORLD / f"{region.lower().replace(' ', '-')}.md").write_text("\n".join(out))
        print(region, len(members))
