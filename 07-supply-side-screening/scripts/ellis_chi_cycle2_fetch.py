#!/usr/bin/env python3
"""Cycle 2 primary-source fetch for Ellis Y. (Ying-Kiu) Chi:
1. OpenAlex A5009403476 works list (all 3 works)
2. HPL-95-36 (HTGraph, 1995) via Wayback Machine CDX + HTML/PS/PDF
3. USPTO Assignment API / Google Patents check for Ellis Chi + Kasi/Koistinen/Frolund + 6202060
4. Wayback snapshots of Justia patents (bypassing live 403)
5. MIT 6.033 Spring 1995 roster & MIT 6.915 Fall 1995 Wayback archive & MIT ~eye CDX
"""
import hashlib
import json
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle2")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 AcademicAudit/1.0"}

manifest = {}

def fetch(fn, url, timeout=30, extra_headers=None):
    try:
        hdrs = dict(HEADERS)
        if extra_headers:
            hdrs.update(extra_headers)
        req = urllib.request.Request(url, headers=hdrs)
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

# 1. OpenAlex works for A5009403476
fetch("openalex_A5009403476_works.json", "https://api.openalex.org/works?filter=author.id:A5009403476&per-page=25")

# 2. HPL-95-36 (HTGraph 1995) via Wayback CDX & download
cdx95 = fetch("wb_hpl_95_36_cdx.json", "https://web.archive.org/cdx/search/cdx?url=hpl.hp.com/techreports/95/HPL-95-36*&output=json&limit=30")
if cdx95:
    try:
        rows = json.loads(cdx95)
        got_html = got_pdf = got_ps = False
        for r in rows[1:]:
            ts, orig, mime, code = r[1], r[2], r[3], r[4]
            if code != "200":
                continue
            low = orig.lower()
            if low.endswith(".html") and not got_html:
                fetch("wb_hpl_95_36.html", f"https://web.archive.org/web/{ts}id_/{orig}")
                got_html = True
                time.sleep(0.4)
            elif low.endswith(".pdf") and not got_pdf:
                fetch("wb_hpl_95_36.pdf", f"https://web.archive.org/web/{ts}id_/{orig}", timeout=60)
                got_pdf = True
                time.sleep(0.4)
            elif (low.endswith(".ps") or low.endswith(".ps.gz")) and not got_ps:
                fetch("wb_hpl_95_36.ps", f"https://web.archive.org/web/{ts}id_/{orig}", timeout=60)
                got_ps = True
                time.sleep(0.4)
    except Exception as e:
        print("  HPL-95-36 CDX parse err:", e)

# 3. Wayback snapshots of Justia patents (bypassing live 403)
time.sleep(0.5)
for tag, target in [
    ("justia_6202060", "patents.justia.com/patent/6202060"),
    ("justia_inv_ellis_y_chi", "patents.justia.com/inventor/ellis-y-chi"),
    ("justia_inv_ellis_chi", "patents.justia.com/inventor/ellis-chi"),
]:
    cdx = fetch(f"wb_{tag}_cdx.json", f"https://web.archive.org/cdx/search/cdx?url={target}&output=json&limit=10")
    if cdx:
        try:
            rows = json.loads(cdx)
            for r in reversed(rows[1:]):
                if r[4] == "200":
                    fetch(f"wb_{tag}.html", f"https://web.archive.org/web/{r[1]}id_/{r[2]}")
                    break
        except Exception as e:
            print(f"  {tag} parse err:", e)
    time.sleep(0.5)

# 4. USPTO Assignment API v1 (public)
for tag, field, q in [
    ("uspto_assign_6202060", "PatentNumber", "6202060"),
    ("uspto_assign_ellis_chi", "AssignorName", "Chi, Ellis"),
    ("uspto_assign_frolund", "AssignorName", "Frolund, Svend"),
    ("uspto_assign_koistinen", "AssignorName", "Koistinen, Jari"),
]:
    url = f"https://assignment-api.uspto.gov/patent/lookup?filter={field}&query={urllib.parse.quote(q)}"
    fetch(f"{tag}.xml", url, extra_headers={"Accept": "application/xml"})
    time.sleep(0.4)

# 5. MIT 6.033 Spring 1995 & MIT 6.915 Fall 1995 & MIT ~eye CDX
fetch("mit_6033_sp95_sections.html", "https://web.mit.edu/6.033/1995/handouts/html/sections.html")
fetch("wb_mit_6915_cdx.json", "https://web.archive.org/cdx/search/cdx?url=theory.lcs.mit.edu/~rosario/6.915/*&output=json&limit=30")
time.sleep(0.5)
fetch("wb_mit_eye_web_cdx.json", "https://web.archive.org/cdx/search/cdx?url=web.mit.edu/eye/*&output=json&limit=30")
time.sleep(0.5)
fetch("wb_hpl_personal_chi_cdx.json", "https://web.archive.org/cdx/search/cdx?url=hpl.hp.com/personal/*Chi*&output=json&limit=30")

(OUT / "provenance_manifest_cycle2.json").write_text(json.dumps(manifest, indent=2))
print("Done Cycle 2 fetch.")
