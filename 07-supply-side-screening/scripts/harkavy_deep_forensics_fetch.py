#!/usr/bin/env python3
"""
Deep OSINT & Forensic Fetch for Group 1B #2: Michael Harkavy
Strictly public open-web sources only (Wayback CDX for CMU/Berkeley homepages,
RDAP for harkavy domains, USENIX EC '95/'96 primary papers, DBLP/OpenAlex/Patents).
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
    # 1. Wayback CDX for CMU & UC Berkeley personal homepages (~bif, ~harkavy)
    ("wb_cdx_cmu_bif.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.cmu.edu/~bif*&output=json&fl=timestamp,original,statuscode,mimetype&limit=100"),
    ("wb_cdx_cmu_harkavy.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.cmu.edu/~harkavy*&output=json&fl=timestamp,original,statuscode,mimetype&limit=100"),
    ("wb_cdx_berkeley_bif.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.berkeley.edu/~bif*&output=json&fl=timestamp,original,statuscode,mimetype&limit=100"),
    ("wb_cdx_berkeley_harkavy.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.berkeley.edu/~harkavy*&output=json&fl=timestamp,original,statuscode,mimetype&limit=100"),
    ("wb_cdx_cs_berkeley_tygar.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.berkeley.edu/~tygar/*&output=json&fl=timestamp,original,statuscode,mimetype&limit=100"),
    # 2. Domain RDAP checks
    ("rdap_harkavy_com.json", "https://rdap.verisign.com/com/v1/domain/harkavy.com"),
    ("rdap_harkavy_net.json", "https://rdap.verisign.com/net/v1/domain/harkavy.net"),
    # 3. Primary USENIX EC '96 & EC '95 papers (Anonymous Atomic Transactions; Token & Notational Money)
    ("usenix_ec96_camp_harkavy.pdf", "https://www.usenix.org/legacy/publications/library/proceedings/ec96/full_papers/camp/camp.pdf"),
    ("usenix_ec96_camp_harkavy.html", "https://www.usenix.org/legacy/publications/library/proceedings/ec96/full_papers/camp/camp_html/index.html"),
    ("usenix_ec95_camp_token.pdf", "https://www.usenix.org/legacy/publications/library/proceedings/ec95/full_papers/camp/camp.pdf"),
    ("usenix_ec95_camp_token.html", "https://www.usenix.org/legacy/publications/library/proceedings/ec95/full_papers/camp/camp.html"),
    # 4. OpenAlex author search & works
    ("openalex_harkavy_authors.json", "https://api.openalex.org/authors?search=Michael+Harkavy&per-page=25"),
    ("openalex_harkavy_works.json", "https://api.openalex.org/works?search=Michael+Harkavy+auction+OR+NetBill+OR+atomic&per-page=25"),
]

manifest = []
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

with open(os.path.join(RAW_DIR, "provenance_manifest_harkavy_deep.json"), "w") as f:
    json.dump(manifest, f, indent=2)
print("Done. Manifest saved.")
