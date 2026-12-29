#!/usr/bin/env python3
"""
Stage 3B: Emit structured cross-tagged Stage 3 shortlist (34 evaluated net-new candidates)
combining Stage 2 quantitative records with Stage 3 web/career/industry cross-tagging.
Outputs:
  - data/stage3_shortlist.json
  - data/stage3_shortlist.csv
"""

import csv
import json
import os

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
DATA_DIR = os.path.join(BASE_DIR, "data")

# Cross-tagged Stage 3 findings for all 34 seed candidates (facts separated from gaps)
STAGE3_TAGS = {
    "michael szydlo": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 1,
        "career_path": "Harvard Math PhD (1999) -> RSA Labs Senior Research Scientist (2000-2007) -> Akamai Senior Software Developer / Manager (2007-2011)",
        "timezone_region": "US East (Cambridge/Bedford MA, UTC-5) [Verified]",
        "birth_est": "~1971-1973 (PhD 1999) [Inferred]",
        "industry_pivot": "YES (exited RSA crypto research into Akamai distributed systems engineering in 2007)",
        "cpp_systems_signal": "HIGH (Akamai global CDN rate-limiting & distributed controllers; low-space Merkle algorithms)",
        "exposure_2007_2011": "LOW academic exposure (stopped publishing crypto papers after leaving RSA in 2007)",
        "hard_exclusion": "NONE",
    },
    "moses liskov": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 2,
        "career_path": "MIT CS PhD (2004, Amortized E-Cash w/ Micali; Tweakable Block Ciphers w/ Rivest & Wagner) -> William & Mary Asst Prof -> MITRE Corp (2009)",
        "timezone_region": "US East (VA/MA, UTC-5) [Verified]",
        "birth_est": "1975 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (left academia in 2009 to join MITRE applied cryptography)",
        "cpp_systems_signal": "MODERATE/UNVERIFIED (Mobile Proactive Secret Sharing 2008; applied crypto at MITRE)",
        "exposure_2007_2011": "LOW-MODERATE (transitioned out of faculty role in 2009)",
        "hard_exclusion": "NONE",
    },
    "michael wiener": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 3,
        "career_path": "Waterloo B.A.Sc. EE/CS (1986) -> Bell-Northern Research -> Entrust (early PKI architect) -> Irdeto (white-box crypto & tamper resistance)",
        "timezone_region": "Canada East (Ottawa ON, UTC-5) [Verified]",
        "birth_est": "~1963-1964 (B.A.Sc. 1986) [Borderline upper edge]",
        "industry_pivot": "YES (career industrial cryptographer, never career university faculty)",
        "cpp_systems_signal": "HIGH (Entrust PKI & Irdeto white-box C/C++ software tamper-resistance; DES Cracker; parallel collision search on hashes & ECC)",
        "exposure_2007_2011": "MODERATE (SAC 2007 Program Chair; later wrote personal finance blog Michael James on Money)",
        "hard_exclusion": "NONE (borderline age ~1964, within 1962-1981 buffer)",
    },
    "bennet yee": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 4,
        "career_path": "Oregon State BS Math/CE -> CMU CS PhD (advisor Doug Tygar; e-commerce & cryptographic postage) -> Microsoft -> UCSD Faculty (1996-2003) -> Google SWE (2003+)",
        "timezone_region": "US West (California, UTC-8) [Verified]",
        "birth_est": "~1966-1970 (CMU PhD ~1994, UCSD 1996) [Inferred]",
        "industry_pivot": "YES (left UCSD academia in 2003 for Google systems/security engineering; prior Microsoft SWE)",
        "cpp_systems_signal": "VERY HIGH (Microsoft SWE; Google Native Client C++ SFI; ALTS applied crypto; secure coprocessors)",
        "exposure_2007_2011": "LOW academic exposure post-2003 (industrial engineer at Google)",
        "hard_exclusion": "NONE",
    },
    "zulfikar ramzan": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 5,
        "career_path": "MIT EECS PhD (2001, advisor Ron Rivest; Group blind digital signatures) -> Bell Labs -> DoCoMo USA Labs -> Symantec STAR Tech Dir (2007-2009) -> Immunet/Sourcefire (2010)",
        "timezone_region": "US West (California, UTC-8) [Verified]",
        "birth_est": "1975 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (career industry cryptographer & Windows security/malware tech director)",
        "cpp_systems_signal": "HIGH (Symantec STAR Windows malware/reputation architecture; Immunet cloud AV)",
        "exposure_2007_2011": "HIGH corporate/conference exposure (Crimeware book 2008; Crypto 2010 General Chair)",
        "hard_exclusion": "NONE (high public executive/conference workload in 2008-2010 is soft constraint)",
    },
    "stuart stubblebine": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 6,
        "career_path": "AT&T Labs -> VP & Cryptographer CertCo (1998-2001) -> Independent Founder, Stubblebine Research Labs LLC (2001-2015) & Stubblebine Consulting",
        "timezone_region": "US (NJ/NY East Coast UTC-5 & UC Davis 2002-2004) [Verified]",
        "birth_est": "~1964-1968 (PhD/AT&T early 1990s) [Inferred]",
        "industry_pivot": "YES (independent solo lab/consultant 2001-2015 — rare autonomous work schedule)",
        "cpp_systems_signal": "MODERATE/UNVERIFIED (PKI, timestamps, certifying data, bit commitment, expert witness)",
        "exposure_2007_2011": "LOW-MODERATE (solo consulting/expert witness 2009-2010; 2010 bit commitment paper)",
        "hard_exclusion": "NONE",
    },
    "aleksandr yampolskiy": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 7,
        "career_path": "Yale Crypto PhD (2006, Data Entanglement / VRFs) -> Microsoft / Oracle -> Goldman Sachs (late 2000s) -> Gilt Groupe CISO (~2009-2010) -> SecurityScorecard CEO",
        "timezone_region": "US East (New York NY, UTC-5) [Verified]",
        "birth_est": "~1978-1980 (Yale PhD 2006) [Inferred; verify exact birth]",
        "industry_pivot": "YES (left academia in 2006 into Microsoft/Oracle/Goldman Sachs finance security)",
        "cpp_systems_signal": "MODERATE-HIGH (Microsoft, Oracle, Goldman Sachs trading/entitlement infrastructure)",
        "exposure_2007_2011": "LOW academic exposure (stopped publishing after 2007 Data Entanglement journal paper)",
        "hard_exclusion": "NONE (verify exact birth year in Stage 4)",
    },
    "sattam al-riyami": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 8,
        "career_path": "Royal Holloway Univ of London PhD (2004, Elliptic Curve Pairings; 2002 Renewing Cryptographic Timestamps; 2003 Certificateless PKC) -> vanished from public academia post-2006",
        "timezone_region": "UK (London, UTC+0) [Verified through 2004-2006; post-2006 location unverified]",
        "birth_est": "~1974-1979 (PhD 2004) [Inferred]",
        "industry_pivot": "UNVERIFIED / VANISHED (disappeared from public crypto literature after ~2006)",
        "cpp_systems_signal": "UNVERIFIED (strong elliptic curve & timestamping mastery)",
        "exposure_2007_2011": "VERY LOW (classic academic vanishing node post-2006)",
        "hard_exclusion": "NONE (check post-2006 location in Stage 4)",
    },
    "jeffrey burstein": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 9,
        "career_path": "MIT EECS M.Eng. (May 1998, Ron Rivest group, 'An Implementation of MicroMint' hash-collision electronic cash) -> completely vanished from public academic/media web",
        "timezone_region": "US (MIT, UTC-5) [Verified 1998; post-1998 unverified]",
        "birth_est": "1975 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (non-PhD M.Eng. engineering exit in 1998; zero academic papers thereafter)",
        "cpp_systems_signal": "HIGH-POTENTIAL (built actual MicroMint hash-collision coin implementation in 1998)",
        "exposure_2007_2011": "ZERO PUBLIC EXPOSURE (complete vanishing node)",
        "hard_exclusion": "NONE",
    },
    "todd parnell": {
        "stage3_verdict": "STAGE4_TOP10",
        "stage3_rank": 10,
        "career_path": "MIT EECS S.B./M.Eng. (1999, 'Anonymous Authentication of Membership in Dynamic Groups') -> Trilogy Development Group SWE (Austin TX; patent on peer ownership of shared objects)",
        "timezone_region": "US Central (Austin TX, UTC-6) [Verified]",
        "birth_est": "1977 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (non-PhD M.Eng. exit to closed-source enterprise SWE in 1999)",
        "cpp_systems_signal": "HIGH (enterprise distributed/peer shared-object software + Apache Commons math contributions)",
        "exposure_2007_2011": "VERY LOW (vanished from academia after 1999)",
        "hard_exclusion": "NONE",
    },
    "xavier brucker": {
        "stage3_verdict": "STAGE4_RESERVE_VANISHING",
        "stage3_rank": 11,
        "career_path": "MIT S.M. Engineering Systems/TPP (2002, electronic payment systems taxonomy & double-spending prevention) -> vanished from public web",
        "timezone_region": "US/Europe (MIT 2002; likely French/Western) [Partial]",
        "birth_est": "1976 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (exited academia after 2002 S.M.)",
        "cpp_systems_signal": "LOW/UNVERIFIED (policy/systems taxonomy focus rather than low-level C++)",
        "exposure_2007_2011": "ZERO PUBLIC EXPOSURE",
        "hard_exclusion": "NONE",
    },
    "ariel rideout": {
        "stage3_verdict": "STAGE4_RESERVE_VANISHING",
        "stage3_rank": 12,
        "career_path": "MIT EECS M.Eng. (2005, Apuma spam proxy using Hashcash proof-of-work & micro-payments/micro-bonds) -> exited academia",
        "timezone_region": "US (MIT 2005) [Verified 2005]",
        "birth_est": "~1981-1982 (M.Eng. 2005) [Borderline young]",
        "industry_pivot": "YES (non-PhD M.Eng. exit in 2005)",
        "cpp_systems_signal": "MODERATE (built Apuma proxy plugin system; Hashcash familiarity)",
        "exposure_2007_2011": "VERY LOW",
        "hard_exclusion": "NONE (borderline young ~1981-1982)",
    },
    "binh vo": {
        "stage3_verdict": "STAGE3_HOLD_YOUNG",
        "stage3_rank": 13,
        "career_path": "MIT B.S. (2005) / M.Eng. (Feb 2007, 'A Fair Payment System with Online Anonymous Transfer')",
        "timezone_region": "US (MIT 2007) [Verified]",
        "birth_est": "~1983 (B.S. 2005) [Likely outside 1965-1978 core]",
        "industry_pivot": "YES (M.Eng. exit 2007)",
        "cpp_systems_signal": "MODERATE",
        "exposure_2007_2011": "LOW",
        "hard_exclusion": "AGE_LIKELY_TOO_YOUNG (B.S. 2005 implies ~1983 birth, age 25 in 2008)",
    },
    "chris crutchfield": {
        "stage3_verdict": "STAGE3_HOLD_YOUNG",
        "stage3_rank": 14,
        "career_path": "UC Berkeley undergrad (~2006) -> MIT CSAIL M.S. (MD6 hash function team w/ Rivest) -> Snap Inc. / UCSD",
        "timezone_region": "US (CA/MA) [Verified]",
        "birth_est": "~1983-1985 (Berkeley undergrad 2006) [Too young]",
        "industry_pivot": "YES",
        "cpp_systems_signal": "HIGH",
        "exposure_2007_2011": "LOW-MODERATE",
        "hard_exclusion": "AGE_LIKELY_TOO_YOUNG (undergrad ~2006 implies ~1984 birth)",
    },
    "david jao": {
        "stage3_verdict": "STAGE3_ACADEMIC_CONTROL",
        "stage3_rank": 15,
        "career_path": "MIT BS (1998, Putnam, Bucsela Prize) -> Harvard Math PhD -> Microsoft Research -> Univ of Waterloo Prof (2006+, SIDH co-inventor)",
        "timezone_region": "Canada East (Waterloo ON, UTC-5) [Verified]",
        "birth_est": "1975-1978 [Putnam 1995-1997]",
        "industry_pivot": "NO (continuous active professor since 2006 + Microsoft Research postdoc)",
        "cpp_systems_signal": "MODERATE (ARM pairing crypto, US Patent 7,856,100 in 2010)",
        "exposure_2007_2011": "HIGH academic activity (continuous 2008-2010 publications)",
        "hard_exclusion": "NONE (retained as high-capability academic control)",
    },
    "bryan ford": {
        "stage3_verdict": "STAGE3_ACADEMIC_CONTROL",
        "stage3_rank": 16,
        "career_path": "MIT PhD (Sep 2008, P2P NAT traversal) -> MPI-SWS Germany Postdoc (2008-2009) -> Yale Asst Prof (Sep 2009) -> EPFL",
        "timezone_region": "Germany UTC+1 (2008-2009!) -> US East UTC-5 (Sep 2009+)",
        "birth_est": "1973 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "NO (continuous academic track)",
        "cpp_systems_signal": "VERY HIGH (P2P networking, OS, consensus)",
        "exposure_2007_2011": "HIGH academic activity + located in Germany (UTC+1) during Bitcoin 2008-2009 launch",
        "hard_exclusion": "SOFT_TIMEZONE_2008_2009 (MPI Germany postdoc 2008-2009)",
    },
    "david schultz": {
        "stage3_verdict": "STAGE3_HOLD_VERIFY",
        "stage3_rank": 17,
        "career_path": "UC Berkeley -> MIT CSAIL PhD track under Barbara Liskov (Program Counter Security Model 2005; Mobile Proactive Secret Sharing 2008; IFDB PostgreSQL)",
        "timezone_region": "US (CA/MA, UTC-5) [Verified]",
        "birth_est": "~1980-1983 [Inferred]",
        "industry_pivot": "LATE (still MIT PhD student in 2008-2012)",
        "cpp_systems_signal": "HIGH (C source transformation, PostgreSQL)",
        "exposure_2007_2011": "MODERATE (MIT grad student)",
        "hard_exclusion": "NONE",
    },
    "mark herschberg": {
        "stage3_verdict": "STAGE3_HIGH_EXPOSURE",
        "stage3_rank": 18,
        "career_path": "MIT BS/M.Eng. (1997 under Rivest, Java e-voting) -> startup CTO, HBS software, MIT UPOP instructor, author",
        "timezone_region": "US East (NY/MA, UTC-5) [Verified]",
        "birth_est": "~1974-1975 (M.Eng. 1997) [Inferred]",
        "industry_pivot": "YES (startup CTO)",
        "cpp_systems_signal": "MODERATE (Java-centric thesis; startup CTO)",
        "exposure_2007_2011": "HIGH public executive/teaching profile",
        "hard_exclusion": "NONE",
    },
    "jeffrey cohen": {
        "stage3_verdict": "STAGE3_HOLD_YOUNG",
        "stage3_rank": 19,
        "career_path": "MIT M.Eng. (2007, Information Slicing keyless anonymity) -> Akamai -> Northwestern/UChicago lecturer",
        "timezone_region": "US (MA/IL) [Verified]",
        "birth_est": "~1982-1984 (M.Eng. 2007) [Likely young]",
        "industry_pivot": "YES (Akamai -> teaching)",
        "cpp_systems_signal": "MODERATE (Python/web teaching focus)",
        "exposure_2007_2011": "MODERATE",
        "hard_exclusion": "NONE",
    },
    "hoeteck wee": {
        "stage3_verdict": "STAGE3_ACADEMIC_CONTROL",
        "stage3_rank": 20,
        "career_path": "MIT BS (Putnam 1998-2000) -> UC Berkeley PhD -> Columbia Postdoc (2007-2008) -> ENS Paris / NTT Research",
        "timezone_region": "US East (2007-2008) -> Europe/Singapore/US",
        "birth_est": "1978-1981 [Putnam 1998-2000]",
        "industry_pivot": "NO (pure theoretical cryptographer)",
        "cpp_systems_signal": "LOW (pure theory)",
        "exposure_2007_2011": "HIGH academic activity (STOC 2009)",
        "hard_exclusion": "NONE",
    },
    "gerrit bleumer": {
        "stage3_verdict": "STAGE3_REGION_BORDERLINE",
        "stage3_rank": 21,
        "career_path": "German cryptographer (blind signatures/e-cash) -> Senior Cryptography Architect at Francotyp-Postalia (Germany); author Electronic Postage Systems (2007)",
        "timezone_region": "Germany (UTC+1) [Outside UTC-8..UTC+0 core]",
        "birth_est": "~1964-1968 [Inferred]",
        "industry_pivot": "YES (Francotyp-Postalia)",
        "cpp_systems_signal": "HIGH (HSM & secure metering)",
        "exposure_2007_2011": "HIGH (2007 Springer book; 2010 Encyclopedia board)",
        "hard_exclusion": "SOFT_TIMEZONE_GERMANY (UTC+1)",
    },
    "yacov yacobi": {
        "stage3_verdict": "STAGE3_SENIOR_LIKELY",
        "stage3_rank": 22,
        "career_path": "Technion PhD -> Bellcore Senior Scientist -> Microsoft Research (e-cash risk management, partial real-time audits)",
        "timezone_region": "US West (Redmond WA, UTC-8) [Verified]",
        "birth_est": "Pre-1960 likely (Technion PhD ~1980s, Bellcore 1980s-90s)",
        "industry_pivot": "YES (industrial research at Bellcore/MSR)",
        "cpp_systems_signal": "MODERATE",
        "exposure_2007_2011": "MODERATE",
        "hard_exclusion": "AGE_LIKELY_SENIOR (career active since 1980s)",
    },
    "josh cates": {
        "stage3_verdict": "EXCLUDED_HARD_DECEASED",
        "stage3_rank": 99,
        "career_path": "MIT EECS M.Eng. (2003, Chord/DHash DHT), Vividon, VMware",
        "timezone_region": "US (MA/CA)",
        "birth_est": "1977-03-31 [Verified]",
        "industry_pivot": "N/A",
        "cpp_systems_signal": "VERY HIGH",
        "exposure_2007_2011": "N/A",
        "hard_exclusion": "HARD_PHYSICAL_EXCLUSION: Deceased January 2, 2004 (verified via Legacy.com & MIT 6.828 JOS dedication)",
    },
    "eric smith": {
        "stage3_verdict": "EXCLUDED_HOMONYM_COLLISION",
        "stage3_rank": 98,
        "career_path": "Homonym collision: 1994 Putnam student != D. Eric Smith (Caltech BS 1987, UT Austin Physics PhD 1993, Santa Fe Institute)",
        "timezone_region": "US",
        "birth_est": "Mismatch (SFI D. Eric Smith ~1965; Putnam student ~1974)",
        "industry_pivot": "N/A",
        "cpp_systems_signal": "N/A",
        "exposure_2007_2011": "N/A",
        "hard_exclusion": "HOMONYM_DISAMBIGUATION: Two distinct people merged on 'eric smith'",
    },
    "eric kuo": {
        "stage3_verdict": "EXCLUDED_HOMONYM_COLLISION",
        "stage3_rank": 97,
        "career_path": "Homonym risk: MIT Putnam 1995-97 / Bucsela Prize 1999 Eric H. Kuo (combinatorics / graphical condensation) vs 2008 Multivariate PKC author",
        "timezone_region": "US (MIT)",
        "birth_est": "1976-1978 (MIT Putnam)",
        "industry_pivot": "UNVERIFIED",
        "cpp_systems_signal": "UNVERIFIED",
        "exposure_2007_2011": "LOW",
        "hard_exclusion": "HOMONYM_RISK: Requires verifying whether ePrint 2008 author is the MIT Putnam combinatorialist",
    },
    "william schneider": {
        "stage3_verdict": "STAGE3_VANISHED_NO_WEB_TRACE",
        "stage3_rank": 23,
        "career_path": "MIT S.B./M.Eng. (1999, 'Enforcing honest behavior in agent economics') -> zero unambiguous web trace",
        "timezone_region": "US (MIT 1999)",
        "birth_est": "1976 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (non-PhD exit)",
        "cpp_systems_signal": "UNVERIFIED",
        "exposure_2007_2011": "ZERO PUBLIC EXPOSURE",
        "hard_exclusion": "NONE (too common a name without secondary employer lead)",
    },
    "shih-yu wang": {
        "stage3_verdict": "STAGE3_VANISHED_NO_WEB_TRACE",
        "stage3_rank": 24,
        "career_path": "MIT S.B./M.Eng. (1999, 'Automating the United States payment system') -> zero unambiguous web trace",
        "timezone_region": "US (MIT 1999)",
        "birth_est": "1976 [Verified: MIT DSpace LC Authority]",
        "industry_pivot": "YES (non-PhD exit)",
        "cpp_systems_signal": "UNVERIFIED",
        "exposure_2007_2011": "ZERO PUBLIC EXPOSURE",
        "hard_exclusion": "NONE",
    },
    "ellis chi": {
        "stage3_verdict": "STAGE3_VANISHED_NO_WEB_TRACE",
        "stage3_rank": 25,
        "career_path": "MIT M.Eng. (1997, 'Clearinghouse--a payment framework for distributed object systems') -> zero web trace",
        "timezone_region": "US (MIT 1997)",
        "birth_est": "~1974-1975 (M.Eng. 1997)",
        "industry_pivot": "YES (non-PhD exit)",
        "cpp_systems_signal": "UNVERIFIED",
        "exposure_2007_2011": "ZERO PUBLIC EXPOSURE",
        "hard_exclusion": "NONE",
    },
    "reuben sterling": {
        "stage3_verdict": "STAGE3_HOLD_YOUNG",
        "stage3_rank": 26,
        "career_path": "MIT M.Eng. (2006, Byzantine fault-tolerant synchronous communication / NTP)",
        "timezone_region": "US (MIT 2006)",
        "birth_est": "~1982-1984 (M.Eng. 2006)",
        "industry_pivot": "YES",
        "cpp_systems_signal": "HIGH (embedded/Byzantine)",
        "exposure_2007_2011": "LOW",
        "hard_exclusion": "NONE (borderline young)",
    },
    "david steinsaltz": {
        "stage3_verdict": "STAGE3_ACADEMIC_CONTROL",
        "stage3_rank": 27,
        "career_path": "Yale Putnam 1985 -> probability/demography academic (Oxford/Berkeley)",
        "timezone_region": "US/UK (UTC+0)",
        "birth_est": "1964-1968 [Putnam 1985]",
        "industry_pivot": "NO (pure probability/demography academic, no crypto/systems record)",
        "cpp_systems_signal": "LOW",
        "exposure_2007_2011": "MODERATE academic",
        "hard_exclusion": "NO_CRYPTO_SYSTEMS_EVIDENCE",
    },
    "venu vasudevan": {
        "stage3_verdict": "STAGE3_LOW_FIT_TOPIC",
        "stage3_rank": 28,
        "career_path": "Motorola Labs (ad hoc credit transfers 2007; cited Merkle 1980)",
        "timezone_region": "US (IL, UTC-6)",
        "birth_est": "Unverified",
        "industry_pivot": "YES (Motorola Labs)",
        "cpp_systems_signal": "MODERATE",
        "exposure_2007_2011": "MODERATE",
        "hard_exclusion": "NONE (deprioritized vs Top 10)",
    },
    "david margrave": {
        "stage3_verdict": "STAGE3_PARSER_ARTIFACT_CHECK",
        "stage3_rank": 29,
        "career_path": "Listed on FC 2005 HTML entry 'Probabilistic Escrow of Financial Transactions'; web search did not match MIT/crypto bio",
        "timezone_region": "Unverified",
        "birth_est": "Unverified",
        "industry_pivot": "Unverified",
        "cpp_systems_signal": "Unverified",
        "exposure_2007_2011": "Unverified",
        "hard_exclusion": "UNVERIFIED_AUTHORSHIP (needs raw FC 2005 PDF check)",
    },
    "erik nordlander": {
        "stage3_verdict": "STAGE3_PARSER_ARTIFACT_CHECK",
        "stage3_rank": 30,
        "career_path": "Listed on FC 2005 HTML entry 'Probabilistic Escrow of Financial Transactions'; zero independent crypto web trace",
        "timezone_region": "Unverified",
        "birth_est": "Unverified",
        "industry_pivot": "Unverified",
        "cpp_systems_signal": "Unverified",
        "exposure_2007_2011": "Unverified",
        "hard_exclusion": "UNVERIFIED_AUTHORSHIP (needs raw FC 2005 PDF check)",
    },
    "andrew albrecht": {
        "stage3_verdict": "STAGE3_RESERVE",
        "stage3_rank": 31,
        "career_path": "Single-paper Haber 1991 citing author (2006 Trust Establishment in Data Sharing: Incentive Model)",
        "timezone_region": "US (Indiana Univ co-authors)",
        "birth_est": "Unverified",
        "industry_pivot": "Unverified",
        "cpp_systems_signal": "Unverified",
        "exposure_2007_2011": "LOW",
        "hard_exclusion": "NONE (deprioritized vs stronger multi-channel Top 10)",
    },
}


