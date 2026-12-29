#!/usr/bin/env python3
"""Stage 1b: Enrich raw evidence with zero-429 primary sources:
  1. OpenCitations Meta API -> resolve all 226 pre-2009 citing DOIs (Haber 1991/93/97, Merkle 1980)
  2. Putnam Mathematical Competition official results HTML (1985-1988, 1994-2000 -> 1965-1978 birth cohort!)
  3. IACR ePrint remaining pages (2001-2008, pages 2-5 so we get ALL ~2,800 preprints!)
  4. Official Financial Cryptography (ifca.ai) & PETS (petsymposium.org) & WEIS (econinfosec.org) pages
"""

import datetime
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

USER_AGENT = "FindingSatoshiSupplySideResearch/1.0 (mailto:research@example.org)"
MANIFEST_PATH = os.path.join(RAW_DIR, "provenance_manifest.json")
PROVENANCE = json.load(open(MANIFEST_PATH)) if os.path.exists(MANIFEST_PATH) else []


def fetch_url(url: str, raw_filename: str, delay: float = 0.2, timeout: int = 25):
    out_path = os.path.join(RAW_DIR, raw_filename)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        return open(out_path, "rb").read()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
            status = getattr(resp, "status", 200)
        with open(out_path, "wb") as fh:
            fh.write(data)
        PROVENANCE.append({
            "file": raw_filename,
            "url": url,
            "status": status,
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        })
        time.sleep(delay)
        return data
    except Exception as e:
        PROVENANCE.append({
            "file": raw_filename,
            "url": url,
            "status": f"ERROR: {e}",
            "bytes": 0,
            "sha256": None,
            "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        })
        print(f"  [WARN] {raw_filename}: {e}", file=sys.stderr, flush=True)
        return None


def fetch_opencitations_meta():
    print("=== 1. Resolving 226 COCI pre-2009 citing DOIs via OpenCitations Meta API ===", flush=True)
    dois = set()
    for slug in ("haber1991", "bayer1993", "haber1997", "merkle1980"):
        p = os.path.join(RAW_DIR, f"coci_{slug}.json")
        if not os.path.exists(p):
            continue
        for it in json.load(open(p)):
            cdate = (it.get("creation") or "")[:4]
            cdoi = (it.get("citing") or "").strip()
            if cdate.isdigit() and 1988 <= int(cdate) <= 2008 and cdoi:
                dois.add(cdoi)
    doi_list = sorted(dois)
    print(f"  Unique pre-2009 citing DOIs: {len(doi_list)}", flush=True)
    ok_batches = 0
    for i in range(0, len(doi_list), 10):
        chunk = doi_list[i:i + 10]
        joined = "__".join(f"doi:{urllib.parse.quote(d, safe='')}" for d in chunk)
        url = f"https://opencitations.net/meta/api/v1/metadata/{joined}"
        raw = fetch_url(url, f"ocmeta_batch_{i//10:02d}.json", delay=0.25, timeout=30)
        if raw:
            ok_batches += 1
    print(f"  Resolved batches: {ok_batches}/{(len(doi_list)+9)//10}", flush=True)


def fetch_putnam_results():
    print("=== 2. Fetching Putnam Mathematical Competition results (1985-1988, 1994-2000) ===", flush=True)
    years = [1985, 1986, 1987, 1988, 1994, 1995, 1996, 1997, 1998, 1999, 2000]
    ok = 0
    for y in years:
        url = f"https://kskedlaya.org/putnam-archive/putnam{y}results.html"
        raw = fetch_url(url, f"putnam_{y}.html", delay=0.15)
        if raw:
            ok += 1
    print(f"  Fetched {ok}/{len(years)} Putnam result pages", flush=True)


def fetch_eprint_extra_pages():
    print("=== 3. Fetching remaining IACR ePrint pages (2001-2008) ===", flush=True)
    fetched = 0
    for y in range(2001, 2009):
        p1 = open(os.path.join(RAW_DIR, f"eprint_{y}.html"), errors="replace").read()
        # Check pagination links like ?page=2 or /2004/?page=2 or /2004/2
        page_nums = sorted({int(m) for m in re.findall(r'[?&]page=(\d+)', p1) if int(m) > 1})
        if not page_nums:
            # Check max page if ePrint uses /YYYY?offset=... or similar
            offsets = sorted({int(m) for m in re.findall(r'offset=(\d+)', p1) if int(m) > 0})
            for off in offsets:
                raw = fetch_url(f"https://eprint.iacr.org/{y}/?offset={off}", f"eprint_{y}_off{off}.html", delay=0.15)
                if raw:
                    fetched += 1
        else:
            for pn in page_nums:
                raw = fetch_url(f"https://eprint.iacr.org/{y}/?page={pn}", f"eprint_{y}_p{pn}.html", delay=0.15)
                if raw:
                    fetched += 1
    print(f"  Fetched {fetched} extra ePrint pages", flush=True)


def fetch_official_fc_pet_weis():
    print("=== 4. Fetching official Financial Cryptography (ifca.ai) & PETS (petsymposium.org) & WEIS ===", flush=True)
    # FC 1997-2008 program pages
    fc_urls = [
        ("fc97", "https://ifca.ai/fc97/program.html"),
        ("fc98", "https://ifca.ai/fc98/program.html"),
        ("fc99", "https://ifca.ai/fc99/program.html"),
        ("fc00", "https://ifca.ai/fc00/program.html"),
        ("fc01", "https://ifca.ai/fc01/program.html"),
        ("fc02", "https://ifca.ai/fc02/program.html"),
        ("fc03", "https://ifca.ai/fc03/program.html"),
        ("fc04", "https://ifca.ai/fc04/program.html"),
        ("fc05", "https://ifca.ai/fc05/program.html"),
        ("fc06", "https://ifca.ai/fc06/program.html"),
        ("fc07", "https://ifca.ai/fc07/program.html"),
        ("fc08", "https://ifca.ai/fc08/program.html"),
    ]
    fc_ok = 0
    for slug, u in fc_urls:
        raw = fetch_url(u, f"official_{slug}.html", delay=0.15)
        if raw:
            fc_ok += 1
    print(f"  Official FC program pages: {fc_ok}/{len(fc_urls)}", flush=True)

    # PET/PETS 2000-2008
    pet_ok = 0
    for y in range(2000, 2009):
        raw = fetch_url(f"https://petsymposium.org/{y}/program.php", f"official_pet{y}.html", delay=0.15)
        if not raw:
            raw = fetch_url(f"https://petsymposium.org/{y}/", f"official_pet{y}_idx.html", delay=0.15)
        if raw:
            pet_ok += 1
    print(f"  Official PET/PETS pages: {pet_ok}/9", flush=True)

    # WEIS 2006-2008
    weis_ok = 0
    for y in (2006, 2007, 2008):
        raw = fetch_url(f"http://weis{y}.econinfosec.org/program.html", f"official_weis{y}.html", delay=0.15)
        if not raw:
            raw = fetch_url(f"http://weis{y}.econinfosec.org/", f"official_weis{y}_idx.html", delay=0.15)
        if raw:
            weis_ok += 1
    print(f"  Official WEIS 2006-2008 pages: {weis_ok}/3", flush=True)


def main():
    import socket
    try:
        socket.getaddrinfo("opencitations.net", 443)
    except OSError as e:
        print(f"Network unavailable: {e}", file=sys.stderr)
        sys.exit(1)
    fetch_opencitations_meta()
    fetch_putnam_results()
    fetch_eprint_extra_pages()
    fetch_official_fc_pet_weis()
    with open(MANIFEST_PATH, "w", encoding="utf-8") as fh:
        json.dump(PROVENANCE, fh, indent=2, ensure_ascii=False)
    print("\nStage 1b enrichment complete.", flush=True)


if __name__ == "__main__":
    main()
