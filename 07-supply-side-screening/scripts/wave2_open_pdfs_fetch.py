#!/usr/bin/env python3
"""Download open non-DSpace primary papers (MIT CSAIL & USENIX) for Wave 2 zero-deduction candidates."""
import hashlib
import json
import os
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_wave2/open_papers"
os.makedirs(OUT, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

URLS = [
    ("david_chau_ACHR06.pdf", "https://people.csail.mit.edu/rivest/pubs/ACHR06.pdf"),
    ("jeffrey_cohen_nsdi07_katti.pdf", "https://www.usenix.org/event/nsdi07/tech/full_papers/katti/katti.pdf"),
    ("james_robertson_nsdi04_chord.pdf", "https://www.usenix.org/legacy/events/nsdi04/tech/full_papers/dabek/dabek.pdf"),
    ("james_robertson_pdos_nsdi04.pdf", "https://pdos.csail.mit.edu/papers/chord:nsdi04/chord:nsdi04.pdf"),
]

res = []
for fn, u in URLS:
    rec = {"file": fn, "url": u, "status": None, "bytes": 0}
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
            rec["status"] = r.status
            rec["bytes"] = len(data)
            rec["sha256"] = hashlib.sha256(data).hexdigest()
            p = os.path.join(OUT, fn)
            with open(p, "wb") as f:
                f.write(data)
            rec["path"] = p
    except Exception as e:
        rec["error"] = str(e)
    res.append(rec)
    print(f"{fn}: status={rec['status']} bytes={rec['bytes']} err={rec.get('error')}")

with open(os.path.join(OUT, "open_papers_manifest.json"), "w") as f:
    json.dump(res, f, indent=2)
