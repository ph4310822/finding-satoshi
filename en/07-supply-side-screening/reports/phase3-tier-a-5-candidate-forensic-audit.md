# Phase 3 Tier A 5-Candidate Primary-Source Forensic Audit (Ben Lynn / D'Amiano / Beverly Yang / Aaron Archer / Khamitov)

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/reports/phase3-tier-a-5-candidate-forensic-audit.md)  
> **Date**: 2026-12-29  
> **Status**: Complete (all 5 Phase 3 Tier A candidates audited via primary homepages, C source code, IACR ePrint, Crossref, and 2008–2011 career verification; zero new Group 1 upgrades; all triaged cleanly)  
> **Script**: [`phase3_tier_a_forensic_fetch.py`](../../../07-supply-side-screening/scripts/phase3_tier_a_forensic_fetch.py)  
> **Structured Outputs**: [`provenance_manifest_phase3_tier_a.json`](../../../07-supply-side-screening/raw/provenance_manifest_phase3_tier_a.json), [`phase3_tier_a_audit.csv`](../../../07-supply-side-screening/data/phase3_tier_a_audit.csv)

---

## 1. Comparative Primary-Source Audit Matrix

| Rank | Name | Institution & Channel | Est. Birth Cohort | 2008–2011 Verified Time Zone & Employer | ePrint Hits | Primary Forensic Findings | Post-Audit Group |
|---:|---|---|---|---|---:|---|---|
| **1** | **Stefano D'Amiano** | **Cornell** (CS M.Eng. mid-1990s) | ~**1970–1973** | **US East UTC-5** (Wall Street / Managing Director, Bank of America) | `0` | Co-authored `EUROCRYPT '94` generic digital-money methodology; non-PhD `M.Eng.` exited CS academia into Wall Street quantitative finance (direct 2008 crisis insider); constrained by Italian origin, banking MD executive load, and zero C++/P2P/BFT systems trace | **Group 2** |
| **2** | **Dr. Ben Lynn** (Benjamin Yin-Sun Lynn) | **Stanford** Ph.D. 2007 ∩ Stage 1 CryptoVenue | ~**1977–1978** (Univ. of Sydney; 1994/1995 Australian Math Olympiad) | **US West UTC-8** (Google Mountain View, 2007–2017) | `5` (2002–2003) | Audited his Stanford homepage `lynn_stanford_home.html` and **1,120 lines of primary PBC C code** (`bls.c` + `curve.c`): **`118 / 118` (100.0%) K&R braces (`Allman = 0`)**, **2-space indentation (`tabs = 0`)**, **zero Hungarian notation (`Hungarian = 0`)**, pure `snake_case` C, single-space `README` (`0/6` double space), author of ***Git Magic*** (2007–2008) steeped in **Linux / Git / Haskell** Unix culture — directly opposite Satoshi's Windows/MSVC/SVN/Allman/4-space/Hungarian C++ stack — plus full-time Google SWE workload | **Group 2 / 3 Borderline** |
| **3** | **Dr. Beverly Yang** | **Stanford** CS Ph.D. 2004 | ~**1976–1978** | **US West UTC-8** (Google Research) | `0` | Crossref confirms 2002–2004 P2P papers including ***PPay*** (1,359 citations) followed by exit into Google Research (web-mining / distributed DBs); lacks public-key crypto, ECC, probability, and Win32 C++ trace | **Group 2 / 3 Borderline** |
| **4** | **Dr. Aaron F. Archer** | **Cornell** OR Ph.D. 2004 ∩ **Stage 1 Putnam** | ~**1976** (Harvey Mudd BS 1998 #1) | **US East UTC-5** (AT&T Shannon Labs, 2004–2013) | `0` | Elite math/mechanism-design scholar (Putnam + Hertz Fellow + Éva Tardos Ph.D.), but focused strictly on combinatorial optimization & OR at AT&T Shannon Labs (2004–2013) with zero cryptography / P2P / e-cash systems footprint | **Group 3** |
| **5** | **Ildar M. Khamitov** | **CMU** (2003–2004 *PayCash*) | ~**1974–1980** | **St. Petersburg, Russia UTC+3** (Director of SWE, Cyphermint) | `0` | Co-authored *PayCash* (2004) with CMU's Jon Peha, but primary industry record confirms he worked in **St. Petersburg, Russia (`UTC+3`)** as Cyphermint's Director of Software Engineering — outside the Western `UTC-8..UTC+0` corridor with Russian native background | **Group 3** |

---

## 2. Key Empirical Takeaways

1. **Primary Source-Code Calibration (Ben Lynn)**: Although Ben Lynn unites Australian Math Olympiad talent (~1977–1978 birth), Commonwealth English, BLS short signatures, and elite C cryptographic library authoring, auditing 1,120 lines of PBC C source + *Git Magic* documents a 100% K&R / 2-space / Linux / Git / Haskell engineering culture paired with full-time Google SWE employment (`2007–2017`).
2. **Geographic Calibration (Ildar Khamitov)**: Resolving his Cyphermint employment cleanly separates his CMU co-authorship from his actual **St. Petersburg, Russia (`UTC+3`)** base.
3. **Phase 3 Complete**: All 9 Phase 3 Tier S + Tier A candidates are now audited in full, yielding 1 Group 1B upgrade (**Michael Harkavy**, `#12`) and 1 benchmark European Group 2 vanishing node (**Dr. Markus A. Stadler**, `#13`).
