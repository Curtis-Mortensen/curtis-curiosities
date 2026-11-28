# find_cuts.py — "which parts of this clip are zoom checks we should cut?"
#
# Why this file exists:
#   Sped up 15x, every quick zoom-out the artist does to check his work looks like a flicker.
#   He doesn't draw during those checks, so we can cut them out.
#
# What it does:
#   Reads the CSV from canvas_frac.py and splits the clip into "views": stretches where the canvas
#   coverage stays steady. Then it decides, view by view:
#     - Zoom-out check: coverage is clearly lower (below 70%) than the working views around it, and the
#       canvas doesn't touch a side edge. Cut it, unless he held it 6+ seconds (that's a real overview
#       the viewer can follow).
#     - Working view (normal, zoomed in, or panned): keep it if it lasts at least 1 second.
#     - Anything shorter than 1 second (flashes, transitions, quick zoom-in peeks): cut.
#   It also lists "review" spots: zoom-outs held 4-6 s that got cut. Those are the closest calls,
#   so a human glances at them on the review sheet.
#
# How it fits with the other files:
#   run_all.py calls this once per clip and saves the result as a JSON file. make_final_ps1.py turns
#   those JSON files into the render script.
#
# Usage: python3 find_cuts.py frac.csv [min_keep_sec=6] [tol=0.02] [pad=0.05]
# Prints JSON: {"duration", "min_keep", "keep": [[start, end], ...], "cuts": [[start, end, min_frac, max_frac], ...],
#               "review": [[start, end], ...]}
import sys, csv, json, statistics

raw = list(csv.reader(open(sys.argv[1])))[1:]
rows = [(float(x[0]), float(x[1])) for x in raw]        # (time, frac)
side = [int(x[2]) for x in raw]                         # 1 = canvas touches a side edge (zoomed in)
MIN_KEEP = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0   # hold a zoom-out this long and it stays in
TOL = float(sys.argv[3]) if len(sys.argv) > 3 else 0.02       # how much coverage can wobble within one view
PAD = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05       # trim this much extra around each cut

SEG_MIN = 1.0    # views shorter than this (seconds) are flashes or transitions
CTX = 20.0       # how far (seconds) to look before/after a view to find the working level around it
RATIO = 0.7      # coverage below 70% of that working level counts as "zoomed out"
REVIEW_MIN = 4.0 # zoom-outs held this long (but under MIN_KEEP) go on the review sheet

dt = rows[1][0] - rows[0][0]          # time between frames
dur = rows[-1][0] + dt                # clip length

# Step 1: split into views. Each view remembers the median of its last ~0.5 s, so the slow drift
# from new pen strokes covering the canvas doesn't break one view into many. Zooms jump much faster.
WIN = max(1, int(round(0.5 / dt)))
runs = []     # each: [start, end, level, recent values]
side_n = []   # each: [frames touching a side edge, total frames]
for k, (t, v) in enumerate(rows):
    if runs and abs(v - runs[-1][2]) <= TOL:
        r = runs[-1]
        r[1] = t + dt
        r[3].append(v)
        if len(r[3]) > WIN:
            r[3].pop(0)
        r[2] = statistics.median(r[3])
        side_n[-1][0] += side[k]
        side_n[-1][1] += 1
    else:
        runs.append([t, t + dt, v, [v]])
        side_n.append([side[k], 1])

# Step 2: classify each view that's at least SEG_MIN long. Shorter ones are never kept.
longs = [i for i, (s, e, _, _) in enumerate(runs) if e - s >= SEG_MIN]
keep_idx = set()
review = []
for i in longs:
    s, e, v, _ = runs[i]
    # The highest working level nearby on each side, then the lower of those two sides.
    before = [runs[j][2] for j in longs if j < i and runs[j][1] >= s - CTX]
    after = [runs[j][2] for j in longs if j > i and runs[j][0] <= e + CTX]
    sides = [max(x) for x in (before, after) if x]
    ref = min(sides) if sides else v
    zoomed_out = v < RATIO * ref and side_n[i][0] < 0.5 * side_n[i][1]
    if not zoomed_out or e - s >= MIN_KEEP:
        keep_idx.add(i)
    elif e - s >= REVIEW_MIN:
        review.append([round(s, 3), round(e, 3)])

keep = [[runs[i][0], runs[i][1]] for i in sorted(keep_idx)]
if not keep:
    keep = [[0, dur]]

# Step 3: join kept views that are only a frame or two apart (that gap is just noise).
merged = []
for s, e in keep:
    if merged and s - merged[-1][1] < 2 * dt + 1e-9:
        merged[-1][1] = e
    else:
        merged.append([s, e])

# Step 4: trim a hair off each kept view so the first frame of a zoom animation doesn't sneak in.
for k in merged:
    if k[0] > 0:
        k[0] += PAD
    if k[1] < dur - 1e-6:
        k[1] -= PAD

# The cut list (the gaps between kept views), with the coverage range inside each, for reports.
cuts = []
for a, b in zip(merged, merged[1:]):
    seg = [v for t, v in rows if a[1] <= t < b[0]]
    cuts.append([round(a[1], 3), round(b[0], 3), round(min(seg), 3) if seg else None, round(max(seg), 3) if seg else None])

print(json.dumps({"duration": round(dur, 3), "min_keep": MIN_KEEP,
                  "keep": [[round(s, 3), round(e, 3)] for s, e in merged],
                  "cuts": cuts, "review": review}, indent=1))
