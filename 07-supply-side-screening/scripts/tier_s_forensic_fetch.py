#!/usr/bin/env python3
"""
Tier S Primary-Source Forensic Fetcher (9 Core Candidates)
Fetches reproducible primary-source pages, public OSS commit histories,
IETF RFC metadata, and IACR ePrint 2008-2011 timelines to check:
  1. Exact birth years / undergrad graduation years
  2. 2008-2011 public commit / paper / RFC / conference timestamps
  3. Open-source C++ / Java / code samples and timezone offsets
  4. Hard physical / timeline overlaps against Satoshi's verified 2008-2011 milestones

Saves snapshots under 07-supply-side-screening/raw/tier_s/ with SHA-256 manifest
at raw/provenance_manifest_tier_s.json. Zero anti-bot bypasses.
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
RAW_TS = os.path.join(BASE_DIR, "raw", "tier_s")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_tier_s.json")
os.makedirs(RAW_TS, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AcademicForensicAudit/1.0",
    "Accept": "application/json, text/html, text/plain, */*",
}
CTX = ssl.create_default_context()


def check_network():
    try:
        socket.getaddrinfo("api.github.com", 443)
        return True
    except OSError:
        return False


def fetch_and_save(fname, url, manifest, timeout=25, delay=0.4):
    out_path = os.path.join(RAW_TS, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status = resp.getcode()
            data = resp.read()
            snip = data[:500].decode("utf-8", errors="ignore").lower()
            if "just a moment..." in snip or "making sure you're not a bot" in snip or "making sure you&#39;re not a bot" in snip:
                manifest.append({"file": f"tier_s/{fname}", "url": url, "status": "SKIPPED_ANTIBOT", "bytes": 0, "sha256": None, "fetched_utc": ts})
                print(f"  [SKIP_BOT] {fname}")
                return False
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

    manifest = []

    print("=== 1. Sean Rhea — GoldenCheetah 2008-2011 GitHub Commits & Bio ===")
    fetch_and_save(
        "sean_rhea_gc_commits_2008_2011.json",
        "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits?since=2008-01-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100&page=1",
        manifest,
    )
    fetch_and_save(
        "sean_rhea_gc_commits_2008_2009.json",
        "https://api.github.com/repos/GoldenCheetah/GoldenCheetah/commits?since=2008-01-01T00:00:00Z&until=2009-12-31T23:59:59Z&per_page=100&page=1",
        manifest,
    )
    fetch_and_save("sean_rhea_site.html", "https://srhea.net/", manifest)

    print("\n=== 2. Todd C. Parnell — Apache Commons Math MATH-120 & PascalDistribution ===")
    fetch_and_save(
        "todd_parnell_commons_math_commits.json",
        "https://api.github.com/repos/apache/commons-math/commits?path=src/java/org/apache/commons/math/distribution/PascalDistributionImpl.java&per_page=30",
        manifest,
    )
    fetch_and_save(
        "todd_parnell_commons_math_commits_v2.json",
        "https://api.github.com/repos/apache/commons-math/commits?path=src/main/java/org/apache/commons/math/distribution/PascalDistributionImpl.java&per_page=30",
        manifest,
    )
    fetch_and_save(
        "todd_parnell_jira_math120.json",
        "https://issues.apache.org/jira/rest/api/2/issue/MATH-120",
        manifest,
    )

    print("\n=== 3. Michael Szydlo — szydlo.com Primary Bio/Resume/Publications ===")
    fetch_and_save("michael_szydlo_home.html", "http://www.szydlo.com/", manifest)
    fetch_and_save("michael_szydlo_bio.html", "http://www.szydlo.com/bio.html", manifest)
    fetch_and_save("michael_szydlo_pubs.html", "http://www.szydlo.com/publications.html", manifest)
    fetch_and_save("michael_szydlo_resume.html", "http://www.szydlo.com/resume.html", manifest)

    print("\n=== 4. Jonathan Herzog — jonathanherzog.com Primary CV ===")
    fetch_and_save("jonathan_herzog_home.html", "https://jonathanherzog.com/", manifest)
    fetch_and_save("jonathan_herzog_cv.html", "https://jonathanherzog.com/cv/", manifest)

    print("\n=== 5. Bennet S. Yee — bennetyee.org Primary Bio & NaCl Commits ===")
    fetch_and_save("bennet_yee_home.html", "https://www.bennetyee.org/", manifest)
    fetch_and_save(
        "bennet_yee_nacl_github.json",
        "https://api.github.com/search/commits?q=author:bsy+org:chromium&per_page=30",
        manifest,
    )

    print("\n=== 6. Daniel R. L. Brown — IETF RFC 5480/5753/5915 & IACR ePrint 2008-2011 ===")
    for rfc in ["rfc5480", "rfc5753", "rfc5758", "rfc5915"]:
        fetch_and_save(f"daniel_brown_{rfc}.json", f"https://datatracker.ietf.org/doc/{rfc}/doc.json", manifest)
    for yr in [2009, 2010, 2011]:
        fetch_and_save(f"eprint_{yr}_p1.html", f"https://eprint.iacr.org/{yr}/", manifest)

    print("\n=== 7. Andrei Serjantov — HotPETs 2009 / 2010 & PETS 2009 / 2010 Dates ===")
    fetch_and_save("serjantov_pets2009.html", "https://petsymposium.org/2009/", manifest)
    fetch_and_save("serjantov_hotpets2009.html", "https://petsymposium.org/2009/hotpets/", manifest)
    fetch_and_save("serjantov_pets2010.html", "https://petsymposium.org/2010/", manifest)
    fetch_and_save("serjantov_hotpets2010.html", "https://petsymposium.org/2010/hotpets/", manifest)

    print("\n=== 8. IACR ePrint Author Search (2008-2011) for All 9 Tier S ===")
    for slug, q in [
        ("brown", "Daniel Brown"),
        ("liskov", "Moses Liskov"),
        ("ferguson", "Niels Ferguson"),
        ("szydlo", "Michael Szydlo"),
        ("herzog", "Jonathan Herzog"),
        ("serjantov", "Andrei Serjantov"),
        ("yee", "Bennet Yee"),
    ]:
        qs = urllib.parse.urlencode({"q": q})
        fetch_and_save(f"eprint_search_{slug}.html", f"https://eprint.iacr.org/search?{qs}", manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    ok = sum(1 for m in manifest if m.get("status") == 200)
    print(f"\nTier S forensic fetch complete: {ok}/{len(manifest)} HTTP 200.")


if __name__ == "__main__":
    main()
