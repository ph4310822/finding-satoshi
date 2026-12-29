#!/usr/bin/env python3
"""
Phase 2 Blind-Spot Expansion Parser, Deduplicator, Cross-Joiner & Stratifier
Parses:
  - E1_CAMBRIDGE_TR:  raw/phase2/cambridge_UCAM_CL_TR.bib (1988-2008, UK UTC+0, full abstracts!)
  - E1_BERKELEY_TR:   raw/phase2/berkeley_tr_1990..2008.html (1990-2008, US West UTC-8)
  - E1_MIT_EXPANDED:  raw/phase2/mit_p2_*.json (1988-2008, US East UTC-5, LC birth years!)
  - E2_PUTNAM_89_93:  raw/phase2/putnam_1989_1993.json (1989-1993 peak birth cohort ~1968-1975!)
  - E3_IND_PATENTS:   raw/phase2/industrial_patents_1995_2008.json (Certicom/Surety/CyberCash/Counterpane/ZKS)

Cross-joins against Stage 1 pool (4,864 persons) and prior repo dossiers to detect:
  1. New cross-channel intersections (e.g. Putnam 1989-1993 ∩ Stage 1 Crypto/ePrint/Citation!)
  2. Net-new Cambridge (UK UTC+0) & UC Berkeley (US West UTC-8) & MIT (US East UTC-5) non-PhD / vanishing-node discoveries
  3. Industrial ECC / secp256k1 / e-cash / timestamping patent inventors

Outputs:
  - data/phase2_expansion_pool.csv
  - data/phase2_expansion_pool.json
  - data/phase2_expansion_summary.json
"""

import csv
import glob
import html
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, "/Users/daniel/workspace/satoshi/07-supply-side-screening/scripts")
from stage1_build import (
    CRYPTO_RE,
    MONETARY_RE,
    PROB_RE,
    SYSTEMS_P2P_RE,
    TOPIC_RE,
    parse_person_name,
    parse_year,
    split_author_list,
)
from stage2_filter import WELL_KNOWN_ACADEMIC_OR_PUBLIC

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_P2 = os.path.join(BASE_DIR, "raw", "phase2")
DATA_DIR = os.path.join(BASE_DIR, "data")

STRICT_RELEVANCE_RE = re.compile(
    r"crypt|ecash|e-cash|electronic cash|digital cash|digital currency|micropayment|micro-payment|"
    r"payment|double.?spend|blind signature|timestamp|time-stamp|hash chain|merkle|elliptic curve|"
    r"ecdsa|secp|proof.?of.?work|hashcash|client puzzle|peer-to-peer|peer to peer|\bp2p\b|"
    r"distributed hash|\bdht\b|oceanstore|chord|tapestry|byzantine|consensus|quorum|sybil|"
    r"mixnet|mix-net|onion routing|anonym|pseudonym|remailer|unlinkab|zero.?knowledge|"
    r"digital signature|public.?key|pki|secret sharing|electronic voting|e-voting|"
    r"auction|mechanism design|incentive|reputation|trust management|electronic commerce|e-commerce|"
    r"gambler|ruin|random walk|martingale|poisson|bitcoin|monetary",
    re.I,
)


