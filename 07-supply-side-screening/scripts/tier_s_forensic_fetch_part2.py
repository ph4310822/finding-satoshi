#!/usr/bin/env python3
"""
Tier S Forensic Fetcher Part 2 (Targeted Primary Resumes, Programming Pages & Full 2008-2010 Commits)
"""

import hashlib
import json
import os
import socket
import ssl
import sys
import time
import urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_TS = os.path.join(BASE_DIR, "raw", "tier_s")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_tier_s.json")
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicForensicAudit/1.0"}
CTX = ssl.create_default_context()


def check_network():
    try:
        socket.getaddrinfo("api.github.com", 443)
        return True
    except OSError:
        return False


def fetch_and_save(fname, url, manifest, timeout=25, delay=0.3):
    out_path = os.path.join(RAW_TS, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status = resp.getcode()
            data = resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest.append({"file": f"tier_s/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": sha, "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
            return True
    except Exception as e:
        manifest.append({"file": f"tier_s/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)
        return False


def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)

    manifest = json.load(open(MANIFEST_PATH)) if os.path.exists(MANIFEST_PATH) else []

    targets = [
        ("michael_szydlo_resume2025b.pdf", "http://www.szydlo.com/Resume2025b.pdf"),
        ("jonathan_herzog_resume.html", "https://jonathanherzog.com/resume/"),
        ("jonathan_herzog_programming.html", "https://jonathanherzog.com/programming/"),
        ("jonathan_herzog_publications.html", "https://jonathanherzog.com/publications/"),
        ("jonathan_herzog_archives.html", "https://jonathanherzog.com/archives.html"),
        ("bennet_yee_ucsd.html", "https://www.bennetyee.org/ucsd-pages/index.html"),
        ("sean_rhea_gc_by_author_p1.json", "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits?author=sean.c.rhea@gmail.com&since=2008-01-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100&page=1"),
        ("sean_rhea_gc_by_author_p2.json", "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits?author=sean.c.rhea@gmail.com&since=2008-01-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100&page=2"),
        ("sean_rhea_gc_by_author_p3.json", "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits?author=sean.c.rhea@gmail.com&since=2008-01-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100&page=3"),
        ("sean_rhea_gc_2008_sample.json", "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits?since=2008-08-01T00:00:00Z&until=2009-03-31T23:59:59Z&per_page=100&page=1"),
    ]
    for fn, url in targets:
        fetch_and_save(fn, url, manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Tier S Part 2 fetch complete.")


if __name__ == "__main__":
    main()
