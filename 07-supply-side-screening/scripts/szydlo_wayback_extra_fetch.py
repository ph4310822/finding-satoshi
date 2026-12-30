#!/usr/bin/env python3
"""Fetch key Wayback historical snapshots of szydlo.com (2002, 2004, Feb 2007, Dec 2010, 2013 old CV cvszydlo.pdf & cddhnote.pdf)."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "michael_szydlo_deep")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_szydlo_wayback.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicForensicAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("web.archive.org", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=45, delay=1.2):
    out_path = os.path.join(OUT_DIR, fname)
    ts = datetime.now(timezone.utc).isoformat()
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as resp:
            status, data = resp.getcode(), resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            manifest.append({
                "file": f"profiles/michael_szydlo_deep/{fname}",
                "url": url, "status": status, "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts,
            })
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"profiles/michael_szydlo_deep/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("wb_20020531_home.html", "https://web.archive.org/web/20020531022340id_/http://szydlo.com:80/"),
        ("wb_20040519_home.html", "https://web.archive.org/web/20040519182403id_/http://szydlo.com:80/"),
        ("wb_20070218_home.html", "https://web.archive.org/web/20070218162547id_/http://www.szydlo.com:80/index.html"),
        ("wb_20101219_home.html", "https://web.archive.org/web/20101219223502id_/http://szydlo.com:80/"),
        ("wb_20131209_cvszydlo.pdf", "https://web.archive.org/web/20131209093446id_/http://www.szydlo.com/cvszydlo.pdf"),
        ("wb_20131209_cddhnote.pdf", "https://web.archive.org/web/20131209100045id_/http://www.szydlo.com/cddhnote.pdf"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    json.dump(manifest, open(MANIFEST_PATH, "w"), indent=2)
    print(f"Wayback extra fetch complete ({len(manifest)} snapshots).")

if __name__ == "__main__":
    main()
