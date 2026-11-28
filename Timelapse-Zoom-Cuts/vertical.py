# vertical.py — "turn the widescreen short cut into a 9:16 video for TikTok / YouTube Shorts"
#
# Why this file exists:
#   A phone screen is tall and narrow, but the recording is wide and full of Krita toolbars. This file
#   keeps only the canvas, places it on a background of the canvas's own colour (so there's empty space
#   above and below), and moves a tall "camera" window to follow where he is drawing.
#
# What it does, in two passes:
#   Pass 1 (small, fast copy of the video): for each frame it finds
#     - the canvas box (where the light-cyan canvas is on screen), and
#     - where new strokes appeared (pixels that got darker in the last 0.5 s).
#     A big change across most of the screen means he zoomed, panned or we hit a cut: that starts a new
#     "view". Each view gets ONE steady canvas box and ONE straight-line camera move (fitted to where the
#     strokes happened), so the camera holds still or glides in one direction, never back and forth.
#   Pass 2 (full size): builds each 1080x1920 frame. The window is as wide as the canvas box (at most
#     MAXW source pixels) and 9:16 tall. Anything in it that isn't canvas becomes background, including big
#     gray patches when the canvas is rotated.
#
# How it fits with the other files:
#   Input is short_cut.py's output (or any widescreen timelapse from this folder).
#
# Usage: python3 vertical.py short.mp4 short-vertical.mp4
import sys, subprocess, numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
W, H, S = 1920, 1080, 4            # analysis runs at 1/4 size (480x270)
w, h = W // S, H // S
WX0, WX1, WY0, WY1 = 40, 395, 48, 248   # the gray workspace area, in 1/4-size pixels (no toolbars/panels)
MAXW = 900                         # widest camera window in full-size pixels; bigger = less zoomed in


def frames(width, height, args=()):
    """Decode the video with ffmpeg and yield one frame at a time as a numpy array (height x width x RGB)."""
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", src, *args,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = width * height * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            return
        yield np.frombuffer(b, np.uint8).reshape(height, width, 3)


def is_paper(a):
    """True where a pixel is the light-cyan canvas colour."""
    return (a[..., 1] > 190) & (a[..., 2] > 190) & (a[..., 1] - a[..., 0] > 8)


# ---------- pass 1: canvas box, stroke position and view number for every frame ----------
boxes, acts, views = [], [], []
hist = []                          # recent grayscale frames, to see what changed in the last 0.5 s
view = 0
prev_box = None
canvas_prev = None
for f in frames(w, h, ["-vf", f"scale={w}:{h}"]):
    f = f.astype(int)
    canvas = is_paper(f)
    ws = canvas[WY0:WY1, WX0:WX1]
    cols = np.where(ws.mean(0) > 0.3)[0]     # columns / rows that are mostly canvas
    rows = np.where(ws.mean(1) > 0.3)[0]
    box = (WX0 + cols.min(), WY0 + rows.min(), WX0 + cols.max() + 1, WY0 + rows.max() + 1) if len(cols) and len(rows) else prev_box
    gray = f.mean(2)
    act = None
    if len(hist) >= 15:
        old = hist[-15]
        if (np.abs(gray - old) > 40)[WY0:WY1, WX0:WX1].mean() > 0.08:
            view += 1                # most of the screen changed: zoom, pan or a cut
            hist = []
        else:
            darker = (old - gray > 40) & canvas_prev   # new dark marks on the canvas = new strokes
            if darker.sum() > 8:
                ys, xs = np.nonzero(darker)
                act = (xs.mean(), ys.mean())
    if prev_box is not None and box is not None and max(abs(a - b) for a, b in zip(box, prev_box)) > 6:
        view += 1                    # the canvas jumped on screen: new view
        hist = []
    hist.append(gray)
    canvas_prev = canvas
    boxes.append(box); acts.append(act); views.append(view); prev_box = box
n = len(boxes)

# ---------- plan the camera: one steady box and one straight-line pan per view ----------
spans = []
i = 0
while i < n:
    j = i
    while j < n and views[j] == views[i]:
        j += 1
    spans.append((i, j)); i = j
plan = []                          # per frame: (window left, window top, window width, window height, canvas box)
for i, j in spans:
    x0, y0, x1, y1 = np.median(np.array([b for b in boxes[i:j] if b is not None]) * S, 0)
    bw, bh = x1 - x0, y1 - y0
    cw = min(bw, MAXW); ch = cw * 16 / 9
    t = np.array([k for k in range(i, j) if acts[k] is not None])
    if len(t) >= 10:
        ax = np.array([acts[k][0] * S for k in t])
        slope, icpt = np.polyfit(t, ax, 1)                # straight line through the stroke positions
        xs = slope * np.arange(i, j) + icpt
        if abs(xs[-1] - xs[0]) < 0.1 * cw:                 # hardly moves: just hold still
            xs[:] = ax.mean()
    else:
        xs = np.full(j - i, (x0 + x1) / 2)                 # no strokes seen: centre on the canvas
    ay = [acts[k][1] * S for k in t] if len(t) else [(y0 + y1) / 2]
    cy = (y0 + y1) / 2 if ch >= bh else float(np.mean(ay))
    for k, cx in zip(range(i, j), xs):
        cx = min(max(cx, x0 + cw / 2), x1 - cw / 2)        # keep the window over the canvas
        cyk = cy if ch >= bh else min(max(cy, y0 + ch / 2), y1 - ch / 2)
        plan.append((cx - cw / 2, cyk - ch / 2, cw, ch, (x0, y0, x1, y1)))

# ---------- pass 2: build every 1080x1920 frame at full size ----------
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
bg = None
for k, f in enumerate(frames(W, H)):
    wx, wy, cw, ch, (x0, y0, x1, y1) = plan[min(k, n - 1)]
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    # Background = this frame's canvas colour, eased over time so it never flickers.
    reg = f[y0:y1:4, x0:x1:4].reshape(-1, 3).astype(int)
    paper = reg[is_paper(reg)]
    if len(paper):
        col = np.median(paper, 0)
        bgf = col if bg is None else bgf * 0.9 + col * 0.1
        bg = bgf.astype(np.uint8)
    cwi, chi = int(round(cw)), int(round(ch))
    comp = np.empty((chi, cwi, 3), np.uint8); comp[:] = bg
    sx0, sy0 = int(round(wx)), int(round(wy))
    ix0, iy0, ix1, iy1 = max(sx0, x0), max(sy0, y0), min(sx0 + cwi, x1), min(sy0 + chi, y1)
    if ix1 > ix0 and iy1 > iy0:
        piece = f[iy0:iy1, ix0:ix1].copy()
        # Big gray patches (rotated-canvas corners) -> background. The "opening" step erases thin shapes
        # from this mask first, so gray sketch lines are never painted over.
        p = piece.astype(int)
        grayish = ((abs(p[..., 0] - p[..., 1]) < 10) & (abs(p[..., 1] - p[..., 2]) < 10)
                   & (p[..., 0] > 95) & (p[..., 0] < 160)).astype(np.uint8)
        if grayish.mean() > 0.01:
            grayish = cv2.morphologyEx(grayish, cv2.MORPH_OPEN, np.ones((31, 31), np.uint8))
            piece[grayish > 0] = bg
        comp[iy0 - sy0:iy1 - sy0, ix0 - sx0:ix1 - sx0] = piece
    enc.stdin.write(cv2.resize(comp, (1080, 1920), interpolation=cv2.INTER_AREA if cwi > 1080 else cv2.INTER_LANCZOS4).tobytes())
enc.stdin.close(); enc.wait()
print("frames", n, "views", len(spans))
