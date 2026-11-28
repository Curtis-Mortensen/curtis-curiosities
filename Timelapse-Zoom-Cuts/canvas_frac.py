# canvas_frac.py — "how zoomed in is the artist, frame by frame?"
#
# Why this file exists:
#   The artist draws in Krita on a light-cyan canvas surrounded by a gray workspace. When he zooms out
#   to check his work, the canvas shrinks on screen; when he zooms in, it grows. So measuring how much
#   of the screen is canvas tells us his zoom level without any video-editing software.
#
# What it does:
#   Reads a video with ffmpeg (shrunk to a tiny 192x108 picture so it's fast), and for every frame writes
#   one line to a CSV file:
#     t    = time in seconds
#     frac = share of the work area that is light-cyan canvas (0.0 to 1.0)
#     side = 1 if the canvas touches the left or right edge of the gray workspace, else 0.
#            Touching a side edge means he's zoomed in past "whole canvas" view, which a zoom-out
#            check never does. This stops panned working views from being mistaken for zoom-outs.
#
# How it fits with the other files:
#   run_all.py calls this once per clip. find_cuts.py reads the CSV it writes. flicker_scan.py also
#   uses it on the finished timelapse to look for leftover flickers.
#
# Usage: python3 canvas_frac.py input.mkv out.csv [fps]
import sys, subprocess, numpy as np

src, out = sys.argv[1], sys.argv[2]
fps = sys.argv[3] if len(sys.argv) > 3 else "60"

# Tiny frame size: plenty for measuring big shapes, and ~100x less data than full HD.
W, H = 192, 108

# Ask ffmpeg to decode the video and hand us raw pixels (3 bytes per pixel: red, green, blue).
# -nostdin stops ffmpeg from reading keyboard input, which matters when this runs inside a loop.
p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", src,
                      "-vf", f"fps={fps},scale={W}:{H}:flags=area",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

# The "work area" box (skips the toolbars and the docker panels on the right).
x0, x1, y0, y1 = int(W * 0.03), int(W * 0.85), int(H * 0.10), int(H * 0.95)
# Rows that hold the gray workspace (below the top toolbars, above the status bar).
R0, R1 = 19, 100

rows = []
i = 0
frame_size = W * H * 3
while True:
    b = p.stdout.read(frame_size)
    if len(b) < frame_size:      # the video has ended
        break
    full = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(int)

    # 1) frac: count light-cyan pixels inside the work area.
    f = full[y0:y1, x0:x1]
    r, g, bl = f[..., 0], f[..., 1], f[..., 2]
    canvas = (g > 190) & (bl > 190) & (g - r > 8)   # bright, and a bit more green/blue than red
    frac = canvas.mean()

    # 2) side: find where the gray workspace starts and ends, then check whether the canvas
    #    fills the leftmost or rightmost columns of it.
    band = full[R0:R1]
    rr, gg, bb = band[..., 0], band[..., 1], band[..., 2]
    cv = (gg > 190) & (bb > 190) & (gg - rr > 8)
    gray = (abs(rr - gg) < 10) & (abs(gg - bb) < 10) & (rr > 95) & (rr < 160)
    work_cols = np.where((cv | gray)[:, 14:].mean(0) > 0.5)[0] + 14   # columns that are workspace
    side = 0
    if len(work_cols) > 20:
        L, Rt = work_cols.min(), work_cols.max()
        if cv[:, L:L + 2].mean() > 0.6 or cv[:, Rt - 1:Rt + 1].mean() > 0.6:
            side = 1

    rows.append((i / float(fps), frac, side))
    i += 1

with open(out, "w") as fh:
    fh.write("t,frac,side\n")
    fh.writelines(f"{t:.4f},{v:.4f},{s}\n" for t, v, s in rows)
