# The 10M token pipeline

This folder turns survival questions into short answer cards, where every statement points to an exact quote in a real source.

## How a fact earns its place

1. A script downloads the real document.
2. Haiku picks out a claim and copies the exact quote behind it.
3. Plain code searches the document for that quote. Not found means thrown away.
4. A second Haiku judges whether the quote really supports the claim.
5. Haiku writes the card from the surviving facts, and code removes lines without a fact number.
6. A third Haiku compares every line with its quotes, and corrects or removes the bad ones.
7. A larger AI model reads the whole card. Its changes are in `review_notes.py`, and they go through steps 3 and 6 too.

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
| `catalog.py` | Grows the source list to 150. Written but never run | yes, about 1M |
| `citation_map.py` | Finds the works each subject leans on | no |
| `nz_trials.py` | Collects real New Zealand wheat harvests | yes |
| `nz_model_test.py` | Compares a crop model with those harvests | no |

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
- `haiku.py` stops new calls at 9.85M tokens. Raise `BUDGET` there to go on.
- The model test needs one extra package: `pip install "setuptools<70" wheel`, then `pip install --no-build-isolation pcse`.
- In a cloud session, the environment must allow the web addresses used in `harvesters/`, `find_pages.py` and `nz_trials.py`.
