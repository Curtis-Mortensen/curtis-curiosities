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

## 2026-12-24 and 25: ran the atlas (complete)

Approved plan: `master-plan.md`. Results: `atlas/README.md`. What changed on the way: the end of `plans/atlas-plan.md`.

**Decisions**
- Two purses: 30M new Haiku tokens for the index, and 5M Sonnet tokens for pages. `haiku.py` counts them apart, by stage name.
- User preference: no review stop, run many helpers side by side, and update the plan while learning.
- Pages copy text only from works that are public domain, US government or Creative Commons. Other works are listed under "Read next".
- Libraries that refuse scripts were left alone. Nothing was done to get around a refusal.
- `safety_notes.py` holds warnings from the larger model's own knowledge. They have no quote, so every card shows them in a separate, labelled box.
- The last Haiku tokens went to mapping books found through `series.py`, thin topics first. It was stopped by hand to leave room for the last test card.

**Assumptions**
- "Useful" is Haiku's opinion from a title and summary. Good for comparing, not for counting.
- Works found are counted per topic and per library, so the same work can be counted more than once.

**Bugs and problems met**
- Haiku renumbered sources and lost count, so profiles landed on the wrong library. Now matched by web address.
- Source profiles first saw only website menus. Menus are now removed, and 37 pages built by scripts are opened in a real browser.
- DataCite took 18 seconds a search. Libraries are now asked side by side.
- Many Wikipedia titles were only forwarding pages. A second pass follows them.
- Archive.org text files are not always named after the book. The script now asks for the real name.
- `probe.py` crashed when it read `handbooks.csv` while another script was writing it. Run again, it worked. Do not run the two together.
- The plan's 5-hour limit stopped everything once. Finished steps are kept, so it continued where it was.
- The automatic search gave probes 23 and 28 the wrong books. Probes 46 and 47 repeat them with chosen books.
- **A dangerous error passed both Haiku checks.** Card 45 told readers to can green beans in boiling water. The quote held only the time, and Haiku added the method. The book meant a pressure canner. Fixed by hand, along with a misplaced altitude rule on card 24. The other boiling-water times on cards 24 and 45 were compared with their quotes. Next time: the quote must contain the method as well as the number, and every dangerous number should be checked against its page.
- Card 26 first said a larger model had reviewed it. That was false and was fixed.
- Some numbered steps are missing on the test cards (22, 24, 43 and others), because lines without a fact number are removed.

**Checks**
- 87 of 95 planted errors were caught, and 11 of 105 true facts were wrongly rejected.
- All programs compile. There are no automated tests, as the repo rules ask.

**Not done**
- No table of numbers was loaded without AI, and there was no separate picture test.
- 1,281 books and bulletins in `series.csv` were matched by title. Most have not been opened further.
- The two-column PDF fix in `web.py` has not been confirmed on a real two-column paper.
- No human expert has checked anything.


## 2026-12-25: 25 life cards (stopped: tokens used up, 2 of 25 cards written)

Approved plan: `master-plan.md`. About 5.2M new Haiku tokens were used.

**Decisions**
- The larger model chose 81 works by hand for 25 questions (`life_plans.py`), and the reader must now name the method behind every time or dose.
- `danger_check.py` replaces the old line check for probe cards. It shows the page around each quote. In a test it caught the planted green-bean mistake in 2 of 3 tries with the first version, so it is a help, not a guarantee.
- The spending cap was not raised again. Going past 5M is for Curtis to decide.

**Results**
- 1,456 checked facts for all 25 questions. Cards 50 and 58 written, checked and given safety notes.

**Bugs and problems met**
- **About 1.0M tokens were wasted, by my mistakes.** Drafts were kept only in the memory of two running programs. I paused those programs to rescue the drafts when tokens ran low, and the rescue crashed them. 16 drafts and their checks were lost. `probe_card.py` and `danger_check.py` now save every paid answer to `cache/`, so this cannot happen again.
- The estimate was also too low. Reading cost about 34,000 tokens per book, not 27,500, and the first danger check cost far more than the check it was added to. Even without the waste, 5M would not have finished all 25.
- Four works gave no facts: the ship's medicine book for 48, the midwives' book for 49, the cassava paper for 64, and WHO's emergency book for 70 (its 11 quotes did not match the text). So 48, 49, 64 and 70 are thinner than planned.
- Card 50 repeats old advice against tourniquets, and a lidocaine limit that is too high for many people. Both are faithful to their books, so no check could catch them. The safety notes correct them.

