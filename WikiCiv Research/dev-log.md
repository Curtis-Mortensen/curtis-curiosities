# Dev log

## 2026-12-24: first upload

- Added the plan, the cost-benefit report, the index of indexes, research notes, data and scripts.
- Decision: paper abstracts downloaded for the screening test are not committed, because this repo is public and publishers may own them. Titles and labels are kept.
- Decision: `build.py` paths were made relative so it runs from this folder.
- Assumption: subagent research notes are kept as written.
- Known problems: several sites blocked automated checks and were left unchecked; many access and licence labels in the index need checking; the sample question is incomplete; `pools.py` and `geo.py` load `oa.py` in a roundabout way; the first run of `oa.py` also rewrites the screening batch files.