def parse_cambridge_bib():
    path = os.path.join(RAW_P2, "cambridge_UCAM_CL_TR.bib")
    if not os.path.exists(path):
        return [], 0
    txt = open(path, errors="ignore").read()
    raw_entries = re.split(r"\n(?=@)", txt)
    works = []
    total_in_window = 0

    def get_field(entry, name):
        m = re.search(rf"\b{name}\s*=\s*(\{{(?:[^{{}}]|\{{[^{{}}]*\}})*\}}|\"[^\"]*\"|\d+)", entry, re.S | re.I)
        if not m:
            return ""
        val = m.group(1).strip()
        if (val.startswith("{") and val.endswith("}")) or (val.startswith('"') and val.endswith('"')):
            val = val[1:-1]
        val = re.sub(r"[{}]", "", val)
        val = re.sub(r"\s+", " ", val).strip()
        return val

    for ent in raw_entries:
        if not ent.strip().startswith("@"):
            continue
        id_m = re.match(r"@\w+\{([^,]+),", ent.strip())
        tr_id = id_m.group(1).strip() if id_m else ""
        yr = parse_year(get_field(ent, "year"))
        if not yr or yr < 1988 or yr > 2008:
            continue
        total_in_window += 1
        title = get_field(ent, "title")
        abstract = get_field(ent, "abstract")
        author_str = get_field(ent, "author")
        url = get_field(ent, "url")
        # Filter to relevant topics (title OR abstract)
        if not STRICT_RELEVANCE_RE.search(title + " " + abstract):
            continue
        # BibTeX authors are separated by ' and '
        authors = [a.strip() for a in re.split(r"\s+and\s+", author_str) if a.strip()]
        if not authors:
            continue
        works.append({
            "channel": "E1_CAMBRIDGE_TR",
            "subsource": f"cambridge_tr_{yr}",
            "work_id": f"cam:{tr_id}",
            "year": yr,
            "title": title,
            "abstract_snippet": abstract[:300],
            "venue": f"Cambridge CL Tech Report ({tr_id})",
            "institution": "University of Cambridge (UK, UTC+0)",
            "region": "UK_UTC0",
            "url": url,
            "authors_raw": authors,
            "raw_file": "phase2/cambridge_UCAM_CL_TR.bib",
        })
    return works, total_in_window


def parse_berkeley_trs():
    works = []
    total_parsed = 0
    pat = re.compile(r'<p><a href="(/Pubs/TechRpts/\d+/[^"]+)">([^<]+)</a>\s*\(([^)]+)\)<br>([^<]+)</p>', re.I)
    for p in sorted(glob.glob(os.path.join(RAW_P2, "berkeley_tr_*.html"))):
        yr = int(re.search(r"berkeley_tr_(\d{4})\.html", p).group(1))
        txt = open(p, errors="ignore").read()
        for href, raw_title, tr_code, raw_auth in pat.findall(txt):
            total_parsed += 1
            title = html.unescape(raw_title).strip()
            auth_str = html.unescape(raw_auth).strip()
            if not STRICT_RELEVANCE_RE.search(title):
                continue
            authors = split_author_list(auth_str)
            if not authors:
                continue
            works.append({
                "channel": "E1_BERKELEY_TR",
                "subsource": f"berkeley_tr_{yr}",
                "work_id": f"ucb:{tr_code}",
                "year": yr,
                "title": title,
                "abstract_snippet": "",
                "venue": f"UC Berkeley EECS Tech Report ({tr_code})",
                "institution": "University of California, Berkeley (US West, UTC-8)",
                "region": "US_WEST_UTC8",
                "url": f"https://www2.eecs.berkeley.edu{href}",
                "authors_raw": authors,
                "raw_file": f"phase2/{os.path.basename(p)}",
            })
    return works, total_parsed


def parse_mit_phase2():
    works = []
    seen = set()
    for p in sorted(glob.glob(os.path.join(RAW_P2, "mit_p2_*.json"))):
        tag = os.path.basename(p).replace("mit_p2_", "").replace(".json", "")
        data = json.load(open(p))
        objs = data.get("_embedded", {}).get("searchResult", {}).get("_embedded", {}).get("objects", [])
        for obj in objs:
            item = obj.get("_embedded", {}).get("indexableObject", {})
            md = item.get("metadata", {})
            uri = (md.get("dc.identifier.uri") or [{}])[0].get("value", "")
            yr = parse_year((md.get("dc.date.issued") or [{}])[0].get("value", ""))
            if not yr or yr < 1988 or yr > 2008:
                continue
            title = (md.get("dc.title") or [{}])[0].get("value", "").strip()
            authors_raw = [x.get("value", "") for x in (md.get("dc.contributor.author") or []) if x.get("value")]
            degrees = [x.get("value", "") for x in (md.get("dc.description.degree") or []) if x.get("value")]
            if not authors_raw or not STRICT_RELEVANCE_RE.search(title):
                continue
            wid = uri or f"mitp2:{yr}:{title[:40]}"
            if wid in seen:
                continue
            seen.add(wid)
            works.append({
                "channel": "E1_MIT_EXPANDED",
                "subsource": f"mit_p2_{tag}",
                "work_id": wid,
                "year": yr,
                "title": title,
                "abstract_snippet": "",
                "venue": f"MIT ({'/'.join(degrees) if degrees else 'Thesis'})",
                "degrees": degrees,
                "institution": "Massachusetts Institute of Technology (US East, UTC-5)",
                "region": "US_EAST_UTC5",
                "url": uri,
                "authors_raw": authors_raw,
                "raw_file": f"phase2/{os.path.basename(p)}",
            })
    return works


