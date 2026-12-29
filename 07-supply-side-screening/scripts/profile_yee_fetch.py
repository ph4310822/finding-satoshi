#!/usr/bin/env python3
"""Primary-source fetcher for Profile #02: Dr. Bennet S. Yee."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "bennet_yee")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_profile_yee.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("www.bennetyee.org", 443)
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
            manifest.append({"file": f"profiles/bennet_yee/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"profiles/bennet_yee/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("bennet_yee_cv.pdf", "https://www.bennetyee.org/ucsd-pages/cv.pdf"),
        ("bennet_yee_bio.html", "https://www.bennetyee.org/ucsd-pages/bio.html"),
        ("bennet_yee_papers.html", "https://www.bennetyee.org/ucsd-pages/papers.html"),
        ("bennet_yee_sanctuary.pdf", "https://www.bennetyee.org/ucsd-pages/pub/sanctuary.pdf"),
        ("bennet_yee_blog.html", "http://tamecard.blogspot.com/"),
        ("wikidata_yee.json", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Bennet+Yee&language=en&format=json"),
        ("crossref_yee.json", "https://api.crossref.org/works?query.author=Bennet+Yee&rows=40"),
        ("github_bennetyee_user.json", "https://api.github.com/users/bennetyee"),
        ("github_bennetyee_repos.json", "https://api.github.com/users/bennetyee/repos?per_page=50"),
        ("mathstodon_bsy_acct.json", "https://mathstodon.xyz/api/v1/accounts/lookup?acct=bsy"),
        ("mathstodon_bsy.html", "https://mathstodon.xyz/@bsy"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Profile Yee fetch complete.")

if __name__ == "__main__":
    main()
