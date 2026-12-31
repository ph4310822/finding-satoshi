#!/usr/bin/env python3
"""Cycle 1b primary-source fetch for Ellis Y. (Ying-Kiu) Chi:
1. MIT DSpace REST API -> metadata JSON + full 1997 M.Eng. thesis PDF (1721.1/44481)
2. Wayback Machine HPL-97-14.html + HPL-97-14.pdf + HPL-97-14.ps.gz
3. Justia Patents inventor page (ellis-y-chi / ellis-chi) + Justia 6202060 to resolve Bao Q. Tran vs Ellis Y. Chi discrepancy
4. Wayback CDX for shiftleft.com / HPL-97-14 & web.mit.edu/6.033
"""
import hashlib
import json
import re
import ssl
import time
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle1b")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 AcademicAudit/1.0"}

manifest = {}

def fetch(fn, url, timeout=35):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            data = r.read()
            (OUT / fn).write_bytes(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest[fn] = {"url": url, "final_url": r.geturl(), "status": r.status, "bytes": len(data), "sha256": sha}
            print(f"[OK {r.status}] {fn}: {len(data):,} bytes ({sha[:12]})", flush=True)
            return data
    except Exception as e:
        manifest[fn] = {"url": url, "error": str(e)}
        print(f"[ERR] {fn}: {e}", flush=True)
        return None

# 1. MIT DSpace REST API for 1721.1/44481
item_data = fetch("mit_dspace_44481_item.json", "https://dspace.mit.edu/server/api/pid/find?id=1721.1/44481")
if item_data:
    item = json.loads(item_data)
    uuid = item.get("uuid") or item.get("id")
    print("  MIT DSpace UUID:", uuid, flush=True)
    if uuid:
        bundles_data = fetch("mit_dspace_44481_bundles.json", f"https://dspace.mit.edu/server/api/core/items/{uuid}/bundles")
        if bundles_data:
            bundles = json.loads(bundles_data)
            for b in (bundles.get("_embedded", {}).get("bundles") or []):
                if b.get("name") == "ORIGINAL":
                    bs_url = b.get("_links", {}).get("bitstreams", {}).get("href")
                    if bs_url:
                        bs_data = fetch("mit_dspace_44481_bitstreams.json", bs_url)
                        if bs_data:
                            bs = json.loads(bs_data)
                            for s in (bs.get("_embedded", {}).get("bitstreams") or []):
                                name = s.get("name", "thesis.pdf")
                                content_url = s.get("_links", {}).get("content", {}).get("href")
                                if content_url and name.lower().endswith(".pdf"):
                                    fetch(f"mit_thesis_{name}", content_url, timeout=90)

# 2. Wayback Machine HPL-97-14 HTML & PDF
fetch("wb_hpl_97_14_1997.html", "https://web.archive.org/web/19971109010109id_/http://www.hpl.hp.com:80/techreports/97/HPL-97-14.html")
time.sleep(0.5)
cdx_pdf = fetch("wb_hpl_97_14_pdf_cdx.json", "https://web.archive.org/cdx/search/cdx?url=www.hpl.hp.com/techreports/97/HPL-97-14.pdf&output=json&limit=20")
if cdx_pdf:
    try:
        rows = json.loads(cdx_pdf)
        for r in rows[1:]:
            if r[4] == "200":
                ts, orig = r[1], r[2]
                fetch("wb_hpl_97_14.pdf", f"https://web.archive.org/web/{ts}id_/{orig}", timeout=60)
                break
    except Exception as e:
        print("  CDX pdf parse err:", e)
time.sleep(0.5)
cdx_ps = fetch("wb_hpl_97_14_ps_cdx.json", "https://web.archive.org/cdx/search/cdx?url=www.hpl.hp.com/techreports/97/HPL-97-14.ps*&output=json&limit=20")
if cdx_ps:
    try:
        rows = json.loads(cdx_ps)
        for r in rows[1:]:
            if r[4] == "200":
                ts, orig = r[1], r[2]
                fetch("wb_hpl_97_14.ps.gz", f"https://web.archive.org/web/{ts}id_/{orig}", timeout=60)
                break
    except Exception as e:
        print("  CDX ps parse err:", e)

# 3. Justia patents verification (resolve US6202060 discrepancy!)
fetch("justia_inventor_ellis_y_chi.html", "https://patents.justia.com/inventor/ellis-y-chi")
time.sleep(0.4)
fetch("justia_inventor_ellis_chi.html", "https://patents.justia.com/inventor/ellis-chi")
time.sleep(0.4)
fetch("justia_us6202060.html", "https://patents.justia.com/patent/6202060")

# 4. Also check Wayback for shiftleft.com HPL-97-14 or MIT 6.033
time.sleep(0.5)
fetch("wb_shiftleft_cdx.json", "https://web.archive.org/cdx/search/cdx?url=shiftleft.com/*micropayment*&output=json&limit=20")

(OUT / "provenance_manifest_cycle1b.json").write_text(json.dumps(manifest, indent=2))
print("Done Cycle 1b fetch.")
