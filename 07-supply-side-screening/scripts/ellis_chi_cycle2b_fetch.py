#!/usr/bin/env python3
"""Cycle 2b primary-source fetch:
- Wayback CDX for eyc@mit.edu / web.mit.edu/eyc/* / www.mit.edu/people/eyc/* / mit.edu/~eyc/*
- Wayback CDX for ellischicpa.com / ellischi.com
- Google Patents / PatentsView search for Kasi + Koistinen + Frolund + Chi
- CA DCA / CBA public search endpoint check
- Wayback MIT 6.033 Spring 1995 (eyc)
"""
import hashlib
import json
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle2b")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

manifest = {}

def fetch(fn, url, timeout=25, extra_headers=None):
    try:
        hdrs = dict(HEADERS)
        if extra_headers:
            hdrs.update(extra_headers)
        req = urllib.request.Request(url, headers=hdrs)
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            data = r.read()
            (OUT / fn).write_bytes(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest[fn] = {"url": url, "final_url": r.geturl(), "status": r.status, "bytes": len(data), "sha256": sha}
            print(f"[OK {r.status}] {fn}: {len(data):,} bytes ({sha[:12]})", flush=True)
            return data
    except Exception as e:
        manifest[fn] = {"url": url, "error": str(e)}
        print(f"[ERR] {fn}: {e}", flush=True)
        return None

# 1. Wayback CDX for eyc (REAL MIT handle!)
for tag, pattern in [
    ("wb_mit_eyc_web", "web.mit.edu/eyc/*"),
    ("wb_mit_eyc_tilde", "web.mit.edu/~eyc/*"),
    ("wb_mit_eyc_people", "www.mit.edu/people/eyc/*"),
    ("wb_mit_6033_95", "web.mit.edu/6.033/1995/*"),
    ("wb_ellischicpa", "ellischicpa.com/*"),
    ("wb_ellischi", "ellischi.com/*"),
]:
    fetch(f"{tag}_cdx.json", f"https://web.archive.org/cdx/search/cdx?url={pattern}&output=json&limit=30")
    time.sleep(0.5)

# 2. Google Patents XHR search for Ellis Y. Chi & Frolund/Koistinen/Kasi
for tag, q in [
    ("gp_search_ellis_chi", 'inventor:"Ellis Y. Chi"'),
    ("gp_search_ellis_chi2", 'inventor:"Ellis Chi"'),
    ("gp_search_frolund_kasi", 'inventor:"Svend Frolund" inventor:"Jari Koistinen"'),
    ("gp_search_kasi_hp", 'inventor:"Jayaram" inventor:"Koistinen" assignee:"Hewlett-Packard"'),
]:
    url = "https://patents.google.com/xhr/query?url=" + urllib.parse.quote(f"q={q}&num=20")
    fetch(f"{tag}.json", url)
    time.sleep(0.4)

# 3. Check if web.mit.edu/eyc or MIT 6.033 archive is live
fetch("mit_eyc_live.html", "https://web.mit.edu/eyc/")
fetch("mit_6033_sp95_home.html", "https://web.mit.edu/6.033/1995/")

(OUT / "provenance_manifest_cycle2b.json").write_text(json.dumps(manifest, indent=2))
print("Done Cycle 2b fetch.")
