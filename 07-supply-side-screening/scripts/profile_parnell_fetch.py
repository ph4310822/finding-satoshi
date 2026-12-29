#!/usr/bin/env python3
"""Primary-source fetcher for Profile #03: Todd C. Parnell."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "todd_parnell")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_profile_parnell.json")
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
            manifest.append({"file": f"profiles/todd_parnell/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({"file": f"profiles/todd_parnell/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        ("dspace_parnell_thesis.html", "https://dspace.mit.edu/handle/1721.1/80196"),
        ("patent_us6629153.html", "https://patents.google.com/patent/US6629153B1/en"),
        ("crossref_parnell.json", "https://api.crossref.org/works?query.author=Todd+Parnell&rows=25"),
        ("wikidata_parnell.json", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Todd+Parnell&language=en&format=json"),
        ("apache_math120_search.json", "https://api.github.com/search/commits?q=repo:apache/commons-math+Parnell"),
        ("apache_pascal_dist.java", "https://raw.githubusercontent.com/apache/commons-math/MATH_2_2/src/main/java/org/apache/commons/math/distribution/PascalDistributionImpl.java"),
        ("apache_pascal_test.java", "https://raw.githubusercontent.com/apache/commons-math/MATH_2_2/src/test/java/org/apache/commons/math/distribution/PascalDistributionTest.java"),
        ("jira_math120_pascal.diff", "https://issues.apache.org/jira/secure/attachment/12334042/ASF.LICENSE.NOT.GRANTED--pascal.diff"),
        ("eprint_search_parnell.html", "https://eprint.iacr.org/search?q=Todd+Parnell"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Profile Parnell fetch complete.")

if __name__ == "__main__":
    main()
