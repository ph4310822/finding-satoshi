#!/usr/bin/env python3
"""Unified symmetric 'Missing Evidence = 0 (Never Penalized)' scoring engine
across the entire 5,669-person supply-side screening pool.

Combines:
  - Top un-falsified survivors from the 19 full dossiers (#01-#19)
  - Tier A industrial/academic vanishers previously downgraded ONLY for missing evidence
  - Round 2 A-tier rescues (deep-verified)
  - Round 3 v2 full-pool rescues (after regex plural/stem fixes & PhD-dir restoration)
  - Logically falsified control benchmarks (e.g., #01 Szydlo, #02 Yee, #08 Ferguson, #07 Rhea)

Outputs:
  - 07-supply-side-screening/data/unified_all_finalists_no_missing_penalty.csv
  - 07-supply-side-screening/data/unified_top10_suspects_no_missing_penalty.csv
  - 07-supply-side-screening/data/unified_top10_summary.json
"""
import csv
import json

OUT_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/data"

# Rubric caps:
#   A_anchors <= 20: a_cohort (<=10) + a_tz (<=10)
#   B_caps    <= 45: b_crypto (<=12) + b_prob (<=10) + b_ecash (<=11) + b_p2p_bft (<=6) + b_sys_cpp (<=6)
#   C_fp_op   <= 35: c_utc (<=10) + c_style (<=15) + c_opsec (<=10)
#   Pos_total <= 100
#   Neg_total <= 0 (ONLY primary-source proven negative evidence; missing = 0)
#   Net_score = Pos_total + Neg_total

