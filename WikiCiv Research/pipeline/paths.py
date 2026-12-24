# Why this file exists: one place that knows where our folders are, so no other file has to.
#   INDEX = finished results, saved to GitHub.
#   ATLAS = the map of where knowledge is, also saved to GitHub.
#   CACHE = downloaded pages and abstracts. Publishers may own these, so git ignores them.
import json
from pathlib import Path

HERE = Path(__file__).parent
INDEX = HERE.parent / "index"
ATLAS = HERE.parent / "atlas"
CACHE = HERE / "cache"
CACHE.mkdir(exist_ok=True)
QUESTIONS = json.loads((HERE / "questions.json").read_text())

def load(path):
    return json.loads(path.read_text())

def save(path, thing):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(thing, indent=1, ensure_ascii=False))
