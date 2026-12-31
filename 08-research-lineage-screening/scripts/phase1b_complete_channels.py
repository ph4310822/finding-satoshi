#!/usr/bin/env python3
"""
Phase 1B (Verified Crossref + arXiv Edition):
Fast, clean supplemental harvest using verified 200-OK APIs (Crossref + arXiv).
Merges cleanly with the 5,249 Phase 1A OpenAlex Lab/RHUL/Bristol authors.
"""
import csv
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
os.makedirs(f"{BASE}/raw/phase1", exist_ok=True)
os.makedirs(f"{BASE}/data", exist_ok=True)

HEADERS = {"User-Agent": "satoshi-v4-audit/1.3 (mailto:daniel.satoshi.audit@example.org)"}
MAILTO = "daniel.satoshi.audit@example.org"
NON_WEST_CC = {"CN", "JP", "KR", "TW", "HK", "SG", "AU", "NZ", "IN", "VN", "TH", "MY", "ID", "IR", "PK", "TR", "SA", "AE", "OM", "EG", "ZA", "BR", "AR", "CL", "MX", "RU", "UA", "BY"}
PRIMARY_WEST_CC = {"US", "GB", "CA", "IE"}
WEST_CC = PRIMARY_WEST_CC | {"CH", "DE", "FR", "NL", "BE", "AT", "SE", "NO", "DK", "FI", "IT", "ES", "PT", "LU", "IL"}
BIO_NOISE_RE = re.compile(r"\b(bacteria|quorum.?sensing|vibrio|pseudomonas|biofilm|gene|protein|neuron|cancer|clinical|patient|byzantine empire|constantinople|ottoman|archaeolog|medieval|theology|surgery|hospital)\b", re.I)

CROSSREF_LAB_UNIV = [
    ("MSR_REDMOND", "CH_A_LAB", "US", "Microsoft Research", "cryptography byzantine consensus timestamp peer-to-peer electronic cash sybil"),
    ("BELL_LABS", "CH_A_LAB", "US", "Bell Laboratories", "cryptography byzantine consensus timestamp electronic cash digital signature"),
    ("WATERLOO", "CH_B_STRONGHOLD", "CA", "University of Waterloo", "elliptic curve cryptography electronic cash byzantine consensus sybil"),
    ("PURDUE", "CH_B_STRONGHOLD", "US", "Purdue University", "cryptography byzantine electronic cash peer-to-peer sybil protocol"),
    ("JHU", "CH_B_STRONGHOLD", "US", "Johns Hopkins University", "cryptography electronic cash timestamp byzantine elliptic curve"),
    ("GATECH", "CH_B_STRONGHOLD", "US", "Georgia Institute of Technology", "cryptography byzantine peer-to-peer security consensus sybil"),
    ("IMPERIAL", "CH_B_STRONGHOLD", "GB", "Imperial College London", "cryptography byzantine consensus peer-to-peer electronic cash security"),
    ("EDINBURGH", "CH_B_STRONGHOLD", "GB", "University of Edinburgh", "cryptography byzantine distributed consensus security protocol"),
    ("UT_AUSTIN", "CH_B_STRONGHOLD", "US", "University of Texas at Austin", "byzantine fault tolerance consensus cryptography peer-to-peer"),
    ("UMICH", "CH_B_STRONGHOLD", "US", "University of Michigan", "cryptography peer-to-peer security byzantine incentive electronic cash"),
    ("UCSD", "CH_B_STRONGHOLD", "US", "University of California San Diego", "cryptography security byzantine peer-to-peer digital signature"),
    ("UCL", "CH_B_STRONGHOLD", "GB", "University College London", "cryptography electronic cash anonymity peer-to-peer security"),
]

CROSSREF_VENUES = [
    ("PODC", "Principles of Distributed Computing", "byzantine consensus agreement broadcast quorum sybil"),
    ("IEEE_SP", "IEEE Symposium on Security and Privacy", "cryptography electronic cash protocol peer-to-peer signature"),
    ("ACM_CCS", "Computer and Communications Security", "cryptography electronic cash byzantine peer-to-peer signature timestamp"),
    ("DSN", "Dependable Systems and Networks", "byzantine fault tolerance consensus intrusion protocol"),
    ("ESORICS", "European Symposium on Research in Computer Security", "cryptography electronic cash payment signature protocol"),
    ("SAC", "Selected Areas in Cryptography", "elliptic curve hash signature ecdsa koblitz implementation"),
    ("CT_RSA", "Topics in Cryptology", "elliptic curve signature electronic cash timestamp merkle"),
]

