#!/usr/bin/env python3
"""
Deep OSINT & Forensic Fetch for Group 1B #1: Michael J. Wiener
Strictly public open-web sources only (RDAP, Wayback CDX, Blogger public feeds/pages,
IACR ePrint PDFs, OEIS wiki). Saves SHA-256 provenance manifest.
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
    "Accept": "*/*",
}

TARGETS = [
    # 1. Domain RDAP & Wayback CDX
    ("rdap_michaeljamesonmoney.json", "https://rdap.verisign.com/com/v1/domain/michaeljamesonmoney.com"),
    ("wb_cdx_michaeljamesonmoney.json", "https://web.archive.org/cdx/search/cdx?url=michaeljamesonmoney.com/*&output=json&fl=timestamp,original,statuscode,mimetype&collapse=timestamp:6&limit=200"),
    # 2. Blogger public feeds (posts & comments) + Bitcoin label + key 2008/2009 months
    ("blog_feed_bitcoin.json", "https://www.michaeljamesonmoney.com/feeds/posts/default/-/Bitcoin?alt=json&max-results=50"),
    ("blog_feed_bitcoin_lower.json", "https://www.michaeljamesonmoney.com/feeds/posts/default/-/bitcoin?alt=json&max-results=50"),
    ("blog_feed_2008.json", "https://www.michaeljamesonmoney.com/feeds/posts/default?alt=json&published-min=2008-01-01T00:00:00Z&published-max=2009-03-01T00:00:00Z&max-results=200"),
    ("blog_feed_2009_2011.json", "https://www.michaeljamesonmoney.com/feeds/posts/default?alt=json&published-min=2009-03-01T00:00:00Z&published-max=2011-06-01T00:00:00Z&max-results=500"),
    ("blog_comments_2008_2011.json", "https://www.michaeljamesonmoney.com/feeds/comments/default?alt=json&published-min=2008-01-01T00:00:00Z&published-max=2011-06-01T00:00:00Z&max-results=500"),
    ("blog_search_bitcoin.html", "https://www.michaeljamesonmoney.com/search?q=bitcoin"),
    ("blog_search_satoshi.html", "https://www.michaeljamesonmoney.com/search?q=satoshi"),
    ("blog_search_cryptography.html", "https://www.michaeljamesonmoney.com/search?q=cryptography"),
    # 3. IACR ePrint PDFs (solo & lead papers)
    ("eprint_2003_186.pdf", "https://eprint.iacr.org/2003/186.pdf"),
    ("eprint_2005_318.pdf", "https://eprint.iacr.org/2005/318.pdf"),
    ("eprint_2019_298.pdf", "https://eprint.iacr.org/2019/298.pdf"),
    # 4. OEIS & Queen's University public bio
    ("oeis_wiener.html", "https://oeis.org/wiki/User:Michael_J._Wiener"),
    ("queensu_wiener.html", "https://www.queensu.ca/mathstat/"),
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

with open(os.path.join(RAW_DIR, "provenance_manifest_wiener_deep.json"), "w") as f:
    json.dump(manifest, f, indent=2)
print("Done. Manifest saved.")
