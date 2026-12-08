# Timelapse Zoom Cuts — Dev Log

## 2026-11-28 — Add to repo as a one-command pipeline

What was built (Nov 24-25, in a Claude session):
- Detection based on canvas coverage: the light-cyan canvas vs the gray Krita workspace.
- First tested on clip 5 ("hand-size"), then run over all 8 Folk Hero clips with one Sonnet agent per clip
  checking cuts by eye and a supervisor reviewing their flags.

Bugs found by that review, each fixed in the detector rather than by hand-editing one clip:
1. **Drawing between quick checks was cut.** He often draws 2-5 s, checks, and returns to the same view.
   The old rule ("keep views of 6 s+") threw those short stretches away. Fixed by classifying each view.
2. **Zoomed-in drawing was cut.** He draws zoomed in for 5-10 s at a time. Fixed by only cutting views that
   are clearly *more zoomed out* than the working views around them (below 70%); working views of 1 s+ stay.
3. **Panned views looked like zoom-outs.** Panning to a canvas edge lowers coverage. Fixed by adding the
   `side` flag (canvas touches the workspace's side edge = zoomed in) to `canvas_frac.py`.
4. **Zoomed-out "final looks" at clip ends.** The first/last view of a clip used to always be kept, which
   flashed at the joins between clips. They now follow the same rule as everything else.
5. **Slow drift from new strokes split views.** Each view now follows a moving median of its last 0.5 s.

One manual fix in the delivered video: a 5-frame pan blip in clip 6 (~907-910 s), found by the final
flicker scan and removed by hand. `run_all.py` doesn't repeat that hand edit; its flicker scan flags it
on the review sheet instead.

Cost review: the first run used roughly 5.5M effective tokens in the main chat plus about 680K reported
by the agents (their full cost isn't on record). Most of it went into building the detector, and into
8 agents viewing about 160 contact sheets. A rerun with the old skill was estimated at ~3.5-4.5M.

Decisions for this version (Curtis, 2026-11-28):
- Replace the per-clip agents with `run_all.py`, since detection is automatic now (suggestion 1).
- Check the finished video with `flicker_scan.py`, and only look at close calls on one `review.png`
  (suggestion 2).
- No review agent. Curtis reviews `review.png` and the video himself (suggestion 3 declined).
- Run each job in a fresh chat (suggestion 4), and skip the Drive upload: the connector can't take a
  file this size (suggestion 5).
- Estimated cost per run: ~0.3M effective tokens.

Removed during the move: the "ffmpeg not found" and "missing clip" checks in the generated PowerShell
script, per the repo's no-defensive-code rule. ffmpeg itself reports both errors.

Tested: `run_all.py` on clips 3 and 5 (2 min). Its keep lists matched the delivered timelapse exactly,
it found 0 leftover flickers, and `review.png` showed the 3 close-call cuts (zoomed-out overviews held 4-6 s).
The PowerShell script has been rendered here only through its bash twin, not yet on Windows.

## 2026-11-28 — Short cut and vertical (TikTok/Shorts) scripts

Added `short_cut.py`, `edit_short.py`, `find_pauses.py` and `vertical.py`. These are the steps used to make the
Folk Hero short loop and its 9:16 version.

Decisions (Curtis):
- The short cut is picked by Curtis from the full 15x video, as keep-ranges. It loops: the finished drawing is
  held 2 s at the start and the end.
- Further trims are given in the short video's own timestamps, which `edit_short.py` translates back.
- Vertical keeps only the canvas, on a background of the canvas's own colour. The window is as wide as the canvas
  (at most 900 px), so the whole drawing fits at the start and end, and zoomed-in moments aren't blown up.
- The camera never wanders side to side. Each view gets one straight-line pan fitted to where the strokes
  happened, or holds still if they barely move.

Problems hit while making it:
- Cutting one video into eight pieces with `trim` in one ffmpeg run used too much memory and was killed.
  Switched to a single `select` filter.
- The first vertical version cropped inside the canvas, which was too zoomed in and cut off the finished
  drawing. It also followed the pen with a 1.5 s moving average, which drifted side to side.
  Replaced with padding plus straight-line pans.
- A background colour sampled once didn't match every view, which left a faint box. It's now measured per
  frame and eased.
- Rotated-canvas views showed gray corners. Big gray patches are now painted with the background.
  A morphological opening keeps sketch lines safe.
- Cut points from Curtis were often half a second off what he described. Checking 5 frames around each
  point (1 s apart), and a frame-by-frame canvas-coverage readout at joins, found the exact spots,
  including 5 zoomed-out frames left at one join.
- A join that lands on a few zoomed-out frames is the kind of thing `flicker_scan.py` catches, so run it
  (after `canvas_frac.py` at 30 fps) on every short cut too.

Tested: these scripts reproduce the delivered Folk Hero short and vertical cuts. The vertical frames matched exactly.

## 2026-12-03 — Clip order bug with OBS filenames (Mimic chest timelapse)

Bug: the joined timelapse came out in the wrong order. `make_final_ps1.py` sorted clips by the first number
in each clip's filename. OBS names like `2026-09-29 22-39-24.mp4` all start with the year, so every clip got
the same key and the order was whatever `glob` returned. The per-clip checks didn't catch it, because they only
look inside each clip, not at the order of the joined video.

Fix: sort by the `<N>` that `run_all.py` puts at the front of each cuts JSON name, which is the order in
clips.txt. Numbered names like `folk-hero 7 ...` already relied on clips.txt order matching their number, so
nothing changes for them.

Process note (saved in the skill): order is decided from each clip's first and last frame, even when Curtis
lists an order, and checked again on the joined video with a contact sheet.

Tested: regenerated the render script for the 4 Mimic chest clips; the `-i` order matched clips.txt and the
re-rendered video ran from blank sketch to finished drawing. Rendering clips one at a time and joining them
with the concat demuxer (`-c copy`) also worked.
