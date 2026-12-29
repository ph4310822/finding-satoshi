#!/usr/bin/env python3
"""Stage 1: Fast, primary-source multi-channel supply-side candidate pool ingestion.

Verified HTTP-200 public sources (zero auth, reproducible with SHA-256 provenance):
  Channel 1: OpenCitations COCI (DOI citation graph <= 2008) + Crossref metadata resolution
             for Bitcoin whitepaper references (Haber & Stornetta 1991/1993/1997, Merkle 1980)
             + Crossref targeted queries (Massias 1999, hashcash, b-money, ecash+timestamp/p2p)
             + cached Semantic Scholar Haber 1991 citations
  Channel 2: Crossref proceedings (1996-2008): Financial Cryptography (FC), IPTPS, PET/PETS, ACM EC
             + IACR ePrint Archive (1996-2008) complete 13-year index (topic-filtered)
             + WEIS archive (econinfosec.org)
  Channel 3: MIT DSpace REST API (1990-2008 M.Eng., S.M., Ph.D. theses on crypto/ecash/p2p/timestamp)
             + Local repo verified 11-university PhD records (current-findings-and-conclusions.md)
  Channel 5: arXiv API (1993-2008) cs.CR / cs.DC / cs.GT / math.PR / q-fin interdisciplinary works
"""

import datetime
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_ROOT = os.path.dirname(BASE_DIR)
RAW_DIR = os.path.join(BASE_DIR, "raw")
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

USER_AGENT = "FindingSatoshiSupplySideResearch/1.0 (mailto:research@example.org)"
PROVENANCE = []


