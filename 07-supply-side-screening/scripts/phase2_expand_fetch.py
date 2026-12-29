#!/usr/bin/env python3
"""
Phase 2 Supply-Side Blind-Spot Expansion Fetcher
Collects raw primary-source archives (1990-2008) from:
  E1a. University of Waterloo UWSpace (DSpace REST API - M.Math./M.A.Sc./Ph.D. theses, UTC-5)
  E1b. University of Cambridge Computer Lab Technical Reports (UCAM-CL-TR 1985-2008, UTC+0)
  E1c. UC Berkeley EECS Technical Reports (1990-2008 annual HTML index pages, UTC-8)
  E1d. CMU SCS Technical Reports Archive (reports-archive.adm.cs.cmu.edu 1990-2008, UTC-5)
  E1e. Stanford InfoLab / CS Technical Reports (ilpubs.stanford.edu, UTC-8)
  E3.  Google Patents / USPTO / Lens / EPO public probe for 1995-2008 digital-cash & timestamp patents

Preserves every raw snapshot under 07-supply-side-screening/raw/phase2/ and appends
SHA-256 provenance entries to raw/provenance_manifest_phase2.json.
Fast socket DNS pre-check avoids polluting manifest if run without network.
"""

import hashlib
import json
import os
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_P2 = os.path.join(BASE_DIR, "raw", "phase2")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase2.json")
os.makedirs(RAW_P2, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AcademicSupplySideResearch/1.0",
    "Accept": "application/json, text/html, application/xml, */*",
}

CTX = ssl.create_default_context()


def check_network():
    try:
        socket.getaddrinfo("www.cl.cam.ac.uk", 443)
        return True
    except OSError:
        return False


def fetch_and_save(fname, url, manifest, timeout=25, delay=0.4):
    out_path = os.path.join(RAW_P2, fname)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 100:
        data = open(out_path, "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        print(f"  [CACHED] {fname} ({len(data)} bytes)")
        return True

    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as resp:
            status = resp.getcode()
            data = resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest.append({
                "file": f"phase2/{fname}",
                "url": url,
                "status": status,
                "bytes": len(data),
                "sha256": sha,
                "fetched_utc": ts,
            })
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
            return True
    except Exception as e:
        manifest.append({
            "file": f"phase2/{fname}",
            "url": url,
            "status": f"ERROR: {e}",
            "bytes": 0,
            "sha256": None,
            "fetched_utc": ts,
        })
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)
        return False


def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE: DNS resolution failed (run with network access).", file=sys.stderr)
        sys.exit(2)

    manifest = []
    if os.path.exists(MANIFEST_PATH):
        try:
            manifest = json.load(open(MANIFEST_PATH))
        except Exception:
            manifest = []

    print("=== E1a. University of Waterloo UWSpace (DSpace REST) ===")
    uw_queries = {
        "uw_ecash": "electronic cash OR digital cash OR micropayment OR blind signature OR payment",
        "uw_ecc_crypto": "elliptic curve OR timestamping OR hash function OR digital signature OR merkle",
        "uw_p2p_byz": "peer-to-peer OR distributed hash OR byzantine OR anonymity OR mixnet OR onion routing",
        "uw_prob_game": "random walk OR game theory OR auction OR mechanism design OR cryptographic protocol",
    }
    for tag, q in uw_queries.items():
        qs = urllib.parse.urlencode({"query": q, "size": 100, "dsoType": "ITEM"})
        url = f"https://uwspace.uwaterloo.ca/server/api/discover/search/objects?{qs}"
        fetch_and_save(f"{tag}.json", url, manifest, timeout=30)

    print("\n=== E1b. University of Cambridge Computer Lab Technical Reports (UCAM-CL-TR) ===")
    fetch_and_save("cambridge_tr_index.html", "https://www.cl.cam.ac.uk/techreports/", manifest, timeout=30)

    print("\n=== E1c. UC Berkeley EECS Technical Reports (1990-2008) ===")
    for yr in range(1990, 2009):
        url = f"https://www2.eecs.berkeley.edu/Pubs/TechRpts/{yr}/"
        fetch_and_save(f"berkeley_tr_{yr}.html", url, manifest, timeout=25, delay=0.25)

    print("\n=== E1d. CMU SCS Technical Reports (1990-2008) ===")
    for yr in range(1990, 2009):
        url = f"https://reports-archive.adm.cs.cmu.edu/cs{yr}.html"
        fetch_and_save(f"cmu_tr_{yr}.html", url, manifest, timeout=20, delay=0.25)

    print("\n=== E1e. Stanford InfoLab Technical Reports (by year / search) ===")
    fetch_and_save("stanford_ilpubs_all.html", "http://ilpubs.stanford.edu:8090/view/year/", manifest, timeout=20)
    # Also try Stanford CS TRs via CSTR / OAI or Stanford SearchWorks / arXiv-style
    for yr in range(1995, 2009):
        fetch_and_save(f"stanford_ilpubs_{yr}.html", f"http://ilpubs.stanford.edu:8090/view/year/{yr}.html", manifest, timeout=15, delay=0.2)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    ok = sum(1 for m in manifest if m.get("status") == 200)
    print(f"\nPhase 2 fetch complete: {ok}/{len(manifest)} manifest entries OK.")


if __name__ == "__main__":
    main()
