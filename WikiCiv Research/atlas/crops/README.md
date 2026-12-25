# Which crop grows where

Four tables joined by a script from free public data. No AI wrote any of the numbers.

| Table | What it answers | Rows |
|---|---|---|
| [by-country.csv](by-country.csv) | What does this country grow, on how much land, and what yield does it get? | 8,974 |
| [by-crop.csv](by-crop.csv) | Which countries grow this crop most, so who is likely to know it best? | 156 crops |
| [plant-limits.csv](plant-limits.csv) | How cold, hot, dry, wet, sour or salty can this plant stand, and how many days until harvest? | 2,568 plants |
| [planting-calendar.csv](planting-calendar.csv) | When do farmers in about 250 places plant and harvest the main crops? | 1,510 |

**How to use them.** Find your lowest and highest temperatures and yearly rain. Pick plants from `plant-limits.csv` whose limits fit. Then find a place with a similar latitude and climate in `planting-calendar.csv` and copy its dates.

**Be careful with**
- **Yields.** They are what a country gets now, with its present seed, fertilizer and machines. The 1961 to 1965 column is a better guess for farming with few supplies, but it is still not a promise.
- **Country averages.** Big countries hold many climates, and FAO estimates some figures itself.
- **Plant limits.** They are rough and come from many books. Always grow a small trial plot first.
- **Edible or not.** The list includes medicines, timber and poisonous plants. Being on it does not make a plant safe to eat.

**Sources.** FAO, FAOSTAT crops and livestock products (average of 2019 to 2023). FAO EcoCrop, as copied by the OpenCLIM project. Sacks and others, 2010, crop calendar data set, University of Wisconsin. Check each owner's terms before publishing the tables elsewhere.

Made by `pipeline/crop_tables.py`.
