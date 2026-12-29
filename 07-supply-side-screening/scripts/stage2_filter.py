#!/usr/bin/env python3
"""
Stage 2: Hard-Field Filtering & "Vanishing Node" Stratification
Reads data/stage1_pool.json (4,864 unique persons) and applies ONLY
non-spoofable structural/timeline/region bounds + academic exposure stratification:
  - Age / era window (target birth 1965-1978, buffer 1962-1981)
  - Region / timezone filter (exclude unambiguous East Asia / Australia-only affiliations;
    preserve verified West and unknown-region entries for Stage 3 verification)
  - Prolific-academic vs. Vanishing-node stratification
  - Multi-tier prioritization (Tier 1, Tier 2A, Tier 2B, Tier 3, Control/Excluded)

Outputs:
  - data/stage2_filtered.json
  - data/stage2_filtered.csv
  - data/stage2_summary.json
"""

import csv
import json
import os
import re
from collections import Counter

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
DATA_DIR = os.path.join(BASE_DIR, "data")

WEST_INST_PATTERNS = [
    r"\bmit\b", r"massachusetts institute", r"harvard", r"princeton", r"stanford",
    r"berkeley", r"\bcaltech\b", r"california institute", r"cornell", r"\bcmu\b",
    r"carnegie mellon", r"waterloo", r"toronto", r"british columbia", r"mcgill",
    r"queen'?s university", r"carleton", r"cambridge", r"oxford", r"imperial",
    r"university college london", r"\bucl\b", r"edinburgh", r"bristol", r"royal holloway",
    r"\beth\b", r"zurich", r"zürich", r"epfl", r"saarland", r"mpi", r"max planck",
    r"nyu", r"new york university", r"columbia", r"yale", r"brown", r"duke",
    r"chicago", r"michigan", r"washington", r"rice", r"pennsylvania", r"upenn",
    r"ucla", r"ucsd", r"ucsb", r"uci", r"uc davis", r"uc santa", r"johns hopkins",
    r"maryland", r"virginia", r"texas", r"austin", r"georgia tech", r"georgia institute",
    r"illinois", r"uiuc", r"wisconsin", r"minnesota", r"purdue", r"indiana",
    r"northwestern", r"rutgers", r"stony brook", r"massachusetts", r"umass",
    r"dartmouth", r"williams college", r"swarthmore", r"harvey mudd", r"macalester",
    r"oberlin", r"pomona", r"amherst", r"tufts", r"boston", r"northeastern",
    r"utah", r"colorado", r"arizona", r"florida", r"north carolina", r"unc\b",
    r"ohio state", r"penn state", r"vanderbilt", r"emory", r"rochester",
    r"case western", r"rensselaer", r"wpi", r"cal poly", r"rose-hulman",
    r"virginia tech", r"notre dame", r"georgetown", r"brandeis", r"wesleyan",
    r"lehigh", r"pittsburgh", r"simon fraser", r"alberta", r"montreal",
    r"mcMaster", r"western ontario", r"ottawa", r"dalhousie", r"york university",
    r"manitoba", r"saskatchewan", r"calgary", r"victoria", r"leuven", r"inria",
    r"ens\b", r"ruhr", r"bochum", r"darmstadt", r"tübingen", r"tubingen",
    r"dresden", r"karlsruhe", r"aarhus", r"eindhoven", r"radboud", r"nijmegen",
    r"delft", r"twente", r"tampere", r"helsinki", r"aalto", r"kth", r"chalmers",
    r"barcelona", r"madrid", r"rome", r"milan", r"salerno", r"pisa", r"bologna",
    r"dublin", r"trinity college", r"galway", r"warwick", r"manchester",
    r"southampton", r"glasgow", r"st andrews", r"newcastle", r"sheffield",
    r"rsa laboratories", r"bell labs", r"ibm", r"microsoft", r"intel", r"hp labs",
    r"xerox", r"parc", r"sri", r"rand", r"nrl", r"nist", r"mitre", r"certicom",
]
WEST_RE = re.compile("|".join(WEST_INST_PATTERNS), re.I)

