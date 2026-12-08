# flicker_scan.py — "did any zoom flickers survive into the finished timelapse?"
#
# Why this file exists:
#   Instead of looking at every cut by eye (slow and expensive), we check the finished video once.
#   A leftover zoom-out shows up as a few frames where the canvas suddenly gets much smaller than
#   the frames around it, then snaps back.
#
# What it does:
#   Reads a CSV made by canvas_frac.py on the finished timelapse (at 30 fps) and prints a JSON list of
#   suspicious spots: [output_time_seconds, number_of_frames]. A spot is a run of 6 frames or fewer
#   where coverage drops below 60% of the surrounding 1-second median, and the canvas isn't touching
#   a side edge (that would be a zoomed-in pan, which is fine).
#
# How it fits with the other files:
#   run_all.py renders the timelapse, runs canvas_frac.py on it, then runs this. The spots go on the
#   review sheet made by review_sheet.py.
#
# Usage: python3 flicker_scan.py timelapse.csv
import sys, csv, json, statistics

r = [(float(x[0]), float(x[1]), int(x[2])) for x in list(csv.reader(open(sys.argv[1])))[1:]]
v = [x[1] for x in r]
n = len(v)
spots = []
i = 0
while i < n:
    # The "normal" level here: median of about 1 s before and after, skipping the frames right next to i.
    lo, hi = max(0, i - 30), min(n, i + 36)
    ctx = statistics.median(v[lo:max(lo + 1, i - 3)] + v[min(n - 1, i + 6):hi])
    if v[i] < 0.6 * ctx and r[i][2] == 0:
        j = i
        while j < n and v[j] < 0.6 * ctx:   # how long does the dip last?
            j += 1
        if j - i <= 6:                       # short dip = flicker; long dip = a deliberate overview
            spots.append([round(r[i][0], 2), j - i])
        i = j
    else:
        i += 1
print(json.dumps(spots))
