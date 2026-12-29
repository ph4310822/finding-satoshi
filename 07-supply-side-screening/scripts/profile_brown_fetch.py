#!/usr/bin/env python3
"""Primary-source fetcher for Profile #05: Dr. Daniel R. L. Brown."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "daniel_brown")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_profile_brown.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("www.rfc-editor.org", 443)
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
            manifest.append({"file": f"profiles/daniel_brown/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"profiles/daniel_brown/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("rfc5480.txt", "https://www.rfc-editor.org/rfc/rfc5480.txt"),
        ("rfc5915.txt", "https://www.rfc-editor.org/rfc/rfc5915.txt"),
        ("sec2_v2.pdf", "https://www.secg.org/sec2-v2.pdf"),
        ("crossref_brown.json", "https://api.crossref.org/works?query.author=Daniel+R.+L.+Brown&rows=40"),
        ("wikidata_brown.json", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Daniel+R.+L.+Brown&language=en&format=json"),
        ("ietf_mailarchive_cfrg_brown.html", "https://mailarchive.ietf.org/arch/search/?q=author%3A%22Daniel+Brown%22+list%3Acfrg"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Profile Brown fetch complete.")

if __name__ == "__main__":
    main()