CANDIDATES = [
    # --- ACTIVE UN-FALSIFIED FINALISTS ---
    {
        "name": "Michael J. Wiener",
        "origin": "Existing Profile #11 (Stage 1/3)",
        "track": "Industrial Crypto Architect",
        "birth_est": "~1963-1964 (Waterloo 1986)",
        "tz_2008_2011": "Canada East UTC-5 (Ottawa, Verified)",
        "a_cohort": 6, "a_tz": 10,
        "b_crypto": 12, "b_prob": 9, "b_ecash": 8, "b_p2p_bft": 0, "b_sys_cpp": 6,
        "c_utc": 10, "c_style": 15, "c_opsec": 8,
        "neg": -13,
        "falsified": False,
        "missing_fields": "Public P2P/BFT & e-cash code/papers",
        "key_positives": "187 live comments 05-10 UTC=1.1%; 242k words 0 double-word / 100% cannot / 91.0% double-space / Canadian UK+US mix; Entrust PKI + Irdeto closed C/C++ white-box crypto; parallel hash/ECC collision search; lifelong non-manager",
        "key_negatives": "~1963-64 upper cohort edge (-3); 2008-11 18-27 blog posts/mo (-8); consistent BTC skepticism (-2)",
    },
    {
        "name": "Michael R. Harkavy",
        "origin": "Existing Profile #12 (Phase 3 CMU/UCB)",
        "track": "5-Domain Vanishing Node",
        "birth_est": "~1972-1976 (CMU PhD <=1995)",
        "tz_2008_2011": "US East UTC-5 -> US West UTC-8 (<=2001, then vanished)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 11, "b_prob": 9, "b_ecash": 11, "b_p2p_bft": 6, "b_sys_cpp": 2,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": -6,
        "falsified": False,
        "missing_fields": "Post-2001 career, C++/Win32 code, UTC diurnal, mature solo writing",
        "key_positives": "US 6,076,078 + 1996 paper citing Haber & Stornetta (1991) ref [13] + public log + one-time pubkey coins + multi-input/change + 12 USC 1829; 1998 Vickrey econ + 3t<m BFT MPC + prob bounds; 1999 ultra-minimal bio + 0-byte UCB homepage + 25-yr total vanishing",
        "key_negatives": "1996-98 grad-school coauthored papers show 'can not' & 'the the'/typos (-6; soft signal, not mature-period solo falsifier)",
    },
    {
        "name": "Jeffrey Robert Burstein",
        "origin": "Existing Profile #10 (Stage 1/4 MIT)",
        "track": "R2 MIT Non-PhD Vanisher",
        "birth_est": "1975 (Verified MIT LC)",
        "tz_2008_2011": "US East UTC-5 (MIT <=1998, then vanished)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 9, "b_prob": 0, "b_ecash": 11, "b_p2p_bft": 5, "b_sys_cpp": 6,
        "c_utc": 0, "c_style": 5, "c_opsec": 10,
        "neg": -7,
        "falsified": False,
        "missing_fields": "Post-1998 career, probability theory, UTC diurnal, double-space",
        "key_positives": "1998 MIT M.Eng. under Ron Rivest: native Win32 NPMM32.DLL + Windows Registry + local hard-drive wallet + prefix-bit hash-collision CoinMint + distributed.net minting insight + anti-intermediary regulatory warning; 28-yr academic vanishing",
        "key_negatives": "Pure US spelling (-3); minor 23yo thesis typos (-2); possible VeriSign VIP PM RFC 6287 (-2)",
    },
    {
        "name": "Ellis Y. Chi",
        "origin": "Audited Wave 1 (Deep-Dive + 2 Critics, Track R2 MIT)",
        "track": "R2 MIT Non-PhD (Demoted Group 3)",
        "birth_est": "1974-1975 (Verified MIT/Wayback)",
        "tz_2008_2011": "US West (HP Labs Palo Alto <=1998, then unconfirmed)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 6, "b_prob": 0, "b_ecash": 11, "b_p2p_bft": 4, "b_sys_cpp": 5,
        "c_utc": 0, "c_style": 0, "c_opsec": 2,
        "neg": -20,
        "falsified": False,
        "missing_fields": "Post-1998 career (CA Board of Accountancy 403-blocked), probability, UTC",
        "key_positives": "MIT 1997 M.Eng. Clearinghouse + HPL-97-14 micropayments + US 6,256,641 B1 (ONLY 1 verified patent; US 6,381,617 & 6,389,431 are Frolund/Guerraoui only; US 6,202,060 is Bao Q. Tran)",
        "key_negatives": "Pervasive HK Cantonese L1 transfer across HPL-95-36/HPL-97-14/thesis/5 HTML pages (-8); bubbly emoticon persona + visually verified 'the the' p.49 & high typos (-6); pure US even after UK stay (-3); Unix/POSIX K&R 2-space C++ + system() PGP (-3)",
    },
    {
        "name": "Dr. Tomas Sander",
        "origin": "Audited Top-4 Deep-Dive + Critic #3 (Track R1 E-Cash)",
        "track": "R1 E-Cash / HP Labs Privacy",
        "birth_est": "~1968-1970 (Dortmund Math PhD 1996)",
        "tz_2008_2011": "US East UTC-5 (HP Labs Princeton NJ / NYC, Verified)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 12, "b_prob": 8, "b_ecash": 11, "b_p2p_bft": 3, "b_sys_cpp": 0,
        "c_utc": 0, "c_style": 0, "c_opsec": 2,
        "neg": -16,
        "falsified": False,
        "missing_fields": "Win32/C++ code, P2P networking, UTC diurnal",
        "key_positives": "CRYPTO '99 Auditable Anonymous E-Cash (signature-free Merkle tree); 14 yrs HP Labs Princeton UTC-5; co-authored PETS '09 (HPL-2009-119) & US 8,266,439 directly with Stuart Haber",
        "key_negatives": "German native / Dortmund 1996 German PhD (-5); heavy verified 2008-10 HP Labs privacy/cloud load: 6+ papers incl. Oct 2008 HPL-2008-192, Oct 2009 US 8,655,827, 2010 U.S. FTC speaker & 2010 Seligman workshop/Springer Positive Computing (-8); pure US spelling (-3)",
    },
    {
        "name": "Stefano D'Amiano",
        "origin": "Existing Profile #15 (Phase 3 Cornell)",
        "track": "E-Cash + Wall St Quant Vanisher",
        "birth_est": "~1970-1973 (Cornell M.Eng. ~1994)",
        "tz_2008_2011": "US East UTC-5 (NYC Wall Street, Verified)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 11, "b_prob": 10, "b_ecash": 11, "b_p2p_bft": 0, "b_sys_cpp": 0,
        "c_utc": 0, "c_style": 0, "c_opsec": 9,
        "neg": -9,
        "falsified": False,
        "missing_fields": "Post-1995 P2P/BFT, C++/Win32 code, writing style, UTC diurnal",
        "key_positives": "EUROCRYPT '94 digital currency methodology + CMU computational finance/stochastic modeling + Wall Street 2008 financial crisis insider + 30-yr academic silence post-1995",
        "key_negatives": "2008-09 BofA-Merrill Lynch MD merger workload (-6); Italian native background (-3)",
    },
    {
        "name": "Dr. Robert J. Lambert",
        "origin": "Audited Top-4 Deep-Dive + Critic #3 (Waterloo/Certicom)",
        "track": "R4 secp256k1 ECC Industrial",
        "birth_est": "~1966-1969 (Waterloo B.A.Sc./M.A.Sc./Ph.D. 1996)",
        "tz_2008_2011": "Canada East UTC-5 (Cambridge ON / Waterloo, Verified USPTO PDFs)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 12, "b_prob": 6, "b_ecash": 0, "b_p2p_bft": 0, "b_sys_cpp": 6,
        "c_utc": 0, "c_style": 7, "c_opsec": 6,
        "neg": -7,
        "falsified": False,
        "missing_fields": "Public e-cash/monetary, P2P/BFT, live forum/email prose, double-space, UTC diurnal",
        "key_positives": "GLV endomorphism co-inventor (secp256k1!); 123p 1996 Waterloo EE PhD (35,931 words) verifies 17/17 cannot, authentic Canadian UK+US mix (favourable/focussed/modelled/labelled/cancelled/verb analyses + favor/factorization/minimize/recognized), near-zero typos; 0 ePrint papers 2008-11",
        "key_negatives": "4 genuinely new 2007-11 Certicom/BlackBerry patents (US 8,442,216 Oct 28 2008; sole-inventor US 8,781,112 Oct 29 2008; US 8,650,639 Sep 29 2010; US 9,251,325 PCT May 20 2011) + RFC 5656 Dec 2009 review + Certicom Director of New Technology / RIM acquisition transition (-7)",
    },
    {
        "name": "Dr. Robert P. Gallant",
        "origin": "Audited Top-4 Deep-Dive + Critic #3 (Waterloo -> MUN NL)",
        "track": "R4 secp256k1 ECC -> Pure Math Faculty",
        "birth_est": "~1970-1971 (Memorial Univ Medal 1993, Waterloo PhD 1997)",
        "tz_2008_2011": "Canada Newfoundland UTC-3:30/UTC-2:30 (Corner Brook NL, Verified)",
        "a_cohort": 10, "a_tz": 5,
        "b_crypto": 12, "b_prob": 7, "b_ecash": 0, "b_p2p_bft": 0, "b_sys_cpp": 0,
        "c_utc": 0, "c_style": 3, "c_opsec": 8,
        "neg": -7,
        "falsified": False,
        "missing_fields": "Public e-cash/monetary, P2P/BFT, C++/Win32, solo prose (UWSpace WAF-blocked), UTC",
        "key_positives": "GLV endomorphism co-inventor (secp256k1!) + parallelized Pollard lambda search (Math. Comp. 2000); Canadian English; low social media exposure",
        "key_negatives": "Left Certicom by 2005 to become full-time Assoc. Prof. & Math Program Chair at Grenfell Campus MUN (Corner Brook NL, US 7,844,051 Nov 2005), pivoting to pure graph theory (limited packings 2008-10) + ePrint 2010/370 Jun 2010 (-7)",
    },
    {
        "name": "Joseph N. Figueroa",
        "origin": "Audited Wave 1 (Deep-Dive + Critic #1, Track R2 MIT)",
        "track": "R2 MIT Non-PhD (Demoted Group 3)",
        "birth_est": "~1974-1975 (MIT S.B. 1996, M.Eng. 1997)",
        "tz_2008_2011": "US West UTC-8 (Microsoft Kirkland/Redmond WA, Verified USPTO PDFs)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 3, "b_prob": 0, "b_ecash": 7, "b_p2p_bft": 0, "b_sys_cpp": 4,
        "c_utc": 0, "c_style": 0, "c_opsec": 0,
        "neg": -21,
        "falsified": False,
        "missing_fields": "P2P/BFT, probability, UTC diurnal",
        "key_positives": "MIT 1996/97 EECS (joesurf@athena.mit.edu), Win32 C/CryptoAPI iCheck thesis, scribed MIT 6.857 Lecture 2",
        "key_negatives": "Verified non-vanisher: active Microsoft Kirkland/Redmond employee filing US 8,116,971 (Jun 2008), US 8,150,741 (Mar 2010), US 8,560,839 (Dec 2010) + Veraxiom founder (-8); visually confirmed '== malloc' bugs x2 (pp.63-64 & 80-81), 'RSA is NP-complete' (p.49), '3000% decrease' (p.48) (-6); pure US + bilingual transfer & 'pubic key'/typos (-7)",
    },
    {
        "name": "Zheng Yang",
        "origin": "Audited Wave 1 (Deep-Dive + Critic #1, Track R2 MIT)",
        "track": "R2 MIT Non-PhD (Demoted Group 3)",
        "birth_est": "1973 (Verified MIT LC)",
        "tz_2008_2011": "US East UTC-5 (MIT <=1999, post-1999 unresolved)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 6, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 6, "b_sys_cpp": 5,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": -15,
        "falsified": False,
        "missing_fields": "Post-1999 career (2011-26 ePrint confirmed homonym), e-cash, probability, UTC",
        "key_positives": "Verified 1973 birth; MIT 1999 S.M. (Barbara Liskov / Miguel Castro, zyang@mit.edu): built BFT-DNS using PBFT replication library + AdHash/MD5; post-1999 silence unbroken",
        "key_negatives": "Severe, pervasive Mainland Chinese L1 transfer surviving 4 proofreaders across 91p (visually verified pp.2,14,61,83-85) (-10); pure US spelling (-3); pure Unix/DEC Alpha OSF/1 (-2)",
    },
    # --- WAVE 2 NEWLY DISCOVERED ZERO-NEG & AUDITED FINALISTS ---
    {
        "name": "William Robert Schneider",
        "origin": "NEW WAVE 2 (Provisional Hold — DSpace WAF Gated)",
        "track": "R2 MIT Non-PhD (Provisional 0-Neg)",
        "birth_est": "1976 (Verified MIT LC; Class of '98 S.B. / '99 M.Eng.)",
        "tz_2008_2011": "US East UTC-5 (MIT <=1999; unconfirmed DC wrschneider lead)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 0, "b_prob": 2, "b_ecash": 5, "b_p2p_bft": 3, "b_sys_cpp": 2,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": 0,
        "falsified": False,
        "missing_fields": "Full thesis PDF (MIT DSpace WAF-gated; 0 abstract in local JSON), wrschneider MIT bridge check, code, style, UTC",
        "key_positives": "Verified 1976 birth; MIT 1999 S.B./M.Eng. (Jeffrey O. Kephart & Barbara Liskov, bschneid@mit.edu): 'Enforcing honest bahavior in agent economics'; 27-yr academic silence (HOLD: strong unconfirmed 3-way match to Bill Schneider 'wrschneider' at Advisory Board Co. DC)",
        "key_negatives": "NONE verified yet (0 neg strictly pending DSpace thesis PDF or wrschneider MIT bridge)",
    },
    {
        "name": "James Stewart Robertson",
        "origin": "NEW WAVE 2 (Full 49p Solo Thesis Audited + Critic #2)",
        "track": "R2 MIT Non-PhD PDOS Vanisher",
        "birth_est": "1977 (Verified MIT LC)",
        "tz_2008_2011": "US East UTC-5 (MIT PDOS <=2004, then vanished)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 2, "b_prob": 0, "b_ecash": 2, "b_p2p_bft": 6, "b_sys_cpp": 6,
        "c_utc": 0, "c_style": 3, "c_opsec": 10,
        "neg": -9,
        "falsified": False,
        "missing_fields": "Post-2004 career, real crypto/ECC, probability, UTC diurnal",
        "key_positives": "Verified 1977 birth; MIT 2003 M.Eng. (Kaashoek, jsr@csail.mit.edu) Melody/Paynet + NSDI '04 Chord/DHash DHT; C++/SFS/Berkeley DB/OpenSSL; 9/9 cannot; Sec. 6.2 public audit log note; 22-yr complete silence post-2004",
        "key_negatives": "Visually verified doubled words ('who who' p.5, 'on on' p.25) & frequent proofreading slips across 9,993 words (-4); pure US spelling (-3); pure Unix/PlanetLab/XMMS/Perl (-2)",
    },
    {
        "name": "May K. Tse",
        "origin": "NEW WAVE 2 (DSpace WAF Gated, Non-Competitive)",
        "track": "R2 MIT Non-PhD (Provisional 0-Neg)",
        "birth_est": "1977 (Verified MIT LC)",
        "tz_2008_2011": "US East UTC-5 (MIT <=2000, post-2000 unresolved)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 5, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 0, "b_sys_cpp": 3,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": 0,
        "falsified": False,
        "missing_fields": "Full thesis PDF (MIT DSpace WAF-gated; 0 abstract in local JSON), post-2000 career, e-cash, P2P, style, UTC",
        "key_positives": "Verified 1977 birth; MIT 2000 M.Eng. (Jerome H. Saltzer): 'A security model for authentication on high-end servers using digital signatures'; 26-yr academic silence",
        "key_negatives": "NONE verified yet (0 neg pending DSpace PDF, below Top 10 cutoff)",
    },
    {
        "name": "David Chi-Shing Chau",
        "origin": "NEW WAVE 2 (SCN '06 Audited + Critic #2 Cohort Fix)",
        "track": "R2 MIT Non-PhD (Younger Cohort)",
        "birth_est": "~1982-1983 (MIT S.B. May 2005 / M.Eng. 2006)",
        "tz_2008_2011": "US East UTC-5 (MIT <=2006, post-2006 unresolved)",
        "a_cohort": 3, "a_tz": 8,
        "b_crypto": 9, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 5, "b_sys_cpp": 4,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": -4,
        "falsified": False,
        "missing_fields": "Full solo thesis PDF (DSpace WAF-gated), post-2006 career, e-cash, probability, style, UTC",
        "key_positives": "MIT 2006 M.Eng. (Roger Racine & Barbara Liskov, ddcc@mit.edu) X-38 FTPP authenticated voting + SCN '06 Lightweight Email Signatures w/ Adida, Hohenberger, Ronald L. Rivest (IBS + ring sigs); 20-yr silence",
        "key_negatives": "Younger cohort boundary ~1982-83 symmetric with Draper cohort twin Reuben Sterling (-4)",
    },
    # --- TIED / IMMEDIATE WATCHLIST & DEMOTED WAVE 1/2 ---
    {
        "name": "Daniel Evans Stine",
        "origin": "Audited Wave 1 (Deep-Dive + Critic #1 Breakthrough)",
        "track": "R2 MIT Non-PhD (Demoted Group 3)",
        "birth_est": "~1972 (MIT Class of 1994 S.B. / 1995 S.M.)",
        "tz_2008_2011": "US East UTC-5 (Copyright Clearance Center, Danvers/Boston MA, Verified)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 2, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 4, "b_sys_cpp": 4,
        "c_utc": 0, "c_style": 6, "c_opsec": 2,
        "neg": -10,
        "falsified": False,
        "missing_fields": "Real crypto, e-cash, probability, UTC diurnal",
        "key_positives": "Clean native prose (amongst 2 vs among 1, 6/6 cannot); Borland Turbo C++ 4.0 x86 DOS build (0 printed C code in thesis); Draper 3-channel Byzantine resilience (non-cryptographic 32-bit checksum)",
        "key_negatives": "Verified non-vanisher via MIT Kappa Sigma '94 -> Platform Manager/Principal Architect at Copyright Clearance Center since ~2009 + GitHub dstine (39 repos: Java/Python/Chef/AWS, 0 C/C++) + JUC 2014 talks (-7); pure US spelling (-3)",
    },
    {
        "name": "Dr. Jonathan David Traupman",
        "origin": "Audited Top-4 Deep-Dive + Critic #3 (Hard-Trough Warning)",
        "track": "R3 P2P Markets (Demoted Group 3)",
        "birth_est": "~1974 (Yale B.S. 1996, Berkeley PhD May 2007)",
        "tz_2008_2011": "US West UTC-8 (Silicon Valley: Yahoo Research / LinkedIn)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 0, "b_prob": 8, "b_ecash": 6, "b_p2p_bft": 6, "b_sys_cpp": 2,
        "c_utc": 0, "c_style": 2, "c_opsec": 1,
        "neg": -24,
        "falsified": False,
        "missing_fields": "Crypto/ECC, C++/Win32",
        "key_positives": "UC Berkeley 2007 PhD (Robert Wilensky advisor; Doug Tygar stepped in final semester): eBay market reputation, EM-Trust, Sybil resistance; 31/31 cannot",
        "key_negatives": "HARD-TROUGH WARNING: 36 Apache Mahout JIRA events (Mar-Oct 2011, 41 w/ attachments) show 11/36 (30.6%) / 13/41 (31.7%) across 6 nights inside Satoshi 05-10 UTC trough + Pacific Time quotes ('this evening' 07:58 UTC, 111023 patch 06:04 UTC Oct 24) (-10); full-time Yahoo/LinkedIn LASER ad-ML & Java/Hadoop career (-6); 0/105 (0.0%) live double-space + visually verified PhD doubled words/typos (voluteered/can be be used/for for sale) (-5); pure US spelling (-3)",
    },
    {
        "name": "Shih-Yu Wang",
        "origin": "Audited Wave 1 (Deep-Dive + Critic #1, Track R2 MIT)",
        "track": "R2 MIT Non-PhD (Demoted Group 3)",
        "birth_est": "1976 (Verified MIT LC)",
        "tz_2008_2011": "US East UTC-5 (MIT <=1999; unconfirmed Bain/Sloan MBA lead)",
        "a_cohort": 10, "a_tz": 8,
        "b_crypto": 0, "b_prob": 0, "b_ecash": 7, "b_p2p_bft": 0, "b_sys_cpp": 0,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": -15,
        "falsified": False,
        "missing_fields": "Post-1999 career (Bain/Sloan MBA unconfirmed -> c_opsec=10 preserved), code, crypto, P2P, UTC",
        "key_positives": "Verified 1976 birth; MIT 1999 S.B./M.Eng. (Amar Gupta): 174p commercial US check-clearing/ACH/Cheqvision survey",
        "key_negatives": "Affirmative elementary crypto errors: misspells MIT Kerberos as 'Koboros' p.161 / 'Kerboros' p.174 + no-hash digital signature (-5); severe non-native grammar & careless typo density across 174p + pure US spelling (-10)",
    },
    {
        "name": "Jeffrey Steven Cohen",
        "origin": "Audited Wave 2 (NSDI '07 + Critic #2 Non-Vanisher)",
        "track": "R2 MIT Non-PhD (Demoted Group 3)",
        "birth_est": "~1980-1981 (MIT B.S. 2003 / M.Eng. 2007)",
        "tz_2008_2011": "US East UTC-5 (Cambridge/NYC, Panjiva/Autodesk)",
        "a_cohort": 6, "a_tz": 10,
        "b_crypto": 1, "b_prob": 4, "b_ecash": 0, "b_p2p_bft": 6, "b_sys_cpp": 4,
        "c_utc": 0, "c_style": 0, "c_opsec": 1,
        "neg": -10,
        "falsified": False,
        "missing_fields": "E-cash/monetary, ECC, UTC diurnal",
        "key_positives": "MIT 2007 M.Eng. (Dina Katabi) FlowerPot anonymous BitTorrent + NSDI '07 Information Slicing + Cuckoo Hashing w/ Daniel Kane",
        "key_negatives": "Verified non-vanisher: Panjiva & Autodesk SWE, Quora Top Writer, MIT Mystery Hunt puzzle author 2006-15+ (-8); younger cohort ~1980-81 symmetric with Leslie (-2)",
    },
    {
        "name": "Dr. Chris Hall",
        "origin": "Existing Profile #17 (Phase 4 Princeton)",
        "track": "Applied Crypto + ECC Math",
        "birth_est": "~1973-1976 (Princeton Math PhD 2003)",
        "tz_2008_2011": "Canada East UTC-5 / US Mountain UTC-7",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 12, "b_prob": 7, "b_ecash": 0, "b_p2p_bft": 0, "b_sys_cpp": 0,
        "c_utc": 0, "c_style": 5, "c_opsec": 8,
        "neg": -11,
        "falsified": False,
        "missing_fields": "E-cash/monetary, P2P, C++, double-space, UTC",
        "key_positives": "Twofish co-designer + PRNG cryptanalysis at Counterpane + Princeton Math PhD in elliptic curves/arithmetic geometry",
        "key_negatives": "Post-1999 pure arithmetic geometry faculty shift + 2008-09 journal/Wyoming faculty (-8); pure US (-3)",
    },
    {
        "name": "Dr. Adam M. Costello",
        "origin": "NEW RESCUE (Round 3 v2, Restored Berkeley PhD)",
        "track": "R3 P2P Fault Tolerance",
        "birth_est": "~1973-1977 (Berkeley PhD Dec 2005)",
        "tz_2008_2011": "US West UTC-8 (Google Kirkland WA)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 3, "b_prob": 4, "b_ecash": 0, "b_p2p_bft": 6, "b_sys_cpp": 4,
        "c_utc": 0, "c_style": 0, "c_opsec": 7,
        "neg": -6,
        "falsified": False,
        "missing_fields": "E-cash/monetary, ECC/crypto, Win32 client, UTC diurnal",
        "key_positives": "UC Berkeley PhD Dec 2005 'Randomized Forwarding for Fault Tolerance in Peer-to-Peer Networks' (Tangle DHT); creator of Punycode (RFC 3492); low-level systems/protocol designer; exited academia post-2005",
        "key_negatives": "Google full-time SWE & public nicemice.net/RFC attribution (-6)",
    },
    {
        "name": "Dr. Mathieu Ciet",
        "origin": "NEW RESCUE (Round 2/3, Track R4 ECC)",
        "track": "R4 Louvain ECC -> Apple",
        "birth_est": "~1975-1977 (UCLouvain PhD 2003)",
        "tz_2008_2011": "US West UTC-8 (Apple Cupertino from late 2008)",
        "a_cohort": 10, "a_tz": 9,
        "b_crypto": 12, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 0, "b_sys_cpp": 6,
        "c_utc": 0, "c_style": 0, "c_opsec": 8,
        "neg": -9,
        "falsified": False,
        "missing_fields": "E-cash/monetary, P2P/BFT, probability, English style, UTC",
        "key_positives": "UCLouvain 2003 PhD on fast/secure ECC arithmetic (SAME UCL Crypto Group lab as Bitcoin whitepaper ref [5]!); Gemalto smartcard side-channel -> Apple Cupertino white-box crypto & hash security; low social exposure",
        "key_negatives": "French native speaker (-4); active Apple patent filings right in Oct/Dec 2008 & 2009 (-5)",
    },
    {
        "name": "Dr. Thomas J. (T. J.) Giuli",
        "origin": "NEW RESCUE (Round 2/3, Track R3 P2P)",
        "track": "R3 Stanford LOCKSS P2P",
        "birth_est": "~1975-1978 (Stanford PhD ~2005)",
        "tz_2008_2011": "US East UTC-5 (Ford Research Dearborn MI)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 5, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 6, "b_sys_cpp": 5,
        "c_utc": 0, "c_style": 0, "c_opsec": 6,
        "neg": -8,
        "falsified": False,
        "missing_fields": "E-cash/monetary, ECC, probability, Win32, writing style, UTC",
        "key_positives": "Stanford LOCKSS (anti-Sybil rate-limited sampled voting P2P preservation, SOSP/USENIX/TOCS) + '2 P2P Or Not 2 P2P?'; exited academia ~2006 into Ford Research (UTC-5)",
        "key_negatives": "2008-10 Ford automotive telematics patents, SPUR paper & public spokesperson role (-8)",
    },
    {
        "name": "Dr. Matthew John Leslie",
        "origin": "NEW ELEVATION (Phase 4 Tier A Oxford)",
        "track": "R3 Oxford DHT Vanisher",
        "birth_est": "~1980-1981 (Oxford BA 1999-2002)",
        "tz_2008_2011": "UK UTC+0 (Oxford <=2006, then vanished)",
        "a_cohort": 6, "a_tz": 8,
        "b_crypto": 0, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 6, "b_sys_cpp": 6,
        "c_utc": 0, "c_style": 2, "c_opsec": 10,
        "neg": -4,
        "falsified": False,
        "missing_fields": "Post-2006 career, crypto, e-cash, probability, UTC",
        "key_positives": "Oxford DPhil 2005-06 'Reliable Data Storage in DHTs' & 'Decentralised Storage' (British spelling!) for CERN SAM-Grid; vanished from academic publishing post-2006",
        "key_negatives": "Younger cohort buffer ~1980-81 (-2); CERN Grid computing focus (-2)",
    },
    {
        "name": "Reuben Marbell Sterling",
        "origin": "NEW RESCUE (Round 2/3, Track R2 MIT)",
        "track": "R2 MIT Non-PhD Vanisher",
        "birth_est": "~1981-1983 (MIT M.Eng. Jan 2006)",
        "tz_2008_2011": "US East UTC-5 (MIT <=2006, then vanished)",
        "a_cohort": 3, "a_tz": 8,
        "b_crypto": 3, "b_prob": 0, "b_ecash": 0, "b_p2p_bft": 6, "b_sys_cpp": 5,
        "c_utc": 0, "c_style": 0, "c_opsec": 10,
        "neg": -4,
        "falsified": False,
        "missing_fields": "Post-2006 career, e-cash, ECC, probability, style, UTC",
        "key_positives": "MIT Jan 2006 M.Eng.: COTS point-to-point software Byzantine fault tolerant computer & clock synchronization; complete post-2006 academic vanishing",
        "key_negatives": "Younger cohort boundary ~1981-83 (-4)",
    },
    # --- LOGICALLY FALSIFIED / HARD-FRICTION BENCHMARKS (FOR TRANSPARENT COMPARISON) ---
    {
        "name": "Dr. Michael Gregory Szydlo",
        "origin": "Existing Profile #01 (FALSIFIED BENCHMARK)",
        "track": "Chronicle Falsified Control",
        "birth_est": "~1970-1971 (Verified)",
        "tz_2008_2011": "US East UTC-5 (Akamai MA)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 12, "b_prob": 10, "b_ecash": 8, "b_p2p_bft": 6, "b_sys_cpp": 6,
        "c_utc": 10, "c_style": 0, "c_opsec": 10,
        "neg": -29,
        "falsified": True,
        "missing_fields": "Long-form public forum corpus",
        "key_positives": "Full 5-domain resume + 1999-2000 Leuven coincidence + 0/10 UTC trough + szydlo.com 2006-11 freeze",
        "key_negatives": "IRREVERSIBLE FALSIFIER (Arrow of Time): 12/12 solo/1st papers & 2p 2006 resume riddled with chronic typos (mortage/quantatative/the the/of of) (-12); 100% 'can not' + 0-27% double-space + pure US (-8); Word/PCTeX (-3); 2009-11 Akamai manager (-6)",
    },
    {
        "name": "Dr. Bennet S. Yee",
        "origin": "Existing Profile #02 (FALSIFIED BENCHMARK)",
        "track": "Timezone-Shifted Control",
        "birth_est": "~1962-1963",
        "tz_2008_2011": "US West UTC-8 (Google CA)",
        "a_cohort": 6, "a_tz": 10,
        "b_crypto": 11, "b_prob": 5, "b_ecash": 11, "b_p2p_bft": 4, "b_sys_cpp": 6,
        "c_utc": 0, "c_style": 11, "c_opsec": 6,
        "neg": -25,
        "falsified": True,
        "missing_fields": "Post-2008 independent Win32 C++",
        "key_positives": "1996 Anonymous Atomic Transactions + US 5,781,723 + 1997 Haber & Stornetta + 94-100% double-space",
        "key_negatives": "IRREVERSIBLE FALSIFIER: 393 Google NaCl commits (10-14 UTC=0/393) + 38 blog posts (05-10 UTC=21.1%) prove 4-5h phase shift (-14); 212 full-time Google commits 2009-11 (-6); ~1962-63 (-3); pure US (-2)",
    },
    {
        "name": "Dr. Moses D. Liskov",
        "origin": "Existing Profile #04 (FALSIFIED BENCHMARK)",
        "track": "High-Friction Control",
        "birth_est": "1975 (Verified)",
        "tz_2008_2011": "US East UTC-5 (W&M -> MITRE)",
        "a_cohort": 10, "a_tz": 10,
        "b_crypto": 12, "b_prob": 8, "b_ecash": 10, "b_p2p_bft": 4, "b_sys_cpp": 0,
        "c_utc": 0, "c_style": 4, "c_opsec": 8,
        "neg": -26,
        "falsified": True,
        "missing_fields": "Win32 C++, UTC diurnal",
        "key_positives": "Amortized E-Cash w/ Micali, MIT PhD 2004, exited academia 2009",
        "key_negatives": "2009 MITRE NSA/DHS/DoD path (-10); pure theoretical formalism (-8); pure US/low double-space (-8)",
    },
]

