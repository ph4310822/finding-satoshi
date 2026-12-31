#!/usr/bin/env python3
"""Download full primary MIT thesis PDFs & CMU USENIX papers for the newly discovered zero-deduction wave (Wave 2)."""
import hashlib
import json
import os
import time
import urllib.parse
import urllib.request

OUT_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_wave2"
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 AcademicAudit/1.0"}

MIT_HANDLES = [
    ("james_robertson", "1721.1/29691"),
    ("william_schneider", "1721.1/80115"),
    ("david_chau_ftpp", "1721.1/36909"),
    ("david_chau_les", "1721.1/87551"),
    ("may_tse", "1721.1/86573"),
    ("melanie_moy", "1721.1/28446"),
    ("jeffrey_cohen", "1721.1/41651"),
]

def fetch(url, timeout=45):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read()

manifest = {"mit": [], "cohen_search": None, "lei_tang": []}

# 1. Also discover Jeffrey Steven Cohen handle via MIT DSpace search API
try:
    q = urllib.parse.quote("FlowerPot anonymous BitTorrent")
    st, data = fetch(f"https://dspace.mit.edu/server/api/discover/search/objects?query={q}&size=5")
    js = json.loads(data.decode("utf-8", errors="replace"))
    objs = js.get("_embedded", {}).get("searchResult", {}).get("_embedded", {}).get("objects", [])
    for o in objs:
        idx = o.get("_embedded", {}).get("indexableObject", {})
        h = idx.get("handle")
        if h:
            MIT_HANDLES.append(("jeffrey_cohen", h))
            manifest["cohen_search"] = h
            print("Discovered Jeffrey Cohen handle:", h)
            break
except Exception as e:
    print("Cohen search err:", e)

# 2. Download MIT DSpace metadata & ORIGINAL PDF bitstreams
for slug, handle in MIT_HANDLES:
    cdir = os.path.join(OUT_DIR, slug)
    os.makedirs(cdir, exist_ok=True)
    rec = {"slug": slug, "handle": handle, "files": []}
    try:
        pid_url = f"https://dspace.mit.edu/server/api/pid/find?id={handle}"
        st, item_bytes = fetch(pid_url)
        item = json.loads(item_bytes.decode("utf-8"))
        uuid = item["uuid"]
        rec["uuid"] = uuid
        with open(os.path.join(cdir, "dspace_item.json"), "wb") as f:
            f.write(item_bytes)
        rec["files"].append({"name": "dspace_item.json", "bytes": len(item_bytes), "sha256": hashlib.sha256(item_bytes).hexdigest()})

        # Fetch bundles
        st, bun_bytes = fetch(f"https://dspace.mit.edu/server/api/core/items/{uuid}/bundles")
        buns = json.loads(bun_bytes.decode("utf-8")).get("_embedded", {}).get("bundles", [])
        orig = next((b for b in buns if b.get("name") == "ORIGINAL"), None)
        if orig:
            buuid = orig["uuid"]
            st, bs_bytes = fetch(f"https://dspace.mit.edu/server/api/core/bundles/{buuid}/bitstreams")
            bitstreams = json.loads(bs_bytes.decode("utf-8")).get("_embedded", {}).get("bitstreams", [])
            for bs in bitstreams:
                bname = bs.get("name", "file.pdf")
                if bname.lower().endswith(".pdf"):
                    content_url = f"https://dspace.mit.edu/server/api/core/bitstreams/{bs['uuid']}/content"
                    st, pdf_bytes = fetch(content_url, timeout=90)
                    out_pdf = os.path.join(cdir, f"thesis_{bname}")
                    with open(out_pdf, "wb") as f:
                        f.write(pdf_bytes)
                    rec["files"].append({
                        "name": os.path.basename(out_pdf),
                        "bytes": len(pdf_bytes),
                        "sha256": hashlib.sha256(pdf_bytes).hexdigest(),
                        "url": content_url,
                    })
                    print(f"[{slug}] Downloaded {os.path.basename(out_pdf)} ({len(pdf_bytes)/1e6:.2f} MB)")
    except Exception as e:
        rec["error"] = str(e)
        print(f"[{slug}] ERROR: {e}")
    manifest["mit"].append(rec)
    time.sleep(0.4)

# 3. Download Lei Tang CMU USENIX 1995/1996 papers
lt_dir = os.path.join(OUT_DIR, "lei_tang")
os.makedirs(lt_dir, exist_ok=True)
LT_URLS = [
    ("usenix_ec95_tang.txt", "https://www.usenix.org/legacy/publications/library/proceedings/ec95/full_papers/tang.txt"),
    ("usenix_ec95_tang.ps", "https://www.usenix.org/legacy/publications/library/proceedings/ec95/full_papers/tang.ps"),
]
for fname, url in LT_URLS:
    rec = {"file": fname, "url": url, "status": None, "bytes": 0}
    try:
        st, data = fetch(url, timeout=30)
        rec["status"] = st
        rec["bytes"] = len(data)
        rec["sha256"] = hashlib.sha256(data).hexdigest()
        with open(os.path.join(lt_dir, fname), "wb") as f:
            f.write(data)
        print(f"[lei_tang] {fname}: status={st} bytes={len(data)}")
    except Exception as e:
        rec["error"] = str(e)
        print(f"[lei_tang] {fname}: err={e}")
    manifest["lei_tang"].append(rec)

mpath = os.path.join(OUT_DIR, "provenance_manifest_wave2.json")
with open(mpath, "w") as f:
    json.dump(manifest, f, indent=2)
print("Saved wave 2 manifest:", mpath)
