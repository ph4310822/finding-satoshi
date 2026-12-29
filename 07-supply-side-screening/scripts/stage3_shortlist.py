#!/usr/bin/env python3
"""
Stage 3A: Select Top 30 High-Signal Net-New Candidates across 4 Archetypes
from data/stage2_filtered.json for targeted open-source / career / industry /
C++ / timezone / 2007-2011 exposure cross-tagging.

Outputs:
  - data/stage3_candidates_seed.json
  - data/stage3_candidates_seed.csv
"""

import csv
import json
import os

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
DATA_DIR = os.path.join(BASE_DIR, "data")

# Curated transparent selection across 4 distinct supply-side archetypes
# (every person comes directly from Stage 2 Tier 1 / Tier 2A / Tier 2B net-new pool)
SELECTED_SPECS = [
    # Archetype A: Putnam ∩ Crypto / Systems / Math-Econ (tight undergrad birth window)
    ("david jao", "A_Putnam_Crypto"),
    ("eric kuo", "A_Putnam_Crypto"),
    ("eric smith", "A_Putnam_Crypto"),
    ("hoeteck wee", "A_Putnam_Crypto"),
    ("david steinsaltz", "A_Putnam_Crypto"),

    # Archetype B: Multi-Channel Vanishing / Industry-Pivot Crypto & E-Cash Researchers
    ("moses liskov", "B_MultiChannel_Crypto_ECash"),
    ("zulfikar ramzan", "B_MultiChannel_Crypto_ECash"),
    ("bryan ford", "B_MultiChannel_Crypto_ECash"),
    ("sattam al-riyami", "B_MultiChannel_Crypto_ECash"),
    ("michael wiener", "B_MultiChannel_Crypto_ECash"),
    ("aleksandr yampolskiy", "B_MultiChannel_Crypto_ECash"),
    ("gerrit bleumer", "B_MultiChannel_Crypto_ECash"),
    ("stuart stubblebine", "B_MultiChannel_Crypto_ECash"),
    ("yacov yacobi", "B_MultiChannel_Crypto_ECash"),
    ("chris crutchfield", "B_MultiChannel_Crypto_ECash"),
    ("david schultz", "B_MultiChannel_Crypto_ECash"),
    ("bennet yee", "B_MultiChannel_Crypto_ECash"),
    ("venu vasudevan", "B_MultiChannel_Crypto_ECash"),

    # Archetype C: MIT S.B./M.Eng./S.M. Engineering Blind Spot (E-Cash / Payment / P2P / Byzantine)
    ("jeffrey burstein", "C_MIT_Eng_BlindSpot"),
    ("william schneider", "C_MIT_Eng_BlindSpot"),
    ("xavier brucker", "C_MIT_Eng_BlindSpot"),
    ("binh vo", "C_MIT_Eng_BlindSpot"),
    ("josh cates", "C_MIT_Eng_BlindSpot"),
    ("todd parnell", "C_MIT_Eng_BlindSpot"),
    ("shih-yu wang", "C_MIT_Eng_BlindSpot"),
    ("ariel rideout", "C_MIT_Eng_BlindSpot"),
    ("ellis chi", "C_MIT_Eng_BlindSpot"),
    ("reuben sterling", "C_MIT_Eng_BlindSpot"),
    ("jeffrey cohen", "C_MIT_Eng_BlindSpot"),
    ("mark herschberg", "C_MIT_Eng_BlindSpot"),

    # Archetype D: High-Precision 3-Domain / Merkle-Haber Single-Channel Vanishing Nodes
    ("michael szydlo", "D_SingleChannel_3Domain"),
    ("david margrave", "D_SingleChannel_3Domain"),
    ("erik nordlander", "D_SingleChannel_3Domain"),
    ("andrew albrecht", "D_SingleChannel_3Domain"),
]


def main():
    d = json.load(open(os.path.join(DATA_DIR, "stage2_filtered.json")))
    by_key = {r["canonical_key"]: r for r in d}

    out = []
    missing = []
    for key, arch in SELECTED_SPECS:
        rec = by_key.get(key)
        if not rec:
            missing.append(key)
            continue
        item = {
            "archetype": arch,
            "canonical_key": rec["canonical_key"],
            "display_name": rec["display_name"],
            "stage2_tier": rec["stage2_tier"],
            "stage2_score": rec["stage2_score"],
            "macro_channels": rec["macro_channels"],
            "domain_flags": rec["domain_flags"],
            "work_count": rec["work_count"],
            "first_year": rec["first_year"],
            "last_year": rec["last_year"],
            "verified_birth_year": rec["verified_birth_year"],
            "est_birth_min": rec["est_birth_min"],
            "est_birth_max": rec["est_birth_max"],
            "institutions": rec["institutions"],
            "degrees": rec["degrees"],
            "citation_seeds": rec["citation_seeds"],
            "works": rec["works"][:6],
        }
        out.append(item)

    if missing:
        print("WARNING missing keys:", missing)

    with open(os.path.join(DATA_DIR, "stage3_candidates_seed.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    with open(os.path.join(DATA_DIR, "stage3_candidates_seed.csv"), "w", newline="") as f:
        cols = ["archetype", "display_name", "stage2_tier", "stage2_score", "macro_channels", "first_year", "last_year", "birth", "degrees", "sample_work"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for x in out:
            b = x["verified_birth_year"] or (f"{x['est_birth_min']}-{x['est_birth_max']}" if x["est_birth_min"] else "")
            w.writerow({
                "archetype": x["archetype"],
                "display_name": x["display_name"],
                "stage2_tier": x["stage2_tier"],
                "stage2_score": x["stage2_score"],
                "macro_channels": ";".join(x["macro_channels"]),
                "first_year": x["first_year"] or "",
                "last_year": x["last_year"] or "",
                "birth": b,
                "degrees": ";".join(x["degrees"]),
                "sample_work": x["works"][0]["title"][:110] if x["works"] else "",
            })

    print(f"Selected {len(out)} net-new Stage 3 seed candidates (missing={len(missing)}).")
    for i, x in enumerate(out, 1):
        b = str(x["verified_birth_year"] or (f"{x['est_birth_min']}-{x['est_birth_max']}" if x["est_birth_min"] else "-"))
        print(f"  {i:2d}. [{x['archetype']:27s}] {x['display_name']:26s} | b={b:9s} | {x['works'][0]['title'][:58]}")


if __name__ == "__main__":
    main()
