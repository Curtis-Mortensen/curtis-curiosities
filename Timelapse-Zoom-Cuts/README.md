# Timelapse Zoom Cuts

Turns an artist's screen recordings of drawing in Krita into a sped-up timelapse, with his quick
zoom-out (and zoom-in) checks cut out. At 15x speed those checks look like flickers; he doesn't draw
during them, so removing them makes the timelapse smooth without losing any of the drawing.

Built for the Folk Hero art (8 clips, 1 h 42 min of footage → 5 min 52 s at 15x), November 2026.

## How it works

The canvas is light cyan and the workspace around it is gray, so the share of the screen that's canvas
tells us how zoomed in he is. A sudden short drop = a zoom-out check → cut. Steady stretches = working
views → keep, including zoomed-in and panned views where he's actually drawing.

| File | What it does |
|---|---|
| `canvas_frac.py` | Measures canvas coverage (and whether the canvas touches a side edge) for every frame |
| `find_cuts.py` | Decides which views are zoom checks to cut, and which cuts are close calls worth a look |
| `make_final_ps1.py` | Writes the PowerShell render script for Windows (and a bash copy) |
| `flicker_scan.py` | Checks the finished timelapse for any flickers that slipped through |
| `review_sheet.py` | Makes one picture of the close calls and leftover flickers for a human to check |
| `run_all.py` | Runs everything above in order with one command |

## Running it

Needs Python 3 with numpy, plus ffmpeg and curl.

1. Share the Drive folder of clips as "Anyone with the link can view".
2. Write `clips.txt`, one line per clip in timelapse order: `N|drive_file_id|local filename`, e.g.
   `1|1AbC...xyz|folk-hero 1 from-scratch.mkv`. Use the filenames on your PC (they can differ from Drive's).
3. `python3 run_all.py clips.txt work`

You get, in `work/`: `timelapse-15x.mp4`, `make_final_timelapse.ps1` (re-render on Windows at any speed or fps),
`review.png` (close calls + leftover flickers), and `summary.txt`.

To re-render on Windows (ffmpeg via `winget install Gyan.FFmpeg`):

```
powershell -ExecutionPolicy Bypass -File .\make_final_timelapse.ps1 -Folder "C:\path\to\clips" -Speed 15 -Fps 30 -Output "timelapse.mp4"
```

## Tuning

The rules live at the top of `find_cuts.py`: zoom-outs held 6 s or more stay in (`MIN_KEEP`), views under 1 s
are cut (`SEG_MIN`), and "zoomed out" means coverage below 70% of the nearby working level (`RATIO`).
The colour thresholds in `canvas_frac.py` assume the light-cyan canvas; a different canvas colour or a
painted-over canvas would need new thresholds.
