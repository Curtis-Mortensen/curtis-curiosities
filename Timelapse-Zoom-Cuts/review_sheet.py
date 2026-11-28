# review_sheet.py — "make one picture of the few spots a human should glance at"
#
# Why this file exists:
#   Checking the timelapse is cheapest as a single image: a grid of labelled frames from just the
#   close calls, instead of watching six minutes of video or looking at every cut.
#
# What it does:
#   Reads a JSON list of spots, each {"video": path, "t": seconds, "step": seconds, "label": text},
#   grabs 3 frames per spot (t - step, t, t + step), labels each, and tiles them into one PNG with
#   3 frames per row (one spot per row). If there are no spots, it writes nothing.
#
# How it fits with the other files:
#   run_all.py builds the spot list (leftover flickers from flicker_scan.py, plus close-call cuts from
#   find_cuts.py) and calls this at the end.
#
# Usage: python3 review_sheet.py spots.json out.png
import sys, json, os, subprocess, tempfile

spots = json.load(open(sys.argv[1]))
out = sys.argv[2]
tmp = tempfile.mkdtemp()
k = 0
for sp in spots:
    for dt in (-sp["step"], 0, sp["step"]):
        t = max(0, sp["t"] + dt)
        text = f"{sp['label']} {t:.2f}s".replace(":", " ")   # ':' has a special meaning in ffmpeg filters
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", sp["video"],
                        "-frames:v", "1", "-vf", f"scale=480:-1,drawtext=text='{text}':x=6:y=6:fontsize=20:fontcolor=red:box=1",
                        os.path.join(tmp, f"k{k:03d}.png")])
        k += 1
if k:
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", os.path.join(tmp, "k%03d.png"),
                    "-vf", f"tile=3x{len(spots)}", "-frames:v", "1", out])
    print("wrote", out, "with", len(spots), "spots")