# Compute totals and sort
for c in CANDIDATES:
    c["a_total"] = c["a_cohort"] + c["a_tz"]
    c["b_total"] = c["b_crypto"] + c["b_prob"] + c["b_ecash"] + c["b_p2p_bft"] + c["b_sys_cpp"]
    c["c_total"] = c["c_utc"] + c["c_style"] + c["c_opsec"]
    c["pos_total"] = c["a_total"] + c["b_total"] + c["c_total"]
    c["net_score"] = c["pos_total"] + c["neg"]
    assert c["a_total"] <= 20, f"A cap exceeded for {c['name']}"
    assert c["b_total"] <= 45, f"B cap exceeded for {c['name']}"
    assert c["c_total"] <= 35, f"C cap exceeded for {c['name']}"

active = [c for c in CANDIDATES if not c["falsified"]]
# Sort by Net Score DESC, then Verified Positive DESC, then Negative (closer to 0) DESC, then Verified birth/C++ tiebreak
active.sort(key=lambda x: (-x["net_score"], -x["pos_total"], -x["neg"], -x["b_sys_cpp"], x["name"]))
for idx, c in enumerate(active, 1):
    c["rank"] = idx

falsified = [c for c in CANDIDATES if c["falsified"]]
falsified.sort(key=lambda x: (-x["net_score"], x["name"]))
for idx, c in enumerate(falsified, 1):
    c["rank"] = f"F{idx}"

