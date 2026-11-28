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
