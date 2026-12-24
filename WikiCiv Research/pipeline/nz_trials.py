# Why this file exists: it collects real New Zealand wheat harvests to test a crop model on.
# The Foundation for Arable Research (FAR) posts a short report for each trial. We download
# them, Haiku picks out place, dates and average yield, and plain code checks that each
# quote is really in the report. Saves index/nz-wheat-trials.csv, used by nz_model_test.py.
import csv, re, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from extract_facts import squash
from haiku import ask
from paths import INDEX
from web import download, pdf_to_text

SEARCHES = ["harvest snippet wheat", "harvest snippet autumn sown feed wheat irrigated", "harvest snippet milling wheat",
            "harvest snippets 2023", "harvest snippets 2022", "wheat cultivar performance trial irrigated"]
TEXT = {"type": "string"}
SCHEMA = {"type": "object", "required": ["trials"], "properties": {"trials": {"type": "array", "items": {
    "type": "object", "required": ["place", "wheat_type", "water", "sown", "harvested", "yield_t_ha", "dates_quote", "yield_quote"],
    "properties": {"place": TEXT, "wheat_type": TEXT, "water": {"enum": ["irrigated", "dryland", "not stated"]},
        "sown": {"type": "string", "description": "YYYY-MM-DD"}, "harvested": {"type": "string", "description": "YYYY-MM-DD"},
        "yield_t_ha": {"type": "number", "description": "site mean yield for this harvest only, not a multi-year mean"},
        "dates_quote": TEXT, "yield_quote": TEXT}}}}}

def read_report(url):
    text = pdf_to_text(download(url) or b"")
    if "wheat" not in text.lower() or "sown on" not in text.lower():
        return []
    answer = ask("nz trials", url.split("/")[-1], f"""List every AUTUMN-sown wheat cultivar trial in this report that gives a sowing date, a harvest date and a site mean yield for that harvest. Skip barley, spring-sown and other trials. Copy both quotes exactly from the report. dates_quote must hold both dates, yield_quote must hold the site mean yield.
<<<
{text[:40000]}
>>>""", SCHEMA)
    page = squash(text)
    return [{**t, "report": url} for t in answer["trials"]
            if squash(t["dates_quote"]) in page and squash(t["yield_quote"]) in page
            and f"{t['yield_t_ha']:g}" in t["yield_quote"]]

def run():
    pages = [download("https://www.far.org.nz/search?q=" + urllib.parse.quote(s)).decode() for s in SEARCHES]
    reports = sorted({u for p in pages for u in re.findall(r'https://assets\.far\.org\.nz/[^"]+\.pdf', p) if "nippet" in u})
    with ThreadPoolExecutor(6) as pool:
        trials = [t for found in pool.map(read_report, reports) for t in found]
    # The same trial can appear in two reports. Place, sowing date and yield together identify it.
    unique = {(t["place"].split(",")[0].strip().lower(), t["sown"], t["yield_t_ha"]): t for t in trials}
    with open(INDEX / "nz-wheat-trials.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, list(SCHEMA["properties"]["trials"]["items"]["properties"]) + ["report"])
        writer.writeheader()
        writer.writerows(sorted(unique.values(), key=lambda t: (t["sown"], t["place"])))
    print(f"{len(reports)} reports, {len(unique)} trials")

if __name__ == "__main__":
    run()
