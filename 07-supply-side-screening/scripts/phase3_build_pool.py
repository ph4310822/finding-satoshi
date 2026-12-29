#!/usr/bin/env python3
"""
Phase 3 Upstream Channel Expansion Parser, Deduplicator & Stratifier
Covers: Stanford University, Carnegie Mellon University (CMU), ETH Zurich, and Cornell University (1990-2008).

Deduplicates against the existing 4,960-person combined pool (Stage 1: 4,864 + Phase 2 net-new: 96),
isolates directly affiliated non-faculty authors with multi-domain (Crypto + E-Cash/Monetary + P2P/BFT + Probability)
overlap, and exports:
  - data/phase3_expansion_pool.csv
  - data/phase3_expansion_summary.json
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
    parse_person_name,
)
from stage2_filter import WELL_KNOWN_ACADEMIC_OR_PUBLIC, EAST_RE

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_P3 = os.path.join(BASE_DIR, "raw", "phase3")
DATA_DIR = os.path.join(BASE_DIR, "data")

INST_META = {
    "stanford": ("I97018004", "Stanford University", "US_WEST_UTC-8"),
    "cmu": ("I74973139", "Carnegie Mellon University", "US_EAST_UTC-5"),
    "ethz": ("I35440088", "ETH Zurich", "EUROPE_UTC+1"),
    "cornell": ("I205783295", "Cornell University", "US_EAST_UTC-5"),
}

STRICT_P3_RE = re.compile(
    r"crypt|ecash|e-cash|electronic cash|digital cash|digital currency|micropayment|micro-payment|"
    r"double.?spend|blind signature|timestamp|time-stamp|hash chain|merkle|elliptic curve|"
    r"ecdsa|secp|proof.?of.?work|hashcash|client puzzle|peer-to-peer|peer to peer|\bp2p\b|"
    r"distributed hash|\bdht\b|byzantine|consensus|quorum|sybil|paxos|state machine replication|"
    r"mixnet|mix-net|onion routing|anonym|pseudonym|remailer|unlinkab|zero.?knowledge|"
    r"digital signature|public.?key|secret sharing|electronic voting|e-voting|"
    r"reputation|incentive|mechanism design|auction|trust management|electronic payment|payment system|"
    r"gambler|ruin|random walk|martingale|poisson|secure multi.?party|oblivious transfer|threshold",
    re.I,
)

NOISE_WORK_RE = re.compile(
    r"alcoholics anonymous|alcohol use|genomic|clinical|patient|cancer|farmer|land rights|"
    r"hypothetical questions|conformal field theory|activity recognition|medical|smoking|"
    r"health care|hospital|psychiatric|substance abuse|therapy|rehabilitation|performance-based incentive plan|"
    r"music file sharing|video broadcast|sensor network|ad-hoc network|wireless sensor|"
    r"integrable systems|gene expression|proteomics|mri|fMRI|neuro",
    re.I,
)
PHASE3_FACULTY_CONTROL = set(WELL_KNOWN_ACADEMIC_OR_PUBLIC) | {
    "dan boneh", "john mitchell", "david mazieres", "david dill", "hector garcia-molina",
    "rajeev motwani", "tim roughgarden", "moshe shoham", "yoav shoham", "nick mckeown",
    "mendel rosenblum", "monica lam", "balaji prabhakar", "stephen boyd", "andrea goldsmith",
    "j d tygar", "doug tygar", "j tygar", "adrian perrig", "michael reiter", "david brumley",
    "virgil gligor", "manuel blum", "luis von ahn", "vipul goyal", "elaine shi", "bryan parno",
    "srini seshan", "peter steenkiste", "hui zhang", "david andersen", "mor harchol-balter",
    "tuomas sandholm", "lorrie cranor", "lorrie faith cranor", "anupam datta", "nicolas christin",
    "ueli maurer", "srdjan capkun", "stefan wolf", "martin hirt", "kenneth paterson",
    "david basin", "roger wattenhofer", "gustavo alonso", "thomas gross", "friedemann mattern",
    "christian cachin", "dennis hofheinz", "ewan kirchner", "serge vaudenay", "karl aberer",
    "fred schneider", "fred b schneider", "robbert van renesse", "kenneth birman", "ken birman",
    "emin gun sirer", "emin sirer", "rafael pass", "andrew myers", "lorenzo alvisi",
    "hakim weatherspoon", "joe halpern", "joseph halpern", "joseph y halpern", "eva tardos",
    "jon kleinberg", "dexter kozen", "robert constable", "greg morrisett", "stephen wicker",
    "gun sirer", "pradeep shenoy", "matt franklin", "matthew franklin", "shai halevi",
    "hugo krawczyk", "craig gentry", "brent waters", "amit sahai", "benny pinkas",
    "yehuda lindell", "jonathan katz", "ran canetti", "tal rabin", "moni naor",
    "jan camenisch", "ivan damgard", "ronald cramer", "renato renner", "victor shoup",
    "xavier boyen", "hovav shacham", "elaine shi", "ari juels", "thomas ristenpart",
    "vitaly shmatikov", "michael walfish", "sriram keshav", "johannes gehrke",
    "moti yung", "gene tsudik", "dawn song", "nicholas hopper", "nick hopper",
    "marta kwiatkowska", "paul syverson", "roger dingledine", "nick mathewson",
    "ian goldberg", "michael freedman", "david wagner", "ross anderson", "bart preneel",
    "markus jakobsson", "stuart haber", "scott stornetta", "bruce schneier",
    "manuel blum", "lenore blum", "avrim blum", "guy blelloch", "phillip gibbons",
    "garth gibson", "mahadev satyanarayanan", "randal bryant", "edmund clarke",
    "stephen brookes", "frank pfenning", "robert harper", "jeannette wing",
    "arthur jones", "alan demers", "david gries", "johannes gehrke", "kavita bala",
    "alberto sangiovanni-vincentelli", "john chuang", "christos papadimitriou",
    "luca trevisan", "sanjam garg", "raluca ada popa", "vern paxson", "scott shenker",
    "ion stoica", "john kubiatowicz", "anthony joseph", "eric brewer", "david culler",
    "priya narasimhan", "stefano tessaro", "bernhard plattner", "burkhard stiller",
    "sam toueg", "maurice herlihy", "maurice p herlihy", "christos faloutsos",
    "gregory ganger", "gregory r ganger", "hubert comon", "kevin leyton-brown",
    "kevin leyton\u2010brown", "bradley malin", "ranveer chandra", "indranil gupta",
    "al demers", "benjamin van roy", "amin saberi", "jamie callan", "karen clay",
    "karen b clay", "giovanni felder", "tomas feder", "tomás feder",
}


def load_existing_pools():
    existing = {}
    s1_path = os.path.join(DATA_DIR, "stage1_pool.csv")
    with open(s1_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ck = row["canonical_key"].strip().lower()
            existing[ck] = {
                "source": "stage1",
                "display_name": row["display_name"],
                "channels": row.get("macro_channels", ""),
                "in_existing_repo": row.get("in_existing_repo", "0") == "1",
                "work_count": int(row.get("work_count", 0) or 0),
            }
    p2_path = os.path.join(DATA_DIR, "phase2_expansion_pool.csv")
    with open(p2_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ck = row["canonical_key"].strip().lower()
            if ck not in existing:
                existing[ck] = {
                    "source": "phase2",
                    "display_name": row["display_name"],
                    "channels": row.get("p2_channels", ""),
                    "in_existing_repo": row.get("in_existing_repo", "0") == "1",
                    "work_count": int(row.get("p2_work_count", 0) or 0),
                }
            else:
                existing[ck]["channels"] += "," + row.get("p2_channels", "")
    return existing


def parse_direct_html_alumni():
    """Extract names mentioned on Stanford Crypto / Boneh / ETH Zurich alumni pages."""
    alumni_tags = defaultdict(set)
    html_files = [
        ("stanford_crypto_home.html", "Stanford_Crypto_Page"),
        ("stanford_boneh_students.html", "Stanford_Boneh_Page"),
        ("eth_maurer_group.html", "ETH_Crypto_Page"),
    ]
    for fn, tag in html_files:
        p = os.path.join(RAW_P3, fn)
        if not os.path.exists(p):
            continue
        raw = open(p, errors="ignore").read()
        # Strip tags cleanly to extract candidate name tokens from link texts and list items
        text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
        for m in re.finditer(r">([^<]{3,60})<", text):
            chunk = html.unescape(m.group(1)).strip()
            chunk = re.sub(r"\s+", " ", chunk)
            # Match 2-3 capitalized words typical of person names
            if re.match(r"^[A-Z][a-zA-Z\-']+(?:\s+[A-Z]\.?)?\s+[A-Z][a-zA-Z\-']+$", chunk):
                _, ck_alum, _ = parse_person_name(chunk)
                if ck_alum:
                    alumni_tags[ck_alum].add(tag)
    return alumni_tags


def main():
    existing = load_existing_pools()
    alumni_tags = parse_direct_html_alumni()
    print(f"Loaded existing combined pool: {len(existing):,} unique persons (Stage 1 + Phase 2).")

    # Parse OpenAlex JSONs
    works_by_id = {}
    inst_work_counts = Counter()
    json_files = sorted(glob.glob(os.path.join(RAW_P3, "oa_*.json")))
    for jf in json_files:
        bn = os.path.basename(jf)
        m = re.match(r"oa_([a-z]+)_([a-z0-9_]+)_p(\d+)\.json", bn)
        if not m:
            continue
        slug, qslug, _ = m.groups()
        iid, ilabel, iregion = INST_META[slug]
        try:
            js = json.loads(open(jf, encoding="utf-8").read())
        except Exception as e:
            print(f"  [WARN] Failed to load {bn}: {e}")
            continue
        for w in js.get("results", []):
            wid = w.get("id")
            if not wid:
                continue
            yr = w.get("publication_year")
            if not yr or yr < 1990 or yr > 2008:
                continue
            title = (w.get("title") or "").strip()
            if not title:
                continue
            # Require strict topical relevance on title & reject medical/social/physics noise
            if not STRICT_P3_RE.search(title) or NOISE_WORK_RE.search(title):
                continue
            if wid not in works_by_id:
                works_by_id[wid] = {
                    "id": wid,
                    "title": title,
                    "year": yr,
                    "cited_by_count": w.get("cited_by_count") or 0,
                    "type": w.get("type") or "",
                    "doi": w.get("doi") or "",
                    "authorships": w.get("authorships") or [],
                    "queried_slugs": set(),
                    "queries": set(),
                }
            works_by_id[wid]["queried_slugs"].add(slug)
            works_by_id[wid]["queries"].add(qslug)

    for w in works_by_id.values():
        for slug in w["queried_slugs"]:
            inst_work_counts[slug] += 1

    print(f"Parsed {len(works_by_id):,} unique strictly-relevant 1990-2008 works across 4 institutions:")
    for slug, cnt in sorted(inst_work_counts.items()):
        print(f"  - {INST_META[slug][1]}: {cnt:,} works")

    # Aggregate authors
    authors = {}
    for w in works_by_id.values():
        title = w["title"]
        yr = w["year"]
        domains = set()
        if CRYPTO_RE.search(title):
            domains.add("Crypto")
        if MONETARY_RE.search(title):
            domains.add("Monetary")
        if PROB_RE.search(title):
            domains.add("Probability")
        if SYSTEMS_P2P_RE.search(title):
            domains.add("Systems_P2P")
        if not domains:
            domains.add("Crypto_Or_P2P_Adjacent")

        for auth in w["authorships"]:
            aobj = auth.get("author") or {}
            raw_name = (aobj.get("display_name") or "").strip()
            aid = (aobj.get("id") or "").strip()
            if not raw_name or len(raw_name) < 4:
                continue
            _, ck, _ = parse_person_name(raw_name)
            if not ck:
                continue
            # Check which of the 4 target institutions THIS author is directly affiliated with
            direct_slugs = set()
            other_insts = set()
            for inst in (auth.get("institutions") or []):
                inst_id = (inst.get("id") or "").split("/")[-1]
                inst_name = (inst.get("display_name") or "").strip()
                matched_target = False
                for slug, (tiid, tlabel, _) in INST_META.items():
                    if inst_id == tiid or tlabel.lower() in inst_name.lower():
                        direct_slugs.add(slug)
                        matched_target = True
                if not matched_target and inst_name:
                    other_insts.add(inst_name)

            if ck not in authors:
                authors[ck] = {
                    "canonical_key": ck,
                    "display_name": raw_name,
                    "openalex_ids": set(),
                    "direct_slugs": set(),
                    "queried_slugs": set(),
                    "other_insts": set(),
                    "domains": set(),
                    "queries": set(),
                    "years": [],
                    "works": [],
                    "citations": 0,
                }
            rec = authors[ck]
            if len(raw_name) > len(rec["display_name"]):
                rec["display_name"] = raw_name
            if aid:
                rec["openalex_ids"].add(aid.split("/")[-1])
            rec["direct_slugs"].update(direct_slugs)
            rec["queried_slugs"].update(w["queried_slugs"])
            rec["other_insts"].update(other_insts)
            rec["domains"].update(domains)
            rec["queries"].update(w["queries"])
            rec["years"].append(yr)
            rec["works"].append((yr, w["cited_by_count"], title, w["id"]))
            rec["citations"] += w["cited_by_count"]

    # Score and stratify
    rows = []
    tier_counts = Counter()
    net_new_direct_total = 0
    net_new_all_total = 0

    for ck, rec in authors.items():
        in_prev = ck in existing
        in_repo = existing[ck]["in_existing_repo"] if in_prev else False
        prev_channels = existing[ck]["channels"] if in_prev else ""
        if not in_prev:
            net_new_all_total += 1

        is_direct = len(rec["direct_slugs"]) > 0
        if is_direct and not in_prev:
            net_new_direct_total += 1

        # Check East Asia only (when not directly affiliated with target Western universities)
        all_other_str = " ".join(rec["other_insts"])
        is_east_only = (not is_direct) and bool(EAST_RE.search(all_other_str))

        is_faculty_control = ck in PHASE3_FACULTY_CONTROL or in_repo
        # Clean domain count (exclude generic fallback if real domains exist)
        real_domains = [d for d in rec["domains"] if d != "Crypto_Or_P2P_Adjacent"]
        domain_cnt = len(real_domains)
        work_cnt = len(rec["works"])
        first_yr = min(rec["years"])
        last_yr = max(rec["years"])
        atags = sorted(alumni_tags.get(ck, set()))

        # Compute priority score for Phase 3 vanishing-node hunt
        score = 0.0
        reasons = []

        if is_direct:
            score += 20.0
            reasons.append("Direct_Target_Inst:" + "/".join(sorted(rec["direct_slugs"])))
        if domain_cnt >= 3:
            score += 32.0
            reasons.append(f"3+_Domains({'+'.join(sorted(real_domains))})")
        elif domain_cnt == 2:
            score += 22.0
            reasons.append(f"2_Domains({'+'.join(sorted(real_domains))})")
        elif domain_cnt == 1:
            score += 8.0
            reasons.append(f"1_Domain({real_domains[0]})")

        if "Crypto" in real_domains and "Monetary" in real_domains:
            score += 14.0
            reasons.append("Crypto+Monetary")
        if "Crypto" in real_domains and "Systems_P2P" in real_domains:
            score += 12.0
            reasons.append("Crypto+Systems_P2P")
        if "ecash_crypto" in rec["queries"] and "p2p_bft" in rec["queries"]:
            score += 10.0
            reasons.append("DualQuery(ECash∩P2P_BFT)")

        # Era / vanishing-node signal
        if 1994 <= first_yr <= 2006 and last_yr <= 2007:
            score += 12.0
            reasons.append(f"Pre2008_VanishingWindow({first_yr}-{last_yr})")
        elif 1993 <= first_yr <= 2007:
            score += 6.0
            reasons.append(f"TargetWindow({first_yr}-{last_yr})")

        if 1 <= work_cnt <= 3:
            score += 8.0
            reasons.append(f"SparseFootprint(n={work_cnt})")
        elif work_cnt >= 10:
            score -= 15.0
            reasons.append(f"HighVolumeAcademic(n={work_cnt})")

        if atags:
            score += 6.0
            reasons.append("AlumniPage:" + ",".join(atags))

        if not in_prev:
            score += 8.0
            reasons.append("NetNew_vs_4960")
        else:
            # Cross-channel bonus if previously in Putnam / MIT / Berkeley / Cambridge / Patents
            if any(k in prev_channels for k in ("CH3_Putnam", "E2_PUTNAM", "CH3_MIT", "E1_BERKELEY", "E1_CAMBRIDGE", "E3_IND_PATENTS")):
                score += 12.0
                reasons.append(f"CrossChannel_Hit({prev_channels})")

        # Assign tier
        if is_faculty_control:
            tier = "P3_CONTROL_FACULTY_OR_KNOWN"
        elif not is_direct:
            tier = "P3_EXTERNAL_COAUTHOR"
        elif not in_prev and (domain_cnt >= 2 or ("ecash_crypto" in rec["queries"] and "p2p_bft" in rec["queries"])):
            tier = "P3_TIER1_NETNEW_MULTIDOMAIN"
        elif in_prev and is_direct:
            tier = "P3_TIER2_CROSS_INTERSECTION"
        else:
            tier = "P3_TIER3_SINGLE_DOMAIN_DIRECT"

        tier_counts[tier] += 1

        # Pick best representative title (preferring multi-domain or highest-cited)
        best_work = sorted(rec["works"], key=lambda x: (
            (1 if MONETARY_RE.search(x[2]) else 0) + (1 if CRYPTO_RE.search(x[2]) else 0) + (1 if SYSTEMS_P2P_RE.search(x[2]) else 0),
            x[1]
        ), reverse=True)[0]

        inst_labels = [INST_META[s][1] for s in sorted(rec["direct_slugs"])]
        tz_labels = sorted({INST_META[s][2] for s in rec["direct_slugs"]})

        rows.append({
            "phase3_tier": tier,
            "phase3_score": round(score, 1),
            "display_name": rec["display_name"],
            "canonical_key": ck,
            "openalex_id": ";".join(sorted(rec["openalex_ids"])[:2]),
            "in_prev_4960": 1 if in_prev else 0,
            "prev_channels": prev_channels,
            "direct_institutions": "; ".join(inst_labels),
            "timezones": "; ".join(tz_labels),
            "domain_count": domain_cnt,
            "domains": "+".join(sorted(real_domains)) if real_domains else "Adjacent",
            "work_count": work_cnt,
            "total_citations": rec["citations"],
            "first_year": first_yr,
            "last_year": last_yr,
            "alumni_tags": ";".join(atags),
            "reasons": " | ".join(reasons),
            "sample_title": best_work[2],
            "sample_year": best_work[0],
        })

    # Sort cleanly: Tier 1 first, then Tier 2, then Tier 3, then Control, then External; by score desc
    tier_order = {
        "P3_TIER1_NETNEW_MULTIDOMAIN": 0,
        "P3_TIER2_CROSS_INTERSECTION": 1,
        "P3_TIER3_SINGLE_DOMAIN_DIRECT": 2,
        "P3_CONTROL_FACULTY_OR_KNOWN": 3,
        "P3_EXTERNAL_COAUTHOR": 4,
    }
    rows.sort(key=lambda r: (tier_order[r["phase3_tier"]], -r["phase3_score"], -r["domain_count"], -r["total_citations"]))

    out_csv = os.path.join(DATA_DIR, "phase3_expansion_pool.csv")
    fieldnames = [
        "phase3_tier", "phase3_score", "display_name", "canonical_key", "openalex_id",
        "in_prev_4960", "prev_channels", "direct_institutions", "timezones",
        "domain_count", "domains", "work_count", "total_citations",
        "first_year", "last_year", "alumni_tags", "reasons", "sample_title", "sample_year",
    ]
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    summary = {
        "previous_combined_pool": len(existing),
        "phase3_relevant_works": len(works_by_id),
        "phase3_works_by_institution": dict(inst_work_counts),
        "phase3_unique_authors_all": len(rows),
        "phase3_net_new_authors_all": net_new_all_total,
        "phase3_net_new_direct_affiliated": net_new_direct_total,
        "new_combined_pool_direct_only": len(existing) + net_new_direct_total,
        "new_combined_pool_all": len(existing) + net_new_all_total,
        "tier_breakdown": dict(tier_counts),
    }
    with open(os.path.join(DATA_DIR, "phase3_expansion_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("\n=== PHASE 3 EXPANSION SUMMARY ===")
    print(json.dumps(summary, indent=2))

    print("\n=== TOP 35 P3_TIER1_NETNEW_MULTIDOMAIN ===")
    t1 = [r for r in rows if r["phase3_tier"] == "P3_TIER1_NETNEW_MULTIDOMAIN"]
    for i, r in enumerate(t1[:35], 1):
        print(f"{i:2d}. [{r['phase3_score']:4.1f}] {r['display_name']} | {r['direct_institutions']} | {r['first_year']}-{r['last_year']} (n={r['work_count']}, cit={r['total_citations']}) | {r['domains']} | {r['sample_title'][:75]}")

    print("\n=== TOP 15 P3_TIER1 PER INSTITUTION (Balanced Check) ===")
    for slug, (_, ilabel, _) in INST_META.items():
        sub = [r for r in t1 if ilabel in r["direct_institutions"]]
        print(f"\n-- {ilabel} (Tier 1 total: {len(sub)}) --")
        for i, r in enumerate(sub[:8], 1):
            print(f"  {i}. [{r['phase3_score']:4.1f}] {r['display_name']} ({r['first_year']}-{r['last_year']}, n={r['work_count']}, {r['domains']}) — {r['sample_title'][:70]}")

    print("\n=== TOP 15 P3_TIER2_CROSS_INTERSECTION ===")
    t2 = [r for r in rows if r["phase3_tier"] == "P3_TIER2_CROSS_INTERSECTION"]
    for i, r in enumerate(t2[:15], 1):
        print(f"{i:2d}. [{r['phase3_score']:4.1f}] {r['display_name']} | {r['direct_institutions']} ∩ [{r['prev_channels']}] | {r['first_year']}-{r['last_year']} | {r['sample_title'][:65]}")


if __name__ == "__main__":
    main()
