# The 5M token pipeline

This folder turns ten survival questions into short answer cards, where every statement points to an exact quote in a real source.

```
harvest.py  ->  screen.py  ->  find_pages.py  ->  fetch_text.py  ->  extract_facts.py  ->  write_cards.py
 (script)       (Haiku)        (Haiku)            (script)           (Haiku + script)      (Haiku + script)
```

| File | What it does | Uses tokens? |
|---|---|---|
| `run.py` | Start button for the six steps above | - |
| `questions.json` | The ten questions and their search words | - |
| `harvesters/` | One small file per library we search | no |
| `haiku.py` | The only door to the AI. Counts tokens and stops at the budget | - |
| `catalog.py` | Grows the source list to 150 | yes |
| `citation_map.py` | Finds the works each subject leans on | no |
| `nz_trials.py` | Collects real New Zealand wheat harvests | yes |
| `nz_model_test.py` | Compares a crop model with those harvests | no |

## Running it

```
cd "WikiCiv Research/pipeline"
python3 run.py          # all ten questions
python3 run.py 01 04    # just some of them
python3 catalog.py
python3 citation_map.py
python3 nz_trials.py
python3 nz_model_test.py
```

- Finished steps are skipped, so you can stop and start freely. To redo a question, delete its files in `cache/`, `../index/facts/` and `../index/cards/`.
- You need Claude Code signed in, and `pdftotext`. Helpers use your Claude plan.
- The model test needs one extra package: `pip install "setuptools<70" wheel`, then `pip install --no-build-isolation pcse`.
- In a cloud session, the environment must allow the web addresses used in `harvesters/`, `find_pages.py` and `nz_trials.py`.
