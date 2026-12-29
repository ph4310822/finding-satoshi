#!/usr/bin/env python3
"""Supplemental primary fetch for Tier A: Burstein 1998 MicroMint MIT thesis PDF & Tim Deegan Xen commits."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "tier_a")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_tier_a_supp.json")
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
            manifest.append({"file": f"tier_a/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"tier_a/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("burstein_41436316_MIT.pdf", "https://dspace.mit.edu/server/api/core/bitstreams/7fc06352-bc81-4077-a3b6-66799a2a9d32/content"),
        ("deegan_xen_citrix_2009.json", "https://api.github.com/repos/xen-project/xen/commits?author=Tim.Deegan%40citrix.com&since=2008-10-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100"),
        ("deegan_xen_xensource_2008.json", "https://api.github.com/repos/xen-project/xen/commits?author=tim%40xen.org&since=2008-10-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100"),
        ("wiener_blog_2009_archive.html", "https://www.michaeljamesonmoney.com/2009/"),
        ("wiener_blog_2010_archive.html", "https://www.michaeljamesonmoney.com/2010/"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Tier A supplement fetch complete.")

if __name__ == "__main__":
    main()
