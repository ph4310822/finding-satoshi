#!/usr/bin/env python3
"""
Phase 4 Final Upstream Blind-Spot Expansion Parser, Deduplicator & Stratifier
Covers: Oxford (UK UTC+0), UCL (UK UTC+0), Princeton (US East UTC-5),
        University of Toronto (Canada UTC-5), NYU (US East UTC-5), UIUC (US Central UTC-6).
Deduplicates against the entire 5,227-person cumulative pool (Stage 1 + Phase 2 + Phase 3).
"""
import csv, glob, json, os, re, sys
from collections import Counter

sys.path.insert(0, "/Users/daniel/workspace/satoshi/07-supply-side-screening/scripts")
from stage1_build import CRYPTO_RE, MONETARY_RE, PROB_RE, SYSTEMS_P2P_RE, parse_person_name
from phase3_build_pool import STRICT_P3_RE, NOISE_WORK_RE, PHASE3_FACULTY_CONTROL

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_P4 = os.path.join(BASE_DIR, "raw", "phase4")
DATA_DIR = os.path.join(BASE_DIR, "data")

INST_META = {
    "oxford": ("I40120149", "University of Oxford", "UK_UTC0"),
    "ucl": ("I45129253", "University College London", "UK_UTC0"),
    "princeton": ("I20089843", "Princeton University", "US_EAST_UTC-5"),
    "toronto": ("I185261750", "University of Toronto", "CANADA_UTC-5"),
    "nyu": ("I57206974", "New York University", "US_EAST_UTC-5"),
    "uiuc": ("I157725225", "University of Illinois Urbana-Champaign", "US_CENTRAL_UTC-6"),
}

PHASE4_FACULTY_CONTROL = set(PHASE3_FACULTY_CONTROL) | {
    "edward felten", "ed felten", "andrew appel", "arvind narayanan", "j alex halderman",
    "alex halderman", "michaels freedman", "jennifer rexford", "larry peterson", "kai li",
    "boaz barak", "robert tarjan", "sanjeev arora", "bernard chazelle", "moses charikar",
    "david lie", "stefan saroiu", "alec wolman", "charles rackoff", "stephen cook",
    "toniann pitassi", "faith ellen", "vassos hadzilacos", "sam toueg", "daniel wigdor",
    "yevgeniy dodis", "victor shoup", "subhash khot", "michael walfish", "jinyang li",
    "dennis shasha", "david mazieres", "indranil gupta", "klara nahrstedt", "nikita borisov",
    "carl gunter", "william sanders", "roy campbell", "ravishankar iyer", "manoj prabhakaran",
    "andrew miller", "sanjay patel", "matt caesar", "p brighton godfrey", "brighten godfrey",
    "bill roscoe", "a w roscoe", "gavin lowe", "andrew martin", "ivan martinovic",
    "kasper rasmussen", "paul goldberg", "michael wooldridge", "samson abramsky",
    "george danezis", "steven murdoch", "nicolas courtois", "mark handley", "brad karp",
    "emiliano de cristofaro", "sarah meiklejohn", "jens groth", "angela sasse", "m angela sasse",
    "marta kwiatkowska", "leslie goldberg", "peter o'hearn", "david pym", "john shawe-taylor",
    "andrew wiles", "simon donaldson", "roger penrose", "andrew yao", "peter sarnak",
    "richard taylor", "benjamin schlein", "christopher skinner", "manjul bhargava",
}

