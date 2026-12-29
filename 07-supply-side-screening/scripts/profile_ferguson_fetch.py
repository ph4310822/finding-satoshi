#!/usr/bin/env python3
"""Primary-source fetcher for Profile #08: Niels Ferguson."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "niels_ferguson")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_profile_ferguson.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("api.crossref.org", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=25, delay=0.35):
    out_path = os.path.join(OUT_DIR, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status, data = resp.getcode(), resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            manifest.append({"file": f"profiles/niels_ferguson/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"profiles/niels_ferguson/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("wikipedia_ferguson.json", "https://en.wikipedia.org/api/rest_v1/page/summary/Niels_Ferguson"),
        ("wikidata_ferguson.json", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Niels+Ferguson&language=en&format=json"),
        ("crossref_ferguson.json", "https://api.crossref.org/works?query.author=Niels+Ferguson&rows=40"),
        ("schneier_skein.html", "https://www.schneier.com/academic/skein/"),
        ("skein_paper_1_1.pdf", "https://www.schneier.com/wp-content/uploads/2016/02/skein1.1.pdf"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Profile Ferguson fetch complete.")

if __name__ == "__main__":
    main()
