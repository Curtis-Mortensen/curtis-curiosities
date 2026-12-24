# Why this file exists: it downloads things from the internet for the other scripts.
# No AI is involved, so downloads cost no tokens.
# A run makes hundreds of requests, and a few always fail. A failure is written to
# index/failed-downloads.csv and we move on, so one dead link cannot end the whole run.
import csv, json, os, subprocess, tempfile, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from paths import INDEX

def download(url):
    """Return the raw bytes at a web address, or None (and a log line) if it fails."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research index script)"})
    for attempt in range(2):
        try:
            return urllib.request.urlopen(request, timeout=45).read()
        except Exception as error:
            problem = str(error)
            time.sleep(2)
    with open(INDEX / "failed-downloads.csv", "a", newline="") as f:
        csv.writer(f).writerow([url, problem])
    return None

def link(base, **params):
    """Build a web address with search settings on the end."""
    return base + "?" + urllib.parse.urlencode(params)

def get_json(url):
    """Download and unpack a JSON reply. Some libraries answer "no results" with a blank or web page."""
    raw = (download(url) or b"").strip()
    return json.loads(raw) if raw[:1] in (b"{", b"[") else {}

def pdf_to_text(raw):
    """Turn PDF bytes into plain text. -layout keeps table columns lined up."""
    text = subprocess.run(["pdftotext", "-layout", "-", "-"], input=raw, capture_output=True).stdout.decode("utf8", "ignore")
    pages = text.count("\f")  # pdftotext ends every page with this mark
    return text if len(text.strip()) > 200 * pages else read_scan(raw)

def read_scan(raw):
    """Some old books are only photographs of pages. Tesseract, a free tool, reads the letters.

    It makes mistakes, mostly in numbers and tables, so the fact checker is told to be strict.
    """
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["pdftoppm", "-r", "170", "-gray", "-l", "200", "-", f"{folder}/page"], input=raw)
        with ThreadPoolExecutor(3) as pool:
            pages = pool.map(lambda page: subprocess.run(["tesseract", str(page), "-"], capture_output=True, text=True,
                             env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout, sorted(Path(folder).iterdir()))
            return "\f".join(pages)
