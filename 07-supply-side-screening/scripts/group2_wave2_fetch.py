#!/usr/bin/env python3
"""
Primary-Source Deep OSINT & Forensic Fetch for Group 2 Wave 2 (6 Candidates, #14-#19):
  #14 Kai Wei (UC Berkeley WhoPay)
  #15 Stefano D'Amiano (Cornell / CMU / BofA / GQA)
  #16 Dr. Prashant Puniya (NYU Courant / Deutsche Bank / Citigroup)
  #17 Dr. Chris Hall (Counterpane Twofish / Princeton / Wyoming / UWO)
  #18 Dr. Stuart G. Stubblebine (AT&T / CertCo / Stubblebine Research Labs)
  #19 Dr. Sattam S. Al-Riyami (Royal Holloway ISG)
Strictly public open-web sources only. Saves SHA-256 provenance manifest.
"""
import hashlib
import json
import os
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

BASE = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/group2_wave2"
os.makedirs(BASE, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "*/*",
}

TARGETS = [
    # #14 Kai Wei
    ("wei_wb_cdx_berkeley.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.berkeley.edu/~kwei*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("wei_wb_cdx_eecs.json", "https://web.archive.org/cdx/search/cdx?url=www.eecs.berkeley.edu/~kwei*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("wei_oa_works.json", "https://api.openalex.org/works?search=WhoPay+Kai+Wei+Berkeley&per-page=15"),

    # #15 Stefano D'Amiano
    ("damiano_gqa.html", "https://www.gqadvisors.com/"),
    ("damiano_wb_cdx_cornell.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.cornell.edu/*damiano*&output=json&fl=timestamp,original,statuscode&limit=40"),
    ("damiano_oa_works.json", "https://api.openalex.org/works?search=Stefano+D+Amiano+digital+money+OR+NIZK&per-page=15"),

    # #16 Dr. Prashant Puniya
    ("puniya_wb_cdx_nyu.json", "https://web.archive.org/cdx/search/cdx?url=cs.nyu.edu/~puniya/*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=60"),
    ("puniya_nyu_dodis.html", "https://cs.nyu.edu/~dodis/"),
    ("puniya_oa_works.json", "https://api.openalex.org/works?search=Prashant+Puniya&per-page=25"),
    ("puniya_rdap_com.json", "https://rdap.verisign.com/com/v1/domain/puniya.com"),

    # #17 Dr. Chris Hall
    ("hall_uwo_page.html", "https://www.math.uwo.ca/faculty/hall/"),
    ("hall_uwo_home.html", "https://www.math.uwo.ca/~chall/"),
    ("hall_wb_cdx_princeton.json", "https://web.archive.org/cdx/search/cdx?url=www.math.princeton.edu/~cjhall/*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=40"),
    ("hall_wb_cdx_uwyo.json", "https://web.archive.org/cdx/search/cdx?url=www.uwyo.edu/math/*hall*&output=json&fl=timestamp,original,statuscode&limit=40"),
    ("hall_arxiv_api.xml", "http://export.arxiv.org/api/query?search_query=au:Hall_C+AND+(cat:math.NT+OR+cat:math.AG+OR+cat:cs.CR)&max_results=30"),
    ("hall_twofish_pdf.pdf", "https://www.schneier.com/wp-content/uploads/2016/02/paper-twofish-paper.pdf"),

    # #18 Dr. Stuart G. Stubblebine
    ("stubblebine_rdap_com.json", "https://rdap.verisign.com/com/v1/domain/stubblebine.com"),
    ("stubblebine_wb_cdx_com.json", "https://web.archive.org/cdx/search/cdx?url=www.stubblebine.com/*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=80"),
    ("stubblebine_live.html", "https://www.stubblebine.com/"),
    ("stubblebine_oa_works.json", "https://api.openalex.org/works?search=Stuart+Stubblebine&per-page=30"),

    # #19 Dr. Sattam S. Al-Riyami
    ("riyami_wb_cdx_rhul.json", "https://web.archive.org/cdx/search/cdx?url=www.isg.rhul.ac.uk/*riyami*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("riyami_oa_works.json", "https://api.openalex.org/works?search=Sattam+Al-Riyami&per-page=25"),
    ("riyami_cr.json", "https://api.crossref.org/works?query.author=Sattam+Al-Riyami&rows=25"),
    ("riyami_rhul_pure.html", "https://pure.royalholloway.ac.uk/en/publications/cryptographic-schemes-based-on-elliptic-curve-pairings"),
]

manifest = []
for fname, url in TARGETS:
    out_path = os.path.join(BASE, fname)
    entry = {"file": fname, "url": url, "fetched_utc": datetime.now(timezone.utc).isoformat()}
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
            status = getattr(resp, "status", 200)
            with open(out_path, "wb") as f:
                f.write(data)
            entry["status"] = status
            entry["bytes"] = len(data)
            entry["sha256"] = hashlib.sha256(data).hexdigest()
            print(f"[OK {status}] {fname}: {len(data):,} bytes")
    except Exception as e:
        entry["status"] = getattr(e, "code", None)
        entry["error"] = str(e)
        print(f"[ERR {entry['status']}] {fname}: {e}")
    manifest.append(entry)
    time.sleep(0.35)

with open(os.path.join(BASE, "provenance_manifest_group2_wave2.json"), "w") as f:
    json.dump(manifest, f, indent=2)
print("Done Wave 2 fetch.")