**Checks**
- All programs compile. The larger model read cards 50 and 58 for dangers, but did not compare every line with its source.

**Not done**
- 23 cards still to write from their saved facts: about 1.3M tokens. Card 49 has a saved draft.
- The danger check has not been run on the older cards.

## 2026-12-25: the other 23 life cards (complete)

Curtis approved up to 1.5M more Haiku tokens. About 1.47M were used. All 25 cards are written.

**Decisions**
- The most dangerous topics went first, and every draft was saved before its check.
- Checking cost two to three times as much as writing, about 45,000 tokens a card. So five cards (67, 69, 70, 71, 72) were checked line by line by the larger model instead of Haiku.
- Haiku's safety filter refused to check card 63, because of its mould poisons. The prompt was not reworded to get around that. The larger model checked the card itself.
- When a book's advice is unsafe today, the line is changed or removed on the card, not only contradicted in a note. These changes have no quote behind them. `audited-lines.csv` marks them "larger model check".
- User preference: spend in small batches, and ask before going past a budget.

**Unsafe advice that was faithful to its book, so no quote check could catch it**
- Aspirin for small children (53) and for people in shock (52), bands around a snake bite (56), a pencil between the teeth in a tetanus fit (56), making a poisoned person vomit with salt water (64), scrubbing and saving meat from rotten brine (62), oil in the eye after acid (69), and carbon tetrachloride on fires (71).
- **Lesson:** old books need a "is this still taught?" check by someone who knows, on top of the quote check.

**Bugs and problems met**
- The check once pasted its own label ("48 LINE:") into card 66. Fixed on the card and in `danger_check.py`.
- One fact about foam extinguishers (71) said the opposite of its page, and both early Haiku checks passed it. Fixed in the card and in the fact's limits.
- `safety_notes.py` still holds the notes, but the changed card lines live only in the cards. Writing a card again from its draft would bring the old lines back.

**Checks**
- Every fact number on the 25 cards has a quote in its card. All programs compile. No human expert has checked anything.

**Not done**
- The danger check has not been run on cards 01 to 47.

## 2026-12-25: world farming run and world map (complete)

Curtis approved 30M Haiku tokens and no Sonnet, then asked for the index to come first: regional colleges, grey papers and foreign languages, mapped in broad terms.

**Decisions**
- Used OpenAlex's own subjects, because it sorts works in every language the same way. No search had to be translated.
- Free counting first, paid reading second. Reading all 111,000 titles would have cost about 20M, so the best subjects came first.
- One web search per country in its local languages (133 searches). Weak places, such as China, were searched again with narrower questions.
- Crop facts that exist as public tables were joined by script, not written by AI.
- Assumption: farm topics need the strict check only where a mistake can kill.

**Result**
- `atlas/world/`: 36,412 useful titles in 40 languages, 26,684 colleges, 1,445 archives, 971 local sites, and a page per region.
- `atlas/crops/`: four public tables, plus crop titles by climate.
- Danger check on cards 01 to 47: 482 lines changed, mostly by putting back limits and conditions.

**Bugs and problems met**
- **Over budget by 0.9M tokens (3%).** Two readers with 20 helpers each were running when the budget ran out, and the margin was set for fewer. `ROOM_TO_FINISH` is now 1,000,000.
- The danger check removed the household bleach dose from card 08 because a condition was missing. It is back, with the condition, and so are lines on cards 14, 16, 17 and 44. The check is now told to add a missing condition, not remove the line. Other removed lines were read, and were right or not important to safety.
- 11 older cards crashed the check, because some of their pages were never saved. Those facts are now judged by quote only.
- Haiku lost count in two batches, so notes landed on the wrong works. Found by reading a sample. `world_slips.py` now looks for it.
- Batches of 180 titles made Haiku skip the middle. 120 works.
- Haiku's safety filter refused 19 batches of titles. They were left out, and no attempt was made to get around it.
- The first list of local sites read PDFs as gibberish and could not open addresses with Arabic or Chinese letters. Both fixed.
- OpenAlex asks scripts to use at most 10 subjects per question. We broke that for a minute, got refused, and now keep to it.
- Running many browsers and helpers at once filled the memory once. Nothing was lost.