def main():
    seed = json.load(open(os.path.join(DATA_DIR, "stage3_candidates_seed.json")))
    enriched = []
    for rec in seed:
        k = rec["canonical_key"]
        tags = STAGE3_TAGS.get(k, {})
        merged = dict(rec)
        merged.update(tags)
        enriched.append(merged)

    enriched.sort(key=lambda r: (r.get("stage3_rank", 999), -r["stage2_score"]))

    with open(os.path.join(DATA_DIR, "stage3_shortlist.json"), "w") as f:
        json.dump(enriched, f, indent=2, ensure_ascii=False)

    cols = [
        "stage3_rank", "stage3_verdict", "archetype", "display_name", "stage2_score",
        "birth_est", "timezone_region", "industry_pivot", "cpp_systems_signal",
        "exposure_2007_2011", "hard_exclusion", "career_path",
    ]
    with open(os.path.join(DATA_DIR, "stage3_shortlist.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in enriched:
            w.writerow({c: r.get(c, "") for c in cols})

    print(f"Wrote {len(enriched)} cross-tagged Stage 3 records.")
    top10 = [r for r in enriched if r.get("stage3_verdict") == "STAGE4_TOP10"]
    print(f"Stage 4 Top 10 shortlist: {[r['display_name'] for r in top10]}")


if __name__ == "__main__":
    main()