cols = [
    "rank", "name", "origin", "track", "birth_est", "tz_2008_2011",
    "a_total", "b_total", "c_total", "pos_total", "neg", "net_score",
    "a_cohort", "a_tz", "b_crypto", "b_prob", "b_ecash", "b_p2p_bft", "b_sys_cpp",
    "c_utc", "c_style", "c_opsec", "falsified",
    "missing_fields", "key_positives", "key_negatives"
]

with open(f"{OUT_DIR}/unified_all_finalists_no_missing_penalty.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for c in active + falsified:
        w.writerow(c)

top10 = active[:10]
with open(f"{OUT_DIR}/unified_top10_suspects_no_missing_penalty.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for c in top10:
        w.writerow(c)

summary = {
    "total_pool_size": 5664,
    "rescued_pool_v2_size": 5040,
    "top10_count": len(top10),
    "top10_new_rescues_or_elevations": sum(1 for c in top10 if "NEW" in c["origin"]),
    "top10_existing_profiles": sum(1 for c in top10 if "Existing" in c["origin"]),
    "top10_zero_negative_count": sum(1 for c in top10 if c["neg"] == 0),
    "top10": [
        {
            "rank": c["rank"], "name": c["name"], "origin": c["origin"],
            "pos": c["pos_total"], "neg": c["neg"], "net": c["net_score"]
        }
        for c in top10
    ],
    "tied_10b_and_watchlist": [
        {
            "rank": c["rank"], "name": c["name"], "origin": c["origin"],
            "pos": c["pos_total"], "neg": c["neg"], "net": c["net_score"]
        }
        for c in active[10:]
    ],
}
with open(f"{OUT_DIR}/unified_top10_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

print("=== UNIFIED FULL-POOL (5,669) TOP 10 ACTIVE SUSPECTS (MISSING = 0) ===")
for c in top10:
    print(f"  #{c['rank']:2d} | Net {c['net_score']:+3d} (Pos +{c['pos_total']:2d} / Neg {c['neg']:3d}) | A={c['a_total']:2d} B={c['b_total']:2d} C={c['c_total']:2d} | {c['name']} [{c['origin']}]")

print("\n=== TIED #10b & IMMEDIATE WATCHLIST (#11-#19) ===")
for c in active[10:]:
    print(f"  #{c['rank']:2d} | Net {c['net_score']:+3d} (Pos +{c['pos_total']:2d} / Neg {c['neg']:3d}) | A={c['a_total']:2d} B={c['b_total']:2d} C={c['c_total']:2d} | {c['name']} [{c['origin']}]")

print("\n=== LOGICALLY FALSIFIED BENCHMARKS (EXCLUDED FROM ACTIVE TOP 10) ===")
for c in falsified:
    print(f"  {c['rank']:>3s} | Net {c['net_score']:+3d} (Pos +{c['pos_total']:2d} / Neg {c['neg']:3d}) | {c['name']} [{c['origin']}]")
