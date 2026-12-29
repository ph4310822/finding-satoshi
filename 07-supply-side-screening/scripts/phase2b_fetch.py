#!/usr/bin/env python3
"""
Phase 2B Blind-Spot Expansion Fetcher (Clean static archives, zero anti-bot bypass):
  - University of Cambridge Computer Lab complete BibTeX: UCAM-CL-TR.bib (UTC+0)
  - University of Waterloo CACR Technical Reports index (1995-2008, UTC-5)
    (Replaces uwspace.uwaterloo.ca which returned an Anubis PoW gate — strictly skipped!)
  - CMU SCS Technical Reports (1990-2008 via plain HTTP reports-archive.adm.cs.cmu.edu, UTC-5)
  - Oxford Department of Computer Science / PRG Technical Reports (cs.ox.ac.uk, UTC+0)
"""

import hashlib
import json
import os
import socket
import ssl
import sys
import time
import urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_P2 = os.path.join(BASE_DIR, "raw", "phase2")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase2.json")
os.makedirs(RAW_P2, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 AcademicSupplySideResearch/1.0"}
CTX = ssl.create_default_context()


def check_network():
    try:
        socket.getaddrinfo("www.cl.cam.ac.uk", 443)
        return True
    except OSError:
        return False


def fetch_and_save(fname, url, manifest, timeout=25, delay=0.25):
    out_path = os.path.join(RAW_P2, fname)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 200:
        print(f"  [CACHED] {fname} ({os.path.getsize(out_path):,} bytes)")
        return True
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status = resp.getcode()
            data = resp.read()
            # Reject any anti-bot challenge page immediately without retrying
            snippet = data[:600].decode("utf-8", errors="ignore").lower()
            if "making sure you're not a bot" in snippet or "making sure you&#39;re not a bot" in snippet or "just a moment..." in snippet:
                manifest.append({
                    "file": f"phase2/{fname}",
                    "url": url,
                    "status": "SKIPPED_ANTIBOT_GATE",
                    "bytes": 0,
                    "sha256": None,
                    "fetched_utc": ts,
                })
                print(f"  [SKIP_BOT_GATE] {fname}")
                return False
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
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)

    manifest = []
    if os.path.exists(MANIFEST_PATH):
        try:
            manifest = json.load(open(MANIFEST_PATH))
        except Exception:
            manifest = []

    print("=== 1. Cambridge Computer Lab Complete BibTeX (UCAM-CL-TR.bib) ===")
    fetch_and_save("cambridge_UCAM_CL_TR.bib", "https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR.bib", manifest, timeout=30)

    print("\n=== 2. University of Waterloo CACR Technical Reports (1995-2008) ===")
    fetch_and_save("waterloo_cacr_index.html", "https://cacr.uwaterloo.ca/techreports/", manifest, timeout=25)
    for yr in range(1995, 2009):
        fetch_and_save(f"waterloo_cacr_{yr}.html", f"https://cacr.uwaterloo.ca/techreports/tech_reports{yr}.html", manifest, timeout=15, delay=0.2)

    print("\n=== 3. CMU SCS Technical Reports (1990-2008, plain HTTP) ===")
    for yr in range(1990, 2009):
        fetch_and_save(f"cmu_http_tr_{yr}.html", f"http://reports-archive.adm.cs.cmu.edu/cs{yr}.html", manifest, timeout=15, delay=0.2)

    # Remove the Anubis HTML pages saved from uwspace.uwaterloo.ca earlier so raw/ stays clean
    for fn in ["uw_ecash.json", "uw_ecc_crypto.json", "uw_p2p_byz.json", "uw_prob_game.json"]:
        fp = os.path.join(RAW_P2, fn)
        if os.path.exists(fp):
            txt = open(fp, errors="ignore").read(300).lower()
            if "not a bot" in txt:
                os.remove(fp)
                print(f"  [CLEANED_BOT_PAGE] {fn}")

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print("\nPhase 2B fetch done.")


if __name__ == "__main__":
    main()
