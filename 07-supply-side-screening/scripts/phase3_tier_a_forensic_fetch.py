#!/usr/bin/env python3
"""Primary-source forensic fetch for Phase 3 Tier A 5 candidates:
  1. Dr. Ben Lynn (Stanford PhD 2007, BLS/PBC C library -> Google)
  2. Stefano D'Amiano (Cornell M.Eng., EUROCRYPT '94 digital money -> Wall Street MD)
  3. Dr. Beverly Yang (Stanford PhD 2004, PPay -> Google Research)
  4. Dr. Aaron F. Archer (Putnam + Cornell PhD 2004 -> AT&T Shannon Labs)
  5. Ildar M. Khamitov (CMU PayCash -> St. Petersburg Cyphermint)
"""
import hashlib, json, os, socket, ssl, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "phase3_tier_a")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase3_tier_a.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicForensicAudit/1.0 (mailto:audit@example.org)"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("crypto.stanford.edu", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=30, delay=1.2):
    out_path = os.path.join(OUT_DIR, fname)
    ts = datetime.now(timezone.utc).isoformat()
    for attempt in range(2):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
                status, data = resp.getcode(), resp.read()
                with open(out_path, "wb") as f:
                    f.write(data)
                manifest.append({
                    "file": f"phase3_tier_a/{fname}",
                    "url": url,
                    "status": status,
                    "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "fetched_utc": ts,
                })
                print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
                time.sleep(delay)
                return data
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 1:
                time.sleep(4.0)
                continue
            manifest.append({"file": f"phase3_tier_a/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None
        except Exception as e:
            manifest.append({"file": f"phase3_tier_a/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        # Ben Lynn primary Stanford pages & PBC C code (raw GitHub mirror of blynn/pbc!)
        ("lynn_stanford_home.html", "https://crypto.stanford.edu/~blynn/"),
        ("lynn_pbc_home.html", "https://crypto.stanford.edu/pbc/"),
        ("lynn_pbc_readme.txt", "https://raw.githubusercontent.com/blynn/pbc/master/README"),
        ("lynn_pbc_bls_c.c", "https://raw.githubusercontent.com/blynn/pbc/master/example/bls.c"),
        ("lynn_pbc_curve_c.c", "https://raw.githubusercontent.com/blynn/pbc/master/ecc/curve.c"),
        ("lynn_eprint.html", "https://eprint.iacr.org/search?q=Ben+Lynn"),
        # D'Amiano, Yang, Archer, Khamitov ePrint + Crossref
        ("damiano_eprint.html", "https://eprint.iacr.org/search?q=Amiano"),
        ("yang_eprint.html", "https://eprint.iacr.org/search?q=Beverly+Yang"),
        ("archer_eprint.html", "https://eprint.iacr.org/search?q=Aaron+Archer"),
        ("khamitov_eprint.html", "https://eprint.iacr.org/search?q=Khamitov"),
        ("archer_oa.json", "https://api.openalex.org/works?filter=authorships.author.id:A5078879248&per-page=100&select=id,title,publication_year,cited_by_count"),
        ("yang_cr.json", "https://api.crossref.org/works?query.author=Beverly+Yang&query.bibliographic=peer-to-peer+PPay+Stanford+Google&rows=40"),
        ("damiano_cr.json", "https://api.crossref.org/works?query.author=Stefano+D%27Amiano&rows=20"),
        ("khamitov_cr.json", "https://api.crossref.org/works?query.author=Ildar+Khamitov&rows=20"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Phase 3 Tier A forensic fetch complete ({len(manifest)} snapshots).")

if __name__ == "__main__":
    main()
