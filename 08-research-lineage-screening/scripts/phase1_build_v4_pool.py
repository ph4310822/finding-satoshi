#!/usr/bin/env python3
"""
Phase 1: Build V4 Research-Lineage Master Pool across 4 new upstream channels (1994-2008):
  - Channel A: Corporate & National Research Labs (MSR Cambridge/Redmond, HP Labs, IBM Research,
               Bell Labs/AT&T, Xerox PARC, SRI, RSA/MITRE/Sandia)
  - Channel B: UK/NA Applied Security, Crypto, EE & Applied Math Strongholds (RHUL, Bristol,
               Waterloo, Purdue, Johns Hopkins, Georgia Tech, Imperial, Edinburgh, UT Austin, UMich, UCSD, UMD)
  - Channel C: Core BFT Consensus & Systems Security Venues (PODC, DISC, DSN, USENIX Security,
               IEEE S&P, ACM CCS, NDSS, ESORICS, ACSAC, SAC, CT-RSA)
  - Channel D: High-Specificity Cross-Disciplinary Primitives (Byzantine/Timestamp/Merkle/E-Cash x
               Incentive/Probability/Feller/C++/Windows/ECC)

Uses OpenAlex Works API (cursor/page pagination, polite pool) + DBLP venue queries.
Saves raw JSON snapshots, SHA-256 manifest, and deduplicated author CSV.
"""
import csv
import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request
from collections import defaultdict

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
os.makedirs(f"{BASE}/raw/phase1", exist_ok=True)
os.makedirs(f"{BASE}/data", exist_ok=True)

HEADERS = {"User-Agent": "satoshi-v4-pool/1.0 (mailto:research@satoshi-audit.org)"}

NON_WEST_CC = {"CN", "JP", "KR", "TW", "HK", "SG", "AU", "NZ", "IN", "VN", "TH", "MY", "ID", "IR", "PK", "TR", "SA", "AE", "OM", "EG", "ZA", "BR", "AR", "CL", "MX", "RU", "UA", "BY"}
PRIMARY_WEST_CC = {"US", "GB", "CA", "IE"}
WEST_CC = PRIMARY_WEST_CC | {"CH", "DE", "FR", "NL", "BE", "AT", "SE", "NO", "DK", "FI", "IT", "ES", "PT", "LU", "IL"}

# Core OpenAlex Institution IDs (verified standard ROR-mapped IDs, also dynamically verified if needed)
LAB_SEARCH_NAMES = [
    ("MSR_US", "Microsoft Research (United States)", "US"),
    ("MSR_UK", "Microsoft Research (United Kingdom)", "GB"),
    ("HP_LABS", "Hewlett-Packard (United States)", "US"),
    ("HP_UK", "Hewlett-Packard (United Kingdom)", "GB"),
    ("IBM_RES", "IBM Research - Thomas J. Watson Research Center", "US"),
    ("IBM_ALM", "IBM Research - Almaden", "US"),
    ("BELL_LABS", "Bell Labs", "US"),
    ("ATT_LABS", "AT&T (United States)", "US"),
    ("PARC", "Palo Alto Research Center", "US"),
    ("SRI", "SRI International", "US"),
    ("MITRE", "Mitre (United States)", "US"),
    ("SANDIA", "Sandia National Laboratories", "US"),
]

STRONGHOLD_UNIVS = [
    ("RHUL", "Royal Holloway University of London", "GB"),
    ("BRISTOL", "University of Bristol", "GB"),
    ("WATERLOO", "University of Waterloo", "CA"),
    ("PURDUE", "Purdue University West Lafayette", "US"),
    ("JHU", "Johns Hopkins University", "US"),
    ("GATECH", "Georgia Institute of Technology", "US"),
    ("IMPERIAL", "Imperial College London", "GB"),
    ("EDINBURGH", "University of Edinburgh", "GB"),
    ("UT_AUSTIN", "The University of Texas at Austin", "US"),
    ("UMICH", "University of Michigan", "US"),
    ("UCSD", "University of California, San Diego", "US"),
    ("UMD", "University of Maryland, College Park", "US"),
    ("WISC", "University of Wisconsin–Madison", "US"),
    ("UCL", "University College London", "GB"),
]

# Channel C venue search queries (1995-2008) via OpenAlex search/sources
VENUE_QUERIES = [
    ("PODC", "Symposium on Principles of Distributed Computing"),
    ("USENIX_SEC", "USENIX Security Symposium"),
    ("IEEE_SP", "IEEE Symposium on Security and Privacy"),
    ("ACM_CCS", "Computer and Communications Security"),
    ("NDSS", "Network and Distributed System Security Symposium"),
    ("DSN", "Dependable Systems and Networks"),
    ("ESORICS", "European Symposium on Research in Computer Security"),
    ("SAC", "Selected Areas in Cryptography"),
]

