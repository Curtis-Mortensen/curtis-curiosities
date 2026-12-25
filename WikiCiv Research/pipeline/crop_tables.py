# Why this file exists: free tables already know a lot about which crop grows where, so no AI is
# needed. This script joins three of them:
#   1. FAO's harvest figures: how much land each country gives each crop, and the yield it gets.
#   2. FAO EcoCrop: the temperature, rain, soil and season length that 2,568 plants can stand.
#   3. The Sacks crop calendar: when farmers around the world plant and harvest.
# It downloads them into cache/tables and saves four small tables in atlas/crops/.
# Yields are what a country gets today with its present seed, fertilizer and machines. After a
# catastrophe they would usually be lower.
import csv, io, zipfile
from collections import defaultdict
from paths import ATLAS, CACHE
from web import download

TABLES = CACHE / "tables"
SOURCES = {
    "faostat.zip": "https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip",
    "ecocrop.csv": "https://raw.githubusercontent.com/OpenCLIM/ecocrop/main/EcoCrop_DB.csv",
    "calendar.csv": "https://sage-public-files.s3.amazonaws.com/crop-calendar-dataset/All_data_with_climate.csv",
}
YEARS = range(2019, 2024)  # five years together, so one bad harvest does not mislead

def write(name, header, rows):
    (ATLAS / "crops").mkdir(exist_ok=True)
    with open(ATLAS / "crops" / f"{name}.csv", "w", newline="", encoding="utf8") as f:
        out = csv.writer(f)
        out.writerow(header)
        out.writerows(rows)
    print(name, len(rows))

def harvests():
    """Average land and harvest per country and crop, plus the yields of the early 1960s."""
    sums = defaultdict(lambda: defaultdict(list))
    with zipfile.ZipFile(TABLES / "faostat.zip") as z:
        inside = next(n for n in z.namelist() if "All_Data" in n)
        for r in csv.DictReader(io.TextIOWrapper(z.open(inside), encoding="utf8")):
            # Area codes from 5000 up are whole continents, and 351 counts China twice.
            # Items called "primary" or "Equivalent" are sums of other items.
            if r["Value"] and not any(w in r["Item"] for w in ("rimary", "Equivalent", ", Total")) and int(r["Area Code"]) < 5000 and r["Area Code"] != "351" and r["Element"] in ("Area harvested", "Production", "Yield"):
                year = int(r["Year"])
                if year in YEARS or year <= 1965:
                    sums[r["Area"], r["Item"]][r["Element"], year > 1965].append((float(r["Value"]), r["Unit"]))
    mean = lambda found: sum(v for v, _ in found) / len(found) if found else 0
    rows = []
    for (country, crop), found in sums.items():
        land = mean(found["Area harvested", True])
        if land >= 1:
            # FAO writes yield as kg per hectare. Dividing by 1,000 gives tonnes per hectare.
            rows.append([country, crop, round(land), round(mean(found["Production", True])), round(mean(found["Yield", True]) / 1000, 2), round(mean(found["Yield", False]) / 1000, 2) or ""])
    write("by-country", ["country", "crop", "hectares", "tonnes_a_year", "tonnes_per_hectare_2019_2023", "tonnes_per_hectare_1961_1965"], sorted(rows, key=lambda r: (r[0], -r[2])))
    return rows

def limits():
    names = {"COMNAME": "common_names", "ScientificName": "plant", "CAT": "use", "LISPA": "life", "GMIN": "days_to_harvest_min", "GMAX": "days_to_harvest_max", "TMIN": "coldest_c", "TOPMN": "best_from_c", "TOPMX": "best_to_c", "TMAX": "hottest_c", "KTMP": "killed_below_c",
             "RMIN": "least_rain_mm", "ROPMN": "best_rain_from_mm", "ROPMX": "best_rain_to_mm", "RMAX": "most_rain_mm", "PHMIN": "soil_ph_min", "PHMAX": "soil_ph_max", "TEXTR": "soils", "SALR": "salt_it_stands", "DRAR": "drainage", "PHOTO": "day_length", "ALTMX": "highest_m", "CLIZ": "climates"}
    with open(TABLES / "ecocrop.csv", encoding="latin-1") as f:
        rows = [[("" if r[k] == "NA" else r[k].replace("\ufffd", "?"))[:160] for k in names] for r in csv.DictReader(f)]
    write("plant-limits", list(names.values()), rows)

def calendar():
    keep = {"Location": "place", "full.crop.name": "crop", "Plant.start.date": "plant_from", "Plant.end.date": "plant_to", "Harvest.start.date": "harvest_from", "Harvest.end.date": "harvest_to", "tot.days": "days_in_ground", "temp.at.planting": "average_temp_at_planting_c", "lat.avg": "latitude", "Source": "source"}
    with open(TABLES / "calendar.csv", encoding="latin-1") as f:
        rows = [[r[k][:6] if k == "lat.avg" else r[k][:5] if k == "temp.at.planting" else r[k] for k in keep] for r in csv.DictReader(f)]
    write("planting-calendar", list(keep.values()), sorted(rows))

if __name__ == "__main__":
    TABLES.mkdir(exist_ok=True)
    for name, address in SOURCES.items():
        if not (TABLES / name).exists():
            (TABLES / name).write_bytes(download(address))
    rows = harvests()
    limits()
    calendar()
    # Which countries give each crop the most land: a quick way to find who knows it best.
    crops = defaultdict(list)
    for country, crop, land, _, yielded, _ in rows:
        crops[crop].append((land, country, yielded))
    write("by-crop", ["crop", "countries_growing_it", "hectares", "most_land", "median_tonnes_per_hectare"], sorted(
        [[crop, len(c), sum(x[0] for x in c), "; ".join(x[1] for x in sorted(c, reverse=True)[:8]), sorted(x[2] for x in c)[len(c) // 2]] for crop, c in crops.items()], key=lambda r: -r[2]))
