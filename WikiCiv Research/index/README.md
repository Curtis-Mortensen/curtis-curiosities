# The index: start here

21 answer cards for a community rebuilding after a global catastrophe. Statements carry a fact number that leads to an exact quote and its source. The few lines without one are marked as a reviewer's note or as our own test.

**These cards are a starting point, not a manual.** AI wrote and checked them. No human expert has. Before staking a life on one, read the quoted source and ask someone who knows the subject.

## Keep people alive

| Card | How useful | Main gap |
|---|---|---|
| [Safe drinking water](cards/08-safe-water.md) | Strong | Sunlight treatment far from the equator |
| [Toilets and stopping cholera](cards/13-toilets-and-cholera.md) | Strong | How to isolate patients |
| [Wounds and childbirth](cards/14-wounds-and-childbirth.md) | Good, but partly written for trained staff with drugs | Choosing antibiotics for adults |
| [Medicines made locally](cards/09-local-medicines.md) | Good | Making chlorine from salt water |
| [What people need to eat](cards/21-feeding-people.md) | Good | Food per hectare for maize and beans |
| [Storing food](cards/11-storing-food.md) | Good | Salting meat |

## Grow food

| Card | How useful | Main gap |
|---|---|---|
| [Soil fertility without factory fertilizer](cards/15-soil-fertility.md) | Strong. Some advice is over 100 years old | How much bone or ash to spread |
| [Saving seed](cards/12-saving-seed.md) | Good, but leans on seed-bank laboratories | How many plants to save from |
| [Hand soil tests](cards/05-hand-soil-tests.md) | Good for soil type and lime | No hand test for potassium |
| [Salty or waterlogged ground](cards/06-salty-wet-ground.md) | Good | Needs a salt meter to use the numbers |
| [Crops with least fallout uptake](cards/04-low-radionuclide-crops.md) | Good | Depends heavily on your soil |
| [Crops for a cold, dim summer](cards/03-cold-dim-summer.md) | Fair. Much comes from computer models | What people really ate in cold years |
| [Seed banks with hardy varieties](cards/07-cold-seed-banks.md) | Weak. Covers only two or three seed banks | A real directory of seed banks |
| [Local yields against a crop model](cards/10-local-yield-vs-model.md) | Weak as a guide, but includes our own New Zealand test | A model tuned for New Zealand |

## Make things

| Card | How useful | Main gap |
|---|---|---|
| [Steel tools from scrap](cards/17-steel-tools.md) | Strong | Carbon content of unmarked scrap |
| [Charcoal and judging heat](cards/16-charcoal-and-heat.md) | Strong for charcoal | Building a furnace and bellows |
| [Small boilers](cards/18-small-boilers.md) | Good for daily safety. Rules date from about 1890 to 1920 | Modern strength rules |
| [Water power](cards/19-water-power.md) | Good | Wheel and bucket dimensions |
| [Lime and simple cement](cards/20-lime-and-cement.md) | Good | Lime and ash mix ratios |
| [What must never be cut or melted](cards/02-never-cut-or-melt.md) | Good on radioactive sources, fair on the rest | Cylinders, tyres, asbestos removal |
| [What metal is this scrap?](cards/01-scrap-alloy.md) | Weak. Good on steel sparks, thin on other metals | Weights of common metals |

The "how useful" column is the judgement of the AI model that reviewed the cards, not a measurement.

## What we learned about crop models

A free crop model (WOFOST) was compared with 19 real irrigated wheat harvests in New Zealand. It missed by about 2.6 tonnes per hectare. Guessing the average of the other trials missed by only 1.9. The model was not tuned for New Zealand, and this was three seasons of one crop. So **local yield records are worth saving**: today, a downloaded model does not replace them.

## Other files

| File | What it holds |
|---|---|
| `facts/` | Every checked fact, including many not used on a card, and the claims the checker rejected |
| [audited-lines.csv](audited-lines.csv) | Card lines the last check corrected or removed, and why |
| [nz-wheat-trials.csv](nz-wheat-trials.csv), [nz-model-test.csv](nz-model-test.csv) | Real harvests, and the model test |
| [citation-map.csv](citation-map.csv) | The works each subject leans on most |
| [screened-records.csv](screened-records.csv) | Papers and reports scored for usefulness |
| [failed-downloads.csv](failed-downloads.csv) | Documents that could not be opened |
| [token-ledger.csv](token-ledger.csv) | What every AI call cost |

A list of 150 source libraries was planned but not built. The earlier list of 92 is in `../report/`.
