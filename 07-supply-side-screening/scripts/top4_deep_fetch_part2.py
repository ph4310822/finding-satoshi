#!/usr/bin/env python3
"""Part 2 fetch: Sander raw Wayback HPL PDFs (id_) & ICSI, Gallant UWSpace PDF & ePrint, Traupman remaining Mahout JIRAs."""
import hashlib
import json
import os
import re
import urllib.parse
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/top4_deep"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/pdf,*/*;q=0.9",
}

def save(sub, fname, url, timeout=45):
    d = os.path.join(OUT, sub)
    os.makedirs(d, exist_ok=True)
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = r.read()
            p = os.path.join(d, fname)
            with open(p, "wb") as f:
                f.write(data)
            print(f"[OK {r.status}] {sub}/{fname}: {len(data):,} bytes ({hashlib.sha256(data).hexdigest()[:12]})", flush=True)
            return data
    except Exception as e:
        print(f"[ERR] {sub}/{fname}: {e}", flush=True)
        return None

# 1. Traupman remaining Mahout JIRAs
for k in ["MAHOUT-641", "MAHOUT-666", "MAHOUT-772"]:
    save("traupman", f"{k.lower().replace('-', '_')}.json", f"https://issues.apache.org/jira/rest/api/2/issue/{k}")

# 2. Gallant UWSpace HTML -> find bitstream PDF & download
uw_html = save("gallant", "uwspace_10012_825.html", "https://uwspace.uwaterloo.ca/handle/10012/825")
if uw_html:
    s = uw_html.decode("utf-8", errors="ignore")
    # Also check DSpace 7 API /items/ link or bitstream link
    links = re.findall(r'href="([^"]*(?:bitstream|pdf|download)[^"]*)"', s, re.I)
    print("  UWSpace links:", links[:8], flush=True)
    for l in links:
        if ".pdf" in l.lower() or "bitstream" in l.lower():
            u = urllib.parse.urljoin("https://uwspace.uwaterloo.ca/handle/10012/825", l)
            save("gallant", "gallant_waterloo_phd_1997.pdf", u, timeout=90)
            break
# Also try UWSpace DSpace 7 REST API item lookup
uw_api = save("gallant", "uwspace_api_pid.json", "https://uwspace.uwaterloo.ca/server/api/pid/find?id=10012/825")
if uw_api:
    try:
        js = json.loads(uw_api.decode("utf-8"))
        uuid = js.get("uuid")
        if uuid:
            buns = save("gallant", "uwspace_bundles.json", f"https://uwspace.uwaterloo.ca/server/api/core/items/{uuid}/bundles")
            if buns:
                for b in json.loads(buns).get("_embedded", {}).get("bundles", []):
                    if b.get("name") == "ORIGINAL":
                        bs = save("gallant", "uwspace_bitstreams.json", f"https://uwspace.uwaterloo.ca/server/api/core/bundles/{b['uuid']}/bitstreams")
                        for bit in json.loads(bs).get("_embedded", {}).get("bitstreams", []):
                            if bit.get("name", "").lower().endswith(".pdf"):
                                save("gallant", f"gallant_{bit['name']}", f"https://uwspace.uwaterloo.ca/server/api/core/bitstreams/{bit['uuid']}/content", timeout=90)
    except Exception as e:
        print("  UWSpace API parse err:", e, flush=True)

# 3. ePrint PDFs (with Chrome UA + Referer!)
for sub, fn, pid in [
    ("gallant", "eprint_2010_370.pdf", "2010/370"),
    ("gallant", "eprint_2004_306.pdf", "2004/306"),
    ("lambert", "eprint_2019_887.pdf", "2019/887"),
    ("sander", "eprint_2016_1144.pdf", "2016/1144"),
]:
    save(sub, fn, f"https://eprint.iacr.org/{pid}.pdf")

# 4. Sander HP Labs RAW Wayback PDFs (using id_ modifier!) & ICSI TRs
save("sander", "raw_HPL_2003_110.pdf", "https://web.archive.org/web/20160304id_/http://www.hpl.hp.com/techreports/2003/HPL-2003-110.pdf", timeout=60)
save("sander", "raw_HPL_2009_119.pdf", "https://web.archive.org/web/20160304id_/http://www.hpl.hp.com/techreports/2009/HPL-2009-119.pdf", timeout=60)
save("sander", "raw_HPL_2008_192.pdf", "https://web.archive.org/web/20160304id_/http://www.hpl.hp.com/techreports/2008/HPL-2008-192.pdf", timeout=60)
save("sander", "icsi_tr_96_055.ps.gz", "https://www.icsi.berkeley.edu/ftp/pub/techreports/1996/tr-96-055.ps.gz")
save("sander", "icsi_tr_97_049.ps.gz", "https://www.icsi.berkeley.edu/ftp/pub/techreports/1997/tr-97-049.ps.gz")
save("sander", "icsi_tr_99_006.ps.gz", "https://www.icsi.berkeley.edu/ftp/pub/techreports/1999/tr-99-006.ps.gz")
