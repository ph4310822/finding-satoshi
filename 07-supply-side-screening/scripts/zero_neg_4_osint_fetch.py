#!/usr/bin/env python3
"""Fetch Wayback Machine & MIT archive OSINT for the 4 zero-deduction candidates."""
import hashlib
import json
import os
import time
import urllib.parse
import urllib.request

OUT_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_4/osint"
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; AcademicResearch/1.0)"}

def re_safe(s):
    return "".join(c if c.isalnum() else "_" for c in s).strip("_")[:60]

def fetch_url(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read()

PROBES = {
    "joseph_figueroa": [
        "web.mit.edu/joesurf/",
        "www.mit.edu/people/joesurf/",
        "forrest.mit.edu/",
        "web.mit.edu/6.857/",
    ],
    "zheng_yang": [
        "web.mit.edu/zyang/",
        "www.pmg.lcs.mit.edu/~zyang/",
        "pmg.lcs.mit.edu/~zyang/",
        "www.pmg.csail.mit.edu/~zyang/",
        "www.lcs.mit.edu/~zyang/",
    ],
    "daniel_stine": [
        "web.mit.edu/dstine/",
        "web.mit.edu/destine/",
        "www.mit.edu/people/dstine/",
        "www.mit.edu/people/destine/",
        "web.mit.edu/stine/",
    ],
    "shih_yu_wang": [
        "web.mit.edu/sywang/",
        "web.mit.edu/shihyu/",
        "www.mit.edu/people/sywang/",
        "scanner-group.mit.edu/",
    ],
}

# Also check MIT News / The Tech directly via available API or direct fetch
DIRECT_URLS = {
    "joseph_figueroa": [
        "https://news.mit.edu/search?keyword=Joseph+Figueroa",
        "https://courses.csail.mit.edu/6.857/1996/",
        "https://web.archive.org/wayback/available?url=web.mit.edu/joesurf/www/",
    ],
    "zheng_yang": [
        "https://web.archive.org/wayback/available?url=www.pmg.lcs.mit.edu/~zyang/",
        "https://web.archive.org/wayback/available?url=web.mit.edu/zyang/www/",
        "https://pmg.csail.mit.edu/bft/",
    ],
    "daniel_stine": [
        "https://web.archive.org/wayback/available?url=web.mit.edu/dstine/www/",
        "https://web.archive.org/wayback/available?url=web.mit.edu/destine/www/",
    ],
    "shih_yu_wang": [
        "https://web.archive.org/wayback/available?url=web.mit.edu/sywang/www/",
        "https://web.archive.org/wayback/available?url=scanner-group.mit.edu/",
    ],
}

manifest = {"cdx": {}, "direct": {}}

for slug, urls in PROBES.items():
    cdir = os.path.join(OUT_DIR, slug)
    os.makedirs(cdir, exist_ok=True)
    manifest["cdx"][slug] = []
    for u in urls:
        cdx_url = (
            "https://web.archive.org/cdx/search/cdx?url="
            + urllib.parse.quote(u, safe="")
            + "&matchType=prefix&output=json&limit=30&fl=timestamp,original,mimetype,statuscode"
        )
        rec = {"prefix": u, "status": None, "rows": 0, "samples": []}
        try:
            st, data = fetch_url(cdx_url)
            rec["status"] = st
            parsed = json.loads(data.decode("utf-8", errors="replace"))
            if len(parsed) > 1:
                rec["rows"] = len(parsed) - 1
                rec["samples"] = parsed[1:12]
                fname = "cdx_" + re_safe(u) + ".json"
                fpath = os.path.join(cdir, fname)
                with open(fpath, "wb") as f:
                    f.write(data)
                rec["file"] = fpath
                rec["sha256"] = hashlib.sha256(data).hexdigest()
        except Exception as e:
            rec["error"] = str(e)
        manifest["cdx"][slug].append(rec)
        print(f"[CDX {slug}] {u} -> st={rec['status']} rows={rec['rows']} err={rec.get('error')}")
        time.sleep(0.8)

for slug, urls in DIRECT_URLS.items():
    cdir = os.path.join(OUT_DIR, slug)
    os.makedirs(cdir, exist_ok=True)
    manifest["direct"][slug] = []
    for u in urls:
        rec = {"url": u, "status": None, "size": 0}
        try:
            st, data = fetch_url(u)
            rec["status"] = st
            rec["size"] = len(data)
            fname = "direct_" + re_safe(u) + ".txt"
            fpath = os.path.join(cdir, fname)
            with open(fpath, "wb") as f:
                f.write(data)
            rec["file"] = fpath
            rec["sha256"] = hashlib.sha256(data).hexdigest()
        except Exception as e:
            rec["error"] = str(e)
        manifest["direct"][slug].append(rec)
        print(f"[DIRECT {slug}] {u} -> st={rec['status']} size={rec['size']} err={rec.get('error')}")
        time.sleep(0.5)

mpath = os.path.join(OUT_DIR, "osint_manifest.json")
with open(mpath, "w") as f:
    json.dump(manifest, f, indent=2)
print("Saved manifest to", mpath)
