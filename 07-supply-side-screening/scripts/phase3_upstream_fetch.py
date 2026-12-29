#!/usr/bin/env python3
"""Phase 3 Upstream Channel Expansion: Stanford, CMU, ETH Zurich & Cornell (1990-2008 crypto/e-cash/P2P/BFT/probability)."""
import hashlib, json, os, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "phase3")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase3.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicSupplySideAudit/1.0 (mailto:audit@example.org)"}
CTX = ssl.create_default_context()

# OpenAlex verified institution IDs:
# Stanford: I97018004 | CMU: I74973139 | ETH Zurich: I35440088 | Cornell: I205783295
INSTITUTIONS = [
    ("stanford", "I97018004", "Stanford University", "US West UTC-8"),
    ("cmu", "I74973139", "Carnegie Mellon University", "US East UTC-5"),
    ("ethz", "I35440088", "ETH Zurich", "Europe UTC+1"),
    ("cornell", "I205783295", "Cornell University", "US East UTC-5"),
]

QUERIES = [
    ("ecash_crypto", '"electronic cash" OR "micropayment" OR "digital cash" OR "blind signature" OR "ecdsa" OR "elliptic curve" OR "merkle" OR "timestamp"'),
    ("p2p_bft", '"byzantine" OR "peer-to-peer" OR "distributed hash table" OR "anonymous" OR "mixnet" OR "proof of work" OR "quorum"'),
]

def check_network():
    try:
        socket.getaddrinfo("api.openalex.org", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=30, delay=2.0):
    out_path = os.path.join(OUT_DIR, fname)
    ts = datetime.now(timezone.utc).isoformat()
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        data = open(out_path, "rb").read()
        manifest.append({
            "file": f"phase3/{fname}",
            "url": url,
            "status": 200,
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "fetched_utc": ts,
            "cached": True,
        })
        print(f"  [CACHED] {fname} ({len(data):,} bytes)")
        return data

    for attempt in range(3):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
                status, data = resp.getcode(), resp.read()
                with open(out_path, "wb") as f:
                    f.write(data)
                manifest.append({
                    "file": f"phase3/{fname}",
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
            if e.code == 429 and attempt < 2:
                wait = 4.0 * (attempt + 1)
                print(f"  [429 RETRY {attempt+1}] {fname} — sleeping {wait}s")
                time.sleep(wait)
                continue
            manifest.append({
                "file": f"phase3/{fname}",
                "url": url,
                "status": f"ERROR: {e}",
                "bytes": 0,
                "sha256": None,
                "fetched_utc": ts,
            })
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None
        except Exception as e:
            manifest.append({
                "file": f"phase3/{fname}",
                "url": url,
                "status": f"ERROR: {e}",
                "bytes": 0,
                "sha256": None,
                "fetched_utc": ts,
            })
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []

    # 1. OpenAlex institutional harvest across all 4 universities (1990-2008, up to 2 pages x 200 works per query)
    for slug, iid, label, tz in INSTITUTIONS:
        for qslug, qexpr in QUERIES:
            for page in (1, 2):
                params = {
                    "filter": f"authorships.institutions.id:{iid},publication_year:1990-2008",
                    "search": qexpr,
                    "per-page": "200",
                    "page": str(page),
                    "sort": "cited_by_count:desc",
                    "select": "id,title,publication_year,cited_by_count,authorships,primary_location,type,doi",
                }
                url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
                fname = f"oa_{slug}_{qslug}_p{page}.json"
                data = fetch(fname, url, manifest)
                if not data:
                    break
                try:
                    js = json.loads(data)
                    if len(js.get("results", [])) < 200:
                        break
                except Exception:
                    break

    # 2. Direct institutional alumni/group pages (Stanford Crypto, ETH Zurich InfoSec/Crypto, CMU SCS TR index)
    direct_targets = [
        ("stanford_crypto_home.html", "https://crypto.stanford.edu/"),
        ("stanford_boneh_students.html", "https://crypto.stanford.edu/~dabo/"),
        ("cmu_scs_tr_index.html", "http://reports-archive.adm.cs.cmu.edu/cs.html"),
        ("eth_maurer_group.html", "https://crypto.ethz.ch/"),
    ]
    for fn, url in direct_targets:
        fetch(fn, url, manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Phase 3 upstream fetch complete ({len(manifest)} snapshots logged).")

if __name__ == "__main__":
    main()
