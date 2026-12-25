# Why this file exists: while reading a list of 120 titles, Haiku sometimes loses count. From then on
# every note lands on the wrong work: a study of sweet potatoes was labelled "soaking cocoa seeds".
# No AI is needed to notice this. If several notes in a row fit a work the same number of places
# further on, the list has slipped there. Notes and works are compared by the words they share, such as
# place names, Latin plant names and English summaries.
#   python3 world_slips.py          list the slipped batches
#   python3 world_slips.py redo     also delete them, so world_titles.py reads them again
import re, sys
from collections import Counter
from paths import CACHE, load

def words(text):
    return {w[:5] for w in re.findall(r"[a-z]{4,}", text.lower())}

def slip(batch):
    """The biggest number of notes that fit better at one same distance (1 to 15 places) than where they stand."""
    works = [words(w["title"] + " " + w["about"][:300]) for w in batch["works"]]
    common = Counter(w for some in works for w in some)
    moved = Counter()
    for number, place, title in re.findall(r"^#?(\d+)\s*\|[^|]*\|[^|]*\|[^|]*\|([^|\n]*)\|(.+)$", batch["answer"], re.M):
        here, note = int(number) - 1, words(title + " " + place)
        # Rare words count for more: many works in a batch say "yield", but few say "coconut".
        fit = lambda n: sum(1 / common[w] for w in note & works[n]) if 0 <= n < len(works) else 0
        for step in [*range(-15, 0), *range(1, 16)]:
            if fit(here + step) > 0.6 and fit(here + step) > 3 * fit(here):
                moved[step] += 1
    return moved.most_common(1)[0] if moved else (0, 0)

if __name__ == "__main__":
    for path in sorted((CACHE / "world" / "judged").glob("*.json")):
        step, notes = slip(load(path))
        # In 660 batches, chance alone gave up to 5. The two worst real slips gave 13 and 19.
        if notes >= 6:
            print(path.stem, "slipped by", step, "in", notes, "notes")
            if "redo" in sys.argv:
                path.unlink()
