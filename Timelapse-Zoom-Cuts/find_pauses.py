# find_pauses.py — "where does the screen sit completely still?"
#
# Why this file exists:
#   Sometimes the artist steps away for a moment, and the timelapse freezes. Those pauses feel like
#   mistakes in a short video, so we list them for Curtis to keep or cut.
#
# What it does:
#   Runs ffmpeg's freezedetect filter (very strict: almost no pixel may change) and prints each still
#   stretch at least MIN seconds long, as start-end in seconds of the video you give it.
#   Slow pen strokes don't count as still at this strictness. The 2 s holds at the start/end of a
#   short cut will show up too; ignore those.
#
# How it fits with the other files:
#   Run it on short_cut.py's output; the ranges it prints can go straight into edit_short.py.
#
# Usage: python3 find_pauses.py video.mp4 [min_seconds=1]
import sys, subprocess, re

video = sys.argv[1]
MIN = sys.argv[2] if len(sys.argv) > 2 else "1"
log = subprocess.run(["ffmpeg", "-nostdin", "-i", video, "-vf", f"freezedetect=n=0.0001:d={MIN}", "-map", "0:v",
                      "-f", "null", "-"], capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"freeze_start: ([0-9.]+)", log)]
ends = [float(x) for x in re.findall(r"freeze_end: ([0-9.]+)", log)]
for s, e in zip(starts, ends):
    print(f"{s:.2f}-{e:.2f}  ({e - s:.1f} s)")
