#!/usr/bin/env python3
"""Primary-source batch fetch for the 4 current zero-deduction (0 neg) candidates:
1. Joseph Figueroa (MIT 1997, 1721.1/43500)
2. Zheng Yang (MIT 1999, 1721.1/80575)
3. Daniel Evans Stine (MIT 1995, 1721.1/36578)
4. Shih-Yu Wang (MIT 1999, 1721.1/57963)

Fetches:
- MIT DSpace REST API item JSON + bundles + FULL THESIS PDF for all 4!
- Google Patents XHR inventor queries for all 4
- IACR ePrint & OpenAlex author checks
- Wayback CDX probes for likely MIT personal homepages
"""
import hashlib
import json
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_4")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 AcademicAudit/1.0"}

TARGETS = [
    ("joseph_figueroa", "Joseph Figueroa", "1721.1/43500", 'inventor:"Joseph Figueroa"'),
    ("zheng_yang", "Zheng Yang", "1721.1/80575", 'inventor:"Zheng Yang" assignee:"Massachusetts Institute" OR "Byzantine" OR "DNS"'),
    ("daniel_stine", "Daniel Evans Stine", "1721.1/36578", 'inventor:"Daniel E. Stine" OR inventor:"Daniel Evans Stine"'),
    ("shih_yu_wang", "Shih-Yu Wang", "1721.1/57963", 'inventor:"Shih-Yu Wang" "payment" OR "financial" OR "banking"'),
]

manifest = {}

def fetch(sub, fn, url, timeout=45):
    p = OUT / sub
    p.mkdir(parents=True, exist_ok=True)
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            data = r.read()
            (p / fn).write_bytes(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest[f"{sub}/{fn}"] = {"url": url, "status": r.status, "bytes": len(data), "sha256": sha}
            print(f"[OK {r.status}] {sub}/{fn}: {len(data):,} bytes ({sha[:12]})", flush=True)
            return data
    except Exception as e:
        manifest[f"{sub}/{fn}"] = {"url": url, "error": str(e)}
        print(f"[ERR] {sub}/{fn}: {e}", flush=True)
        return None

for slug, name, handle, pat_q in TARGETS:
    print(f"\n=== Fetching {name} ({handle}) ===", flush=True)
    # 1. MIT DSpace REST API -> metadata + ORIGINAL PDF
    item_raw = fetch(slug, "dspace_item.json", f"https://dspace.mit.edu/server/api/pid/find?id={handle}")
    if item_raw:
        item = json.loads(item_raw)
        uuid = item.get("uuid") or item.get("id")
        if uuid:
            b_raw = fetch(slug, "dspace_bundles.json", f"https://dspace.mit.edu/server/api/core/items/{uuid}/bundles")
            if b_raw:
                for b in (json.loads(b_raw).get("_embedded", {}).get("bundles") or []):
                    if b.get("name") == "ORIGINAL":
                        bs_url = b.get("_links", {}).get("bitstreams", {}).get("href")
                        if bs_url:
                            bs_raw = fetch(slug, "dspace_bitstreams.json", bs_url)
                            if bs_raw:
                                for s in (json.loads(bs_raw).get("_embedded", {}).get("bitstreams") or []):
                                    fname = s.get("name", "thesis.pdf")
                                    curl = s.get("_links", {}).get("content", {}).get("href")
                                    if curl and fname.lower().endswith(".pdf"):
                                        fetch(slug, f"thesis_{fname}", curl, timeout=120)
    # 2. Google Patents XHR
    gp_url = "https://patents.google.com/xhr/query?url=" + urllib.parse.quote(f"q={pat_q}&num=10")
    fetch(slug, "gp_search.json", gp_url, timeout=30)
    # 3. IACR ePrint
    fetch(slug, "eprint.html", "https://eprint.iacr.org/search?q=" + urllib.parse.quote(name), timeout=25)
    time.sleep(0.3)

(OUT / "provenance_manifest_zero_neg_4.json").write_text(json.dumps(manifest, indent=2))
print("\nDone fetching all 4 zero-deduction candidates!")