CROSSREF_PRIMITIVES = [
    ("D1_ECASH_PROTO", "electronic cash OR digital cash OR micropayment prototype implementation"),
    ("D2_BYZANTINE_INC", "byzantine fault tolerant consensus incentive economic sybil"),
    ("D3_TIMESTAMP_MERKLE", "secure timestamping merkle hash tree chain cryptographic"),
    ("D4_POW_PUZZLE", "proof of work client puzzle hashcash cryptographic"),
    ("D5_ECC_IMPL", "elliptic curve cryptography koblitz ecdsa implementation C++"),
    ("D6_P2P_SYBIL_ECON", "peer-to-peer sybil reputation incentive scrip currency"),
]

ARXIV_QUERIES = [
    ("ARX_CR_ECASH", "cat:cs.CR AND (all:cash OR all:payment OR all:timestamp OR all:merkle OR all:hashcash)"),
    ("ARX_DC_BFT", "cat:cs.DC AND (all:byzantine OR all:consensus OR all:sybil OR all:peer-to-peer)"),
    ("ARX_CR_ECC", "cat:cs.CR AND (all:elliptic OR all:ecdsa OR all:koblitz OR all:byzantine)"),
]


def fetch_raw(url, timeout=20):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503):
                time.sleep(1.5 * (attempt + 1))
                continue
            return None
        except Exception:
            time.sleep(1.0)
    return None


def normalize_name(s):
    s = re.sub(r"\s+\d{4}$", "", (s or "").strip())
    return re.sub(r"\s+", " ", s.lower())


def is_full_name(s):
    parts = [p for p in re.split(r"[\s.]+", (s or "").strip()) if p]
    if len(parts) < 2:
        return False
    if len(parts[0]) == 1 and len(parts) == 2:
        return False
    return True


def fetch_crossref(params):
    params["filter"] = "from-pub-date:1994-01-01,until-pub-date:2008-12-31"
    params["mailto"] = MAILTO
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    raw = fetch_raw(url)
    if not raw:
        return []
    try:
        data = json.loads(raw.decode("utf-8", errors="replace"))
    except Exception:
        return []
    items = (data.get("message") or {}).get("items") or []
    out = []
    for it in items:
        titles = it.get("title") or []
        title = re.sub(r"\s+", " ", titles[0]).strip() if titles else ""
        if not title or BIO_NOISE_RE.search(title):
            continue
        yr = 0
        for dk in ("published-print", "published-online", "issued", "created"):
            dp = (it.get(dk) or {}).get("date-parts") or [[]]
            if dp and dp[0] and dp[0][0]:
                yr = int(dp[0][0])
                break
        if yr < 1994 or yr > 2008:
            continue
        auths = []
        for a in (it.get("author") or []):
            given = (a.get("given") or "").strip()
            family = (a.get("family") or "").strip()
            nm = f"{given} {family}".strip()
            if nm and is_full_name(nm):
                affs = [x.get("name", "") for x in (a.get("affiliation") or []) if x.get("name")]
                auths.append((nm, affs))
        url_link = ""
        for lk in (it.get("link") or []):
            if "pdf" in (lk.get("content-type") or "").lower() and lk.get("URL"):
                url_link = lk["URL"]
                break
        if not url_link:
            url_link = it.get("URL") or ""
        out.append({"title": title, "year": yr, "authors": auths, "url": url_link})
    return out


