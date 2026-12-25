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
