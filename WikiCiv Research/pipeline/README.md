# The pipeline

This folder turns survival questions into short answer cards, where every statement points to an exact quote in a real source.

## How a fact earns its place

1. A script downloads the real document.
2. Haiku picks out a claim and copies the exact quote behind it.
3. Plain code searches the document for that quote. Not found means thrown away.
4. A second Haiku judges whether the quote really supports the claim.
5. Haiku writes the card from the surviving facts, and code removes lines without a fact number.
6. A third Haiku compares every line with its quotes, and corrects or removes the bad ones.
7. A larger AI model reads the card. For cards 01 to 21 its changes are in `review_notes.py`, and they go through steps 3 and 6 too. For the test cards (22 to 47) and the life cards (48 on) it only added safety notes, kept in `safety_notes.py`.

For the life cards, step 6 is stricter: `danger_check.py` shows the checker the page around each quote, not just the quote, so it can spot a made-up method. Six cards (63, 67, 69, 70, 71 and 72) were checked line by line by the larger AI model instead. Their books and questions are in `life_plans.py`. Run `probe.py`, then `probe_card.py`, then `safety_notes.py`, each with card numbers where it asks for them.

## Round 1: ten questions, found by searching

```
harvest.py  ->  screen.py  ->  find_pages.py  ->  fetch_text.py  ->  extract_facts.py  ->  write_cards.py
 (script)       (Haiku)        (Haiku)            (script)           (Haiku + script)      (Haiku + script)
```

## Round 2: deeper, from hand-picked handbooks

```
gather.py  ->  deepen.py  ->  write_cards.py  ->  fill_gaps.py  ->  finish_cards.py
(script, some   (Haiku +       (Haiku +            (Haiku +          (script + Haiku)
 Haiku search)   script)        script)             script)
```

| File | What it does | Uses tokens? |
|---|---|---|
| `run.py` | Start button for the six steps above | - |
| `questions.json` | The ten questions and their search words | - |
| `round2.py` | Start button for the first three steps of round 2 | - |
| `briefs.py` | The 17 round 2 questions, split into parts | - |
| `shelf.py` | Hand-picked handbooks | - |
| `gaps.py` | Answers a reviewer noticed were missing, and where to find them | - |
| `review_notes.py` | The reviewer's own facts and corrections | - |
| `harvesters/` | One small file per library we search | no |
| `haiku.py` | The only door to the AI. Counts tokens and stops at the budget | - |
| `citation_map.py` | Finds the works each subject leans on | no |
| `nz_trials.py` | Collects real New Zealand wheat harvests | yes |
| `nz_model_test.py` | Compares a crop model with those harvests | no |

## Round 3: the atlas

```
topics.py -> catalogs.py + map_topics.py -> handbooks.py -> thin_topics.py -> series.py -> bulletins.py -> atlas.py
(Haiku)      (script)      (Haiku)          (Haiku)         (Haiku)           (Haiku)      (Haiku)         (free)
```

| File | What it does | Uses tokens? |
|---|---|---|
| `subjects.py`, `topics.py` | Split eight branches into 682 topics | yes |
| `catalogs.py` | Asks twelve libraries what they have | no |
| `map_topics.py` | Judges top results and random dips for every topic | yes |
| `hunts.py`, `sources.py` | Finds and describes the libraries themselves | yes |
| `handbooks.py` | Maps books by their contents page | yes |
| `thin_topics.py` | Searches again for topics with few handbooks | yes |
| `series.py`, `bulletins.py` | Matches famous series and farm bulletins to topics by title | yes |
| `wikipedia.py`, `wikipedia_topics.py` | Reads Wikipedia from its free download and matches articles | a little |
| `probe_plans.py`, `probe.py`, `probe_card.py` | The tests: which sources answer a question best | yes |
| `planted_errors.py` | Hides errors in facts to see if the checker finds them | yes |
| `safety_notes.py` | Adds the larger model's warnings to the test cards | no |
| `pages.py` | Builds the extract pages with Sonnet | yes, its own budget |
| `atlas.py` | Adds everything up into the cost map and branch pages | no |

## Running it

```
cd "WikiCiv Research/pipeline"
python3 run.py          # all ten questions
python3 run.py 01 04    # just some of them
python3 round2.py       # round 2, or: python3 round2.py 01 17
python3 fill_gaps.py    # add "look" to see what it finds without spending tokens
python3 finish_cards.py
python3 citation_map.py
python3 nz_trials.py
python3 nz_model_test.py
```

- Finished steps are skipped, so you can stop and start freely. To redo a question, delete its files in `cache/`, `../index/facts/` and `../index/cards/`.
- You need Claude Code signed in, plus the free tools `pdftotext`, `pdftoppm` and `tesseract` (for scanned books). Helpers use your Claude plan.
- `haiku.py` reads your real plan usage from every reply. It stops at 90% of the week and waits at 88% of the 5-hour limit. It also stops at 137M Haiku tokens in all. Change `WEEK_STOP`, `FIVE_HOUR_PAUSE` or `BUDGET` there.
- The model test needs one extra package: `pip install "setuptools<70" wheel`, then `pip install --no-build-isolation pcse`.
- In a cloud session, the environment must allow the web addresses used in `harvesters/`, `find_pages.py` and `nz_trials.py`.

## Round 5: the world map

```
world_topics.py -> world_counts.py -> world_titles.py -> world_slips.py -> world_open.py -> world_map.py
(Haiku)            (script)           (script + Haiku)   (free check)      (script)         (free)
                                      world_hunts.py searches the local web on the side (Haiku)
```

| File | What it does | Uses tokens? |
|---|---|---|
| `world_topics.py` | Picks the practical subjects out of OpenAlex's 4,516 | yes |
| `world_counts.py` | Counts free works by language, country, college and archive | no |
| `world_titles.py` | Collects titles in 40 languages, and Haiku judges and translates them. Add `tables` to only rewrite the tables | yes |
| `world_slips.py` | Finds batches where Haiku lost count, so notes landed on the wrong work | no |
| `world_hunts.py` | One web search per country, in its own languages, for farm-advice sites and archives | yes |
| `world_open.py` | Tries 40 downloads per language | no |
| `world_map.py` | Writes the readable pages in `atlas/world/` | no |
| `crop_tables.py` | Joins free tables on harvests, plant limits and planting dates | no |

`danger_check.py` has now been run on all the older cards too.

It has been run a second time as well. A second look may mend lines but never delete them.

## Round 6: crop cards and thin topics

```
crop_shelves.py -> crop_cards.py -> danger_check.py -> crop_notes.py
(free)             (Haiku)          (Haiku)            (free)
```

| File | What it does | Uses tokens? |
|---|---|---|
| `crop_shelves.py` | Finds the foreign field trials that open, sorted by crop and climate | no |
| `crop_books.py` | The growing manuals, chosen by hand | no |
| `crop_cards.py` | Picks, reads, checks and writes. Give it card names such as `rice-dry` | yes |
| `crop_notes.py` | Adds safety notes and a list of units, and writes `index/crop-cards.md` | no |
| `thin_plans.py` | Questions and books for cards 73 to 86. Run them like the life cards | no |
