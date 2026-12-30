#!/usr/bin/env python3
"""
Second-pass targeted fetch for Michael J. Wiener:
  1. Full HTML of his 3 key Bitcoin/Cryptography posts on michaeljamesonmoney.com
  2. About page & early 2007/2008 Blogger feed (before 2008-07) + 2009-03..2010-09 posts (paginated)
  3. Open-access crypto paper mirrors (Carleton / cr.yp.to / Queen's)
  4. Wayback CDX of michaeljamesonmoney.blogspot.com (original pre-2012 Blogspot URL!)
"""
import hashlib
import json
import os
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

RAW_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_wiener_deep"
os.makedirs(RAW_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

TARGETS = [
    ("post_2018_04_bitcoin.html", "https://www.michaeljamesonmoney.com/2018/04/bitcoin.html"),
    ("post_2021_05_what_might_have_been.html", "https://www.michaeljamesonmoney.com/2021/05/what-might-have-been.html"),
    ("post_2026_11_quantum_bitcoin.html", "https://www.michaeljamesonmoney.com/2026/11/will-quantum-computers-crack-bitcoin.html"),
    ("blog_about.html", "https://www.michaeljamesonmoney.com/p/about-me.html"),
    ("blog_feed_2007_2008h1.json", "https://www.michaeljamesonmoney.com/feeds/posts/default?alt=json&published-min=2007-01-01T00:00:00Z&published-max=2008-08-01T00:00:00Z&max-results=150"),
    ("blog_feed_2009_mid.json", "https://www.michaeljamesonmoney.com/feeds/posts/default?alt=json&published-min=2009-03-01T00:00:00Z&published-max=2009-10-01T00:00:00Z&max-results=150"),
    ("blog_feed_2009_2010.json", "https://www.michaeljamesonmoney.com/feeds/posts/default?alt=json&published-min=2009-10-01T00:00:00Z&published-max=2010-10-15T00:00:00Z&max-results=150"),
    ("paper_van_oorschot_wiener_pcs.pdf", "https://people.scs.carleton.ca/~paulv/papers/JoC97.pdf"),
    ("paper_wiener_full_cost_2004.pdf", "https://cr.yp.to/bib/2004/wiener.pdf"),
    ("paper_wiener_des93.pdf", "https://people.scs.carleton.ca/~paulv/papers/TR244.pdf"),
    ("paper_wiener_rsa90_mirror.pdf", "https://www.cs.sjsu.edu/faculty/stamp/papers/wiener.pdf"),
    ("wb_cdx_blogspot.json", "https://web.archive.org/cdx/search/cdx?url=michaeljamesonmoney.blogspot.com/&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=50"),
]

manifest_path = os.path.join(RAW_DIR, "provenance_manifest_wiener_deep.json")
manifest = json.load(open(manifest_path)) if os.path.exists(manifest_path) else []

for fname, url in TARGETS:
    out_path = os.path.join(RAW_DIR, fname)
    entry = {
        "file": fname,
        "url": url,
        "fetched_utc": datetime.now(timezone.utc).isoformat(),
    }
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
            status = getattr(resp, "status", 200)
            with open(out_path, "wb") as f:
                f.write(data)
            entry["status"] = status
            entry["bytes"] = len(data)
            entry["sha256"] = hashlib.sha256(data).hexdigest()
            print(f"[OK {status}] {fname}: {len(data):,} bytes")
    except urllib.error.HTTPError as e:
        entry["status"] = e.code
        entry["error"] = str(e)
        print(f"[HTTP {e.code}] {fname}: {e}")
    except Exception as e:
        entry["status"] = None
        entry["error"] = str(e)
        print(f"[ERR] {fname}: {e}")
    manifest.append(entry)
    time.sleep(0.4)

with open(manifest_path, "w") as f:
    json.dump(manifest, f, indent=2)
print("Done extra fetch.")