EAST_ASIA_AU_PATTERNS = [
    r"tsinghua", r"peking university", r"fudan", r"shanghai jiao", r"zhejiang",
    r"nanjing", r"ustc", r"chinese academy", r"beijing", r"wuhan", r"huazhong",
    r"xidian", r"harbin", r"university of tokyo", r"kyoto university", r"osaka university",
    r"tokyo institute", r"waseda", r"keio", r"tohoku", r"nagoya", r"tsukuba",
    r"\bntt\b", r"fujitsu", r"hitachi", r"toshiba", r"\bkaist\b", r"seoul national",
    r"yonsei", r"korea university", r"postech", r"national taiwan", r"academia sinica",
    r"national university of singapore", r"\bnus\b", r"nanyang technological",
    r"hong kong", r"melbourne", r"sydney", r"queensland", r"monash", r"unsw",
    r"australian national", r"\bcsiro\b", r"wollongong", r"macquarie", r"auckland",
    r"waikato", r"iit\b", r"indian institute", r"tifr", r"iisc",
]
EAST_RE = re.compile("|".join(EAST_ASIA_AU_PATTERNS), re.I)

# Known high-profile / established senior cryptographers or canonical public figures
# (kept in data as CONTROL_PUBLIC_FIGURE so we don't pollute the hidden/vanishing hunt)
WELL_KNOWN_ACADEMIC_OR_PUBLIC = {
    "silvio micali", "ronald rivest", "ron rivest", "adi shamir", "whitfield diffie",
    "martin hellman", "ralph merkle", "david chaum", "stuart haber", "scott stornetta",
    "nancy lynch", "barbara liskov", "shafi goldwasser", "oded goldreich", "avi wigderson",
    "dan boneh", "mihir bellare", "phillip rogaway", "ran canetti", "moti yung",
    "hugo krawczyk", "bart preneel", "ross anderson", "bruce schneier", "matt blaze",
    "avi rubin", "aviel rubin", "richard lipton", "andrew odlyzko", "adam back",
    "hal finney", "nick szabo", "wei dai", "craig wright", "ian goldberg",
    "david wagner", "dawn song", "yevgeniy dodis", "anna lysyanskaya", "craig gentry",
    "rafael pass", "dahlia malkhi", "michael reiter", "james aspnes", "tuomas sandholm",
    "markus jakobsson", "ari juels", "helger lipmaa", "colin boyd", "jan camenisch",
    "paul syverson", "roger dingledine", "nick mathewson", "michael freedman",
    "david mazieres", "gene tsudik", "tal rabin", "moni naor", "benny pinkas",
    "amit sahai", "brent waters", "jonathan katz", "yehuda lindell", "ivan damgard",
    "jean-jacques quisquater", "jacques stern", "david pointcheval", "tatsuaki okamoto",
    "kazue sako", "victor shoup", "neal koblitz", "scott vanstone", "alfred menezes",
    "paul van oorschot", "kaisa nyberg", "lars knudsen", "eli biham", "vincent rijmen",
    "joan daemen", "antoine joux", "tanja lange", "daniel bernstein", "d. bernstein",
    "christof paar", "ahmad-reza sadeghi", "stefan brands", "andrew yao",
    "leslie lamport", "marshall pease", "robert shostak", "fred schneider",
    "lorenzo alvisi", "miguel castro", "robert morris", "hari balakrishnan",
    "frans kaashoek", "nick feamster", "srinivasan seshan", "stefan savage",
    "vern paxson", "adrian perrig", "eric brewer", "scott shenker", "ion stoica",
    "sylvia ratnasamy", "antony rowstron", "peter druschel", "ben zhao",
    "john kubiatowicz", "seth james nielson", "kiran kedlaya", "terence tao",
    "noam elkies", "bjorn poonen", "noam shazeer", "david savitt", "henry cohn",
    "robert kleinberg", "jon kleinberg", "ravi vakil", "jacob lurie",
    "manjul bhargava", "ciprian manolescu", "kannan soundararajan", "soundararajan kannan",
}