def parse_putnam_89_93():
    path = os.path.join(RAW_P2, "putnam_1989_1993.json")
    if not os.path.exists(path):
        return []
    rows = json.load(open(path))
    works = []
    for r in rows:
        works.append({
            "channel": "E2_PUTNAM_89_93",
            "subsource": f"putnam_{r['year']}",
            "work_id": f"putnam:{r['year']}:{r['tier']}:{r['name']}",
            "year": r["year"],
            "title": f"Putnam {r['year']} — {r['tier']} ({r['school']})",
            "abstract_snippet": "",
            "venue": f"Putnam Competition {r['year']} ({r['source']})",
            "institution": r["school"],
            "region": "NORTH_AMERICA",
            "putnam_year": r["year"],
            "authors_raw": [r["name"]],
            "raw_file": "phase2/putnam_1989_1993.json",
        })
    return works


def parse_industrial_patents():
    path = os.path.join(RAW_P2, "industrial_patents_1995_2008.json")
    if not os.path.exists(path):
        return []
    rows = json.load(open(path))
    works = []
    for r in rows:
        works.append({
            "channel": "E3_IND_PATENTS",
            "subsource": "industrial_patents_1995_2008",
            "work_id": f"pat:{r['patent_id']}",
            "year": r["year"],
            "title": r["title"],
            "abstract_snippet": r.get("domain", ""),
            "venue": f"Patent/Std ({r['patent_id']}) — {r['assignee']}",
            "institution": r["assignee"],
            "region": "NORTH_AMERICA",
            "authors_raw": r["inventors"],
            "raw_file": "phase2/industrial_patents_1995_2008.json",
        })
    return works


