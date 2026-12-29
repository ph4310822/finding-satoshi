# Stage 3 Report: Capability Cross-Tagging, Industry-Pivot Identification & Top 10 Shortlist

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/reports/stage3-cross-tagging-and-shortlist.md)  
> **Date**: 2026-12-29 | **Status**: Completed  
> **Scripts**: [`stage3_shortlist.py`](../../../07-supply-side-screening/scripts/stage3_shortlist.py), [`stage3_build_shortlist.py`](../../../07-supply-side-screening/scripts/stage3_build_shortlist.py)  
> **Structured Outputs**: [`stage3_shortlist.csv`](../../../07-supply-side-screening/data/stage3_shortlist.csv), [`stage3_shortlist.json`](../../../07-supply-side-screening/data/stage3_shortlist.json)

---

## 1. Stage 3 Cross-Tagging & Cleanup Results

From the 398 net-new priority candidates in Stage 2, **34 highest-signal net-new candidates** were sampled across 4 supply-side archetypes (`A: Putnam ∩ Crypto`, `B: Multi-Channel Crypto/E-Cash`, `C: MIT Non-PhD Engineering Blind Spot`, `D: 3-Domain Vanishing Nodes`) and cross-tagged across six dimensions: career pivot into industry, C++/Windows systems evidence, verified timezone, exact/inferred birth year, 2007–2011 public exposure, and hard physical/homonym checks.

### Critical Exclusions & Homonym Cleanups
- **Hard Physical Exclusion (1)**: **Josh Cates** (MIT `M.Eng.` 2003, born March 31, 1977, Chord/DHash core builder) **tragically passed away on January 2, 2004** (verified via Legacy.com and MIT 6.828 JOS dedication) — 100% hard physical exclusion.
- **Homonym Collisions Caught (2)**:
  - **Eric M. Smith**: The arXiv *Continuous Double Auction* author is **D. Eric Smith** (Caltech B.S. 1987, UT Austin Physics PhD 1993, Santa Fe Institute) — NOT the 1994 undergraduate Putnam contestant.
  - **Eric H. Kuo**: The MIT Putnam 1995–1997 / Bucsela Prize 1999 combinatorialist (*Kuo's graphical condensation*) carries high homonym risk against the 2008 ePrint multivariate PKC author.
- **Age / Region / Exposure Stratification**: Binh D. Vo (B.S. 2005 → ~1983) and Chris Crutchfield (undergrad ~2006 → ~1984) are borderline young; Yacov Yacobi (active since 1980s) is senior; Bryan Ford (MPI Germany 2008–2009, UTC+1) and Gerrit Bleumer (Germany, UTC+1) fall outside the `UTC-8..UTC+0` window during Bitcoin's launch; David Y. Jao and Hoeteck Wee remain continuous public academics.

---

## 2. Top 10 Net-New Shortlist Advancing to Stage 4

All 10 candidates are **100% net-new** relative to prior P2P and 11-university PhD audits in this repository:

| Rank | Name | Archetype | Birth Est. | Verified Timezone | Industry Pivot / Vanishing Signal | Core Interdisciplinary Match |
|---:|---|---|---|---|---|---|
| **1** | **Dr. Michael Szydlo** | D (3-Domain) | ~1971–1973 (Harvard Math PhD 1999) | **US East UTC-5** (Bedford/Cambridge MA) | **Exited RSA Labs in 2007 → Akamai Senior Software Developer (2007–2009)** | World expert on **$O(\log N)$ Merkle Tree traversal** + sealed-bid auctions + global distributed CDN control |
| **2** | **Dr. Moses Liskov** | B (3-Ch, 4-Dom) | **1975** (LC verified) | **US East UTC-5** (VA/MA) | **Left William & Mary faculty in 2009 → MITRE Corp.** | MIT PhD (2004), ***Amortized E-cash*** (w/ Micali), *Tweakable Block Ciphers* (w/ Rivest & Wagner), *Mobile Proactive Secret Sharing* (2008) |
| **3** | **Michael J. Wiener** | B (Industry) | ~1963–1964 (Waterloo 1986, buffer) | **Canada East UTC-5** (Ottawa) | **Career industrial cryptographer** (BNR → Entrust PKI → Irdeto) | **Parallel collision search on hashes & ECDLP**, DES Cracker, C/C++ white-box tamper resistance + finance blog *Michael James on Money* |
| **4** | **Dr. Bennet S. Yee** | B (Industry) | ~1966–1970 (CMU PhD 1994) | **US West UTC-8** (California) | **Left UCSD faculty in 2003 → Google SWE** (prior **Microsoft SWE**) | CMU Doug Tygar e-commerce & cryptographic postage + Microsoft + Google **Native Client (C++ SFI)** & ALTS |
| **5** | **Dr. Zulfikar Amin Ramzan** | B (3-Ch) | **1975** (LC verified) | **US West UTC-8** (California) | MIT PhD (Rivest) → DoCoMo USA → **Symantec STAR Tech Director (2007–2009)** | *Group blind digital signatures* + Windows malware/reputation architecture (high 2008–2010 executive/Crypto-chair exposure noted) |
| **6** | **Dr. Stuart G. Stubblebine** | B (Solo Lab) | ~1964–1968 | **US East UTC-5** (NJ/NY) | **Solo founder of Stubblebine Research Labs LLC (2001–2015)** | AT&T Labs → CertCo VP/Cryptographer → independent work on timestamps, certifying data, bit commitment & fair lotteries |
| **7** | **Dr. Aleksandr Yampolskiy** | B (Finance) | ~1978–1980 (Yale PhD 2006) | **US East UTC-5** (NYC) | **Exited academia in 2006 → Microsoft / Oracle / Goldman Sachs** → Gilt CISO | *Towards a Theory of Data Entanglement* (all-or-nothing censorship-resistant distributed storage) + VRFs + Wall Street trading security |
| **8** | **Dr. Sattam S. Al-Riyami** | B (Vanished) | ~1974–1979 (RHUL PhD 2004) | UK UTC+0 through 2004 *(checked in Stage 4!)* | Vanished from public international crypto literature post-2006 | 2002 *Renewing Cryptographic Timestamps* + 2003 Certificateless PKC + elliptic curve pairings |
| **9** | **Jeffrey Burstein** | C (MIT M.Eng.) | **1975** (LC verified) | US East UTC-5 (MIT 1998; unverified after) | **Complete vanishing node post-1998** | Ron Rivest group M.Eng. thesis ***An Implementation of MicroMint*** (1998 hash-collision electronic cash implementation) |
| **10** | **Todd C. Parnell** | C (MIT M.Eng.) | **1977** (LC verified) | **US Central UTC-6** (Austin TX) | **Exited academia in 1999 → Trilogy SWE** | Rivest security course scribe + *Anonymous Authentication in Dynamic Groups* + **US Patent 6,629,153** (peer ownership of shared objects) + **Apache Commons Math** |

*(Plus 2 MIT vanishing-node reserves noted for Stage 4: **Xavier F. Brucker** [LC birth **1976**, MIT S.M. 2002 electronic payment systems] and **Ariel Lauren Rideout** [MIT M.Eng. 2005, Apuma spam proxy using Hashcash & micro-bonds].)*
