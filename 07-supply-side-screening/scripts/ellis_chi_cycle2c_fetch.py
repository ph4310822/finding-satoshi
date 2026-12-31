#!/usr/bin/env python3
"""Cycle 2c primary-source fetch: Ellis Chi's 1997 MIT personal homepage (www.mit.edu/people/eyc/)
and full check of all eyc/* pages on Wayback."""
import hashlib
import json
import ssl
import time
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle2c")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

URLS = {
    "wb_eyc_index_1997.html": "https://web.archive.org/web/19970618104003id_/http://www.mit.edu:80/people/eyc/index.html",
    "wb_eyc_home_1997.html": "https://web.archive.org/web/19970606174524id_/http://www.mit.edu:80/people/eyc/home.html",
    "wb_eyc_intro_1997.html": "https://web.archive.org/web/19970618104010id_/http://www.mit.edu:80/people/eyc/intro.html",
    "wb_eyc_exact_cdx.json": "https://web.archive.org/cdx/search/cdx?url=www.mit.edu/people/eyc/*&output=json&limit=50",
    "wb_eyc_mit_edu_cdx.json": "https://web.archive.org/cdx/search/cdx?url=mit.edu/people/eyc/*&output=json&limit=50",
}

manifest = {}
for fn, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
            data = r.read()
            (OUT / fn).write_bytes(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest[fn] = {"url": u, "status": r.status, "bytes": len(data), "sha256": sha}
            print(f"[OK {r.status}] {fn}: {len(data):,} bytes ({sha[:12]})", flush=True)
    except Exception as e:
        manifest[fn] = {"url": u, "error": str(e)}
        print(f"[ERR] {fn}: {e}", flush=True)
    time.sleep(0.4)

(OUT / "provenance_manifest_cycle2c.json").write_text(json.dumps(manifest, indent=2))
