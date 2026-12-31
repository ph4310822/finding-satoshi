#!/usr/bin/env python3
"""Cycle 1 primary-source fetch for Ellis Y. (Ying-Kiu) Chi:
- MIT DSpace handle 1721.1/44481 (metadata + bitstream PDF)
- Google Patents US6202060B1
- HP Labs HPL-97-14 (live / Wayback)
- Crossref, OpenAlex, DBLP, IACR ePrint APIs
- Wayback Machine CDX for MIT (~eye / eye), HP Labs, ellischi.com
Saves SHA-256 provenance manifest in raw/profiles/ellis_chi_deep/cycle1/.
"""
import hashlib
import json
import re
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle1")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

URLS = {
    "mit_dspace_44481.html": "https://dspace.mit.edu/handle/1721.1/44481",
    "mit_dspace_44481_full.html": "https://dspace.mit.edu/handle/1721.1/44481?show=full",
    "patent_us6202060.html": "https://patents.google.com/patent/US6202060B1/en",
    "hpl_97_14_live.pdf": "https://www.hpl.hp.com/techreports/97/HPL-97-14.pdf",
    "wb_hpl_97_14_cdx.json": "https://web.archive.org/cdx/search/cdx?url=hpl.hp.com/techreports/97/HPL-97-14*&output=json&limit=30",
    "wb_mit_eye_cdx.json": "https://web.archive.org/cdx/search/cdx?url=mit.edu/*eye/*&output=json&limit=50",
    "wb_ellischi_cdx.json": "https://web.archive.org/cdx/search/cdx?url=ellischi.com/*&output=json&limit=30",
    "crossref_ellis_chi.json": "https://api.crossref.org/works?query.author=Ellis+Chi&rows=25",
    "openalex_ellis_chi.json": "https://api.openalex.org/authors?search=Ellis+Chi&per-page=25",
    "dblp_ellis_chi.json": "https://dblp.org/search/publ/api?q=Ellis+Chi&format=json&h=30",
    "eprint_ellis_chi.html": "https://eprint.iacr.org/search?q=Ellis+Chi",
}

manifest = {}
for fn, url in URLS.items():
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
            data = r.read()
            (OUT / fn).write_bytes(data)
            sha = hashlib.sha256(data).hexdigest()
            manifest[fn] = {"url": url, "final_url": r.geturl(), "status": r.status, "bytes": len(data), "sha256": sha}
            print(f"[OK {r.status}] {fn}: {len(data)} bytes ({sha[:12]})", flush=True)
    except Exception as e:
        manifest[fn] = {"url": url, "error": str(e)}
        print(f"[ERR] {fn}: {e}", flush=True)

# If MIT DSpace page downloaded, discover bitstream PDF link and download it too!
dspace_html = OUT / "mit_dspace_44481.html"
if dspace_html.exists():
    txt = dspace_html.read_text(errors="ignore")
    m = re.findall(r'href="(/bitstream/handle/1721\.1/44481/[^"]+\.pdf[^"]*)"', txt, re.I)
    if m:
        pdf_url = "https://dspace.mit.edu" + m[0].split("?")[0]
        try:
            req = urllib.request.Request(pdf_url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=45, context=CTX) as r:
                data = r.read()
                fn = "mit_1997_clearinghouse_thesis.pdf"
                (OUT / fn).write_bytes(data)
                sha = hashlib.sha256(data).hexdigest()
                manifest[fn] = {"url": pdf_url, "final_url": r.geturl(), "status": r.status, "bytes": len(data), "sha256": sha}
                print(f"[OK {r.status}] {fn}: {len(data)} bytes ({sha[:12]})", flush=True)
        except Exception as e:
            manifest["mit_1997_clearinghouse_thesis.pdf"] = {"url": pdf_url, "error": str(e)}
            print(f"[ERR] thesis pdf: {e}", flush=True)

(OUT / "provenance_manifest_cycle1.json").write_text(json.dumps(manifest, indent=2))
print("Saved manifest to", OUT / "provenance_manifest_cycle1.json")
