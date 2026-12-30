#!/usr/bin/env python3
"""Targeted primary-source fetch for Wave 2 candidates (#14-#19):
DBLP API, IACR ePrint searches & PDFs, and direct Wayback snapshots."""
import hashlib
import json
import os
import urllib.request
import urllib.parse

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/group2_wave2"
os.makedirs(OUT, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ResearchAudit/1.0"}

TARGETS = [
    # DBLP exact publication records
    ("dblp_wei.json", "https://dblp.org/search/publ/api?q=WhoPay+Kai+Wei&format=json&h=30"),
    ("dblp_damiano.json", "https://dblp.org/search/publ/api?q=Stefano+D%27Amiano&format=json&h=30"),
    ("dblp_puniya.json", "https://dblp.org/search/publ/api?q=Prashant+Puniya&format=json&h=30"),
    ("dblp_hall_twofish.json", "https://dblp.org/search/publ/api?q=Twofish+Chris+Hall&format=json&h=30"),
    ("dblp_stubblebine.json", "https://dblp.org/search/publ/api?q=Stuart+Stubblebine&format=json&h=100"),
    ("dblp_riyami.json", "https://dblp.org/search/publ/api?q=Al-Riyami&format=json&h=30"),
    # IACR ePrint search pages
    ("eprint_puniya.html", "https://eprint.iacr.org/search?q=Puniya"),
    ("eprint_riyami.html", "https://eprint.iacr.org/search?q=Al-Riyami"),
    ("eprint_hall.html", "https://eprint.iacr.org/search?q=%22Chris+Hall%22"),
    # Direct IACR ePrint primary PDFs (Al-Riyami & Puniya)
    ("riyami_2003_126.pdf", "https://eprint.iacr.org/2003/126.pdf"),
    ("puniya_2005_075.pdf", "https://eprint.iacr.org/2005/075.pdf"),
    # Direct Wayback snapshots (avoiding wildcard CDX timeouts)
    ("stubblebine_wb_2008.html", "https://web.archive.org/web/20080901id_/http://www.stubblebine.com/"),
    ("stubblebine_wb_2004.html", "https://web.archive.org/web/20040601id_/http://www.stubblebine.com/"),
    ("puniya_wb_nyu_2007.html", "https://web.archive.org/web/20070601id_/http://cs.nyu.edu/~puniya/"),
    ("wei_wb_berkeley_2006.html", "https://web.archive.org/web/20060601id_/http://www.cs.berkeley.edu/~kwei/"),
    ("riyami_wb_rhul_2004.html", "https://web.archive.org/web/20040801id_/http://www.isg.rhul.ac.uk/~sattam/"),
    # Chris Hall solo arXiv math paper (via arXiv abstract search / direct known paper check)
    ("hall_math_uwo_cv.html", "https://www.math.uwo.ca/faculty/hall/"),
]

manifest_path = os.path.join(OUT, "provenance_manifest_group2_wave2_extra.json")
records = []

for fname, url in TARGETS:
    dest = os.path.join(OUT, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    rec = {"file": fname, "url": url}
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
            with open(dest, "wb") as f:
                f.write(data)
            rec["status"] = resp.status
            rec["final_url"] = resp.geturl()
            rec["bytes"] = len(data)
            rec["sha256"] = hashlib.sha256(data).hexdigest()
            print(f"[OK {resp.status}] {fname}: {len(data):,} bytes")
    except Exception as e:
        rec["status"] = getattr(e, "code", None)
        rec["error"] = str(e)
        print(f"[ERR {rec['status']}] {fname}: {e}")
    records.append(rec)

with open(manifest_path, "w") as f:
    json.dump({"targets": records}, f, indent=2)
print("Done Wave 2 extra fetch.")
