#!/usr/bin/env python3
"""Phase 4 Final Upstream Blind-Spot Expansion:
  Oxford (UK UTC+0), UCL (UK UTC+0), Princeton (US East UTC-5),
  University of Toronto (Canada UTC-5), NYU (US East UTC-5), UIUC (US Central UTC-6)
  1990-2008 cryptography / e-cash / P2P / BFT / probability works via OpenAlex.
"""
import hashlib, json, os, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "phase4")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase4.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicSupplySideAudit/1.0 (mailto:audit@example.org)"}
CTX = ssl.create_default_context()

# Verified OpenAlex Institution IDs:
# Oxford: I40120149 | UCL: I45129253 | Princeton: I20089843
# U of Toronto: I185261750 | NYU: I57206974 | UIUC: I157725225
INSTITUTIONS = [
    ("oxford", "I40120149", "University of Oxford", "UK_UTC0"),
    ("ucl", "I45129253", "University College London", "UK_UTC0"),
    ("princeton", "I20089843", "Princeton University", "US_EAST_UTC-5"),
    ("toronto", "I185261750", "University of Toronto", "CANADA_UTC-5"),
    ("nyu", "I57206974", "New York University", "US_EAST_UTC-5"),
    ("uiuc", "I157725225", "University of Illinois Urbana-Champaign", "US_CENTRAL_UTC-6"),
]

QUERIES = [
    ("ecash_crypto", '"electronic cash" OR "micropayment" OR "digital cash" OR "blind signature" OR "ecdsa" OR "elliptic curve" OR "merkle" OR "timestamp"'),
    ("p2p_bft", '"byzantine" OR "peer-to-peer" OR "distributed hash table" OR "mixnet" OR "proof of work" OR "quorum"'),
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
        manifest.append({"file": f"phase4/{fname}", "url": url, "status": 200, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts, "cached": True})
        print(f"  [CACHED] {fname} ({len(data):,} bytes)")
        return data

    for attempt in range(3):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=CTX) as resp:
                status, data = resp.getcode(), resp.read()
                with open(out_path, "wb") as f:
                    f.write(data)
                manifest.append({"file": f"phase4/{fname}", "url": url, "status": status, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "fetched_utc": ts})
                print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
                time.sleep(delay)
                return data
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                wait = 4.0 * (attempt + 1)
                print(f"  [429 RETRY {attempt+1}] {fname} — sleeping {wait}s")
                time.sleep(wait)
                continue
            manifest.append({"file": f"phase4/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None
        except Exception as e:
            manifest.append({"file": f"phase4/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    for slug, iid, label, tz in INSTITUTIONS:
        for qslug, qexpr in QUERIES:
            params = {
                "filter": f"authorships.institutions.id:{iid},publication_year:1990-2008",
                "search": qexpr,
                "per-page": "200",
                "page": "1",
                "sort": "cited_by_count:desc",
                "select": "id,title,publication_year,cited_by_count,authorships,primary_location,type,doi",
            }
            url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
            fetch(f"oa_{slug}_{qslug}_p1.json", url, manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Phase 4 upstream fetch complete ({len(manifest)} snapshots logged).")

if __name__ == "__main__":
    main()
