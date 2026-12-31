#!/usr/bin/env python3
"""Cycle 3 primary-source fetch for Ellis Y. (Ying-Kiu) Chi:
1. Direct PDF downloads of US6256641.pdf, US6381617.pdf, US6389431.pdf from patentimages.storage.googleapis.com
2. Strict-prefix Wayback CDX for www.mit.edu/people/eyc/ and web.mit.edu/eyc/ + direct Wayback probes for
   work1.html, name.html, friends.html, pictures.html, leisure.html
3. Download 2007-03-02 Night Snow2.JPG for EXIF metadata inspection
4. Semantic Scholar API & OpenAlex (expanded) check for all Ellis Chi works
"""
import hashlib
import json
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep/cycle3")
OUT.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

manifest = {}

def fetch(fn, url, timeout=45):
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

# 1. Patent PDFs (direct storage, no 503!)
fetch("US6256641.pdf", "https://patentimages.storage.googleapis.com/63/99/e2/869f007a0efe47/US6256641.pdf", timeout=60)
fetch("US6381617.pdf", "https://patentimages.storage.googleapis.com/5c/11/ec/98ad78326cd04b/US6381617.pdf", timeout=60)
fetch("US6389431.pdf", "https://patentimages.storage.googleapis.com/8b/0f/04/df3ff312ea8380/US6389431.pdf", timeout=60)

# 2. Night Snow2.JPG (2007-03-02) from Wayback for EXIF inspection
fetch("wb_2007_night_snow2.jpg", "https://web.archive.org/web/20070302084600id_/http://www.mit.edu:80/people/eyc/pictures/Night%20Snow2.JPG", timeout=60)

# 3. Strict-prefix Wayback CDX (with trailing slash!) + direct Wayback availability probes for subpages
for tag, target in [
    ("cdx_people_eyc_strict", "www.mit.edu/people/eyc/"),
    ("cdx_web_eyc_strict", "web.mit.edu/eyc/"),
]:
    fetch(f"{tag}.json", f"https://web.archive.org/cdx/search/cdx?url={urllib.parse.quote(target)}&matchType=prefix&output=json&limit=200", timeout=45)
    time.sleep(0.6)

# Direct Wayback availability API for each subpage linked in index.html
for sub in ["work1.html", "name.html", "friends.html", "pictures.html", "leisure.html", "resume.html"]:
    for host_tag, base_u in [("web", f"http://web.mit.edu/eyc/www/{sub}"), ("people", f"http://www.mit.edu/people/eyc/{sub}")]:
        avail = fetch(f"avail_{host_tag}_{sub}.json", f"https://archive.org/wayback/available?url={urllib.parse.quote(base_u)}", timeout=20)
        if avail:
            try:
                j = json.loads(avail)
                snap = j.get("archived_snapshots", {}).get("closest", {})
                if snap.get("available") and snap.get("url"):
                    ts = snap.get("timestamp", "")
                    id_url = f"https://web.archive.org/web/{ts}id_/{base_u}"
                    fetch(f"wb_{host_tag}_{sub}", id_url, timeout=30)
            except Exception as e:
                print(f"  avail parse err {sub}: {e}")
        time.sleep(0.3)

# 4. Semantic Scholar & OpenAlex (author detail + works with search)
fetch("s2_ellis_chi.json", "https://api.semanticscholar.org/graph/v1/author/search?query=Ellis+Chi&fields=name,papers.title,papers.year,papers.venue,papers.authors&limit=10", timeout=25)
fetch("openalex_A5009403476_author.json", "https://api.openalex.org/authors/A5009403476", timeout=25)
fetch("openalex_ellis_chi_works_search.json", "https://api.openalex.org/works?search=%22Ellis+Chi%22&per-page=25", timeout=25)

(OUT / "provenance_manifest_cycle3.json").write_text(json.dumps(manifest, indent=2))
print("Done Cycle 3 fetch.")
