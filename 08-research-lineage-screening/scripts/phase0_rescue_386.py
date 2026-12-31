#!/usr/bin/env python3
"""
Phase 0: Rescue the 386 dropped faculty & evergreen researchers from 07-supply-side-screening
and compute exact 2007-2010 Publication Lull Index + V4 bimodal scoring via OpenAlex API.
"""
import csv
import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
SRC_CSV = "/Users/daniel/workspace/satoshi/07-supply-side-screening/data/rescreen_v2_full_pool.csv"
os.makedirs(f"{BASE}/data", exist_ok=True)
os.makedirs(f"{BASE}/raw", exist_ok=True)
os.makedirs(f"{BASE}/reports", exist_ok=True)

# Undisputed mega-celebrities / already-falsified public Bitcoin/crypto stars
HARD_CELEB_SKIP = {
    "mihir bellare", "ran canetti", "dan boneh", "oded goldreich", "shai halevi",
    "amit sahai", "moti yung", "yehuda lindell", "victor shoup", "ronald cramer",
    "moni naor", "bart preneel", "ivan damgard", "ivan damgård", "rafail ostrovsky",
    "ueli maurer", "nancy a. lynch", "nancy lynch", "silvio micali", "ronald l. rivest",
    "ronald rivest", "adi shamir", "whitfield diffie", "martin hellman", "bruce schneier",
    "philip rogaway", "phillip rogaway", "david chaum", "hal finney", "adam back",
    "nick szabo", "wei dai", "craig wright", "peter todd", "len sassaman",
    "craig gentry", "brent waters", "brent r. waters", "yevgeniy dodis", "anna lysyanskaya",
    "tal rabin", "shafi goldwasser", "hugo krawczyk", "ross anderson", "ross j. anderson",
    "gene tsudik", "robert t. morris", "barbara liskov", "leslie lamport", "dahlial malkhi",
    "dahlia malkhi", "miguel castro", "roger dingledine", "nick mathewson", "ian goldberg",
    "paul syverson", "matthew green", "jonathan katz", "boaz barak", "salil vadhan",
    "avi wigderson", "manuel blum", "richard lipton", "joseph y. halpern", "tuomas sandholm",
    "rafael pass", "michael backes", "ari juels", "adrian perrig", "jan camenisch",
    "markus jakobsson", "david mazieres", "david mazières", "hari balakrishnan",
    "frans kaashoek", "ion stoica", "scott shenker", "sylvia ratnasamy", "ben y. zhao",
    "anthony d. joseph", "dawn song", "dan wallach", "edward felten", "steven bellovin",
    "matt blaze", "gene spafford", "eugene h. spafford", "martin abadi", "martín abadi",
    "david wagner", "vern paxson", "stefan savage", "geoffrey m. voelker",
    "christopher kruegel", "giovanni vigna", "wenke lee", "michael reiter", "michael k. reiter",
    "kenneth p. birman", "ken birman", "robbie van renesse", "robbert van renesse",
    "rachid guerraoui", "lorenzo alvisi", "christian cachin", "elaine shi", "vitalik buterin",
    "gavin andresen", "gregory maxwell", "pieter wuille", "jeff garzik",
    "michael scott",  # MIRACL career crypto-lib author
    "kaoru kurosawa", "willy susilo", "dengguo feng", "man ho au", "fangguo zhang",
    "zhenfu cao", "zhengjun cao", "victor k. wei", "tatsuaki okamoto", "kaisa nyberg",
    "jacques stern", "david pointcheval", "antoine joux", "jean-sebastien coron",
    "claude crepeau", "gilles brassard", "daniel j. bernstein", "tanja lange",
    "ninghui li", "elisa bertino", "sushil jajodia", "ravi sandhu", "virgil gligor",
    "john mitchell", "andrew myers", "fred b. schneider", "david evans",
}

NON_WEST_COUNTRIES = {"CN", "JP", "KR", "TW", "HK", "SG", "AU", "NZ", "IN", "VN", "TH", "MY", "ID", "IR", "PK", "TR", "SA", "AE", "OM", "EG", "ZA", "BR", "AR", "CL", "MX"}
WEST_COUNTRIES = {"US", "GB", "CA", "IE", "CH", "DE", "FR", "NL", "BE", "AT", "SE", "NO", "DK", "FI", "IT", "ES", "PT", "LU"}
PRIMARY_WEST = {"US", "GB", "CA", "IE"}