def fetch_arxiv(search_query, max_results=200):
    params = {
        "search_query": search_query,
        "start": "0",
        "max_results": str(max_results),
        "sortBy": "submittedDate",
        "sortOrder": "ascending",
    }
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(params)
    raw = fetch_raw(url, timeout=25)
    if not raw:
        return []
    out = []
    try:
        ns = {"a": "http://www.w3.org/2005/Atom"}
        root = ET.fromstring(raw)
        for entry in root.findall("a:entry", ns):
            pub = (entry.findtext("a:published", "", ns) or "")[:4]
            yr = int(pub) if pub.isdigit() else 0
            if yr < 1994 or yr > 2008:
                continue
            title = re.sub(r"\s+", " ", entry.findtext("a:title", "", ns) or "").strip()
            if not title or BIO_NOISE_RE.search(title):
                continue
            aid_url = (entry.findtext("a:id", "", ns) or "").strip()
            pdf_url = aid_url.replace("/abs/", "/pdf/") + ".pdf" if "/abs/" in aid_url else aid_url
            auths = []
            for ae in entry.findall("a:author", ns):
                nm = (ae.findtext("a:name", "", ns) or "").strip()
                if nm and is_full_name(nm):
                    auths.append(nm)
            out.append({"title": title, "year": yr, "authors": auths, "url": pdf_url})
    except Exception:
        pass
    return out