# Channel D cross-disciplinary primitive queries (1994-2008)
PRIMITIVE_QUERIES = [
    ("D1_ECASH_PROTO", "electronic cash OR digital cash OR micropayment prototype OR implementation"),
    ("D2_BYZANTINE_INC", "byzantine consensus OR byzantine fault tolerant incentive OR economic OR sybil"),
    ("D3_TIMESTAMP_MERKLE", "timestamping OR time-stamping merkle OR hash chain OR hash tree"),
    ("D4_POW_PUZZLE", "\"proof of work\" OR \"client puzzle\" OR hashcash cryptographic"),
    ("D5_ECC_IMPL", "elliptic curve cryptography C++ OR OpenSSL OR implementation OR Koblitz"),
    ("D6_P2P_SYBIL_ECON", "peer-to-peer sybil OR reputation incentive OR scrip OR currency"),
    ("D7_FELLER_PROB_SEC", "\"gambler's ruin\" OR \"random walk\" OR poisson cryptographic OR byzantine OR consensus"),
    ("D8_ANON_PAY_WIN", "anonymous payment OR blind signature Windows OR C++ OR distributed"),
]

TOPIC_FILTER_Q = "cryptography OR \"electronic cash\" OR \"digital cash\" OR micropayment OR timestamp OR merkle OR byzantine OR consensus OR \"peer-to-peer\" OR sybil OR \"proof of work\" OR \"client puzzle\" OR \"elliptic curve\" OR anonymity OR \"digital signature\""

BIO_NOISE_RE = re.compile(r"\b(bacteria|quorum.?sensing|vibrio|pseudomonas|biofilm|gene|protein|neuron|cancer|clinical|patient|byzantine empire|constantinople|ottoman|archaeolog|medieval|theology)\b", re.I)


def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
    return json.loads(raw.decode("utf-8", errors="replace")), raw


def resolve_institution_id(name, cc):
    q = urllib.parse.quote(name)
    url = f"https://api.openalex.org/institutions?search={q}&per-page=5"
    try:
        data, _ = fetch_json(url)
        for item in data.get("results", []):
            if item.get("country_code") == cc:
                return item["id"].split("/")[-1], item.get("display_name", name)
        if data.get("results"):
            item = data["results"][0]
            return item["id"].split("/")[-1], item.get("display_name", name)
    except Exception as e:
        print(f"  WARN resolve inst {name}: {e}")
    return None, name


def resolve_source_id(name):
    q = urllib.parse.quote(name)
    url = f"https://api.openalex.org/sources?search={q}&per-page=5"
    try:
        data, _ = fetch_json(url)
        if data.get("results"):
            item = data["results"][0]
            return item["id"].split("/")[-1], item.get("display_name", name)
    except Exception as e:
        print(f"  WARN resolve source {name}: {e}")
    return None, name


def fetch_works_pages(filter_str, search_str=None, max_pages=3, per_page=100, tag=""):
    works = []
    for page in range(1, max_pages + 1):
        params = {
            "filter": filter_str,
            "per-page": str(per_page),
            "page": str(page),
            "sort": "cited_by_count:desc",
            "select": "id,title,publication_year,cited_by_count,authorships,open_access,primary_location,type",
        }
        if search_str:
            params["search"] = search_str
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        try:
            data, _ = fetch_json(url)
            res = data.get("results", [])
            if not res:
                break
            works.extend(res)
            if len(res) < per_page:
                break
        except Exception as e:
            print(f"  WARN fetch {tag} p{page}: {e}")
            break
        time.sleep(0.12)
    return works