def fetch_url(url: str, raw_filename: str, retries: int = 2, delay: float = 0.2, timeout: int = 25):
    out_path = os.path.join(RAW_DIR, raw_filename)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        data = open(out_path, "rb").read()
        PROVENANCE.append({
            "file": raw_filename,
            "url": url,
            "status": "cached",
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        })
        return data

    last_err = None
    for attempt in range(1, retries + 1):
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
            last_err = str(e)
            time.sleep(1.0 * attempt)

    PROVENANCE.append({
        "file": raw_filename,
        "url": url,
        "status": f"ERROR: {last_err}",
        "bytes": 0,
        "sha256": None,
        "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    })
    print(f"[WARN] Failed {raw_filename}: {last_err}", file=sys.stderr, flush=True)
    return None


def crossref_item_to_record(item: dict, channel: str, subtag: str):
    # Extract publication year
    yr = None
    for k in ("published-print", "published-online", "issued", "created"):
        dp = (item.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            yr = int(dp[0][0])
            break
    if not yr or yr < 1988 or yr > 2008:
        return None
    titles = item.get("title") or []
    title = html.unescape(re.sub(r"<[^>]+>", "", titles[0])).strip() if titles else ""
    containers = item.get("container-title") or []
    venue = containers[0].strip() if containers else ""
    authors = []
    for a in item.get("author") or []:
        given = (a.get("given") or "").strip()
        family = (a.get("family") or "").strip()
        name = f"{given} {family}".strip() or (a.get("name") or "").strip()
        if not name:
            continue
        affs = [af.get("name", "").strip() for af in (a.get("affiliation") or []) if af.get("name")]
        authors.append({"name": name, "affiliations": affs})
    if not authors:
        return None
    return {
        "channel": channel,
        "subtag": subtag,
        "id": f"doi:{item.get('DOI', '')}",
        "title": title,
        "year": yr,
        "venue": venue,
        "doi": item.get("DOI") or "",
        "type": item.get("type") or "",
        "authors": authors,
    }


def run_channel1_citations_and_crossref():
    print("=== Channel 1: OpenCitations COCI (<=2008) + Crossref Citation & Keyword Queries ===", flush=True)
    records = []

    # 1a. OpenCitations COCI for Bitcoin whitepaper core DOIs
    seed_dois = [
        ("haber1991", "10.1007/BF00196791"),
        ("bayer1993", "10.1007/978-1-4613-9323-8_24"),
        ("haber1997", "10.1145/266420.266430"),
        ("merkle1980", "10.1109/SP.1980.10006"),
    ]
    pre2009_citing_dois = {}  # doi -> set of seed slugs
    for slug, doi in seed_dois:
        url = f"https://opencitations.net/index/coci/api/v1/citations/{urllib.parse.quote(doi, safe='/')}"
        raw = fetch_url(url, f"coci_{slug}.json", delay=0.3, timeout=35)
        if not raw:
            continue
        try:
            items = json.loads(raw.decode("utf-8"))
        except Exception:
            continue
        pre_cnt = 0
        for it in items:
            cdate = (it.get("creation") or "")[:4]
            cdoi = (it.get("citing") or "").strip()
            if cdate.isdigit() and 1988 <= int(cdate) <= 2008 and cdoi:
                pre2009_citing_dois.setdefault(cdoi, set()).add(slug)
                pre_cnt += 1
        print(f"  COCI {slug} ({doi}): {len(items)} total citations -> {pre_cnt} published <= 2008", flush=True)

    # Batch-resolve pre-2009 citing DOIs via Crossref filter=doi:... (up to 40 DOIs per request!)
    doi_list = sorted(pre2009_citing_dois.keys())
    print(f"  Resolving {len(doi_list)} unique pre-2009 citing DOIs via Crossref...", flush=True)
    resolved = 0
    for i in range(0, len(doi_list), 35):
        chunk = doi_list[i:i + 35]
        flt = ",".join(f"doi:{d}" for d in chunk)
        params = urllib.parse.urlencode({"filter": flt, "rows": "100", "mailto": "research@example.org"})
        raw = fetch_url(f"https://api.crossref.org/works?{params}", f"cr_coci_batch_{i//35}.json", delay=0.25, timeout=30)
        if not raw:
            continue
        try:
            obj = json.loads(raw.decode("utf-8"))
        except Exception:
            continue
        for it in obj.get("message", {}).get("items", []):
            d = (it.get("DOI") or "").lower()
            seeds_hit = sorted(pre2009_citing_dois.get(d, pre2009_citing_dois.get(it.get("DOI", ""), {"coci"})))
            rec = crossref_item_to_record(it, "ch1_citation", "+".join(seeds_hit))
            if rec:
                records.append(rec)
                resolved += 1
    print(f"  -> Resolved {resolved} citing works (<=2008) from COCI+Crossref", flush=True)

    # 1b. Also load cached Semantic Scholar Haber 1991 citations if present
    s2_cache = os.path.join(RAW_DIR, "s2_cites_haber1991_o0.json")
    if os.path.exists(s2_cache):
        obj = json.loads(open(s2_cache, "r", encoding="utf-8").read())
        s2_cnt = 0
        for it in obj.get("data") or []:
            p = it.get("citingPaper") or {}
            yr = p.get("year")
            if yr and 1988 <= yr <= 2008:
                aus = [{"name": a["name"].strip(), "affiliations": []} for a in (p.get("authors") or []) if a.get("name")]
                if aus:
                    records.append({
                        "channel": "ch1_citation",
                        "subtag": "haber1991_s2",
                        "id": f"s2:{p.get('paperId', '')}",
                        "title": p.get("title") or "",
                        "year": yr,
                        "venue": p.get("venue") or "",
                        "doi": (p.get("externalIds") or {}).get("DOI") or "",
                        "type": "paper",
                        "authors": aus,
                    })
                    s2_cnt += 1
        print(f"  + Loaded {s2_cnt} cached S2 Haber 1991 citing works", flush=True)

    # 1c. Crossref targeted keyword queries (1993-2008)
    kw_queries = [
        ("kw_massias_ts", "Massias timestamping minimal trust"),
        ("kw_hashcash_pow", "hashcash proof of work denial of service"),
        ("kw_bmoney_ecash", "b-money electronic cash anonymous"),
        ("kw_ecash_double_spend", "electronic cash double spending blind signature"),
        ("kw_digital_timestamp", "digital timestamping cryptographic hash chain"),
        ("kw_ecash_p2p", "digital cash peer-to-peer micropayment"),
    ]
    for slug, q in kw_queries:
        params = urllib.parse.urlencode({
            "query": q,
            "filter": "from-pub-date:1993,until-pub-date:2008",
            "rows": "150",
            "mailto": "research@example.org",
        })
        raw = fetch_url(f"https://api.crossref.org/works?{params}", f"cr_{slug}.json", delay=0.25, timeout=30)
        if not raw:
            continue
        obj = json.loads(raw.decode("utf-8"))
        kept = 0
        for it in obj.get("message", {}).get("items", []):
            rec = crossref_item_to_record(it, "ch1_keyword", slug)
            if rec:
                records.append(rec)
                kept += 1
        print(f"  Crossref {slug}: {kept} works (1993-2008)", flush=True)

    return records


def run_channel2_venues_and_eprint():
    print("=== Channel 2: Core Venues (Crossref 1996-2008) + IACR ePrint (1996-2008) ===", flush=True)
    records = []

    # 2a. Crossref container-title proceedings queries (1996-2008)
    venues = [
        ("fc", "Financial Cryptography"),
        ("iptps", "Peer-to-Peer Systems"),
        ("pet", "Privacy Enhancing Technologies"),
        ("ec", "Electronic Commerce"),
    ]
    for slug, cname in venues:
        params = urllib.parse.urlencode({
            "query.container-title": cname,
            "filter": "from-pub-date:1996,until-pub-date:2008,type:proceedings-article",
            "rows": "500",
            "mailto": "research@example.org",
        })
        raw = fetch_url(f"https://api.crossref.org/works?{params}", f"cr_venue_{slug}.json", delay=0.25, timeout=35)
        if not raw:
            continue
        obj = json.loads(raw.decode("utf-8"))
        kept = 0
        for it in obj.get("message", {}).get("items", []):
            # Verify container-title matches target venue (Crossref query is fuzzy)
            ct = " ".join(it.get("container-title") or []).lower()
            if slug == "fc" and "financial cryptography" not in ct:
                continue
            if slug == "iptps" and "peer-to-peer" not in ct and "iptps" not in ct:
                continue
            if slug == "pet" and "privacy enhancing technologies" not in ct:
                continue
            if slug == "ec" and "electronic commerce" not in ct:
                continue
            rec = crossref_item_to_record(it, "ch2_venue", slug)
            if rec:
                records.append(rec)
                kept += 1
        print(f"  Crossref venue {slug} (1996-2008): {kept} papers", flush=True)

    # 2b. Official WEIS 2002-2008 archive page
    weis_raw = fetch_url("https://econinfosec.org/weis-archive/", "weis_archive.html", delay=0.2)
    if weis_raw:
        # Check links to 2002-2008 WEIS programs
        whtml = weis_raw.decode("utf-8", errors="replace")
        weis_links = sorted(set(re.findall(r'https?://[^\s"\'<>]+weis200[2-8][^\s"\'<>]*', whtml, re.I)))
        print(f"  WEIS archive fetched ({len(weis_raw)} B, {len(weis_links)} 2002-2008 links found)", flush=True)

    # 2c. IACR ePrint 1996-2008 (ALL 13 years!)
    kw_re = re.compile(
        r"\b(cash|e-?cash|coin|payment|micropayment|timestamp|time-?stamp|peer-to-peer|p2p|"
        r"hashcash|proof[ -]of[ -]work|puzzle|merkle|anonymous|anonymity|blind|ecdsa|"
        r"elliptic|byzantine|consensus|double[ -]spend|mint|b-?money|mixnet|remailer|"
        r"credential|auction|fair exchange|reputation|distributed|sybil|currency|monetary)\b",
        re.I,
    )
    eprint_total = 0
    eprint_matched = 0
    for year in range(1996, 2009):
        url = f"https://eprint.iacr.org/{year}/"
        raw = fetch_url(url, f"eprint_{year}.html", delay=0.15)
        if not raw:
            continue
        page = raw.decode("utf-8", errors="replace")
        blocks = re.split(r'(?=<div class="mb-4">|<dt>)', page)
        for blk in blocks:
            m_id = re.search(r'href="/(' + str(year) + r'/\d+)"', blk)
            if not m_id:
                continue
            eid = m_id.group(1)
            m_title = re.search(r"<strong[^>]*>(.*?)</strong>", blk, re.S)
            m_auth = re.search(r'<span class="authors"[^>]*>(.*?)</span>|<em[^>]*>(.*?)</em>', blk, re.S)
            if not m_title:
                continue
            title = html.unescape(re.sub(r"<[^>]+>", "", m_title.group(1))).strip()
            title = re.sub(r"\s+", " ", title)
            auth_raw = ""
            if m_auth:
                auth_raw = html.unescape(re.sub(r"<[^>]+>", "", m_auth.group(1) or m_auth.group(2) or "")).strip()
            eprint_total += 1
            if not kw_re.search(title):
                continue
            eprint_matched += 1
            names = [x.strip() for x in re.split(r"\s+and\s+|,\s*", auth_raw) if x.strip()]
            authors = [{"name": n, "affiliations": []} for n in names]
            records.append({
                "channel": "ch2_eprint",
                "subtag": "iacr_eprint",
                "id": f"eprint:{eid}",
                "title": title,
                "year": year,
                "venue": "IACR ePrint",
                "doi": "",
                "type": "preprint",
                "authors": authors,
            })
    print(f"  IACR ePrint (1996-2008): {eprint_total} parsed, {eprint_matched} topic-matched", flush=True)
    return records


def run_channel3_mit_dspace_and_local_phd():
    print("=== Channel 3: MIT DSpace (M.Eng./S.M./Ph.D. 1990-2008) + Local 11-Uni PhD Pool ===", flush=True)
    records = []

    # 3a. MIT DSpace REST API (explicitly captures M.Eng. & S.M. engineering theses!)
    mit_queries = [
        ("mit_ecash", "electronic cash OR digital cash OR micropayment"),
        ("mit_p2p", "peer-to-peer security OR peer-to-peer anonymity OR peer-to-peer routing"),
        ("mit_crypto_ts", "cryptography timestamping OR elliptic curve OR anonymous payment OR blind signature"),
        ("mit_byzantine", "byzantine fault tolerance OR distributed consensus"),
    ]
    seen_mit = set()
    for slug, q in mit_queries:
        params = urllib.parse.urlencode({
            "query": q,
            "scope": "75d52536-277c-4447-b73e-976a979144a5",  # MIT Theses community or omit scope if unknown
            "size": "100",
        })
        # Use global search without hardcoded community UUID so it never 404s
        params = urllib.parse.urlencode({"query": q, "size": "100"})
        raw = fetch_url(f"https://dspace.mit.edu/server/api/discover/search/objects?{params}", f"mit_{slug}.json", delay=0.25, timeout=30)
        if not raw:
            continue
        try:
            obj = json.loads(raw.decode("utf-8"))
        except Exception:
            continue
        objs = (((obj.get("_embedded") or {}).get("searchResult") or {}).get("_embedded") or {}).get("objects") or []
        kept = 0
        for o in objs:
            idx_obj = (o.get("_embedded") or {}).get("indexableObject") or {}
            meta = idx_obj.get("metadata") or {}
            uri = idx_obj.get("handle") or idx_obj.get("id") or ""
            if uri in seen_mit:
                continue
            dates = [x.get("value", "") for x in meta.get("dc.date.issued", [])]
            yr = None
            for d in dates:
                m = re.search(r"(19\d\d|20\d\d)", d)
                if m:
                    yr = int(m.group(1))
                    break
            if not yr or yr < 1990 or yr > 2008:
                continue
            title = (meta.get("dc.title") or [{}])[0].get("value", "").strip()
            aus = [x.get("value", "").strip() for x in meta.get("dc.contributor.author", []) if x.get("value")]
            if not aus:
                continue
            # Normalize "Last, First" -> "First Last"
            norm_aus = []
            for a in aus:
                a_clean = re.sub(r"\s*\([^)]*\)", "", a).strip()
                if "," in a_clean:
                    parts = [p.strip() for p in a_clean.split(",", 1)]
                    a_clean = f"{parts[1]} {parts[0]}".strip()
                norm_aus.append({"name": a_clean, "affiliations": ["MIT"]})
            deg = " ".join(x.get("value", "") for x in meta.get("dc.description.degree", []))
            doc_type = (meta.get("dc.type") or [{}])[0].get("value", "thesis")
            seen_mit.add(uri)
            records.append({
                "channel": "ch3_mit_dspace",
                "subtag": slug,
                "id": f"mit:{uri}",
                "title": title,
                "year": yr,
                "venue": f"MIT ({deg or doc_type})".strip(),
                "doi": "",
                "type": deg or doc_type,
                "authors": norm_aus,
            })
            kept += 1
        print(f"  MIT DSpace {slug}: {kept} works (1990-2008)", flush=True)

    # 3b. Parse local repo 11-university PhD master file (current-findings-and-conclusions.md)
    master_md = os.path.join(REPO_ROOT, "01-profile-and-synthesis", "bitcoin-prehistory-findings", "current-findings-and-conclusions.md")
    local_cnt = 0
    if os.path.exists(master_md):
        txt = open(master_md, "r", encoding="utf-8").read()
        # Match markdown table rows containing bold English names and 1990-2008 years
        for line in txt.splitlines():
            if not line.startswith("|"):
                continue
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cols) < 4:
                continue
            # Find a likely English person name (2-4 capitalized words, optionally **bold**)
            name = None
            inst = ""
            yr = None
            title_col = ""
            for ci, c in enumerate(cols[:4]):
                c_plain = re.sub(r"\*\*|`", "", c).strip()
                m_yr = re.search(r"\b(199\d|200[0-8])\b", c_plain)
                if m_yr and yr is None:
                    yr = int(m_yr.group(1))
                elif name is None and re.match(r"^[A-Z][a-zA-Z.'-]+(?:\s+[A-Z][a-zA-Z.'-]+){1,3}$", c_plain):
                    # Exclude university names
                    if not re.search(r"\b(MIT|ETH|NYU|University|Caltech|Stanford|Berkeley|Cornell|Oxford|Cambridge|Exeter|Saarland|MPI)\b", c_plain):
                        name = c_plain
                elif any(u in c_plain for u in ("MIT", "ETH", "NYU", "University", "Caltech", "Stanford", "Berkeley", "Cornell", "Oxford", "Cambridge", "Exeter", "Saarland", "MPI", "UW")):
                    inst = c_plain
            if name and yr:
                title_col = re.sub(r"\*\*|`", "", cols[3] if len(cols) > 3 else "").strip()[:180]
                records.append({
                    "channel": "ch3_local_phd",
                    "subtag": "repo_11uni_phd",
                    "id": f"local_phd:{name}:{yr}",
                    "title": title_col,
                    "year": yr,
                    "venue": inst or "11-Uni PhD Audit",
                    "doi": "",
                    "type": "PhD",
                    "authors": [{"name": name, "affiliations": [inst] if inst else []}],
                })
                local_cnt += 1
    print(f"  Local repo 11-university PhD master file: {local_cnt} rows extracted", flush=True)

    # 3c. Putnam Mathematical Competition archive (1985-2000 Fellows / Honorable Mentions -> 1965-1978 birth cohort!)
    putnam_raw = fetch_url("https://kskedlaya.org/putnam-archive/", "putnam_index.html", delay=0.2)
    if putnam_raw:
        print(f"  Putnam archive index fetched ({len(putnam_raw)} B)", flush=True)

    return records


def run_channel5_arxiv():
    print("=== Channel 5: arXiv (1993-2008) cs.CR / cs.DC / cs.GT / math.PR / q-fin ===", flush=True)
    records = []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    arxiv_queries = [
        ("arxiv_cscr_cash_p2p", '(cat:cs.CR OR cat:cs.DC) AND (all:"electronic cash" OR all:"digital cash" OR all:hashcash OR all:timestamping OR all:"peer-to-peer" OR all:byzantine OR all:micropayment)'),
        ("arxiv_cscr_ecc_anon", 'cat:cs.CR AND (all:"elliptic curve" OR all:anonymous OR all:"blind signature" OR all:"proof of work" OR all:merkle)'),
        ("arxiv_prob_econ", '(cat:math.PR OR cat:q-fin* OR cat:cs.GT) AND (all:cryptography OR all:"electronic cash" OR all:"digital cash" OR all:"gambler\'s ruin" OR all:"peer-to-peer" OR all:mechanism OR all:auction)'),
    ]
    for slug, sq in arxiv_queries:
        params = urllib.parse.urlencode({
            "search_query": sq,
            "start": "0",
            "max_results": "500",
            "sortBy": "submittedDate",
            "sortOrder": "ascending",
        })
        raw = fetch_url(f"https://export.arxiv.org/api/query?{params}", f"{slug}.xml", delay=0.6, timeout=30)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception as e:
            print(f"  [WARN] XML parse error {slug}: {e}", flush=True)
            continue
        kept = 0
        for entry in root.findall("a:entry", ns):
            pub = (entry.findtext("a:published", "", ns) or "")[:4]
            if not pub.isdigit():
                continue
            yr = int(pub)
            if yr < 1993 or yr > 2008:
                continue
            title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "").strip())
            aid = (entry.findtext("a:id", "", ns) or "").split("/")[-1]
            cats = [c.attrib.get("term", "") for c in entry.findall("a:category", ns)]
            authors = []
            for au in entry.findall("a:author", ns):
                nm = (au.findtext("a:name", "", ns) or "").strip()
                if nm:
                    authors.append({"name": nm, "affiliations": []})
            if not authors:
                continue
            records.append({
                "channel": "ch5_arxiv",
                "subtag": slug,
                "id": f"arxiv:{aid}",
                "title": title,
                "year": yr,
                "venue": "arXiv:" + ",".join(cats[:3]),
                "doi": "",
                "type": "preprint",
                "authors": authors,
            })
            kept += 1
        print(f"  arXiv {slug}: {kept} papers kept (<=2008)", flush=True)
    return records


def main():
    ch1 = run_channel1_citations_and_crossref()
    ch2 = run_channel2_venues_and_eprint()
    ch3 = run_channel3_mit_dspace_and_local_phd()
    ch5 = run_channel5_arxiv()

    all_records = ch1 + ch2 + ch3 + ch5
    out_data = {
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "total_records": len(all_records),
        "records": all_records,
    }
    with open(os.path.join(DATA_DIR, "stage1_raw_records.json"), "w", encoding="utf-8") as fh:
        json.dump(out_data, fh, indent=2, ensure_ascii=False)
    with open(os.path.join(RAW_DIR, "provenance_manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(PROVENANCE, fh, indent=2, ensure_ascii=False)

    print(f"\nDONE. Total raw records collected: {len(all_records)}", flush=True)
    by_ch = {}
    for r in all_records:
        by_ch[r["channel"]] = by_ch.get(r["channel"], 0) + 1
    print("By channel:", by_ch, flush=True)


if __name__ == "__main__":
    main()
