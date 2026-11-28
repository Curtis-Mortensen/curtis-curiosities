# short_cut.py — "make the short, loopable version from a list of pieces to keep"
#
# Why this file exists:
#   For social media Curtis picks the best moments from the full 15x timelapse. He describes them as
#   timestamps in that video ("keep 0:00 to 0:09, then 0:29 to 0:32, ..."). This file stitches those
#   pieces together and adds a still of the finished drawing at the start and the end, so the video
#   loops: finished drawing -> blank canvas -> drawing -> finished drawing.
#
# What it does:
#   Reads segs.json, a list of [start, end] pairs in seconds of the FULL timelapse, and renders them in
#   order (one pass, using ffmpeg's select filter). The last frame of the full timelapse is held for
#   HOLD seconds before and after.
#
# How it fits with the other files:
#   Input is the timelapse-15x.mp4 from run_all.py. edit_short.py updates segs.json when Curtis asks
#   for more trims. vertical.py turns this file's output into the 9:16 version.
#
# Usage: python3 short_cut.py timelapse-15x.mp4 segs.json out.mp4 [hold_seconds=2]
import sys, json, subprocess, tempfile, os

src, segs_json, out = sys.argv[1], sys.argv[2], sys.argv[3]
HOLD = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
segs = json.load(open(segs_json))
tmp = tempfile.mkdtemp()

# The finished drawing: the very last frame of the full timelapse.
last = os.path.join(tmp, "last.png")
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", src, "-frames:v", "1", last])

# select keeps only frames inside the pieces; setpts renumbers them so there are no gaps;
# the still image goes first, and tpad repeats the final frame at the end.
sel = "+".join(f"between(t\\,{a:.3f}\\,{b:.3f})" for a, b in segs)
graph = (f"[1:v]scale=1920:1080,fps=30,format=yuv420p,setsar=1[h];"
         f"[0:v]select='{sel}',setpts=N/30/TB,format=yuv420p,setsar=1[m];"
         f"[h][m]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop_duration={HOLD}[out]")
gfile = os.path.join(tmp, "graph.txt")
open(gfile, "w").write(graph)
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", src, "-loop", "1", "-t", str(HOLD), "-framerate", "30",
                "-i", last, "-filter_complex_script", gfile, "-map", "[out]", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out])
print(f"wrote {out}: {sum(b - a for a, b in segs) + 2 * HOLD:.1f} s")