def normalize_name(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def is_full_name(s):
    parts = [p for p in re.split(r"[\s.]+", (s or "").strip()) if p]
    if len(parts) < 2:
        return False
    if len(parts[0]) == 1 and len(parts) == 2:
        return False
    return True


def main():
    sha_manifest = {}
    authors = {}  # key -> record

    def ingest_works(works, channel_label, subtag):
        added_w = 0
        for w in works:
            title = (w.get("title") or "").strip()
            if not title or BIO_NOISE_RE.search(title):
                continue
            yr = w.get("publication_year") or 0
            if yr < 1990 or yr > 2008:
                continue
            oa_url = ""
            oa_info = w.get("open_access") or {}
            if oa_info.get("oa_url"):
                oa_url = oa_info["oa_url"]
            elif (w.get("primary_location") or {}).get("pdf_url"):
                oa_url = w["primary_location"]["pdf_url"]
            cites = w.get("cited_by_count") or 0
            added_w += 1

            for auth in w.get("authorships", []):
                a = auth.get("author") or {}
                aid = (a.get("id") or "").split("/")[-1]
                dname = (a.get("display_name") or "").strip()
                if not dname or not is_full_name(dname):
                    continue
                key = aid if aid else normalize_name(dname)

                ccs = set(auth.get("countries") or [])
                inst_names = set()
                for inst in auth.get("institutions") or []:
                    if inst.get("display_name"):
                        inst_names.add(inst["display_name"])
                    if inst.get("country_code"):
                        ccs.add(inst["country_code"])

                if key not in authors:
                    authors[key] = {
                        "oa_id": aid,
                        "display_name": dname,
                        "canonical_name": normalize_name(dname),
                        "channels": set(),
                        "subtags": set(),
                        "countries": set(),
                        "institutions": set(),
                        "years": [],
                        "work_ids": set(),
                        "titles": [],
                        "oa_urls": [],
                        "citations_sum": 0,
                    }
                rec = authors[key]
                rec["channels"].add(channel_label)
                rec["subtags"].add(subtag)
                rec["countries"].update(ccs)
                rec["institutions"].update(inst_names)
                wid = w.get("id", title)
                if wid not in rec["work_ids"]:
                    rec["work_ids"].add(wid)
                    rec["years"].append(yr)
                    rec["citations_sum"] += cites
                    if len(rec["titles"]) < 8:
                        rec["titles"].append(f"[{yr}] {title}")
                    if oa_url and len(rec["oa_urls"]) < 5:
                        rec["oa_urls"].append(f"{yr}|{oa_url}")
        return added_w

    # --- Channel A: Research Labs ---
    print("=== Channel A: Corporate & National Research Labs (1994-2008) ===")
    lab_raw = {}
    for code, name, cc in LAB_SEARCH_NAMES:
        iid, resolved = resolve_institution_id(name, cc)
        if not iid:
            continue
        fstr = f"authorships.institutions.id:{iid},publication_year:1994-2008"
        wks = fetch_works_pages(fstr, search_str=TOPIC_FILTER_Q, max_pages=2, per_page=100, tag=code)
        n_ok = ingest_works(wks, "CH_A_LAB", code)
        lab_raw[code] = {"id": iid, "name": resolved, "works": len(wks), "ingested": n_ok}
        print(f"  {code:10s} ({iid} {resolved}): {len(wks)} works -> {n_ok} ingested")
        time.sleep(0.1)
    raw_bytes = json.dumps(lab_raw, indent=2).encode()
    open(f"{BASE}/raw/phase1/channel_a_labs_meta.json", "wb").write(raw_bytes)
    sha_manifest["channel_a_labs_meta.json"] = hashlib.sha256(raw_bytes).hexdigest()

    # --- Channel B: UK/NA Applied Security & EE/Math Strongholds ---
    print("=== Channel B: UK/NA Applied Security & Non-CS Strongholds (1994-2008) ===")
    univ_raw = {}
    for code, name, cc in STRONGHOLD_UNIVS:
        iid, resolved = resolve_institution_id(name, cc)
        if not iid:
            continue
        fstr = f"authorships.institutions.id:{iid},publication_year:1994-2008"
        wks = fetch_works_pages(fstr, search_str=TOPIC_FILTER_Q, max_pages=2, per_page=100, tag=code)
        n_ok = ingest_works(wks, "CH_B_STRONGHOLD", code)
        univ_raw[code] = {"id": iid, "name": resolved, "works": len(wks), "ingested": n_ok}
        print(f"  {code:10s} ({iid} {resolved}): {len(wks)} works -> {n_ok} ingested")
        time.sleep(0.1)
    raw_bytes = json.dumps(univ_raw, indent=2).encode()
    open(f"{BASE}/raw/phase1/channel_b_strongholds_meta.json", "wb").write(raw_bytes)
    sha_manifest["channel_b_strongholds_meta.json"] = hashlib.sha256(raw_bytes).hexdigest()

    # --- Channel C: Core BFT & Systems Security Venues ---
    print("=== Channel C: Core BFT & Systems Security Venues (1995-2008) ===")
    venue_raw = {}
    for code, vname in VENUE_QUERIES:
        sid, resolved = resolve_source_id(vname)
        if not sid:
            continue
        fstr = f"primary_location.source.id:{sid},publication_year:1995-2008"
        wks = fetch_works_pages(fstr, search_str=None, max_pages=3, per_page=100, tag=code)
        n_ok = ingest_works(wks, "CH_C_VENUE", code)
        venue_raw[code] = {"id": sid, "name": resolved, "works": len(wks), "ingested": n_ok}
        print(f"  {code:10s} ({sid} {resolved[:40]}): {len(wks)} works -> {n_ok} ingested")
        time.sleep(0.1)
    raw_bytes = json.dumps(venue_raw, indent=2).encode()
    open(f"{BASE}/raw/phase1/channel_c_venues_meta.json", "wb").write(raw_bytes)
    sha_manifest["channel_c_venues_meta.json"] = hashlib.sha256(raw_bytes).hexdigest()

    # --- Channel D: Targeted Cross-Disciplinary Primitives ---
    print("=== Channel D: Targeted Cross-Disciplinary Primitives (1994-2008) ===")
    prim_raw = {}
    for code, qstr in PRIMITIVE_QUERIES:
        fstr = "publication_year:1994-2008"
        wks = fetch_works_pages(fstr, search_str=qstr, max_pages=2, per_page=100, tag=code)
        n_ok = ingest_works(wks, "CH_D_PRIMITIVE", code)
        prim_raw[code] = {"query": qstr, "works": len(wks), "ingested": n_ok}
        print(f"  {code:18s}: {len(wks)} works -> {n_ok} ingested")
        time.sleep(0.1)
    raw_bytes = json.dumps(prim_raw, indent=2).encode()
    open(f"{BASE}/raw/phase1/channel_d_primitives_meta.json", "wb").write(raw_bytes)
    sha_manifest["channel_d_primitives_meta.json"] = hashlib.sha256(raw_bytes).hexdigest()

    # Merge with existing 07 canonical names for overlap tracking
    existing_07 = set()
    for r in csv.DictReader(open("/Users/daniel/workspace/satoshi/07-supply-side-screening/data/rescreen_v2_full_pool.csv")):
        existing_07.add(normalize_name(r["display_name"]))

    # Serialize master pool
    out_rows = []
    for key, rec in authors.items():
        ccs = rec["countries"]
        if ccs and ccs.issubset(NON_WEST_CC):
            region = "NON_WEST"
        elif ccs & PRIMARY_WEST_CC:
            region = "PRIMARY_WEST"
        elif ccs & WEST_CC:
            region = "EUROPE_OR_WEST"
        else:
            region = "UNKNOWN"
        yrs = rec["years"]
        out_rows.append({
            "oa_id": rec["oa_id"],
            "display_name": rec["display_name"],
            "canonical_name": rec["canonical_name"],
            "in_07_pool": str(rec["canonical_name"] in existing_07),
            "region": region,
            "countries": ";".join(sorted(ccs)),
            "channels": ";".join(sorted(rec["channels"])),
            "channel_count": len(rec["channels"]),
            "subtags": ";".join(sorted(rec["subtags"])),
            "work_count_v4": len(rec["work_ids"]),
            "citations_sum": rec["citations_sum"],
            "first_year": min(yrs) if yrs else 0,
            "last_year": max(yrs) if yrs else 0,
            "institutions": " | ".join(sorted(rec["institutions"]))[:280],
            "oa_urls": " || ".join(rec["oa_urls"])[:500],
            "sample_titles": " || ".join(rec["titles"])[:450],
        })

    out_rows.sort(key=lambda r: (r["channel_count"], r["work_count_v4"], r["citations_sum"]), reverse=True)
    out_csv = f"{BASE}/data/phase1_v4_master_pool.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)

    net_new = sum(1 for r in out_rows if r["in_07_pool"] == "False")
    west_new = sum(1 for r in out_rows if r["in_07_pool"] == "False" and r["region"] != "NON_WEST")
    summary = {
        "total_unique_authors_phase1": len(out_rows),
        "overlap_with_07": len(out_rows) - net_new,
        "net_new_authors": net_new,
        "net_new_western_or_unknown": west_new,
        "channel_a_authors": sum(1 for r in out_rows if "CH_A_LAB" in r["channels"]),
        "channel_b_authors": sum(1 for r in out_rows if "CH_B_STRONGHOLD" in r["channels"]),
        "channel_c_authors": sum(1 for r in out_rows if "CH_C_VENUE" in r["channels"]),
        "channel_d_authors": sum(1 for r in out_rows if "CH_D_PRIMITIVE" in r["channels"]),
        "multi_channel_authors": sum(1 for r in out_rows if r["channel_count"] >= 2),
        "with_oa_pdf_urls": sum(1 for r in out_rows if r["oa_urls"]),
        "sha256_manifest": sha_manifest,
    }
    with open(f"{BASE}/data/phase1_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print("\n=== PHASE 1 COMPLETE ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
