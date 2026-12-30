#!/usr/bin/env python3
"""Cycle 1 lead-investigator verification fetch: VLDB 1998 p001.pdf, Berkeley People directory (1999-2001), CMU/Berkeley theses."""
import json
import ssl
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_harkavy_deep/cycle1_verify")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

URLS = {
    "vldb_1998_tygar_p001.pdf": "https://www.vldb.org/conf/1998/p001.pdf",
    "wb_ucb_people_1999.html": "https://web.archive.org/web/199911id_/http://www.cs.berkeley.edu/People/alphabetical.shtml",
    "wb_ucb_people_2000.html": "https://web.archive.org/web/200008id_/http://www.cs.berkeley.edu/People/alphabetical.shtml",
    "wb_ucb_people_2001.html": "https://web.archive.org/web/200106id_/http://www.cs.berkeley.edu/People/alphabetical.shtml",
    "wb_ucb_grad_1999.html": "https://web.archive.org/web/199911id_/http://www.cs.berkeley.edu/People/Graduates/alphabetical.shtml",
    "wb_ucb_grad_2000.html": "https://web.archive.org/web/200008id_/http://www.cs.berkeley.edu/People/Graduates/alphabetical.shtml",
    "wb_andrej_forum2000.html": "https://web.archive.org/web/2001id_/http://www.andrej.com/forum2000/how.html",
    "usenix_sec96_su_tygar.html": "https://www.usenix.org/legacy/publications/library/proceedings/sec96/su.html",
    "bennetyee_home.html": "https://www.bennetyee.org/",
    "bennetyee_pubs.html": "https://www.bennetyee.org/pubs.html",
}

res = {}
for fn, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            data = r.read()
            (OUT / fn).write_bytes(data)
            res[fn] = {"url": u, "final_url": r.geturl(), "status": r.status, "bytes": len(data)}
            print(f"[{r.status}] {fn}: {len(data)} bytes -> {r.geturl()}", flush=True)
    except Exception as e:
        res[fn] = {"url": u, "error": str(e)}
        print(f"[ERR] {fn}: {e}", flush=True)

(OUT / "manifest.json").write_text(json.dumps(res, indent=2))