def main():
    stage1_pool = json.load(open(os.path.join(DATA_DIR, "stage1_pool.json")))
    s1_by_key = {r["canonical_key"]: r for r in stage1_pool}

    cam_works, cam_total = parse_cambridge_bib()
    brk_works, brk_total = parse_berkeley_trs()
    mit_works = parse_mit_phase2()
    put_works = parse_putnam_89_93()
    pat_works = parse_industrial_patents()

    all_p2_works = cam_works + brk_works + mit_works + put_works + pat_works

    people = {}
    for w in all_p2_works:
        ch = w["channel"]
        yr = w["year"]
        blob = f"{w['title']} {w.get('abstract_snippet', '')} {w['venue']}"

        for raw_a in w["authors_raw"]:
            disp, key, lc_by = parse_person_name(raw_a)
            if not key:
                continue
            if key not in people:
                s1 = s1_by_key.get(key)
                people[key] = {
                    "canonical_key": key,
                    "display_name": disp,
                    "p2_channels": set(),
                    "s1_channels": set(s1["macro_channels"]) if s1 else set(),
                    "in_stage1": bool(s1),
                    "in_existing_repo": bool(s1 and s1["in_existing_repo"]),
                    "existing_repo_ref": s1["existing_repo_ref"] if s1 else "",
                    "s1_work_count": s1["work_count"] if s1 else 0,
                    "s1_eprint_total": s1["eprint_total"] if s1 else 0,
                    "s1_citation_seeds": list(s1["citation_seeds"]) if s1 else [],
                    "p2_years": [],
                    "putnam_89_93_years": [],
                    "institutions": set(),
                    "degrees": set(s1["degrees"]) if s1 else set(),
                    "verified_birth_year": (s1["verified_birth_year"] if s1 else None),
                    "domain_flags": {
                        "crypto": bool(s1 and s1["domain_flags"]["crypto"]),
                        "monetary": bool(s1 and s1["domain_flags"]["monetary"]),
                        "probability": bool(s1 and s1["domain_flags"]["probability"]),
                        "systems_p2p": bool(s1 and s1["domain_flags"]["systems_p2p"]),
                    },
                    "p2_works": [],
                }
            p = people[key]
            if len(disp) > len(p["display_name"]):
                p["display_name"] = disp
            p["p2_channels"].add(ch)
            if yr:
                p["p2_years"].append(yr)
            if w.get("institution"):
                p["institutions"].add(w["institution"])
            for deg in w.get("degrees") or []:
                p["degrees"].add(deg)
            if lc_by and not p["verified_birth_year"]:
                p["verified_birth_year"] = lc_by
            if ch == "E2_PUTNAM_89_93":
                p["putnam_89_93_years"].append(yr)
                p["domain_flags"]["probability"] = True
            if CRYPTO_RE.search(blob):
                p["domain_flags"]["crypto"] = True
            if MONETARY_RE.search(blob):
                p["domain_flags"]["monetary"] = True
            if PROB_RE.search(blob):
                p["domain_flags"]["probability"] = True
            if SYSTEMS_P2P_RE.search(blob):
                p["domain_flags"]["systems_p2p"] = True
            if not any(x["work_id"] == w["work_id"] for x in p["p2_works"]):
                p["p2_works"].append({
                    "channel": ch,
                    "work_id": w["work_id"],
                    "year": yr,
                    "title": w["title"],
                    "venue": w["venue"],
                    "url": w.get("url", ""),
                    "raw_file": w["raw_file"],
                })

    records = []
    for key, p in people.items():
        all_ch = sorted(p["p2_channels"] | p["s1_channels"])
        p2_yrs = sorted(set(p["p2_years"]))
        put_yrs = sorted(set(p["putnam_89_93_years"]))
        est_bmin = (max(put_yrs) - 22) if put_yrs else None
        est_bmax = (min(put_yrs) - 17) if put_yrs else None
        if p["verified_birth_year"]:
            est_bmin = est_bmax = p["verified_birth_year"]

        df = p["domain_flags"]
        dom_cnt = sum(1 for v in df.values() if v)
        is_known = key in WELL_KNOWN_ACADEMIC_OR_PUBLIC
        is_prolific = p["s1_eprint_total"] >= 8 or (p["s1_work_count"] + len(p["p2_works"])) >= 12
        is_initial = bool(re.match(r"^[a-z]\.\s", key))
        degs = p["degrees"]
        is_non_phd_eng = bool(degs & {"M.Eng.", "S.M.", "S.B."}) and "Ph.D." not in degs and "Sc.D." not in degs

        # Score Phase 2 candidates
        score = 0.0
        reasons = []
        # Cross-channel synergy (Phase 2 ∩ Stage 1 OR >=2 Phase 2 channels)
        if p["in_stage1"] and not is_known:
            score += 24
            reasons.append(f"Phase2 ∩ Stage1 ({','.join(sorted(p['s1_channels']))})")
        if len(p["p2_channels"]) >= 2:
            score += 25
            reasons.append(f"Multi-Phase2 ({','.join(sorted(p['p2_channels']))})")
        if "E2_PUTNAM_89_93" in p["p2_channels"] and (p["in_stage1"] or len(p["p2_channels"]) >= 2):
            score += 22
            reasons.append("Putnam 89-93 Peak Cohort ∩ Technical Channel")
        if "E3_IND_PATENTS" in p["p2_channels"]:
            score += 18
            reasons.append("Industrial ECC/Timestamp/ECash Patent")
        score += dom_cnt * 6
        if df["crypto"] and df["monetary"]:
            score += 10
            reasons.append("Crypto+Monetary")
        if df["crypto"] and df["probability"]:
            score += 6
            reasons.append("Crypto+Prob/Math")
        if df["crypto"] and df["systems_p2p"]:
            score += 6
            reasons.append("Crypto+Systems/P2P")
        if p["verified_birth_year"] and 1965 <= p["verified_birth_year"] <= 1978:
            score += 14
            reasons.append(f"LC verified birth {p['verified_birth_year']}")
        elif put_yrs:
            score += 10
            reasons.append(f"Putnam 89-93 birth est {est_bmin}-{est_bmax}")
        if is_non_phd_eng:
            score += 12
            reasons.append("MIT Non-PhD M.Eng./S.M./S.B.")
        if not p["in_existing_repo"]:
            score += 6
            reasons.append("Net-new vs repo PhD/P2P audits")
        if len(p["p2_works"]) <= 3 and p["s1_work_count"] <= 4 and max(p2_yrs or [0]) <= 2007:
            score += 6
            reasons.append("Sparse/vanishing pre-2008 footprint")
        if is_initial:
            score -= 12

        # Classify Phase 2 Tier
        if p["verified_birth_year"] and (p["verified_birth_year"] < 1962 or p["verified_birth_year"] > 1981):
            tier = "P2_EXCLUDED_AGE"
        elif is_known or is_prolific:
            tier = "P2_CONTROL_KNOWN_OR_PROLIFIC"
        elif is_initial:
            tier = "P2_NEEDS_INITIAL_DISAMBIG"
        elif ("E2_PUTNAM_89_93" in p["p2_channels"] and (p["in_stage1"] or len(p["p2_channels"]) >= 2)) or "E3_IND_PATENTS" in p["p2_channels"] or (p["in_stage1"] and len(p["p2_channels"]) >= 1):
            tier = "P2_TIER1_CROSS_CHANNEL_OR_PATENT"
        elif is_non_phd_eng or dom_cnt >= 3:
            tier = "P2_TIER2_BLINDSPOT_HIGH_SIGNAL"
        else:
            tier = "P2_TIER3_RESERVE"

        records.append({
            "phase2_tier": tier,
            "phase2_score": round(score, 1),
            "canonical_key": key,
            "display_name": p["display_name"],
            "in_stage1": p["in_stage1"],
            "in_existing_repo": p["in_existing_repo"],
            "existing_repo_ref": p["existing_repo_ref"],
            "p2_channels": sorted(p["p2_channels"]),
            "s1_channels": sorted(p["s1_channels"]),
            "all_channels": all_ch,
            "domain_count": dom_cnt,
            "domain_flags": df,
            "p2_work_count": len(p["p2_works"]),
            "s1_work_count": p["s1_work_count"],
            "first_p2_year": p2_yrs[0] if p2_yrs else None,
            "last_p2_year": p2_yrs[-1] if p2_yrs else None,
            "verified_birth_year": p["verified_birth_year"],
            "est_birth_min": est_bmin,
            "est_birth_max": est_bmax,
            "degrees": sorted(degs),
            "institutions": sorted(p["institutions"]),
            "reasons": reasons,
            "p2_works": sorted(p["p2_works"], key=lambda x: (x["year"] or 9999, x["work_id"])),
        })

    t_ord = {
        "P2_TIER1_CROSS_CHANNEL_OR_PATENT": 1,
        "P2_TIER2_BLINDSPOT_HIGH_SIGNAL": 2,
        "P2_TIER3_RESERVE": 3,
        "P2_NEEDS_INITIAL_DISAMBIG": 4,
        "P2_CONTROL_KNOWN_OR_PROLIFIC": 5,
        "P2_EXCLUDED_AGE": 6,
    }
    records.sort(key=lambda r: (t_ord[r["phase2_tier"]], -r["phase2_score"], r["canonical_key"]))

    with open(os.path.join(DATA_DIR, "phase2_expansion_pool.json"), "w") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    csv_cols = [
        "phase2_tier", "phase2_score", "display_name", "canonical_key",
        "in_stage1", "in_existing_repo", "p2_channels", "s1_channels",
        "domain_count", "p2_work_count", "s1_work_count", "first_p2_year",
        "last_p2_year", "verified_birth_year", "est_birth_min", "est_birth_max",
        "degrees", "institutions", "reasons", "sample_title",
    ]
    with open(os.path.join(DATA_DIR, "phase2_expansion_pool.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_cols)
        w.writeheader()
        for r in records:
            w.writerow({
                "phase2_tier": r["phase2_tier"],
                "phase2_score": r["phase2_score"],
                "display_name": r["display_name"],
                "canonical_key": r["canonical_key"],
                "in_stage1": int(r["in_stage1"]),
                "in_existing_repo": int(r["in_existing_repo"]),
                "p2_channels": ";".join(r["p2_channels"]),
                "s1_channels": ";".join(r["s1_channels"]),
                "domain_count": r["domain_count"],
                "p2_work_count": r["p2_work_count"],
                "s1_work_count": r["s1_work_count"],
                "first_p2_year": r["first_p2_year"] or "",
                "last_p2_year": r["last_p2_year"] or "",
                "verified_birth_year": r["verified_birth_year"] or "",
                "est_birth_min": r["est_birth_min"] or "",
                "est_birth_max": r["est_birth_max"] or "",
                "degrees": ";".join(r["degrees"]),
                "institutions": "; ".join(r["institutions"]),
                "reasons": " | ".join(r["reasons"]),
                "sample_title": r["p2_works"][0]["title"][:120] if r["p2_works"] else "",
            })

    # Summary stats
    summary = {
        "cambridge_tr_1988_2008_scanned": cam_total,
        "cambridge_tr_topic_matched": len(cam_works),
        "berkeley_tr_1990_2008_scanned": brk_total,
        "berkeley_tr_topic_matched": len(brk_works),
        "mit_p2_topic_matched": len(mit_works),
        "putnam_89_93_entries": len(put_works),
        "industrial_patent_clusters": len(pat_works),
        "total_phase2_works": len(all_p2_works),
        "total_phase2_unique_persons": len(records),
        "net_new_vs_stage1": sum(1 for r in records if not r["in_stage1"]),
        "net_new_vs_existing_repo": sum(1 for r in records if not r["in_existing_repo"]),
        "stage1_x_phase2_overlaps": sum(1 for r in records if r["in_stage1"]),
        "combined_stage1_plus_phase2_unique_persons": len(stage1_pool) + sum(1 for r in records if not r["in_stage1"]),
        "tier_counts": dict(Counter(r["phase2_tier"] for r in records)),
        "persons_by_p2_channel": dict(Counter(c for r in records for c in r["p2_channels"])),
    }
    with open(os.path.join(DATA_DIR, "phase2_expansion_summary.json"), "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("=== PHASE 2 EXPANSION SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    print("\n=== P2 TIER 1 (TOP 30 CROSS-CHANNEL / PATENT / PUTNAM 89-93) ===")
    t1 = [r for r in records if r["phase2_tier"] == "P2_TIER1_CROSS_CHANNEL_OR_PATENT" and not r["in_existing_repo"]]
    for i, r in enumerate(t1[:30], 1):
        b = r["verified_birth_year"] or (f"{r['est_birth_min']}-{r['est_birth_max']}" if r["est_birth_min"] else "-")
        print(f"{i:2d}. [{r['phase2_score']:5.1f}] {r['display_name']:26s} | p2={r['p2_channels']} | s1={r['s1_channels']} | b={str(b):9s} | {r['p2_works'][0]['title'][:52]}")

    print("\n=== P2 TIER 2 (TOP 30 BLIND-SPOT: CAMBRIDGE / BERKELEY / MIT NON-PHD 3-DOMAIN) ===")
    t2 = [r for r in records if r["phase2_tier"] == "P2_TIER2_BLINDSPOT_HIGH_SIGNAL" and not r["in_existing_repo"]]
    for i, r in enumerate(t2[:30], 1):
        b = r["verified_birth_year"] or (f"{r['est_birth_min']}-{r['est_birth_max']}" if r["est_birth_min"] else "-")
        print(f"{i:2d}. [{r['phase2_score']:5.1f}] {r['display_name']:26s} | p2={r['p2_channels']} | deg={r['degrees']} | b={str(b):5s} | yr={r['first_p2_year']} | {r['p2_works'][0]['title'][:54]}")


if __name__ == "__main__":
    main()
