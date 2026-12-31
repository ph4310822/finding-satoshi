#!/usr/bin/env python3
"""Verify primary post-MIT evidence for Joseph Figueroa, Shih-Yu Wang, Daniel Stine, Zheng Yang."""
import hashlib
import json
import os
import re
import time
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_4/primary_verify"
os.makedirs(OUT, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

TARGETS = [
    ("figueroa_veraxiom_home.html", "https://veraxiom.io/"),
    ("figueroa_veraxiom_about.html", "https://veraxiom.io/about"),
    ("figueroa_US8116971.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8116971.pdf"),
    ("figueroa_US8150741.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8150741.pdf"),
    ("figueroa_US8560839.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8560839.pdf"),
    ("figueroa_mit_6857_lec2.html", "https://courses.csail.mit.edu/6.857/1996/"),
    ("shih_yu_wang_bain.html", "https://www.bain.com/insights/restoring-a-founders-mentality-culture/"),
]

results = []
for fname, url in TARGETS:
    rec = {"file": fname, "url": url, "status": None, "bytes": 0}
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
            rec["status"] = resp.status
            rec["final_url"] = resp.geturl()
            rec["bytes"] = len(data)
            rec["sha256"] = hashlib.sha256(data).hexdigest()
            fpath = os.path.join(OUT, fname)
            with open(fpath, "wb") as f:
                f.write(data)
            rec["path"] = fpath
    except Exception as e:
        rec["error"] = str(e)
    results.append(rec)
    print(f"{fname}: status={rec['status']} bytes={rec['bytes']} err={rec.get('error')}")
    time.sleep(0.4)

with open(os.path.join(OUT, "verify_manifest.json"), "w") as f:
    json.dump(results, f, indent=2)