def classify_age(rec):
    by = rec.get("verified_birth_year")
    bmin = rec.get("est_birth_min")
    bmax = rec.get("est_birth_max")
    fy = rec.get("first_year")

    if by:
        if 1965 <= by <= 1978:
            return "VERIFIED_IN_WINDOW", f"exact birth={by} in [1965,1978]"
        elif 1962 <= by <= 1981:
            return "BORDERLINE_AGE", f"exact birth={by} in buffer [1962,1981]"
        else:
            return "EXCLUDED_AGE", f"exact birth={by} outside [1962,1981]"

    if bmin and bmax:
        # Putnam undergrad window
        if bmin <= 1978 and bmax >= 1965:
            return "PUTNAM_IN_WINDOW", f"Putnam est birth [{bmin},{bmax}] overlaps [1965,1978]"
        elif bmin <= 1981 and bmax >= 1962:
            return "BORDERLINE_AGE", f"Putnam est birth [{bmin},{bmax}] overlaps buffer"
        else:
            return "EXCLUDED_AGE", f"Putnam est birth [{bmin},{bmax}] outside buffer"

    if fy:
        if fy <= 1987:
            return "LIKELY_SENIOR_PRE1965", f"first_year={fy} <= 1987"
        elif 1988 <= fy <= 2008:
            return "PROXY_IN_WINDOW", f"first_year={fy} in [1988,2008]"
    return "UNKNOWN_AGE", "no year metadata"


def classify_region(rec):
    inst_blob = " ".join(rec.get("institutions") or [])
    works_blob = " ".join((w.get("venue") or "") + " " + (w.get("title") or "") for w in rec.get("works") or [])
    full_blob = inst_blob + " " + works_blob

    # Putnam is strictly US/Canada colleges; MIT DSpace is strictly MIT (US)
    if "CH3_PUTNAM" in rec["channels"] or "CH3_MIT_DSPACE" in rec["channels"]:
        return "VERIFIED_WEST", "North America (Putnam/MIT)"

    has_west = bool(WEST_RE.search(inst_blob))
    has_east = bool(EAST_RE.search(inst_blob))
    if has_west:
        return "VERIFIED_WEST", f"West inst ({inst_blob[:60]})"
    if has_east and not has_west:
        return "EXCLUDED_REGION_EAST_AU", f"East Asia/AU inst ({inst_blob[:60]})"

    # Check venue/title only for unmistakable East Asia / AU exclusives if inst empty
    if not inst_blob and EAST_RE.search(works_blob) and not WEST_RE.search(works_blob):
        return "EXCLUDED_REGION_EAST_AU", "East Asia/AU venue clue"

    return "UNKNOWN_REGION", "no explicit affiliation in Stage 1 metadata"


def classify_exposure(rec):
    key = rec["canonical_key"]
    wc = rec["work_count"]
    ep = rec["eprint_total"]
    ly = rec.get("last_year") or 0
    degs = set(rec.get("degrees") or [])

    if key in WELL_KNOWN_ACADEMIC_OR_PUBLIC:
        return "CONTROL_KNOWN_FIGURE"
    if ep >= 8 or wc >= 10:
        return "PROLIFIC_ACADEMIC"

    # Check non-PhD MIT engineering degree
    is_eng_masters = bool(degs & {"M.Eng.", "S.M.", "S.B."}) and "Ph.D." not in degs and "Sc.D." not in degs
    if is_eng_masters:
        return "VANISHING_ENG_DEGREE"
    if wc <= 3 and ly <= 2007:
        return "VANISHING_SPARSE_PRE2008"
    if wc <= 5:
        return "LOW_EXPOSURE"
    return "MODERATE_EXPOSURE"


