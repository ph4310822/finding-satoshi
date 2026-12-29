#!/usr/bin/env python3
"""
Emit structured Phase 2 Verified Blind-Spot Shortlist (15 net-new candidates across
Putnam 1989-1993, Cambridge UCAM-CL-TR, UC Berkeley EECS TR, and Industrial ECC/E-Cash Patents).
Outputs:
  - data/phase2_shortlist.json
  - data/phase2_shortlist.csv
"""

import csv
import json
import os

DATA_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/data"

PHASE2_VERIFIED = [
    {
        "rank": 1,
        "triage": "Tier S (Phase 2 Core Retain)",
        "display_name": "Daniel R. L. Brown",
        "channels": "E2_PUTNAM_89_93 + E3_IND_PATENTS + CH2_CryptoVenue",
        "birth_est": "~1970-1972 (Putnam 1990/1991/1992 Waterloo Winning Team w/ Ian Goldberg)",
        "timezone_2008_2010": "Canada East UTC-5 (Waterloo/Mississauga ON, Certicom Research)",
        "industry_pivot": "YES (Certicom Research 1999-2010+, career industrial cryptographer)",
        "key_facts": "Waterloo PhD (2000, 'The Exact Security of ECDSA'); principal architect of SECG SEC 1 / SEC 2 (which defined secp256k1); authored IETF RFC 5480 (Mar 2009), RFC 5753/5758 (Jan 2010), RFC 5915 (Jun 2010)",
        "open_gaps": "Exact birth year; Windows/C++ desktop client record; monetary/P2P independent evidence",
    },
    {
        "rank": 2,
        "triage": "Tier S (Phase 2 Core Retain)",
        "display_name": "Andrei Serjantov",
        "channels": "E1_CAMBRIDGE_TR + CH2_CryptoVenue",
        "birth_est": "~1976-1978 (Cambridge MA & PhD 2004)",
        "timezone_2008_2010": "UK UTC+0 (London, BNP Paribas Quantitative Research / Electronic Credit Trading)",
        "industry_pivot": "YES (exited Cambridge academia mid-2000s into London investment-bank credit quant research during 2007-2010 financial crisis; later CFO of Nym mixnet)",
        "key_facts": "Cambridge UCAM-CL-TR (2004, 'On the anonymity of anonymity systems'); co-authored foundational Tor/mixnet anonymity metrics w/ Danezis, Dingledine, Syverson; Head of Flow Credit Quant Research & Electronic Credit Trading at BNP Paribas",
        "open_gaps": "Exact birth year; C++/Windows client coding record; Russian/Eastern-European heritage vs British education",
    },
    {
        "rank": 3,
        "triage": "Tier S (Phase 2 Core Retain)",
        "display_name": "Niels Ferguson",
        "channels": "E3_IND_PATENTS",
        "birth_est": "1965-12-10 [Verified]",
        "timezone_2008_2010": "US West UTC-8 (Microsoft, Redmond WA)",
        "industry_pivot": "YES (DigiCash e-cash -> Counterpane -> Microsoft Windows BitLocker architect)",
        "key_facts": "Worked on e-cash at DigiCash (David Chaum); co-designed Twofish, Skein, Yarrow, Fortuna; architected Microsoft Windows BitLocker; at CRYPTO 2007 co-exposed NSA Dual_EC_DRBG elliptic-curve backdoor w/ Dan Shumow",
        "open_gaps": "Native Dutch background (born Eindhoven, Netherlands - soft linguistic signal, not hard veto); full-time Microsoft workload 2008-2010",
    },
    {
        "rank": 4,
        "triage": "Tier S (Phase 2 Core Retain)",
        "display_name": "Jonathan Herzog",
        "channels": "E1_CAMBRIDGE_TR + CH2_CryptoVenue",
        "birth_est": "~1974-1976 (MITRE 1997; MIT PhD under Rivest & Micali)",
        "timezone_2008_2010": "US West -> US East UTC-5 (left NPS Monterey in 2008 -> New England / Basho / solo crypto consulting -> MIT Lincoln Lab 2009)",
        "industry_pivot": "YES (MITRE 1997-2006 -> NPS 2006-2008 -> 2008 leave/Basho/solo cryptographic consultant -> MIT Lincoln Lab 2009)",
        "key_facts": "Co-authored Cambridge TR 'Robbing the bank with a theorem prover' (2005 w/ Rivest, Ross Anderson, Mike Bond, Ben Adida); MIT PhD under Rivest & Micali; independent crypto consultant evaluating OSS crypto libraries in 2006-2009",
        "open_gaps": "Exact birth year; C++/Windows client code record; monetary/P2P evidence",
    },
    {
        "rank": 5,
        "triage": "Tier S (Phase 2 Core Retain)",
        "display_name": "Sean Rhea",
        "channels": "E1_BERKELEY_TR + CH5_arXiv",
        "birth_est": "~1976-1978 (UC Berkeley PhD ~2005)",
        "timezone_2008_2010": "US West UTC-8 (California, Meraki 2007-2010)",
        "industry_pivot": "YES (UC Berkeley OceanStore/OpenDHT -> MIT postdoc / Intel Research -> exited academia in 2007 to Meraki backend C++ scalability)",
        "key_facts": "Creator of OpenDHT & OceanStore contributor; architected Meraki C++ distributed backend/custom DB (Little Table, POTR RPC) in 2007-2010; founded open-source C++ desktop GUI app GoldenCheetah (passed away Sep 2025, long after 2008-2011)",
        "open_gaps": "Exact birth year; cryptography/monetary literature depth beyond distributed systems",
    },
    {
        "rank": 6,
        "triage": "Tier A (High-Signal Retain)",
        "display_name": "Tim Deegan",
        "channels": "E1_CAMBRIDGE_TR",
        "birth_est": "~1978-1980 (Cambridge CS PhD 2006)",
        "timezone_2008_2010": "UK UTC+0 (Cambridge UK, XenSource / Citrix Systems 2007-2010)",
        "industry_pivot": "YES (exited Cambridge PhD in 2006 -> XenSource / Citrix principal hypervisor engineer)",
        "key_facts": "Co-authored Cambridge UCAM-CL-TR-703 (2007, 'Lazy Susan: dumb waiting as proof of work'); 9 years on core Xen hypervisor C/C++ virtual memory & security",
        "open_gaps": "Exact birth year; electronic cash / ECC cryptography depth",
    },
    {
        "rank": 7,
        "triage": "Tier A (High-Signal Retain)",
        "display_name": "Robert P. Gallant",
        "channels": "E3_IND_PATENTS + CH2_CryptoVenue",
        "birth_est": "~1968-1974 (Waterloo CACR / Certicom late 1990s)",
        "timezone_2008_2010": "Canada East UTC-5 (Waterloo/Mississauga ON, Certicom)",
        "industry_pivot": "YES (Certicom Research scientist & industrial ECC inventor)",
        "key_facts": "Co-inventor of GLV endomorphism (US 7,110,538, Crypto 2001) powering fast secp256k1 arithmetic; parallel Pollard rho/lambda discrete log; Certicom ECC challenges",
        "open_gaps": "Exact birth year; P2P/monetary/Windows C++ client evidence",
    },
    {
        "rank": 8,
        "triage": "Tier A (High-Signal Retain)",
        "display_name": "Robert J. Lambert",
        "channels": "E3_IND_PATENTS",
        "birth_est": "~1966-1973 (Waterloo CACR / Certicom)",
        "timezone_2008_2010": "Canada East UTC-5 (Waterloo/Mississauga ON, Certicom)",
        "industry_pivot": "YES (Certicom Research / BlackBerry industrial ECC engineer)",
        "key_facts": "Co-inventor of GLV endomorphism (US 7,110,538); low-level C/C++ ECC side-channel countermeasures, signed Montgomery arithmetic, hashing & PRNG patents",
        "open_gaps": "Exact birth year; P2P/monetary/Windows client evidence",
    },
    {
        "rank": 9,
        "triage": "Tier A (High-Signal Retain)",
        "display_name": "Mike Bond",
        "channels": "E1_CAMBRIDGE_TR",
        "birth_est": "~1976-1978 (Cambridge CS PhD 2004)",
        "timezone_2008_2010": "UK UTC+0 (Cambridge UK, Cryptomathic 2006/2007+)",
        "industry_pivot": "YES (exited Cambridge Ross Anderson security group in 2006/2007 -> Cryptomathic banking security architect)",
        "key_facts": "Cambridge PhD 'Understanding Security APIs' (2004) & UCAM-CL-TR-592 'Unwrapping the Chrysalis'; banking HSM & ATM cryptography expert; built commercial banking Crypto Service Gateway (Barclays)",
        "open_gaps": "Exact birth year; P2P / probability / C++ desktop evidence",
    },
    {
        "rank": 10,
        "triage": "Tier A (High-Signal Retain)",
        "display_name": "Joe Hurd",
        "channels": "E1_CAMBRIDGE_TR",
        "birth_est": "~1974-1976 (Cambridge Trinity College PhD Dec 2001)",
        "timezone_2008_2010": "US West UTC-8 (Portland OR, Galois Inc. 2007-2010)",
        "industry_pivot": "YES (Cambridge PhD -> Friendster -> Galois Inc. high-assurance security software)",
        "key_facts": "Cambridge UCAM-CL-TR (2003, 'Formal verification of probabilistic algorithms' — measure theory, random walks, Miller-Rabin); formal verification of elliptic curve cryptography (2010)",
        "open_gaps": "Exact birth year; Haskell/HOL-centric rather than C++/Windows; monetary/P2P record",
    },
    {
        "rank": 11,
        "triage": "Tier A (Non-PhD Blind Spot)",
        "display_name": "Jason Waddle",
        "channels": "E1_BERKELEY_TR",
        "birth_est": "~1978-1981 (UC Berkeley M.S. ~2005)",
        "timezone_2008_2010": "US West UTC-8 (California, industry security SWE)",
        "industry_pivot": "YES (exited academia after UC Berkeley M.S. under David Wagner)",
        "key_facts": "UC Berkeley TR 'Anonymity in Structured Peer-to-Peer Networks' (2003/2005 w/ Nikita Borisov — entropy anonymity on Chord DHT); hardware fault attacks w/ Wagner; cryptographic/homomorphic passcode patents",
        "open_gaps": "Exact birth year; 2007-2011 employer & C++ record",
    },
    {
        "rank": 12,
        "triage": "Tier A (High-Signal Retain)",
        "display_name": "Kai Wei",
        "channels": "E1_BERKELEY_TR",
        "birth_est": "~1976-1981 (UC Berkeley EECS 2005)",
        "timezone_2008_2010": "US West UTC-8 (California; post-2006 unverified)",
        "industry_pivot": "YES (vanished from academic crypto/P2P publishing after WhoPay)",
        "key_facts": "Lead author of UC Berkeley UCB/CSD-05-1386 (2005) 'WhoPay: A Scalable and Anonymous Payment System for Peer-to-Peer Environments' (public keys representing digital coins + DHT double-spend detection)",
        "open_gaps": "Exact birth year, post-2006 career & nationality/language",
    },
    {
        "rank": 13,
        "triage": "Tier B (Defense/Agency Soft Constraint)",
        "display_name": "Samuel A. Kutin",
        "channels": "E2_PUTNAM_89_93",
        "birth_est": "~1971-1972 (Harvard Putnam Fellow 1991 & 1992)",
        "timezone_2008_2010": "US East UTC-5 (Princeton NJ, IDA / CCR)",
        "industry_pivot": "YES (UChicago PhD 2002 -> IDA Center for Communications Research, Princeton)",
        "key_facts": "2x Putnam Fellow (1991, 1992); Deputy Director at IDA/CCR-P; hash collision analysis & quantum arithmetic circuits",
        "open_gaps": "Classified NSA/IDA defense-research affiliation (soft constraint); C++/monetary evidence",
    },
    {
        "rank": 14,
        "triage": "Tier B (Background/Topic Soft Constraint)",
        "display_name": "Piotr Zieliński",
        "channels": "E1_CAMBRIDGE_TR",
        "birth_est": "~1977-1980 (Cambridge CS PhD ~2005)",
        "timezone_2008_2010": "UK/Europe -> Google (exact 2008-2010 office unverified)",
        "industry_pivot": "YES (Cambridge PhD -> Google distributed systems/ML)",
        "key_facts": "Cambridge 'Paxos at war' (2004), 'Automatic verification and discovery of Byzantine Consensus protocols' (2007), anonymous voting/veto protocols w/ Feng Hao (2009-2010)",
        "open_gaps": "Polish origin (non-native childhood English soft signal); exact 2008-2010 timezone",
    },
    {
        "rank": 15,
        "triage": "Tier B (Public Academic/Mozilla Track)",
        "display_name": "Chris Karlof",
        "channels": "E1_BERKELEY_TR",
        "birth_est": "~1978-1980 (UC Berkeley PhD Feb 2009)",
        "timezone_2008_2010": "US West UTC-8 (Berkeley CA)",
        "industry_pivot": "LATE (PhD defended Feb 2009 -> Mozilla Firefox security)",
        "key_facts": "UC Berkeley PhD under David Wagner & J. Doug Tygar; 'Hidden Markov Model Cryptanalysis', TinySec, e-voting audits, browser pharming/PAKE",
        "open_gaps": "Heavy public PhD & California voting audit workload 2007-2009",
    },
]

with open(os.path.join(DATA_DIR, "phase2_shortlist.json"), "w") as f:
    json.dump(PHASE2_VERIFIED, f, indent=2, ensure_ascii=False)

cols = ["rank", "triage", "display_name", "channels", "birth_est", "timezone_2008_2010", "industry_pivot", "key_facts", "open_gaps"]
with open(os.path.join(DATA_DIR, "phase2_shortlist.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in PHASE2_VERIFIED:
        w.writerow(r)

print(f"Wrote {len(PHASE2_VERIFIED)} Phase 2 verified shortlist records.")
