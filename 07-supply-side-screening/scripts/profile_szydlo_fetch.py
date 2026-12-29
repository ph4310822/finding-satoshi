#!/usr/bin/env python3
"""
Primary-source fetcher for Dr. Michael Gregory Szydlo comprehensive profile:
  - Single-authored PDFs from szydlo.com for direct prose/stylometry/toolchain audit:
      logspacetime03.pdf, szydlo05risk.pdf, sha1fix.pdf, szydlo2partypass.pdf
  - Wayback Machine CDX history of szydlo.com/* (registration & evolution 1998-2026)
  - Wikidata entity search for Michael Gregory Szydlo
  - Crossref / OpenCitations author publication list for Michael Szydlo
Saves under 07-supply-side-screening/raw/profiles/michael_szydlo/ with SHA-256 manifest.
"""

import hashlib
import json
import os
import socket
import ssl
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "michael_szydlo")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_profile_szydlo.json")
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()


def check_network():
    try:
        socket.getaddrinfo("www.szydlo.com", 80)
        return True
    except OSError:
        return False


def fetch_and_save(fname, url, manifest, timeout=25, delay=0.4):
    out_path = os.path.join(OUT_DIR, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status = resp.getcode()
            data = resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest.append({"file": f"profiles/michael_szydlo/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": sha, "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
            return True
    except Exception as e:
        manifest.append({"file": f"profiles/michael_szydlo/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)
        return False


def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)

    manifest = []
    targets = [
        ("logspacetime03.pdf", "http://www.szydlo.com/logspacetime03.pdf"),
        ("szydlo05risk.pdf", "http://www.szydlo.com/szydlo05risk.pdf"),
        ("sha1fix.pdf", "http://www.szydlo.com/sha1fix.pdf"),
        ("szydlo2partypass.pdf", "http://www.szydlo.com/szydlo2partypass.pdf"),
        ("wayback_cdx_szydlo.json", "https://web.archive.org/cdx/search/cdx?url=szydlo.com/*&output=json&fl=timestamp,original,statuscode,mimetype&collapse=timestamp:6&limit=200"),
        ("wikidata_szydlo.json", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Michael+Gregory+Szydlo&language=en&format=json"),
        ("crossref_szydlo.json", "https://api.crossref.org/works?query.author=Michael+Szydlo&rows=40"),
    ]
    for fn, url in targets:
        fetch_and_save(fn, url, manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Profile Szydlo fetch complete.")


if __name__ == "__main__":
    main()