def load_all_existing():
    existing = {}
    for fn, col_ch in [
        ("stage1_pool.csv", "macro_channels"),
        ("phase2_expansion_pool.csv", "p2_channels"),
        ("phase3_expansion_pool.csv", "direct_institutions"),
    ]:
        p = os.path.join(DATA_DIR, fn)
        if not os.path.exists(p): continue
        with open(p, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                ck = row["canonical_key"].strip().lower()
                if ck not in existing:
                    existing[ck] = {"channels": row.get(col_ch, ""), "src": fn}
                else:
                    existing[ck]["channels"] += ";" + row.get(col_ch, "")
    return existing

def main():
    existing = load_all_existing()
    print(f"Loaded prior cumulative pool (Stage 1 + Phase 2 + Phase 3): {len(existing):,} unique persons.")

    works_by_id = {}
    inst_work_counts = Counter()
    for jf in sorted(glob.glob(os.path.join(RAW_P4, "oa_*.json"))):
        m = re.match(r"oa_([a-z]+)_([a-z0-9_]+)_p(\d+)\.json", os.path.basename(jf))
        if not m: continue
        slug, qslug, _ = m.groups()
        js = json.loads(open(jf, encoding="utf-8").read())
        for w in js.get("results", []):
            wid = w.get("id")
            yr = w.get("publication_year")
            title = (w.get("title") or "").strip()
            if not wid or not yr or yr < 1990 or yr > 2008 or not title:
                continue
            if not STRICT_P3_RE.search(title) or NOISE_WORK_RE.search(title):
                continue
            # Also exclude Byzantine archaeology/history/materials, power engineering & pure number-theory noise
            if re.search(r"conjecture|modular form|galois|iwasawa|selmer|tate.?shafarevich|shimura|feynman|string theory|calabi|cohomology|diophantine|rank of elliptic|elliptic curve over|mosaic|archaeolog|egypt|africa|emperor|pagan|orthodox|craftsm|cement|glass|spectroscop|tesserae|medieval|ottoman|roman|christian|sieve method|twist|kac-moody|quadratic number field|division field|character sum|cyclicity of elliptic|function theory|phasor|power grid|earthquake|manuscript|fresco|iconograph|monaster|church|cathedral|art history|ceramic|pottery|coinage of|numismatic", title, re.I):
                continue
            if wid not in works_by_id:
                works_by_id[wid] = {
                    "id": wid, "title": title, "year": yr,
                    "cited_by_count": w.get("cited_by_count") or 0,
                    "authorships": w.get("authorships") or [],
                    "queried_slugs": set(), "queries": set(),
                }
            works_by_id[wid]["queried_slugs"].add(slug)
            works_by_id[wid]["queries"].add(qslug)

    for w in works_by_id.values():
        for s in w["queried_slugs"]:
            inst_work_counts[s] += 1

    print(f"Parsed {len(works_by_id):,} unique strictly-relevant 1990-2008 works across 6 institutions:")
    for s, c in sorted(inst_work_counts.items()):
        print(f"  - {INST_META[s][1]}: {c:,}")

    authors = {}
    for w in works_by_id.values():
        title, yr = w["title"], w["year"]
        domains = set()
        if CRYPTO_RE.search(title): domains.add("Crypto")
        if MONETARY_RE.search(title): domains.add("Monetary")
        if PROB_RE.search(title): domains.add("Probability")
        if SYSTEMS_P2P_RE.search(title): domains.add("Systems_P2P")
        for auth in w["authorships"]:
            aobj = auth.get("author") or {}
            raw_name = (aobj.get("display_name") or "").strip()
            if not raw_name or len(raw_name) < 4: continue
            _, ck, _ = parse_person_name(raw_name)
            if not ck: continue
            direct_slugs = set()
            for inst in (auth.get("institutions") or []):
                iid = (inst.get("id") or "").split("/")[-1]
                iname = (inst.get("display_name") or "").lower()
                for slug, (tiid, tlabel, _) in INST_META.items():
                    if iid == tiid or tlabel.lower() in iname:
                        direct_slugs.add(slug)
            if ck not in authors:
                authors[ck] = {
                    "canonical_key": ck, "display_name": raw_name,
                    "direct_slugs": set(), "domains": set(), "queries": set(),
                    "years": [], "works": [], "citations": 0,
                }
            rec = authors[ck]
            if len(raw_name) > len(rec["display_name"]): rec["display_name"] = raw_name
            rec["direct_slugs"].update(direct_slugs)
            rec["domains"].update(domains)
            rec["queries"].update(w["queries"])
            rec["years"].append(yr)
            rec["works"].append((yr, w["cited_by_count"], title))
            rec["citations"] += w["cited_by_count"]

    rows = []
    tier_counts = Counter()
    net_new_all = 0
    net_new_direct = 0

    for ck, rec in authors.items():
        in_prev = ck in existing
        is_direct = len(rec["direct_slugs"]) > 0
        if not in_prev: net_new_all += 1
        if is_direct and not in_prev: net_new_direct += 1

        is_ctrl = ck in PHASE4_FACULTY_CONTROL
        d_cnt = len(rec["domains"])
        w_cnt = len(rec["works"])
        f_yr, l_yr = min(rec["years"]), max(rec["years"])
        score = 0.0
        reasons = []
        if is_direct: score += 20.0
        if d_cnt >= 3: score += 32.0; reasons.append("3+_Domains")
        elif d_cnt == 2: score += 22.0; reasons.append("2_Domains")
        elif d_cnt == 1: score += 8.0
        if "Crypto" in rec["domains"] and "Monetary" in rec["domains"]: score += 16.0; reasons.append("Crypto+Monetary")
        if "Crypto" in rec["domains"] and "Systems_P2P" in rec["domains"]: score += 12.0; reasons.append("Crypto+Systems_P2P")
        if "ecash_crypto" in rec["queries"] and "p2p_bft" in rec["queries"]: score += 10.0; reasons.append("DualQuery")
        if 1994 <= f_yr <= 2006 and l_yr <= 2007: score += 12.0; reasons.append(f"Pre2008_Vanishing({f_yr}-{l_yr})")
        if 1 <= w_cnt <= 3: score += 8.0
        if not in_prev: score += 8.0
        if any(s in ("oxford", "ucl", "toronto") for s in rec["direct_slugs"]): score += 6.0; reasons.append("UK_or_Canada_English")

        if is_ctrl: tier = "P4_CONTROL_FACULTY"
        elif not is_direct: tier = "P4_EXTERNAL_COAUTHOR"
        elif not in_prev and (d_cnt >= 2 or ("ecash_crypto" in rec["queries"] and "p2p_bft" in rec["queries"])):
            tier = "P4_TIER1_NETNEW_MULTIDOMAIN"
        elif in_prev: tier = "P4_TIER2_CROSS_INTERSECTION"
        else: tier = "P4_TIER3_SINGLE_DOMAIN_DIRECT"
        tier_counts[tier] += 1

        best = sorted(rec["works"], key=lambda x: ((1 if MONETARY_RE.search(x[2]) else 0) + (1 if CRYPTO_RE.search(x[2]) else 0), x[1]), reverse=True)[0]
        rows.append({
            "phase4_tier": tier, "phase4_score": round(score, 1),
            "display_name": rec["display_name"], "canonical_key": ck,
            "in_prev_pool": 1 if in_prev else 0,
            "prev_channels": existing[ck]["channels"][:80] if in_prev else "",
            "direct_institutions": "; ".join(INST_META[s][1] for s in sorted(rec["direct_slugs"])),
            "timezones": "; ".join(sorted({INST_META[s][2] for s in rec["direct_slugs"]})),
            "domain_count": d_cnt, "domains": "+".join(sorted(rec["domains"])) or "Adjacent",
            "work_count": w_cnt, "total_citations": rec["citations"],
            "first_year": f_yr, "last_year": l_yr,
            "reasons": " | ".join(reasons), "sample_title": best[2], "sample_year": best[0],
        })

    order = {"P4_TIER1_NETNEW_MULTIDOMAIN":0,"P4_TIER2_CROSS_INTERSECTION":1,"P4_TIER3_SINGLE_DOMAIN_DIRECT":2,"P4_CONTROL_FACULTY":3,"P4_EXTERNAL_COAUTHOR":4}
    rows.sort(key=lambda r: (order[r["phase4_tier"]], -r["phase4_score"], -r["total_citations"]))
    out_csv = os.path.join(DATA_DIR, "phase4_expansion_pool.csv")
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    summary = {
        "previous_cumulative_all": len(existing),
        "phase4_relevant_works": len(works_by_id),
        "phase4_works_by_institution": dict(inst_work_counts),
        "phase4_unique_authors": len(rows),
        "phase4_net_new_direct": net_new_direct,
        "phase4_net_new_all": net_new_all,
        "new_cumulative_direct_from_base": 5123 + net_new_direct,
        "new_cumulative_all": len(existing) + net_new_all,
        "tier_breakdown": dict(tier_counts),
    }
    json.dump(summary, open(os.path.join(DATA_DIR, "phase4_expansion_summary.json"), "w"), indent=2)
    print(json.dumps(summary, indent=2))

    print("\n=== TOP 30 P4_TIER1_NETNEW_MULTIDOMAIN ===")
    t1 = [r for r in rows if r["phase4_tier"] == "P4_TIER1_NETNEW_MULTIDOMAIN"]
    for i, r in enumerate(t1[:30], 1):
        print(f"{i:2d}. [{r['phase4_score']:4.1f}] {r['display_name']:<26} | {r['direct_institutions']:<36} | {r['first_year']}-{r['last_year']} cit={r['total_citations']:<4} | {r['domains']:<20} | {r['sample_title'][:65]}")

    print("\n=== TOP 15 P4_TIER3 HIGH-SIGNAL (Crypto/ECash/BFT/Mix) ===")
    pat = re.compile(r"payment|cash|money|mint|byzantine|ecdsa|elliptic|merkle|mixnet|sybil|proof.?of.?work|timestamp|blind|quorum|anonymous", re.I)
    t3 = [r for r in rows if r["phase4_tier"] == "P4_TIER3_SINGLE_DOMAIN_DIRECT" and pat.search(r["sample_title"])]
    for i, r in enumerate(t3[:15], 1):
        print(f"{i:2d}. [{r['phase4_score']:4.1f}] {r['display_name']:<26} | {r['direct_institutions']:<36} | {r['first_year']}-{r['last_year']} cit={r['total_citations']:<4} | {r['sample_title'][:65]}")

if __name__ == "__main__":
    main()
