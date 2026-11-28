# run_all.py — "do the whole timelapse job with one command"
#
# Why this file exists:
#   Detection is fully automatic, so there's no need for an AI agent per clip. One script downloads
#   every clip, finds the cuts, renders the timelapse, checks it for flickers, and makes a single
#   review picture. This keeps the AI's token cost tiny: it only starts this script and reads the summary.
#
# What it does, in order:
#   1. Reads clips.txt: one line per clip, "N|drive_file_id|local filename" (N = order in the timelapse).
#   2. Downloads each clip from Google Drive (the folder must be shared "Anyone with the link").
#   3. Measures zoom (canvas_frac.py) and finds cuts (find_cuts.py); saves cuts/<N> <name>.json.
#   4. Writes the PowerShell render script for Curtis's PC (make_final_ps1.py) plus a bash copy.
#   5. Renders the 15x / 30 fps timelapse here with the bash copy.
#   6. Scans the finished video for leftover flickers (canvas_frac.py + flicker_scan.py).
#   7. Makes review.png (review_sheet.py) showing leftover flickers and the close-call cuts.
#   8. Writes summary.txt (a short per-clip table) and deletes the downloaded clips.
#
# How it fits with the other files: it calls all the other scripts in this folder.
#
# Usage: python3 run_all.py clips.txt work_dir
import sys, os, json, subprocess

here = os.path.dirname(os.path.abspath(__file__))
clips_txt, work = sys.argv[1], sys.argv[2]
cuts_dir = os.path.join(work, "cuts")
links = os.path.join(work, "clips")            # the clips again, under Curtis's local filenames
os.makedirs(cuts_dir, exist_ok=True)
os.makedirs(links, exist_ok=True)


def py(script, *args):
    """Run one of the scripts in this folder and return what it printed."""
    return subprocess.run(["python3", "-I", os.path.join(here, script), *args], capture_output=True, text=True).stdout


clips = [line.strip().split("|") for line in open(clips_txt) if line.strip()]
review = []      # close-call spots for the review sheet
table = []       # rows for summary.txt
for n, file_id, name in clips:
    mkv = os.path.join(work, f"clip{n}.mkv")
    csv_path = os.path.join(work, f"clip{n}.csv")
    # Step 2: download. "confirm=t" skips Google's "too big to virus-scan" page for large files.
    if not os.path.exists(mkv):
        subprocess.run(["curl", "-sSL", "-o", mkv,
                        f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t"])
    # Give the clip its local filename (via a shortcut, not a copy) so the render matches Curtis's PC.
    if not os.path.lexists(os.path.join(links, name)):
        os.symlink(os.path.abspath(mkv), os.path.join(links, name))
    # Step 3: measure and detect.
    py("canvas_frac.py", mkv, csv_path, "60")
    d = json.loads(py("find_cuts.py", csv_path, "6"))
    kept = sum(e - s for s, e in d["keep"])
    json.dump({"file": name, "src_fps": 60, "keep": d["keep"], "cut_seconds": round(d["duration"] - kept, 1)},
              open(os.path.join(cuts_dir, f"{n} {name}.json"), "w"))
    table.append(f"{n}  {name}: {len(d['cuts'])} cuts, {d['duration'] - kept:.0f}s removed of {d['duration'] / 60:.1f} min")
    review += [{"video": mkv, "t": round((s + e) / 2, 2), "step": round((e - s) / 3, 2), "label": f"clip{n} cut"}
               for s, e in d["review"]]
    print(table[-1], flush=True)

# Steps 4-5: render script for Curtis, then render here.
ps1 = os.path.join(work, "make_final_timelapse.ps1")
sh = os.path.join(work, "render.sh")
py("make_final_ps1.py", cuts_dir, ps1, "--bash", sh)
video = os.path.join(work, "timelapse-15x.mp4")
subprocess.run(["bash", sh, links, video])

# Step 6: flicker scan on the finished video.
final_csv = os.path.join(work, "timelapse.csv")
py("canvas_frac.py", video, final_csv, "30")
flickers = json.loads(py("flicker_scan.py", final_csv))
review += [{"video": video, "t": t, "step": 0.07, "label": "flicker"} for t, frames in flickers]

# Step 7: one review picture (source-clip frames for close calls, output frames for flickers).
spots_json = os.path.join(work, "spots.json")
json.dump(review, open(spots_json, "w"))
py("review_sheet.py", spots_json, os.path.join(work, "review.png"))

# Step 8: summary, then free the disk space.
length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                              capture_output=True, text=True).stdout)
table += [f"timelapse: {length / 60:.2f} min, {os.path.getsize(video) / 1e6:.0f} MB",
          f"leftover flickers: {len(flickers)} {flickers}",
          f"close-call cuts on review sheet: {len(review) - len(flickers)}"]
open(os.path.join(work, "summary.txt"), "w").write("\n".join(table) + "\n")
print("\n".join(table[-3:]))
for n, _, _ in clips:
    os.remove(os.path.join(work, f"clip{n}.mkv"))
