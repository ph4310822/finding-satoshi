#!/usr/bin/env python3
"""Fetch Todd C. Parnell 1999 MIT thesis (PDF + extracted text) and FC '99 HTML for stylometry & citation audit."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "todd_parnell")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_parnell_thesis.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("dspace.mit.edu", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=40, delay=0.35):
    out_path = os.path.join(OUT_DIR, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status, data = resp.getcode(), resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            manifest.append({
                "file": f"profiles/todd_parnell/{fname}",
                "url": url,
                "status": status,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "fetched_utc": ts,
            })
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({
            "file": f"profiles/todd_parnell/{fname}",
            "url": url,
            "status": f"ERROR: {e}",
            "bytes": 0,
            "sha256": None,
            "fetched_utc": ts,
        })
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("44021696-MIT.pdf.txt", "https://dspace.mit.edu/server/api/core/bitstreams/0d41e8d7-c9c9-4d0c-8bb6-d923cb479f6e/content"),
        ("44021696-MIT.pdf", "https://dspace.mit.edu/server/api/core/bitstreams/413612f0-943c-47ac-9204-0f8f8775038e/content"),
        ("parnell_fc99_duke_http.html", "http://www.cs.duke.edu/~amink/publications/fc99.html"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Parnell thesis fetch complete.")

if __name__ == "__main__":
    main()
