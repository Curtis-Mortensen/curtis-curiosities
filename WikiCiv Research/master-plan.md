# Approved plans

Only add to this file. Never rewrite what is already here.

## 2026-12-24: the atlas of practical knowledge

- Approved by Curtis: 30M new tokens, no review stop, update the plan as we learn, supervise many helpers in parallel, all websites allowed.
- Added by Curtis during the run: a separate 5M tokens for Sonnet to build pages made only of extracts and citations.
- Full plan, kept up to date while it runs: [plans/atlas-plan.md](plans/atlas-plan.md)

## 2026-12-25: 25 life cards from chosen shelves

- Approved by Curtis ("Ok do it"), after the proposal at the end of the atlas run: a larger model picks five or six books per topic, Haiku reads them, about 25 cards for about 5M tokens, starting with topics where a mistake kills.
- Books and questions: `pipeline/life_plans.py`. New extra check for made-up details: `pipeline/danger_check.py`, also to be run on the older test cards.
- The larger model reads every one of these cards and adds missing warnings.
- Outcome: all 25 shelves were read, but only cards 50 and 58 were written before the 5M ran out. The danger check has not been run on the older cards. See `dev-log.md`.

- 2026-12-25: Curtis approved up to 1.5M more Haiku tokens to write the remaining 23 cards, a few at a time.
- Outcome: all 25 life cards are written. The danger check has still not been run on cards 01 to 47.

## 2026-12-25: world farming run

- Approved by Curtis: up to 30M more Haiku tokens. No Sonnet. The larger model chooses books and reads for dangers.
- Organised by climate, not by country: 20 crops in 200 countries would cost nearly a billion tokens.
- Free first: UN harvest figures and crop temperature and rain limits, joined by script into tables by country.
- About 50 crop cards by climate (12M), Chinese sources with a 0.5M trial first (up to 5M), danger check on cards 01 to 47 (2M), thin topics such as trades, livestock and organising people (8M), reserve (3M).
- Farm cards get the strict check too where a mistake can kill: poisons, treated seed, mould, poisonous crops, gas, large animals.
- Changed by Curtis during the run: expand the index first, above all with regional colleges, grey papers and foreign languages. The crop cards by climate were therefore not written.
- Outcome: 30.9M tokens used, 0.9M over the approved 30M. Hunts 11M, titles 17.3M, danger check 2.2M, choosing subjects 0.5M. Result in `atlas/world/` and `atlas/crops/`.

## 2026-12-25: crop cards by climate

- Approved by Curtis: 10% more of the weekly usage, on Haiku. The week stood at 81%, so helpers stop at 90%, which leaves the last point for the supervisor and helpers still running.
- First the crop cards by climate, from field trials in many languages. What is left goes to unread titles and thin topics.
- Outcome: 76 crop cards, 14 thin-topic cards, all titles judged and a second danger check, for about 7 of the 10 points.
