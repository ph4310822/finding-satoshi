#!/usr/bin/env python3
"""Part 3 fetch: Tomas Sander tomassander.com bio/prose, Lambert 2008-11 USPTO PDFs, Gallant ePrint HTML & MUN bio."""
import hashlib
import os
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/top4_deep"
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}

TARGETS = [
    ("sander", "tomassander_home.html", "https://tomassander.com/"),
    ("sander", "tomassander_about.html", "https://tomassander.com/about/"),
    ("lambert", "US7372961.pdf", "https://patentimages.storage.googleapis.com/pdfs/US7372961.pdf"),
    ("lambert", "US7995752.pdf", "https://patentimages.storage.googleapis.com/pdfs/US7995752.pdf"),
    ("lambert", "US7877610.pdf", "https://patentimages.storage.googleapis.com/pdfs/US7877610.pdf"),
    ("gallant", "eprint_2010_370.html", "https://eprint.iacr.org/2010/370"),
    ("gallant", "eprint_2004_306.html", "https://eprint.iacr.org/2004/306"),
    ("lambert", "eprint_2019_887.html", "https://eprint.iacr.org/2019/887"),
    ("sander", "eprint_2016_1144.html", "https://eprint.iacr.org/2016/1144"),
]

for sub, fn, u in TARGETS:
    d = os.path.join(OUT, sub)
    os.makedirs(d, exist_ok=True)
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
            p = os.path.join(d, fn)
            open(p, "wb").write(data)
            print(f"[OK {r.status}] {sub}/{fn}: {len(data):,} bytes ({hashlib.sha256(data).hexdigest()[:12]})", flush=True)
    except Exception as e:
        print(f"[ERR] {sub}/{fn}: {e}", flush=True)
