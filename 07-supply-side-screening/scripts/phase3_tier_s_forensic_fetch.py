#!/usr/bin/env python3
"""Primary-source forensic fetch for Phase 3 Tier S 4 candidates:
  1. Dr. Garth R. Goodson (Waterloo -> CMU BFT -> NetApp)
  2. Dr. Jay J. Wylie (Waterloo -> CMU BFT -> HP Labs)
  3. Dr. Markus A. Stadler (ETH Zurich e-cash/blind sig -> UBS UBILAB -> Crypto AG)
  4. Michael Harkavy (CMU Anonymous Atomic Tx w/ Bennet Yee + Private-Bid Auctions -> vanished)
"""
import hashlib, json, os, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "phase3_tier_s")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_phase3_tier_s.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicForensicAudit/1.0 (mailto:audit@example.org)"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("api.openalex.org", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=35, delay=1.2):
    out_path = os.path.join(OUT_DIR, fname)
    ts = datetime.now(timezone.utc).isoformat()
    for attempt in range(3):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
                status, data = resp.getcode(), resp.read()
                with open(out_path, "wb") as f:
                    f.write(data)
                manifest.append({
                    "file": f"phase3_tier_s/{fname}",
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
                time.sleep(4.0 * (attempt + 1))
                continue
            manifest.append({"file": f"phase3_tier_s/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None
        except Exception as e:
            manifest.append({"file": f"phase3_tier_s/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": ts})
            print(f"  [FAIL] {fname}: {e}")
            time.sleep(delay)
            return None

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []

    # 1. Crossref & OpenAlex author career sweeps (1990-2025)
    targets = [
        ("goodson_oa_works.json", "https://api.openalex.org/works?search=%22Garth+Goodson%22+OR+%22Garth+R.+Goodson%22&per-page=100&select=id,title,publication_year,cited_by_count,authorships,doi,primary_location"),
        ("wylie_oa_works.json", "https://api.openalex.org/works?search=%22Jay+Wylie%22+OR+%22Jay+J.+Wylie%22&per-page=100&select=id,title,publication_year,cited_by_count,authorships,doi,primary_location"),
        ("stadler_oa_works.json", "https://api.openalex.org/works?search=%22Markus+Stadler%22+OR+%22Markus+A.+Stadler%22+cryptography+OR+signature+OR+payment&per-page=100&select=id,title,publication_year,cited_by_count,authorships,doi,primary_location"),
        ("harkavy_oa_works.json", "https://api.openalex.org/works?search=%22Michael+Harkavy%22+OR+%22Michael+Hakavy%22&per-page=50&select=id,title,publication_year,cited_by_count,authorships,doi,primary_location"),
        # Crossref direct author queries
        ("goodson_cr.json", "https://api.crossref.org/works?query.author=Garth+Goodson&rows=50"),
        ("wylie_cr.json", "https://api.crossref.org/works?query.author=Jay+Wylie&rows=50"),
        ("stadler_cr.json", "https://api.crossref.org/works?query.author=Markus+Stadler&query.bibliographic=cryptography+signature+payment&rows=50"),
        ("harkavy_cr.json", "https://api.crossref.org/works?query.author=Michael+Harkavy&rows=50"),
        # IACR ePrint searches
        ("goodson_eprint.html", "https://eprint.iacr.org/search?q=Goodson"),
        ("wylie_eprint.html", "https://eprint.iacr.org/search?q=Wylie"),
        ("stadler_eprint.html", "https://eprint.iacr.org/search?q=Markus+Stadler"),
        ("harkavy_eprint.html", "https://eprint.iacr.org/search?q=Harkavy"),
        # Primary papers (USENIX / CMU PDL / ETH)
        ("harkavy_ec98_auctions.pdf", "https://www.usenix.org/legacy/publications/library/proceedings/ec98/full_papers/harkavy/harkavy.pdf"),
        ("harkavy_ec96_atomic.pdf", "https://www.usenix.org/legacy/publications/library/proceedings/ec96/full_papers/camp/camp.pdf"),
        ("qu_sosp05_goodson_wylie.pdf", "https://www.pdl.cmu.edu/PDL-FTP/Storage/sosp05.pdf"),
        ("goodson_pasis_dsn04.pdf", "https://www.pdl.cmu.edu/PDL-FTP/Storage/dsn04.pdf"),
        ("goodson_phd_thesis_04.pdf", "https://www.pdl.cmu.edu/PDL-FTP/Storage/CMU-PDL-04-103.pdf"),
        ("wylie_phd_thesis_05.pdf", "https://www.pdl.cmu.edu/PDL-FTP/Storage/CMU-PDL-05-103.pdf"),
        ("stadler_eth_tr260.pdf", "https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/69119/eth-3489-01.pdf"),
    ]

    for fn, url in targets:
        fetch(fn, url, manifest)

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Phase 3 Tier S forensic fetch complete ({len(manifest)} snapshots).")

if __name__ == "__main__":
    main()
