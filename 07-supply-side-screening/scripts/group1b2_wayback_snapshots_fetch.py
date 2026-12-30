#!/usr/bin/env python3
"""
Targeted Wayback Machine archival snapshot fetch for Group 1B & Group 2 candidates:
  - Moses Liskov (W&M 2009 homepage + raw .tex handouts)
  - Markus Stadler (ETH Zurich 1999 homepage)
  - Andrei Serjantov (Cambridge 2005 homepage)
  - Bennet Yee (bennetyee.org 2009-01-03 snapshot)
"""
import hashlib
import json
import os
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

BASE = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/group1b2_deep"
os.makedirs(BASE, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
}

TARGETS = [
    ("liskov_wb_20090623_home.html", "https://web.archive.org/web/20090623084358id_/http://www.cs.wm.edu:80/~mliskov/"),
    ("liskov_wb_20061112_ps1.tex", "https://web.archive.org/web/20061112163701id_/http://www.cs.wm.edu:80/~mliskov/6.875/handouts/ps1.tex"),
    ("liskov_wb_20061112_ps2.tex", "https://web.archive.org/web/20061112163635id_/http://www.cs.wm.edu:80/~mliskov/6.875/handouts/ps2.tex"),
    ("stadler_wb_19990224_home.html", "https://web.archive.org/web/19990224204600id_/http://www.inf.ethz.ch:80/personal/stadler/"),
    ("serjantov_wb_20050307_home.html", "https://web.archive.org/web/20050307232912id_/http://www.cl.cam.ac.uk:80/~aas23/"),
    ("yee_wb_20090103_home.html", "https://web.archive.org/web/20090103081322id_/http://www.bennetyee.org:80/"),
]

mpath = os.path.join(BASE, "provenance_manifest_group1b2_deep.json")
manifest = json.load(open(mpath)) if os.path.exists(mpath) else []

for fname, url in TARGETS:
    out_path = os.path.join(BASE, fname)
    entry = {"file": fname, "url": url, "fetched_utc": datetime.now(timezone.utc).isoformat()}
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
    except Exception as e:
        entry["status"] = getattr(e, "code", None)
        entry["error"] = str(e)
        print(f"[ERR] {fname}: {e}")
    manifest.append(entry)
    time.sleep(0.35)

with open(mpath, "w") as f:
    json.dump(manifest, f, indent=2)
print("Done Wayback snapshot fetch.")
