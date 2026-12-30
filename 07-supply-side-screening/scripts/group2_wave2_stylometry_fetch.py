#!/usr/bin/env python3
"""Fetch primary stylometry & archive artifacts for Wave 2 candidates (#14-#19)."""
import hashlib
import json
import os
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/group2_wave2"
os.makedirs(OUT, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}

TARGETS = [
    ("stubblebine_wb_2008_research.html", "https://web.archive.org/web/20080901id_/http://www.stubblebine.com/researchlabs/index.html"),
    ("stubblebine_wb_2008_consulting.html", "https://web.archive.org/web/20080901id_/http://www.stubblebine.com/consulting/index.html"),
    ("hall_arxiv_0803_1682.pdf", "https://arxiv.org/pdf/0803.1682.pdf"),
    ("hall_arxiv_0803_1682_abs.html", "https://arxiv.org/abs/0803.1682"),
    ("riyami_eprint_2003_126.html", "https://eprint.iacr.org/2003/126"),
    ("riyami_eprint_2004_258.html", "https://eprint.iacr.org/2004/258"),
    ("puniya_eprint_2006_078.html", "https://eprint.iacr.org/2006/078"),
    ("puniya_nyu_crypto_2005.pdf", "https://cs.nyu.edu/~dodis/ps/merkle.pdf"),
    ("puniya_nyu_sha_2008.pdf", "https://cs.nyu.edu/~dodis/ps/sha.pdf"),
    ("damiano_techangels.html", "https://www.techangels.ro/"),
]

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

with open(os.path.join(OUT, "provenance_manifest_group2_wave2_stylometry.json"), "w") as f:
    json.dump({"targets": records}, f, indent=2)
print("Done Wave 2 stylometry fetch.")
