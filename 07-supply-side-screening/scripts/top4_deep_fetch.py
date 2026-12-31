#!/usr/bin/env python3
"""Download full primary dissertations, technical reports, ePrint PDFs, USPTO patent PDFs,
and Apache JIRA records for #4 Tomas Sander, #6 Robert J. Lambert, #7 Robert P. Gallant,
and #8 Jonathan David Traupman.
"""
import hashlib
import json
import os
import time
import urllib.parse
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/top4_deep"
os.makedirs(OUT, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

def fetch(url, timeout=45):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.geturl(), r.read()

manifest = {}

def save(sub, fname, url, timeout=45):
    d = os.path.join(OUT, sub)
    os.makedirs(d, exist_ok=True)
    rec = {"sub": sub, "file": fname, "url": url, "status": None, "bytes": 0}
    try:
        st, final_u, data = fetch(url, timeout=timeout)
        rec["status"] = st
        rec["final_url"] = final_u
        rec["bytes"] = len(data)
        rec["sha256"] = hashlib.sha256(data).hexdigest()
        p = os.path.join(d, fname)
        with open(p, "wb") as f:
            f.write(data)
        rec["path"] = p
        print(f"[OK {st}] {sub}/{fname}: {len(data):,} bytes", flush=True)
        manifest[f"{sub}/{fname}"] = rec
        return data
    except Exception as e:
        rec["error"] = str(e)
        print(f"[ERR] {sub}/{fname}: {e}", flush=True)
        manifest[f"{sub}/{fname}"] = rec
        return None

# 1. Jonathan David Traupman (#8)
save("traupman", "berkeley_EECS-2007-75.pdf", "https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-75.pdf", timeout=90)
save("traupman", "mahout_319.json", "https://issues.apache.org/jira/rest/api/2/issue/MAHOUT-319")
save("traupman", "mahout_672.json", "https://issues.apache.org/jira/rest/api/2/issue/MAHOUT-672")
save("traupman", "mahout_search_jtraupman.json", "https://issues.apache.org/jira/rest/api/2/search?jql=text~%22Traupman%22+OR+reporter=%22jtraupman%22&maxResults=30&fields=summary,created,updated,reporter,status")

# 2. Robert J. Lambert (#6)
lam_ps = save("lambert", "waterloo_lambert_thesis.ps", "https://cacr.uwaterloo.ca/techreports/2000/lambert-thesis.ps", timeout=90)
if not lam_ps:
    save("lambert", "waterloo_lambert_thesis_http.ps", "http://www.cacr.math.uwaterloo.ca/techreports/2000/lambert-thesis.ps", timeout=90)
save("lambert", "US8660264.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8660264.pdf")
save("lambert", "US8666062.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8666062.pdf")
save("lambert", "US8280048.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8280048.pdf")
save("lambert", "eprint_lambert.html", "https://eprint.iacr.org/search?q=Robert+Lambert")

# 3. Robert P. Gallant (#7)
save("gallant", "eprint_2010_370.pdf", "https://eprint.iacr.org/2010/370.pdf")
save("gallant", "eprint_gallant.html", "https://eprint.iacr.org/search?q=Robert+Gallant")
save("gallant", "US7844051.pdf", "https://patentimages.storage.googleapis.com/pdfs/US7844051.pdf")
save("gallant", "US7110538.pdf", "https://patentimages.storage.googleapis.com/pdfs/US7110538.pdf")
save("gallant", "uwspace_10012_825.json", "https://uwspace.uwaterloo.ca/server/api/pid/find?id=10012/825")

# 4. Tomas Sander (#4)
save("sander", "US8266439.pdf", "https://patentimages.storage.googleapis.com/pdfs/US8266439.pdf")
save("sander", "eprint_sander.html", "https://eprint.iacr.org/search?q=Tomas+Sander")
save("sander", "icsi_tr_96_055.pdf", "https://www.icsi.berkeley.edu/pubs/techreports/tr-96-055.pdf")
save("sander", "icsi_tr_97_049.pdf", "https://www.icsi.berkeley.edu/pubs/techreports/tr-97-049.pdf")
save("sander", "wb_HPL_2003_110.pdf", "https://web.archive.org/web/20160304/http://www.hpl.hp.com/techreports/2003/HPL-2003-110.pdf", timeout=60)
save("sander", "wb_HPL_2009_119.pdf", "https://web.archive.org/web/20160304/http://www.hpl.hp.com/techreports/2009/HPL-2009-119.pdf", timeout=60)
save("sander", "wb_HPL_2008_192.pdf", "https://web.archive.org/web/20160304/http://www.hpl.hp.com/techreports/2008/HPL-2008-192.pdf", timeout=60)

mpath = os.path.join(OUT, "provenance_manifest_top4.json")
with open(mpath, "w") as f:
    json.dump(manifest, f, indent=2)
print("Saved manifest to", mpath)
