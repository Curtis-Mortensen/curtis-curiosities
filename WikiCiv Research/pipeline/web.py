# Why this file exists: it downloads things from the internet for the other scripts.
# No AI is involved, so downloads cost no tokens.
# A run makes hundreds of requests, and a few always fail. A failure is written to
# index/failed-downloads.csv and we move on, so one dead link cannot end the whole run.
import csv, json, subprocess, time, urllib.parse, urllib.request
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
    return subprocess.run(["pdftotext", "-layout", "-", "-"], input=raw, capture_output=True).stdout.decode("utf8", "ignore")
