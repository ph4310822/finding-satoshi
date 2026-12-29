#!/usr/bin/env python3
"""
Phase 2C: Expand MIT DSpace (1988-2008 S.B./M.Eng./S.M./Ph.D. with LC exact birth years)
across 5 additional interdisciplinary queries:
  - elliptic curve / ECDSA / discrete log
  - proof of work / hashcash / client puzzle / timestamping / merkle
  - anonymity / mixnet / onion routing / blind signature
  - mechanism design / auction / game theory / electronic market / monetary
  - random walk / gambler ruin / poisson / stochastic / probability cryptography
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
RAW_P2 = os.path.join(BASE_DIR, "raw", "phase2")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase2.json")
os.makedirs(RAW_P2, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 AcademicSupplySideResearch/1.0", "Accept": "application/json"}
CTX = ssl.create_default_context()


def check_network():
    try:
        socket.getaddrinfo("dspace.mit.edu", 443)
        return True
    except OSError:
        return False


def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)

    manifest = []
    if os.path.exists(MANIFEST_PATH):
        try:
            manifest = json.load(open(MANIFEST_PATH))
        except Exception:
            manifest = []

    queries = {
        "mit_p2_ecc": '"elliptic curve" OR ECDSA OR "digital signature" cryptography',
        "mit_p2_pow_merkle": '"proof of work" OR hashcash OR "client puzzle" OR "merkle" OR "timestamping"',
        "mit_p2_anon_blind": '"blind signature" OR mixnet OR "onion routing" OR "anonymous" payment OR cash',
        "mit_p2_mech_econ": '"mechanism design" OR "electronic market" OR "micropayment" OR "digital currency" OR "electronic commerce"',
        "mit_p2_prob_crypto": '"random walk" OR "gambler" OR "poisson" cryptography OR security OR network',
    }

    for tag, q in queries.items():
        fname = f"{tag}.json"
        out_path = os.path.join(RAW_P2, fname)
        qs = urllib.parse.urlencode({"query": q, "size": 100, "dsoType": "ITEM"})
        url = f"https://dspace.mit.edu/server/api/discover/search/objects?{qs}"
        ts = datetime.now(timezone.utc).isoformat()
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30, context=CTX) as resp:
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
        time.sleep(0.4)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("MIT DSpace Phase 2C complete.")


if __name__ == "__main__":
    main()
