# Why this file exists: it asks "how wrong is a crop model in New Zealand if it only knows
# global data?" We take the irrigated wheat trials in index/nz-wheat-trials.csv, run the WOFOST
# crop model (used for European crop forecasts) for the same places and dates with NASA
# weather, and compare the two yields. No AI, so no tokens.
#
# Fair-play rules:
#   - The model is not adjusted to fit New Zealand. All nine wheat settings that ship with it
#     are run, all are reported, and the headline is their average.
#   - Only irrigated trials are used, because this version of the model assumes enough water.
#     It also assumes enough fertilizer and no disease, so it should come out a bit high.
#   - We also score a "plain guess": the average of the other trials. A model that cannot beat
#     that guess tells us little about differences between farms.
# Saves index/nz-model-test.csv and prints the summary. Needs the "pcse" package (see README).
import csv, statistics as st
from datetime import date
from pcse.base import ParameterProvider
from pcse.input import DummySoilDataProvider, NASAPowerWeatherDataProvider, WOFOST72SiteDataProvider, YAMLCropDataProvider
from pcse.models import Wofost72_PP
from paths import INDEX

# Approximate town positions (latitude, longitude). NASA's grid squares are about 50 km wide.
PLACES = {"Wakanui": (-43.97, 171.82), "Methven": (-43.63, 171.65), "Temuka": (-44.24, 171.28), "Chertsey": (-43.80, 171.93),
          "Winchester": (-44.19, 171.28), "Greendale": (-43.58, 172.09), "Dorie": (-43.87, 172.08), "Highbank": (-43.58, 171.73),
          "Fairton": (-43.86, 171.79)}
MOISTURE = 0.14  # FAR and farmers weigh grain with some water in it; the model gives dry grain

def model_yield(weather, crops, variety, sown, harvested):
    """Grow one season in the model and return grain in tonnes per hectare."""
    crops.set_active_crop("wheat", variety)
    settings = ParameterProvider(cropdata=crops, soildata=DummySoilDataProvider(), sitedata=WOFOST72SiteDataProvider(WAV=100))
    calendar = [{sown: {"CropCalendar": {"crop_name": "wheat", "variety_name": variety, "crop_start_date": sown, "crop_start_type": "sowing",
                 "crop_end_date": harvested, "crop_end_type": "earliest", "max_duration": 365}, "TimedEvents": None, "StateEvents": None}}]
    model = Wofost72_PP(settings, weather, calendar)
    model.run_till_terminate()
    end = model.get_summary_output()[0]
    return end["TWSO"] / 1000 / (1 - MOISTURE), end["DOM"]

def run():
    with open(INDEX / "nz-wheat-trials.csv", newline="") as f:
        trials = [t for t in csv.DictReader(f) if t["water"] == "irrigated"]
    crops = YAMLCropDataProvider()
    varieties = list(crops.get_crops_varieties()["wheat"])
    weather = {}
    rows = []
    for t in trials:
        place = t["place"].split(",")[0].strip()
        if place not in weather:
            weather[place] = NASAPowerWeatherDataProvider(*PLACES[place])
        runs = {v: model_yield(weather[place], crops, v, date.fromisoformat(t["sown"]), date.fromisoformat(t["harvested"])) for v in varieties}
        rows.append({"place": place, "use": "milling" if "milling" in t["wheat_type"].lower() else "feed and biscuit", "sown": t["sown"], "harvested": t["harvested"], "measured": float(t["yield_t_ha"]),
                     "model_average": round(st.mean(y for y, _ in runs.values()), 1), **{v: round(y, 1) for v, (y, _) in runs.items()},
                     "ripe_before_harvest": sum(d is not None for _, d in runs.values())})
    with open(INDEX / "nz-model-test.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)

    # Milling (bread) wheats are sown later and yield less than feed wheats, which could hide or
    # fake a pattern. So we score each kind by itself as well as both together.
    for kind in ("all", "feed and biscuit", "milling"):
        summarise(kind, [r for r in rows if kind in ("all", r["use"])], ["model_average"] + (varieties if kind == "all" else []))

def summarise(kind, rows, guesses):
    """Print how far each guess was from the measured yields."""
    real = [r["measured"] for r in rows]
    rmse = lambda misses: st.mean(m * m for m in misses) ** .5  # a typical miss that punishes big ones
    print(f"\n{kind}: {len(rows)} irrigated trials, measured average {st.mean(real):.1f} t/ha, range {min(real)}-{max(real)}")
    plain = rmse([(sum(real) - y) / (len(real) - 1) - y for y in real])
    print(f"  {'plain guess':18} typical miss {plain:.1f} t/ha ({100 * plain / st.mean(real):.0f}%)")
    for name in guesses:
        misses = [r[name] - r["measured"] for r in rows]
        print(f"  {name:18} typical miss {rmse(misses):.1f} t/ha ({100 * rmse(misses) / st.mean(real):.0f}%), average miss {st.mean(misses):+.1f}, "
              f"correlation {st.correlation([r[name] for r in rows], real):+.2f}")

if __name__ == "__main__":
    run()
