#!/usr/bin/env python3
"""Cycle 2d primary-source fetch: Download all 3 REAL Hewlett-Packard patents of Ellis Y. Chi
(US6256641B1, US6381617B1, US6389431B1) from Google Patents for exact inventor residence,
filing dates, priority chains, and technical content."""
import hashlib
import json
import ssl
import time
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle2d")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

URLS = {
    "patent_US6256641B1.html": "https://patents.google.com/patent/US6256641B1/en",
    "patent_US6381617B1.html": "https://patents.google.com/patent/US6381617B1/en",
    "patent_US6389431B1.html": "https://patents.google.com/patent/US6389431B1/en",
}

manifest = {}
for fn, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
            data = r.read()
            (OUT / fn).write_bytes(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest[fn] = {"url": u, "status": r.status, "bytes": len(data), "sha256": sha}
            print(f"[OK {r.status}] {fn}: {len(data):,} bytes ({sha[:12]})", flush=True)
    except Exception as e:
        manifest[fn] = {"url": u, "error": str(e)}
        print(f"[ERR] {fn}: {e}", flush=True)
    time.sleep(0.4)

(OUT / "provenance_manifest_cycle2d.json").write_text(json.dumps(manifest, indent=2))
