# edit_short.py — "remove more pieces, using times from the SHORT video"
#
# Why this file exists:
#   After watching the short cut, Curtis asks for trims using the short video's own timestamps
#   ("remove 1:26 to 1:34"). But segs.json is written in FULL-timelapse time. This file translates
#   short-video times back to full-timelapse times and cuts those ranges out of segs.json.
#
# What it does:
#   Reads segs.json and a list of ranges to remove, given as start-end in seconds of the short video
#   (which starts with HOLD seconds of still image). Writes the updated list back to segs.json and
#   prints which full-timelapse times were removed.
#
# How it fits with the other files:
#   Run this, then run short_cut.py again with the same segs.json.
#
# Usage: python3 edit_short.py segs.json 72.0-74.13 86-94 [--hold 2]
import sys, json

segs_json = sys.argv[1]
args = sys.argv[2:]
HOLD = 2.0
if "--hold" in args:
    HOLD = float(args[args.index("--hold") + 1])
    args = args[:args.index("--hold")]
segs = [tuple(s) for s in json.load(open(segs_json))]


def short_to_full(t):
    """Walk the pieces in order, counting how much short-video time each one takes up."""
    acc = HOLD
    for a, b in segs:
        if t <= acc + (b - a):
            return a + (t - acc)
        acc += b - a
    return segs[-1][1]


removes = [tuple(short_to_full(float(x)) for x in r.split("-")) for r in args]
for x, y in removes:
    new = []
    for a, b in segs:
        if y <= a or x >= b:          # this piece doesn't overlap the removed range
            new.append((a, b))
        else:                         # keep whatever is left on either side
            if x > a: new.append((a, x))
            if y < b: new.append((y, b))
    segs = [s for s in new if s[1] - s[0] > 0.05]
json.dump([[round(a, 3), round(b, 3)] for a, b in segs], open(segs_json, "w"))
print("removed (full-timelapse seconds):", [(round(x, 2), round(y, 2)) for x, y in removes])
print(f"short video is now {sum(b - a for a, b in segs) + 2 * HOLD:.1f} s")
