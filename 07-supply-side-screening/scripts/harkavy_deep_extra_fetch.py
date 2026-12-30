#!/usr/bin/env python3
"""
Second-pass targeted fetch for Group 1B #2: Michael Harkavy
  - Exact Wayback snapshot of http://www.cs.berkeley.edu:80/~harkavy/ (2000-08-15)
  - Wayback CDX of cs.cmu.edu/~bif (exact match) and harkavy.com
  - USENIX EC '96 index page to locate Anonymous Atomic Transactions full text
  - MIT/Berkeley/CMU Wayback check for Group 1B #3 Jeffrey Burstein (jburst) too!
"""
import hashlib
import json
import os
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

RAW_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_harkavy_deep"
os.makedirs(RAW_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "*/*",
}

TARGETS = [
    ("wb_20000815_berkeley_harkavy.html", "https://web.archive.org/web/20000815100221id_/http://www.cs.berkeley.edu:80/~harkavy/"),
    ("wb_20010405_berkeley_harkavy_redir.html", "https://web.archive.org/web/20010405083517id_/http://www.cs.berkeley.edu:80/~harkavy"),
    ("wb_cdx_harkavy_com.json", "https://web.archive.org/cdx/search/cdx?url=harkavy.com&output=json&fl=timestamp,original,statuscode&collapse=timestamp:4&limit=30"),
    ("usenix_ec96_index.html", "https://www.usenix.org/legacy/publications/library/proceedings/ec96/"),
    ("usenix_ec96_camp_index.html", "https://www.usenix.org/legacy/publications/library/proceedings/ec96/camp.html"),
    ("usenix_ec96_camp_full.html", "https://www.usenix.org/legacy/publications/library/proceedings/ec96/full_papers/camp/camp.html"),
    ("usenix_ec95_index.html", "https://www.usenix.org/legacy/publications/library/proceedings/ec95/"),
    ("cmu_netbill_wb_cdx.json", "https://web.archive.org/cdx/search/cdx?url=www.ini.cmu.edu/netbill/*&output=json&fl=timestamp,original,statuscode&limit=40"),
]

manifest_path = os.path.join(RAW_DIR, "provenance_manifest_harkavy_deep.json")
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
print("Done Harkavy extra fetch.")