def compute_stage2_score(rec, age_cls, reg_cls, exp_cls):
    score = 0.0
    reasons = []

    # 1. Cross-channel strength (up to +40)
    mc = rec["macro_channel_count"]
    if mc >= 3:
        score += 35
        reasons.append(f"{mc} independent channels")
    elif mc == 2:
        score += 22
        reasons.append("2 independent channels")

    # Special ultra-rare intersections
    mcs = set(rec["macro_channels"])
    if "CH3_Putnam" in mcs and ({"CH2_CryptoVenue", "CH1_Citation", "CH3_MIT_Thesis", "CH5_arXiv"} & mcs):
        score += 18
        reasons.append("Putnam ∩ Crypto/Systems/arXiv")
    if "CH1_Citation" in mcs and ({"CH3_MIT_Thesis", "CH5_arXiv", "CH2_CryptoVenue"} & mcs):
        score += 12
        reasons.append("Haber/Merkle Citation ∩ Technical Channel")
    if "CH3_MIT_Thesis" in mcs and ({"CH1_Citation", "CH2_CryptoVenue", "CH5_arXiv"} & mcs):
        score += 10
        reasons.append("MIT Thesis ∩ External Channel")

    # 2. Interdisciplinary domain breadth (up to +24)
    df = rec["domain_flags"]
    dc = rec["domain_count"]
    score += dc * 5
    if df["crypto"] and df["monetary"]:
        score += 8
        reasons.append("Crypto+Monetary")
    if df["crypto"] and df["probability"]:
        score += 6
        reasons.append("Crypto+Probability/Math")
    if df["crypto"] and df["systems_p2p"]:
        score += 6
        reasons.append("Crypto+Systems/P2P")

    # 3. Direct Haber-Stornetta / Bayer timestamping citation bonus
    seeds = set(rec.get("citation_seeds") or [])
    if seeds & {"haber1991", "bayer1993", "haber1997"}:
        score += 8
        reasons.append(f"Cited {','.join(sorted(seeds))}")
    elif "merkle1980" in seeds:
        score += 4
        reasons.append("Cited merkle1980")

    # 4. Age & Region precision bonuses
    if age_cls == "VERIFIED_IN_WINDOW":
        score += 12
        reasons.append(f"LC/Repo verified birth {rec['verified_birth_year']}")
    elif age_cls == "PUTNAM_IN_WINDOW":
        score += 9
        reasons.append(f"Putnam birth window {rec['est_birth_min']}-{rec['est_birth_max']}")
    elif age_cls == "BORDERLINE_AGE":
        score -= 4

    if reg_cls == "VERIFIED_WEST":
        score += 6

    # 5. Vanishing-node / blind-spot bonus
    if exp_cls == "VANISHING_ENG_DEGREE":
        score += 14
        reasons.append("MIT S.B./M.Eng./S.M. non-PhD blind spot")
    elif exp_cls == "VANISHING_SPARSE_PRE2008":
        score += 8
        reasons.append("Sparse pre-2008 footprint (<=3 works, last<=2007)")
    elif exp_cls == "LOW_EXPOSURE":
        score += 4

    # 6. Net-new bonus (prioritize candidates NOT already audited in repo)
    if not rec["in_existing_repo"]:
        score += 5
        reasons.append("Net-new (not in prior repo audits)")

    # Penalize single-initial ambiguous keys like "c. carlet" so full names surface first
    if re.match(r"^[a-z]\.\s", rec["canonical_key"]):
        score -= 10
        reasons.append("Initial-only author name (needs disambiguation)")

    return round(score, 1), reasons


