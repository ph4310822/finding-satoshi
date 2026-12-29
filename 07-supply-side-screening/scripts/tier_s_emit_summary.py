#!/usr/bin/env python3
"""
Emit structured CSV & JSON summary for the 9 Tier S Core Candidates Forensic Deep Audit.
Outputs:
  - data/tier_s_deep_audit.csv
  - data/tier_s_deep_audit.json
"""

import csv
import json
import os

DATA_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/data"

RECORDS = [
    {
        "post_audit_group": "Group 1 (Top Retained)",
        "rank": 1,
        "name": "Dr. Michael Szydlo",
        "birth_year_status": "Inferred ~1968-1971 (started Aetna quant C work in 1989 concurrent w/ BU Math B.A.; Harvard Math PhD 1999)",
        "timezone_2008_2011": "US East UTC-5 (Cambridge MA, Akamai)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "Resume2025b.pdf verified: 10K LOC C financial cash-flow engine ($15B Aetna portfolio, 1989+); Akamai C/C++ (10K+ LOC/component) global controller (2007-2011); no public OSS repo found",
        "timeline_2008_2011_overlap": "FC 2008 PC, ACNS 2009 PC, 2009 PQC hash-signature chapter; Akamai Senior SWE (2007-2009) -> Manager (2009-2011, 6 senior engineers)",
        "hard_timeline_conflict": "NONE",
        "key_open_gaps": "Exact birth year; public C++ code sample / Windows wxWidgets evidence; 2009-2011 management bandwidth (soft)",
    },
    {
        "post_audit_group": "Group 1 (Top Retained)",
        "rank": 2,
        "name": "Dr. Bennet S. Yee",
        "birth_year_status": "Inferred ~1966-1968 (Oregon State B.S. Math/CE; CMU CS PhD 1994 'Using Secure Coprocessors')",
        "timezone_2008_2011": "US West UTC-8 (California, Google)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "Google Native Client (NaCl) C++ x86 sandbox (Windows/Linux/Mac, IEEE S&P May 2009 Best Paper, CACM 2010); prior Microsoft SWE; currently Oasis Labs (blockchain)",
        "timeline_2008_2011_overlap": "IEEE S&P May 2009 paper/award falls inside Satoshi's quiet stretch (Apr-Oct 2009); continuous Google NaCl engineering 2008-2010",
        "hard_timeline_conflict": "NONE",
        "key_open_gaps": "Exact birth year; Native Client per-commit timestamp histogram; monetary/Feller-probability evidence",
    },
    {
        "post_audit_group": "Group 1 (Top Retained)",
        "rank": 3,
        "name": "Todd C. Parnell",
        "birth_year_status": "Verified 1977 (MIT DSpace LC Authority 'Parnell, Todd C., 1977-')",
        "timezone_2008_2011": "US Central UTC-6 (Austin TX, Trilogy)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "Apache JIRA MATH-120 verified: submitted Pascal / Negative Binomial Distribution Java patch on 2006-02-24 00:12 UTC; US Patent 6,629,153 (peer ownership of shared objects)",
        "timeline_2008_2011_overlap": "Complete public silence across entire 2008-2011 window (MATH-120 resolved 2007-04-05)",
        "hard_timeline_conflict": "NONE",
        "key_open_gaps": "Public OSS code is Java (C++/Windows unverified); 2007-2011 exact employer & activity unverified; e-cash/monetary evidence",
    },
    {
        "post_audit_group": "Group 2 (Strong Fit / Soft Constraints)",
        "rank": 4,
        "name": "Dr. Moses Liskov",
        "birth_year_status": "Verified 1975 (MIT DSpace LC Authority 'Liskov, Moses, 1975-')",
        "timezone_2008_2011": "US East UTC-5 (William & Mary VA -> MITRE MA/VA in 2009)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "MIT 'Amortized E-cash' (2001), 'Tweakable Block Ciphers', 'Mobile Proactive Secret Sharing' (2008 -> Dec 2010 ACM TISSEC), Crypto 2011 Byzantine consensus; no public C++ repo",
        "timeline_2008_2011_overlap": "Left William & Mary faculty in 2009 to join The MITRE Corporation (NSA/DHS/DoD applied crypto contractor)",
        "hard_timeline_conflict": "NONE (MITRE federal/NSA defense affiliation is soft operational constraint)",
        "key_open_gaps": "C++/Windows client engineering record; MITRE start month in 2009",
    },
    {
        "post_audit_group": "Group 2 (Strong Fit / Soft Constraints)",
        "rank": 5,
        "name": "Dr. Daniel R. L. Brown",
        "birth_year_status": "Inferred ~1970-1972 (Waterloo Putnam Winning Team 1990, 1991, 1992 w/ Ian Goldberg; PhD 2000)",
        "timezone_2008_2011": "Canada East UTC-5 (Waterloo/Mississauga ON, Certicom)",
        "eprint_2008_2011": 9,
        "public_code_or_artifacts": "SECG SEC 1 / SEC 2 (defined secp256k1); 42 total ePrint papers; IETF RFC 5480/5753/5758/5915 (39 draft/RFC events in 2008-2010); no public C++ desktop repo",
        "timeline_2008_2011_overlap": "17-month ePrint gap (2008-07-03 to 2009-12), YET active IETF RFC revisions on 2008-10-30, 2008-11-24, 2008-12-12, 2009-01-06, 2009-11-19 (UTC-5 working hours 18:12-23:04 UTC)",
        "hard_timeline_conflict": "NONE (concurrent IETF standardization workload is soft constraint)",
        "key_open_gaps": "Exact birth year; P2P networking, monetary literature, and Windows C++ client evidence",
    },
    {
        "post_audit_group": "Group 2 (Strong Fit / Soft Constraints)",
        "rank": 6,
        "name": "Dr. Andrei Serjantov",
        "birth_year_status": "Inferred ~1976-1978 (Cambridge Queens' College MA & PhD 2004)",
        "timezone_2008_2011": "UK UTC+0 (London, BNP Paribas Flow Credit Quant / Electronic Credit Trading)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "Cambridge PhD 'On the anonymity of anonymity systems' (2004), Tor/mixnet anonymity metrics; BNP Paribas credit quant & e-trading; later CFO Nym mixnet",
        "timeline_2008_2011_overlap": "Co-chaired HotPETs 2009 (Aug 5-7, Seattle UTC-7) & HotPETs 2010 (Jul 21-23, Berlin UTC+2) — overlaps Satoshi's active July 23, 2010 BitcoinTalk DB/RPC posts",
        "hard_timeline_conflict": "NONE (Jul 21-23, 2010 Berlin HotPETs chairing vs Satoshi Jul 23 posts is moderate tension, not physical proof without minute-level session overlap)",
        "key_open_gaps": "Exact birth year; C++/Windows client code; exact Jul 23, 2010 Berlin session schedule vs Satoshi UTC timestamps",
    },
    {
        "post_audit_group": "Group 2 (Strong Fit / Soft Constraints)",
        "rank": 7,
        "name": "Dr. Sean Rhea",
        "birth_year_status": "Verified 1976-08-23 (Houston TX; passed away Sep 13, 2025, 15 years post-Bitcoin)",
        "timezone_2008_2011": "US West UTC-8 (San Francisco CA, Meraki 2007-2010)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "302 verified GoldenCheetah C++/Qt GitHub commits (2009-01-24 to 2010-07-29); OpenDHT/OceanStore; Meraki C++ backend",
        "timeline_2008_2011_overlap": "Only 6/302 (2.0%) commits inside Satoshi's 05:00-11:00 UTC sleep trough (0 in 06:00-09:59 UTC); 0 commits Aug-Nov 2008 & Jan 1-23, 2009; BUT 92 commits in Dec 2009 (45 during Dec 12-20 across Bitcoin v0.2)",
        "hard_timeline_conflict": "NONE (heavy Dec 2009 GoldenCheetah burst + Mac/Qt focus + lack of crypto/monetary publications are soft constraints)",
        "key_open_gaps": "No public cryptography, e-cash, ECDSA, or probability/monetary literature record",
    },
    {
        "post_audit_group": "Group 3 (High-Tension Concurrent Load / Stack Gap)",
        "rank": 8,
        "name": "Dr. Niels Ferguson",
        "birth_year_status": "Verified 1965-12-10 (Eindhoven, Netherlands)",
        "timezone_2008_2011": "US West UTC-8 (Microsoft, Redmond WA)",
        "eprint_2008_2011": 4,
        "public_code_or_artifacts": "DigiCash e-cash; Twofish/Skein/Yarrow/Fortuna; Microsoft Windows BitLocker; CRYPTO 2007 Dual_EC_DRBG backdoor discovery; Cryptography Engineering (2010)",
        "timeline_2008_2011_overlap": "Co-led Skein SHA-3 submission on exact 2008-10-31 NIST deadline (= Bitcoin whitepaper date!), published 4 SHA-3 cryptanalysis ePrint papers (Mar/Apr/Aug 2009, Aug 2010), NIST SHA-3 conferences (Leuven Feb 2009, Santa Barbara Aug 2010) + 2010 textbook",
        "hard_timeline_conflict": "NONE (extreme concurrent SHA-3/book/Microsoft workload + native Dutch background are strong soft constraints)",
        "key_open_gaps": "Check exact Feb 2009 Leuven UTC+1 travel overlap against Satoshi P2P Foundation posts (Feb 11-Mar 8, 2009)",
    },
    {
        "post_audit_group": "Group 3 (High-Tension Concurrent Load / Stack Gap)",
        "rank": 9,
        "name": "Dr. Jonathan Herzog",
        "birth_year_status": "Inferred ~1975 (Harvey Mudd College B.S. Math 1993-1997; MIT PhD 2004)",
        "timezone_2008_2011": "US West -> US East UTC-5 (left NPS 2008 -> Basho 2008 -> MIT Lincoln Lab 2009-2014)",
        "eprint_2008_2011": 0,
        "public_code_or_artifacts": "jonathanherzog.com/programming/ explicitly lists Ada, C, Erlang, Java, MATLAB, OCaml, Prolog, Python, Swift (omits C++); C test harness for LibTomCrypt",
        "timeline_2008_2011_overlap": "61 public blog posts from 2009-09-25 to 2011-07-26 (incl. 2009-12-16, 2010-12-28) + MIT Lincoln Lab + ePrint 2004/334 update on 2009-10-13",
        "hard_timeline_conflict": "NONE (omission of C++ from explicit programming profile + 61 public blog posts are strong soft constraints)",
        "key_open_gaps": "Exact birth year; no public C++/Windows or P2P/monetary record",
    },
]

with open(os.path.join(DATA_DIR, "tier_s_deep_audit.json"), "w") as f:
    json.dump(RECORDS, f, indent=2, ensure_ascii=False)

cols = list(RECORDS[0].keys())
with open(os.path.join(DATA_DIR, "tier_s_deep_audit.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in RECORDS:
        w.writerow(r)

print(f"Wrote {len(RECORDS)} Tier S deep audit records.")