**Not done**
- The 50 crop cards by climate, and the thin topics such as trades and organising people.
- About 31,000 collected titles were not read. None of the foreign works has been read in full.

## 2026-12-25: atlas report as a web page and PDF (complete)

Curtis asked for an HTML report with a matching PDF of about 10 pages: what was researched, how tokens were spent, what we learned, all 662 topics by category with links, and the world map by country and language. Published as a private artifact. No Haiku or Sonnet tokens were used.

**Decisions**
- One page makes both. `report/atlas/index.html` has print rules, and `make_pdf.js` prints it, so the two cannot disagree. The PDF has 9 pages.
- `build_data.py` reads the existing tables. Run it again after the atlas changes, then `node make_pdf.js`, then publish again.
- The data files are `.js`, not `.json`, so the page also opens from a folder without a web server.
- Nothing linked cards to topics, so the larger model matched the 72 cards to 189 topics by hand (`CARD_TOPICS` in `build_data.py`). A card may answer only part of a topic.
- Links point to the branch `claude/lucid-fermi-dcslf3`. After a merge, change `REPO` in `index.html` to `main`.

**Bugs and problems met**
- The longest bars were first cut to the same length, which made different numbers look equal. Fixed.
- We had said about 80,000 titles were judged. The exact number is 77,593. The other 2,280 in that count are the ones Haiku refused.

**Checks**
- Opened in a browser at three widths and in dark mode. Search, filters, map and language choices worked.
- Country counts match the region pages, and every linked card, page and branch file exists. Links to outside sources were not all tested again.

## 2026-12-25: crop cards, thin topics and more titles (complete)

- **Meter.** `pipeline/haiku.py` now reads the real weekly and 5-hour usage from every reply. It stops for good at 90% of the week and waits at 88% of the 5-hour limit.
- **Shelves (free).** `crop_shelves.py` tried 1,663 papers from the world map. 868 opened as readable text, enough for 59 shelves (one crop in one climate).
- **First try: 3 cards.** The facts held up, but trials take the basics for granted: no stake length for cassava, no sowing depth for wheat. So `crop_books.py` now gives each staple one or two growing manuals chosen by hand, and `crop_cards.py` keeps only the pages that name the crop.
- **Scan error.** The Peace Corps rice manual prints a root length as `4"`, almost certainly 1/4 inch with the fraction lost. The quote check cannot catch this, because the wrong number really is in the text. Corrected by hand in the two cards and their facts.
- **Wrong climates.** About 1 title in 70 from countries outside the tropics was filed under the tropics. `climate_fits` now leaves them out. The wheat card for the seasonal tropics rested on three Turkish trials and is made again.
- **Units.** Cards mixed decares, rai, dunums and acres, and one even told the reader not to convert. The script now adds a short list of the units used.
- **Mistake of mine.** When I redid the 3 trial cards I first forgot their saved drafts, which would have paired old text with new fact numbers. They were deleted before the run started.

**Results**
- 76 crop cards for 32 crops (`index/crop-cards.md`), 14 thin-topic cards (73 to 86), and all remaining titles judged: 43,389 kept, 11,454 of them directly usable.
- The danger check was run a second time. Six cards the larger model had read line by line were left out of it.
- 40.0M tokens in this round, 122.1M in all. The weekly meter went from 81% to 88%. That includes the supervisor. About 3 of the approved points were not used.
- Report, PDF (10 pages) and private page updated.

**Decisions**
- Sweet potato, yam, taro and rye had too few papers alone. A growing manual now counts towards a full shelf, so they got cards, some from only two to five trials.
- Safety notes come from the larger model's general knowledge and say so.
- The second danger check may no longer delete lines, only mend them.

**Bugs and problems met**
- The second check removed 35 lines from the older cards, among them boiling water and the antibiotic doses on card 48. 19 were put back by hand with the missing condition added. The other 16 were wrong, unsupported or not important to safety.
- A bean shelf had picked up mung beans and yardlong beans. Two cards were made again and two dropped.
- The rope card called the breaking load a safe load. Corrected.
- Haiku's safety filter refused 12 more batches of titles and a few groups of card lines on plant diseases. We did not work around it. Lines nobody could check were left off.

**Not done**
- No card yet for teff, quinoa, lentils or chickpeas, and few for tropical highlands.
- No farmer, nurse or engineer has read any card.