def run_stage2():
    pool = json.load(open(os.path.join(DATA_DIR, "stage1_pool.json")))
    filtered = []

    for rec in pool:
        age_cls, age_note = classify_age(rec)
        reg_cls, reg_note = classify_region(rec)
        exp_cls = classify_exposure(rec)
        score, reasons = compute_stage2_score(rec, age_cls, reg_cls, exp_cls)

        # Determine Stage 2 Tier
        if age_cls in ("EXCLUDED_AGE", "LIKELY_SENIOR_PRE1965"):
            tier = "EXCLUDED_AGE_OR_SENIOR"
        elif reg_cls == "EXCLUDED_REGION_EAST_AU":
            tier = "EXCLUDED_REGION"
        elif exp_cls in ("CONTROL_KNOWN_FIGURE", "PROLIFIC_ACADEMIC"):
            tier = "CONTROL_ACADEMIC_OR_PUBLIC"
        else:
            # Passes hard filters and is not a prolific career academic / known public figure
            is_initial_only = bool(re.match(r"^[a-z]\.\s", rec["canonical_key"]))
            if rec["macro_channel_count"] >= 2 and not is_initial_only:
                tier = "TIER_1_MULTI_CHANNEL_VANISHING"
            elif exp_cls == "VANISHING_ENG_DEGREE":
                tier = "TIER_2A_MIT_ENG_MASTERS_BLINDSPOT"
            elif (
                ("CH1_CITATION" in rec["channels"] and rec["domain_count"] >= 2 and rec["work_count"] <= 4 and not is_initial_only)
                or (rec["domain_count"] >= 3 and not is_initial_only)
                or ("CH3_MIT_DSPACE" in rec["channels"] and not is_initial_only)
            ):
                tier = "TIER_2B_INTERDISCIPLINARY_VANISHING"
            else:
                tier = "TIER_3_BROAD_RESERVE"

        out = dict(rec)
        out["age_class"] = age_cls
        out["age_note"] = age_note
        out["region_class"] = reg_cls
        out["region_note"] = reg_note
        out["exposure_class"] = exp_cls
        out["stage2_tier"] = tier
        out["stage2_score"] = score
        out["stage2_reasons"] = reasons
        filtered.append(out)

    tier_order = {
        "TIER_1_MULTI_CHANNEL_VANISHING": 1,
        "TIER_2A_MIT_ENG_MASTERS_BLINDSPOT": 2,
        "TIER_2B_INTERDISCIPLINARY_VANISHING": 3,
        "TIER_3_BROAD_RESERVE": 4,
        "CONTROL_ACADEMIC_OR_PUBLIC": 5,
        "EXCLUDED_REGION": 6,
        "EXCLUDED_AGE_OR_SENIOR": 7,
    }
    filtered.sort(key=lambda r: (tier_order[r["stage2_tier"]], -r["stage2_score"], r["canonical_key"]))

    with open(os.path.join(DATA_DIR, "stage2_filtered.json"), "w") as f:
        json.dump(filtered, f, indent=2, ensure_ascii=False)

    csv_fields = [
        "stage2_tier", "stage2_score", "display_name", "canonical_key",
        "in_existing_repo", "macro_channel_count", "macro_channels",
        "domain_count", "crypto", "monetary", "probability", "systems_p2p",
        "age_class", "verified_birth_year", "est_birth_min", "est_birth_max",
        "region_class", "exposure_class", "work_count", "first_year", "last_year",
        "institutions", "degrees", "citation_seeds", "stage2_reasons", "sample_title",
    ]
    with open(os.path.join(DATA_DIR, "stage2_filtered.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in filtered:
            w.writerow({
                "stage2_tier": r["stage2_tier"],
                "stage2_score": r["stage2_score"],
                "display_name": r["display_name"],
                "canonical_key": r["canonical_key"],
                "in_existing_repo": int(r["in_existing_repo"]),
                "macro_channel_count": r["macro_channel_count"],
                "macro_channels": ";".join(r["macro_channels"]),
                "domain_count": r["domain_count"],
                "crypto": int(r["domain_flags"]["crypto"]),
                "monetary": int(r["domain_flags"]["monetary"]),
                "probability": int(r["domain_flags"]["probability"]),
                "systems_p2p": int(r["domain_flags"]["systems_p2p"]),
                "age_class": r["age_class"],
                "verified_birth_year": r["verified_birth_year"] or "",
                "est_birth_min": r["est_birth_min"] or "",
                "est_birth_max": r["est_birth_max"] or "",
                "region_class": r["region_class"],
                "exposure_class": r["exposure_class"],
                "work_count": r["work_count"],
                "first_year": r["first_year"] or "",
                "last_year": r["last_year"] or "",
                "institutions": "; ".join(r["institutions"]),
                "degrees": ";".join(r["degrees"]),
                "citation_seeds": ";".join(r["citation_seeds"]),
                "stage2_reasons": " | ".join(r["stage2_reasons"]),
                "sample_title": r["works"][0]["title"][:120] if r["works"] else "",
            })

    tier_counts = Counter(r["stage2_tier"] for r in filtered)
    age_counts = Counter(r["age_class"] for r in filtered)
    reg_counts = Counter(r["region_class"] for r in filtered)
    exp_counts = Counter(r["exposure_class"] for r in filtered)

    def preview(tier_name, n=25):
        rows = [r for r in filtered if r["stage2_tier"] == tier_name]
        return [
            {
                "name": r["display_name"],
                "score": r["stage2_score"],
                "in_repo": r["in_existing_repo"],
                "channels": r["macro_channels"],
                "domains": [k for k, v in r["domain_flags"].items() if v],
                "years": [r["first_year"], r["last_year"]],
                "birth": r["verified_birth_year"] or (f"{r['est_birth_min']}-{r['est_birth_max']}" if r["est_birth_min"] else None),
                "inst": r["institutions"][:2],
                "degrees": r["degrees"],
                "works": r["work_count"],
                "sample_title": r["works"][0]["title"][:95] if r["works"] else "",
            }
            for r in rows[:n]
        ]

    summary = {
        "total_input": len(filtered),
        "tier_counts": dict(tier_counts),
        "net_new_by_tier": dict(Counter(r["stage2_tier"] for r in filtered if not r["in_existing_repo"])),
        "age_counts": dict(age_counts),
        "region_counts": dict(reg_counts),
        "exposure_counts": dict(exp_counts),
        "tier1_top25": preview("TIER_1_MULTI_CHANNEL_VANISHING", 30),
        "tier2a_top25": preview("TIER_2A_MIT_ENG_MASTERS_BLINDSPOT", 25),
        "tier2b_top20": preview("TIER_2B_INTERDISCIPLINARY_VANISHING", 20),
    }
    with open(os.path.join(DATA_DIR, "stage2_summary.json"), "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("=== STAGE 2 COUNTS ===")
    print(json.dumps({k: v for k, v in summary.items() if not k.startswith("tier1_") and not k.startswith("tier2")}, indent=2, ensure_ascii=False))
    print("\n=== TIER 1 (TOP 25 MULTI-CHANNEL VANISHING NODES) ===")
    for x in summary["tier1_top25"][:25]:
        print(f"  [{x['score']:5.1f}] {x['name']:26s} | new={not x['in_repo']} | {x['channels']} | dom={x['domains']} | yrs={x['years']} | birth={x['birth']} | {x['sample_title'][:55]}")
    print("\n=== TIER 2A (TOP 20 MIT M.Eng./S.M./S.B. BLIND SPOT) ===")
    for x in summary["tier2a_top25"][:20]:
        print(f"  [{x['score']:5.1f}] {x['name']:26s} | deg={x['degrees']} | birth={x['birth']} | yrs={x['years']} | {x['sample_title'][:65]}")


if __name__ == "__main__":
    run_stage2()
