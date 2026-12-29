#!/usr/bin/env python3
"""Primary-source fetcher for Profile #07: Dr. Sean Christopher Rhea."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "sean_rhea")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_profile_rhea.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("www.srhea.net", 443)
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
            manifest.append({"file": f"profiles/sean_rhea/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"profiles/sean_rhea/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("srhea_home.html", "https://www.srhea.net/"),
        ("github_srhea_user.json", "https://api.github.com/users/srhea"),
        ("github_srhea_repos.json", "https://api.github.com/users/srhea/repos?per_page=50"),
        ("gc_2009_commit_diff.json", "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits/3ddb693713"),
        ("gc_2009_powerhist.cpp", "https://raw.githubusercontent.com/GoldenCheetah/GoldenCheetah/3ddb693713/src/PowerHist.cpp"),
        ("crossref_rhea.json", "https://api.crossref.org/works?query.author=Sean+Rhea&rows=40"),
        ("wikidata_rhea.json", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Sean+Rhea&language=en&format=json"),
        ("eprint_search_rhea.html", "https://eprint.iacr.org/search?q=Sean+Rhea"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Profile Rhea fetch complete.")

if __name__ == "__main__":
    main()
