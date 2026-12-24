# Restart index: cost-benefit summary (2026-12-24)

Full report: `../report/`.

## Budget tiers (planning estimates)
| Budget | Sources cataloged | Harvest scripts | Records screened | Answer cards |
|---|---|---|---|---|
| 1M | 100 | 3 | 300 | 1 |
| 5M | 150 | 8 | 2,000 | 10, plus a New Zealand model-vs-field test |
| 10M | 200 | 12 | 4,000 | 22 |
| 20M | 250 | 18 | 10,000 | 40 |

Recommendation: spend 1M, measure with /usage, then decide on 5M.

## Measured
- Screening by agent: about 2,100 tokens a record at 40 per batch, 700 at 200 per batch. A lean scripted call (about 250) is an estimate.
- Haiku vs Sonnet on 80 records: 75% same label; Haiku missed 1 of 40 that Sonnet marked useful and over-marked 11.
- One sample answer card (airplane scrap alloys): 85k tokens, incomplete.
- Candidate pool (one broad OpenAlex query per domain): 387,537 works; 35,752 cited over 50 times. Screening all by agents is about 271M tokens; by Haiku API about $10-15 (arithmetic, untested).
- No evidence found that modelling is 90% accurate for New Zealand crops.
