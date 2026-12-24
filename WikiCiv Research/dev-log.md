# Dev log

## 2026-12-24: first upload

- Added the plan, the cost-benefit report, the index of indexes, research notes, data and scripts.
- Decision: paper abstracts downloaded for the screening test are not committed, because this repo is public and publishers may own them. Titles and labels are kept.
- Decision: `build.py` paths were made relative so it runs from this folder.
- Assumption: subagent research notes are kept as written.
- Known problems: several sites blocked automated checks and were left unchecked; many access and licence labels in the index need checking; the sample question is incomplete; `pools.py` and `geo.py` load `oa.py` in a roundabout way; the first run of `oa.py` also rewrites the screening batch files.

## 2026-12-24: built and ran the research pipeline (complete)

**Result:** 21 answer cards in `index/`, backed by 2,010 checked facts from 188 documents. 9,812,796 tokens used of 10M. Start at `index/README.md`.

**What the user asked for**
- First a 5M token run with Haiku agents and scripts. Later raised to 10M in total, with the AI taking responsibility for what the index should hold.
- The user especially liked the double Haiku checks, so they were extended to every step, including the reviewer's own lines.

**Decisions**
- All bulk work uses Haiku through `claude -p` with almost no tools. A lean call costs 5,000 to 40,000 tokens. A normal helper agent costs about 77,000 before it does anything.
- The budget counts new input, cache writes and output. Cheap repeated reads from cache are logged but not counted. The larger model that wrote the code and reviewed the cards is not in the ledger.
- Round 2 replaced broad searching with hand-picked handbooks, because 1,941 screened papers gave few practical facts. Old, copyright-free books and WHO manuals were far better.
- Eleven new questions were added: food storage, seed, toilets and cholera, wounds and birth, soil fertility, charcoal, steel, boilers, water power, lime, and nutrition. Electronics, motor rewinding and efficient engines were left for later.
- After reading every card, the reviewer filled gaps with `gaps.py` and corrected cards in `review_notes.py`. The last check flagged 27 of the reviewer's lines. Its wording was accepted except in five places: the boiling altitude (the reviewer's safer rule was kept and labelled), the chlorine stock row, the potassium line, the sugary drinks line and the low-water boiler line.
- Publishers' pages and abstracts stay in `pipeline/cache/`, which git ignores.

**Assumptions**
- A quote counts as found when its letters and digits match, ignoring spaces and punctuation.
- Old boiler, steel and farming books are useful for understanding, but not as modern safety rules.

**Checks**
- Code found 290 quotes that did not match their documents, and the second Haiku rejected 184 claims. None of those are in the index.
- Every fact number used on a card has its quote listed. All programs compile. There are no automated tests, as the repo rules ask.
- The New Zealand model test: the crop model missed by 2.6 t/ha, a plain guess by 1.9 t/ha, over 19 trials.

**Bugs and problems met**
- Screening 200 papers at once made Haiku skip almost all of them, and at 100 it invented scores for papers it was not shown. Fixed: batches of 100, unknown numbers ignored, missing ones asked again once.
- The checker rejected good table rows until it was shown the table's heading.
- The last check first deleted useful lines. It now returns a corrected line, which may only cite facts the old line had.
- Clean-up removed heading rows from five tables. Fixed in `write_cards.py`, and the headings were put back by hand.
- Two-column PDFs get their columns mixed when read line by line, so some good quotes were thrown away. `finish_cards.py` reads them both ways. The earlier steps still do not.
- Card 18 first missed the most important boiler rule, what to do when the water is low, although the book was on the shelf. Reading every card is still needed.
- `finish_cards.py` applies each change once. To redo it, put back the cards from before the review first.
- CDC, the U.S. Forest Products Laboratory and the U.S. defence library refuse scripts. Internet Archive full text and some WHO regional sites were not reachable. See `index/failed-downloads.csv`.

**Not done**
- `catalog.py`, which would grow the source list from 92 to 150, was written but never run. It needs about 1M tokens. The money went to better cards instead.
- Weak cards: 01 scrap metals, 07 seed banks, 10 crop models. Card 02 still lacks cylinders and asbestos removal.
- No human expert has checked any card.

## 2026-12-24: planned the atlas run (awaiting approval)

- Wrote `plans/atlas-plan.md`, a 20M token plan. Nothing in it has been run.
- **Correction:** the entry above says 1,941 screened papers gave few practical facts. That was not a fair conclusion. Only titles and summaries were screened, 505 looked useful, and only 31 of those were read. Papers that were read gave the most test methods per document. The new plan tests papers against handbooks fairly.
- User preference: the broad index matters most, meaning where the practical knowledge is and what it would cost to compile. Deep probes should test assumptions and steer later research.
- Assumption: 20M means new tokens on top of the 9.8M used.