def main():
    authors = {}
    p1_csv = f"{BASE}/data/phase1_v4_master_pool.csv"
    if os.path.exists(p1_csv):
        for r in csv.DictReader(open(p1_csv, encoding="utf-8")):
            ck = normalize_name(r["display_name"])
            authors[ck] = {
                "oa_id": r.get("oa_id", ""),
                "display_name": r["display_name"],
                "canonical_name": ck,
                "channels": set(x for x in r["channels"].split(";") if x),
                "subtags": set(x for x in r["subtags"].split(";") if x),
                "countries": set(x for x in r["countries"].split(";") if x),
                "institutions": set(x.strip() for x in r["institutions"].split("|") if x.strip()),
                "years": [int(r["first_year"]), int(r["last_year"])] if int(r["first_year"] or 0) > 0 else [],
                "work_count": int(r["work_count_v4"] or 0),
                "citations_sum": int(r["citations_sum"] or 0),
                "titles": [x.strip() for x in r["sample_titles"].split("||") if x.strip()],
                "oa_urls": [x.strip() for x in r["oa_urls"].split("||") if x.strip()],
            }
    print(f"Loaded {len(authors)} authors from Phase 1A.")

    def add_author_work(dname, ch_label, subtag, yr, title, url_str="", inst="", cc=""):
        ck = normalize_name(dname)
        if ck not in authors:
            authors[ck] = {
                "oa_id": "",
                "display_name": dname,
                "canonical_name": ck,
                "channels": set(),
                "subtags": set(),
                "countries": set(),
                "institutions": set(),
                "years": [],
                "work_count": 0,
                "citations_sum": 0,
                "titles": [],
                "oa_urls": [],
            }
        rec = authors[ck]
        rec["channels"].add(ch_label)
        rec["subtags"].add(subtag)
        if inst:
            rec["institutions"].add(inst)
        if cc:
            rec["countries"].add(cc)
        tentry = f"[{yr}] {title}"
        if tentry not in rec["titles"]:
            rec["work_count"] += 1
            rec["years"].append(yr)
            if len(rec["titles"]) < 8:
                rec["titles"].append(tentry)
        if url_str and len(rec["oa_urls"]) < 6:
            uentry = f"{yr}|{url_str}"
            if uentry not in rec["oa_urls"]:
                rec["oa_urls"].append(uentry)

    stats = {}

    print("=== Crossref Channel A/B (MSR Redmond, Bell Labs + 10 UK/NA Strongholds) ===")
    for code, ch_lbl, cc, aff, qstr in CROSSREF_LAB_UNIV:
        wks = fetch_crossref({"query.bibliographic": qstr, "query.affiliation": aff, "rows": "100"})
        stats[code] = len(wks)
        for w in wks:
            for nm, affs in w["authors"]:
                add_author_work(nm, ch_lbl, code, w["year"], w["title"], w["url"], inst=(affs[0] if affs else aff), cc=cc)
        print(f"  {code:14s}: {len(wks)} works")
        time.sleep(0.2)

    print("=== Crossref Channel C (7 Core BFT & Systems Security Venues, 1994-2008) ===")
    for code, venue_name, qstr in CROSSREF_VENUES:
        wks = fetch_crossref({"query.container-title": venue_name, "query.bibliographic": qstr, "rows": "120"})
        stats[code] = len(wks)
        for w in wks:
            for nm, affs in w["authors"]:
                add_author_work(nm, "CH_C_VENUE", code, w["year"], w["title"], w["url"], inst=(affs[0] if affs else ""))
        print(f"  {code:14s}: {len(wks)} works")
        time.sleep(0.2)

    print("=== Crossref Channel D (6 Cross-Disciplinary Primitives, 1994-2008) ===")
    for code, qstr in CROSSREF_PRIMITIVES:
        wks = fetch_crossref({"query.bibliographic": qstr, "rows": "100"})
        stats[code] = len(wks)
        for w in wks:
            for nm, affs in w["authors"]:
                add_author_work(nm, "CH_D_PRIMITIVE", code, w["year"], w["title"], w["url"], inst=(affs[0] if affs else ""))
        print(f"  {code:20s}: {len(wks)} works")
        time.sleep(0.2)

    print("=== arXiv Channel D (1994-2008 cs.CR & cs.DC Preprints with Direct PDFs) ===")
    for code, aq in ARXIV_QUERIES:
        wks = fetch_arxiv(aq, max_results=200)
        stats[code] = len(wks)
        for w in wks:
            for nm in w["authors"]:
                add_author_work(nm, "CH_D_PRIMITIVE", code, w["year"], w["title"], w["url"])
        print(f"  {code:16s}: {len(wks)} preprints (1994-2008)")
        time.sleep(0.5)

    existing_07 = set()
    for r in csv.DictReader(open("/Users/daniel/workspace/satoshi/07-supply-side-screening/data/rescreen_v2_full_pool.csv")):
        existing_07.add(normalize_name(r["display_name"]))

    out_rows = []
    for ck, rec in authors.items():
        ccs = rec["countries"]
        if ccs and ccs.issubset(NON_WEST_CC):
            region = "NON_WEST"
        elif ccs & PRIMARY_WEST_CC:
            region = "PRIMARY_WEST"
        elif ccs & WEST_CC:
            region = "EUROPE_OR_WEST"
        else:
            region = "UNKNOWN"
        yrs = [y for y in rec["years"] if y > 0]
        out_rows.append({
            "oa_id": rec["oa_id"],
            "display_name": rec["display_name"],
            "canonical_name": ck,
            "in_07_pool": str(ck in existing_07),
            "region": region,
            "countries": ";".join(sorted(ccs)),
            "channels": ";".join(sorted(rec["channels"])),
            "channel_count": len(rec["channels"]),
            "subtags": ";".join(sorted(rec["subtags"])),
            "work_count_v4": rec["work_count"],
            "citations_sum": rec["citations_sum"],
            "first_year": min(yrs) if yrs else 0,
            "last_year": max(yrs) if yrs else 0,
            "institutions": " | ".join(sorted(rec["institutions"]))[:280],
            "oa_urls": " || ".join(rec["oa_urls"])[:550],
            "sample_titles": " || ".join(rec["titles"])[:450],
        })

    out_rows.sort(key=lambda r: (r["channel_count"], r["work_count_v4"], r["citations_sum"]), reverse=True)
    with open(p1_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)

    net_new = sum(1 for r in out_rows if r["in_07_pool"] == "False")
    west_new = sum(1 for r in out_rows if r["in_07_pool"] == "False" and r["region"] != "NON_WEST")
    summary = {
        "total_unique_authors_v4": len(out_rows),
        "overlap_with_07": len(out_rows) - net_new,
        "net_new_authors": net_new,
        "net_new_western_or_unknown": west_new,
        "channel_a_lab_authors": sum(1 for r in out_rows if "CH_A_LAB" in r["channels"]),
        "channel_b_stronghold_authors": sum(1 for r in out_rows if "CH_B_STRONGHOLD" in r["channels"]),
        "channel_c_venue_authors": sum(1 for r in out_rows if "CH_C_VENUE" in r["channels"]),
        "channel_d_primitive_authors": sum(1 for r in out_rows if "CH_D_PRIMITIVE" in r["channels"]),
        "multi_channel_2plus": sum(1 for r in out_rows if r["channel_count"] >= 2),
        "multi_channel_3plus": sum(1 for r in out_rows if r["channel_count"] >= 3),
        "with_urls": sum(1 for r in out_rows if r["oa_urls"]),
        "channel_fetch_stats": stats,
    }
    with open(f"{BASE}/data/phase1_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print("\n=== PHASE 1B (CROSSREF+ARXIV) COMPLETE ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