def fetch_json(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "satoshi-v4-audit/1.0 (mailto:research@satoshi-audit.org)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def normalize_name(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def score_lull_and_profile(row, oa_author):
    counts = {}
    if oa_author:
        for item in (oa_author.get("counts_by_year") or []):
            y = item.get("year")
            c = item.get("works_count", 0)
            if y is not None:
                counts[int(y)] = int(c)
    c_02_06 = sum(counts.get(y, 0) for y in range(2002, 2007))
    c_07_10 = sum(counts.get(y, 0) for y in range(2007, 2011))
    c_11_15 = sum(counts.get(y, 0) for y in range(2011, 2016))
    c_total = oa_author.get("works_count", 0) if oa_author else int(row.get("work_count") or 0)

    r_02_06 = c_02_06 / 5.0
    r_07_10 = c_07_10 / 4.0
    r_11_15 = c_11_15 / 5.0
    baseline = max(r_02_06, r_11_15, 0.5)
    lull = round(1.0 - (r_07_10 / baseline), 3)

    # Extract country & institutions from OpenAlex
    countries = set()
    insts = []
    if oa_author:
        for aff in (oa_author.get("affiliations") or []):
            inst = aff.get("institution") or {}
            if inst.get("country_code"):
                countries.add(inst["country_code"])
            if inst.get("display_name"):
                yrs = aff.get("years", [])
                yr_str = f"({min(yrs)}-{max(yrs)})" if yrs else ""
                insts.append(f"{inst['display_name']}{yr_str}")
        for inst in (oa_author.get("last_known_institutions") or []):
            if inst.get("country_code"):
                countries.add(inst["country_code"])
            if inst.get("display_name") and inst["display_name"] not in " ".join(insts):
                insts.append(inst["display_name"])

    # Determine region
    if countries and countries.issubset(NON_WEST_COUNTRIES):
        region = "NON_WEST"
    elif countries & PRIMARY_WEST:
        region = "PRIMARY_WEST"
    elif countries & WEST_COUNTRIES or row.get("region_class") == "VERIFIED_WEST":
        region = "EUROPE_OR_WEST"
    else:
        region = "UNKNOWN"

    # Compute V4 rescue score
    score = 0
    reasons = []
    fy = int(row.get("first_year") or 0)
    ly = int(row.get("last_year") or 0)
    if 1990 <= fy <= 2005:
        score += 10
        reasons.append(f"era_ok({fy})")
    elif 1986 <= fy <= 2007:
        score += 5
        reasons.append(f"era_edge({fy})")
    elif fy > 0 and fy < 1986:
        score -= 10
        reasons.append(f"too_early({fy})")

    if region == "PRIMARY_WEST":
        score += 12
        reasons.append("primary_west")
    elif region == "EUROPE_OR_WEST":
        score += 6
        reasons.append("west_eu")
    elif region == "NON_WEST":
        score -= 40
        reasons.append("non_west")

    doms = set(d.strip().lower() for d in (row.get("domains") or "").split(";") if d.strip())
    titles_l = (row.get("sample_titles") or "").lower()
    if any(k in titles_l for k in ["cash", "payment", "micropayment", "mint", "currency", "scrip", "coin", "auction", "incentive", "economic"]):
        score += 12
        reasons.append("monetary_incentive")
    if any(k in titles_l for k in ["timestamp", "time-stamp", "merkle", "hash", "byzantine", "consensus", "sybil", "peer-to-peer", "p2p", "broadcast", "quorum"]):
        score += 12
        reasons.append("ts_bft_p2p")
    if any(k in titles_l for k in ["elliptic", "ecdsa", "signature", "crypt", "puzzle", "proof of work", "zero-knowledge", "anonym"]):
        score += 8
        reasons.append("crypto")
    if any(k in titles_l for k in ["probabil", "stochastic", "markov", "poisson", "random", "game theory", "nash", "bayesian"]):
        score += 8
        reasons.append("prob_game")
    if any(k in titles_l for k in ["c++", "windows", "prototype", "implementation", "system", "practical", "efficient"]):
        score += 8
        reasons.append("sys_proto")

    inst_str = " | ".join(insts[:5]) if insts else (row.get("institutions") or "")
    inst_l = inst_str.lower()
    if any(k in inst_l for k in ["microsoft", "hewlett-packard", "hp labs", "ibm", "bell labs", "at&t", "parc", "sri", "rsa", "certicom", "intel", "sandia", "mitre", "royal holloway", "waterloo", "bristol", "cambridge", "purdue", "johns hopkins"]):
        score += 12
        reasons.append("target_lab_or_hub")

    # Lull scoring (crucial Phase 0 upgrade!)
    if counts:
        if c_07_10 <= 4 and c_02_06 >= 3 and lull >= 0.5:
            score += 20
            reasons.append(f"strong_lull_07_10(lull={lull},02-06={c_02_06},07-10={c_07_10})")
        elif c_07_10 <= 8 and lull >= 0.3:
            score += 10
            reasons.append(f"mod_lull_07_10(lull={lull},07-10={c_07_10})")
        elif c_07_10 >= 25:
            score -= 18
            reasons.append(f"hyper_prolific_07_10({c_07_10})")
        elif c_07_10 >= 15:
            score -= 8
            reasons.append(f"busy_07_10({c_07_10})")
    else:
        reasons.append("no_oa_counts")

    return {
        "display_name": row["display_name"],
        "old_bucket": row["bucket"],
        "v4_phase0_score": score,
        "region": region,
        "countries": ";".join(sorted(countries)),
        "first_year": fy,
        "last_year_in_07": ly,
        "oa_works_total": c_total,
        "works_2002_2006": c_02_06,
        "works_2007_2010": c_07_10,
        "works_2011_2015": c_11_15,
        "lull_index_07_10": lull,
        "oa_id": (oa_author.get("id") or "") if oa_author else "",
        "institutions": inst_str[:220],
        "domains": row.get("domains", ""),
        "reasons": ";".join(reasons),
        "sample_titles": (row.get("sample_titles") or "")[:240],
    }


def main():
    rows = [
        r for r in csv.DictReader(open(SRC_CSV, encoding="utf-8"))
        if r["bucket"] in ("FAMOUS_FACULTY_OR_CELEB", "PROLIFIC_CONTROL")
    ]
    print(f"Loaded {len(rows)} dropped faculty/evergreen rows from 07 pool.")

    to_query = []
    skipped_celebs = []
    for r in rows:
        nm = normalize_name(r["display_name"])
        if nm in HARD_CELEB_SKIP:
            skipped_celebs.append(r["display_name"])
            continue
        if r["region_class"] == "NON_WEST" or r["full_name_ok"] != "True":
            continue
        to_query.append(r)

    print(f"Skipped {len(skipped_celebs)} undisputed celebs; querying OpenAlex for {len(to_query)} non-celeb faculty/evergreen nodes...")

    raw_cache_path = f"{BASE}/raw/phase0_openalex_authors.json"
    cache = json.load(open(raw_cache_path)) if os.path.exists(raw_cache_path) else {}

    results = []
    for idx, r in enumerate(to_query, 1):
        name = r["display_name"].strip()
        if name not in cache:
            q = urllib.parse.quote(name)
            url = f"https://api.openalex.org/authors?search={q}&per-page=3"
            try:
                data = fetch_json(url)
                # Pick best matching author (prefer CS/Math/Eng with works around 1990-2015)
                best = None
                for a in data.get("results", []):
                    dn = normalize_name(a.get("display_name", ""))
                    if dn == normalize_name(name) or normalize_name(name).split()[-1] in dn:
                        best = a
                        break
                if best is None and data.get("results"):
                    best = data["results"][0]
                cache[name] = best
            except Exception as e:
                cache[name] = None
            time.sleep(0.12)
            if idx % 25 == 0:
                print(f"  Queried {idx}/{len(to_query)}...")
                with open(raw_cache_path, "w") as f:
                    json.dump(cache, f)

        scored = score_lull_and_profile(r, cache.get(name))
        results.append(scored)

    with open(raw_cache_path, "w") as f:
        json.dump(cache, f)

    results.sort(key=lambda x: (x["v4_phase0_score"], x["lull_index_07_10"]), reverse=True)

    out_csv = f"{BASE}/data/phase0_rescued_386.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    # Summary stats
    west_ok = [x for x in results if x["region"] != "NON_WEST"]
    strong_lull = [x for x in west_ok if "strong_lull_07_10" in x["reasons"]]
    mod_lull = [x for x in west_ok if "mod_lull_07_10" in x["reasons"]]
    summary = {
        "total_386_input": len(rows),
        "skipped_undisputed_celebs": len(skipped_celebs),
        "queried_non_celeb_faculty": len(to_query),
        "western_or_unknown_survivors": len(west_ok),
        "strong_lull_07_10_count": len(strong_lull),
        "mod_lull_07_10_count": len(mod_lull),
        "top_25": west_ok[:25],
    }
    with open(f"{BASE}/data/phase0_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print(f"Phase 0 DONE. Western/Unknown={len(west_ok)}, strong_lull={len(strong_lull)}, mod_lull={len(mod_lull)}")
    for i, x in enumerate(west_ok[:20], 1):
        print(f"  #{i:2d} [{x['v4_phase0_score']:3d}] {x['display_name']} ({x['countries'] or x['region']}) | 02-06:{x['works_2002_2006']} 07-10:{x['works_2007_2010']} 11-15:{x['works_2011_2015']} lull={x['lull_index_07_10']} | {x['institutions'][:55]}")


if __name__ == "__main__":
    main()
