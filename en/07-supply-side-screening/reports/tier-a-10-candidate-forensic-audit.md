# Tier A 10 Net-New Candidates Primary-Source Forensic Audit (Stage 4 + Phase 2 Expansion)

> **Language / 语言**: [中文](../../../07-supply-side-screening/reports/tier-a-10-candidate-forensic-audit.md) | English  
> **Audit Date**: 2026-12-29  
> **Scope**: All **10 Tier A net-new candidates** retained across Stage 4 (3: Michael J. Wiener, Jeffrey Robert Burstein, Dr. Stuart G. Stubblebine) and Phase 2 Blind-Spot Expansion (7: Tim Deegan, Robert P. Gallant, Robert J. Lambert, Mike Bond, Joe Hurd, Jason Waddle, Kai Wei)  
> **Provenance & Data**: [`provenance_manifest_tier_a.json`](../../../07-supply-side-screening/raw/provenance_manifest_tier_a.json) · [`provenance_manifest_tier_a_supp.json`](../../../07-supply-side-screening/raw/provenance_manifest_tier_a_supp.json) · [`tier_a_deep_audit.csv`](../../../07-supply-side-screening/data/tier_a_deep_audit.csv)  
> **Scripts**: [`tier_a_forensic_fetch.py`](../../../07-supply-side-screening/scripts/tier_a_forensic_fetch.py) · [`tier_a_supplement_fetch.py`](../../../07-supply-side-screening/scripts/tier_a_supplement_fetch.py)  
> **Evidentiary Disclaimer**: Built strictly from publicly verifiable thesis PDFs, archived blogs, Cypherpunks archives, and open academic/OSS metadata. **Never makes or implies any Satoshi Nakamoto identity attribution.**

---

## 1. Two Major Primary-Source Breakthroughs

Applying the exact same primary-source forensic standard used on our 9 Tier S profiles to all 10 Tier A net-new candidates surfaced **two striking upgrades** while cleanly down-weighting or triaging the remaining eight:

1. **Breakthrough #1 — Jeffrey Robert Burstein (Exact Birth Year `1975`, 46-Page 1998 MIT Thesis PDF Audited)**:
   - Downloaded and audited his full 46-page MIT EECS M.Eng. thesis submitted **May 22, 1998** under **Ronald L. Rivest** ([`burstein_41436316_MIT.pdf`](../../../07-supply-side-screening/raw/provenance_manifest_tier_a_supp.json), *An Implementation of MicroMint*);
   - **Primary Finding**: Far from theoretical, Burstein **personally built a working Windows 95 / Windows NT 32-bit native DLL (`NPMM32.DLL`, reading Windows Registry) hash-collision coin minter (`CoinMint`) and local hard-drive wallet (`MicroMint wallet` + `printwallet`) in 1998**, explicitly discussing harnessing distributed Internet hashing networks like `distributed.net` (p. 21) to mint hash-collision coins—and then **vanished completely from academic, open-source, and social-media indexes for 28 years**.
2. **Breakthrough #2 — Michael J. Wiener (Ottawa UTC-5, 98 Primary Blog Posts from 2009–2010 Audited)**:
   - Fetched the complete **2009 (37 posts)** and **2010 (61 posts)** archives of his quantitative personal-finance blog `michaeljamesonmoney.com`;
   - **Primary Stylometry Finding**: Restricted strictly to `<article>` body prose, his **double-space-after-period rate measured `232 / 270` (85.9%) in 2009 and `359 / 368` (97.6%) in 2010**, combined with authentic **Commonwealth Canadian hybrid spelling** (**`behaviour`, `defence`, `honour`, `favour`, `cheque`** alongside `program`, `check`)—mirroring Satoshi's 93%+ double-space and hybrid UK-Commonwealth baseline! Combined with his Entrust PKI architecture, Irdeto/Cloakware white-box C/C++ obfuscation, classic hash/ECC parallel collision-search papers, 30+ Cypherpunks 1993–1997 citations, and launching a quantitative finance blog in 2007 (while notably avoiding writing about Bitcoin), he warrants top-tier follow-up—tempered honestly by his ~1963–1964 birth-year edge and high 2009–2010 blogging/Irdeto workload.

---

## 2. Master Primary-Source Audit Matrix (All 10 Tier A Candidates)

| # | Candidate | Birth Year | 2008–2010 TZ | Primary-Source Forensic Findings | Post-Audit Tier |
|---:|---|---|---|---|---|
| **A1** | **Jeffrey Robert Burstein** | **1975** (MIT LC authority; age 33 in 2008) | US East MIT (unindexed post-1998) | **46-pp. MIT thesis PDF verified**: personally built **Windows 95/NT 32-bit native DLL hash-collision coin minter `CoinMint` + local wallet `NPMM32.DLL`** (Windows Registry) under Ron Rivest (May 1998), then vanished completely for 28 years; 0 ePrint papers | **Upgraded → Tier S-Candidate / Group 1B (Priority Dossier)** |
| **A2** | **Michael J. Wiener** | ~1963–1964 (Waterloo 1986; ~1–2 yr early edge) | Ottawa, Canada **UTC-5** | **98 primary 2009–2010 finance blog posts audited**: **85.9% → 97.6% double-space** + Canadian UK/US hybrid spelling (`behaviour/defence/honour/favour/cheque`); Entrust PKI + Irdeto white-box C/C++ + hash/ECC parallel collision search; 30+ Cypherpunks 1993–97 citations; tension: early birth edge + 98 blog posts & full-time Irdeto | **Upgraded → Tier S-Candidate / Group 1B (Priority Dossier)** |
| **A3** | **Kai Wei** | ~1976–1981 (UC Berkeley EECS 2005) | US West CA **UTC-8** | **15-pp. UC Berkeley TR `CSD-05-1386.pdf` audited**: designed ***WhoPay*** (coins as public keys + DHT real-time double-spend detection + critique of 15–35¢ credit-card fees), vanished academically after ICDCS 2006; soft tension: centralized broker/judge group-signature model & pure US spelling (`anonymize`, `synchronize`, `can not`) | **Retained Tier A / Group 2 (P2P E-Cash Vanishing Node)** |
| **A4** | **Dr. Stuart G. Stubblebine** | ~1964–1966 (UMD PhD 1992; early edge) | US East NJ/NY **UTC-5** | **Independent Stubblebine Research Labs (2001–2015)**; local `cyp-1996.txt:857295` captures PGP `PathServer` announcement co-signed with Mike Reiter (20+ Cypherpunks hits 1994–98); CertCo VP/cryptographer + 2009 bit-commitment paper; soft tension: heavy 2008–2010 expert-witness patent litigation load | **Retained Tier A / Group 2 (Independent Lab Watchlist)** |
| **A5** | **Robert P. Gallant** | ~1968–1974 (Waterloo / Certicom) | Ontario, Canada **UTC-5** | **GLV endomorphism inventor (accelerates `secp256k1`)**; published ePrint `2010/370` (discrete logs); pure Certicom ECC algebra/patents with no e-cash, P2P, or Windows client engineering record | **Group 2 (Secondary Watchlist, same lineage as #05)** |
| **A6** | **Robert J. Lambert** | ~1966–1973 (Waterloo / Certicom) | Ontario, Canada **UTC-5** | **GLV co-inventor** (Certicom/BlackBerry ECC engineer); 0 ePrint in 2008–2011 (note: UK policing papers in Crossref belong to unrelated UK academic `Robert Lambert`, cleaned); no verified e-cash/P2P/Windows desktop client record | **Group 2 (Secondary Watchlist, same lineage as #05)** |
| **A7** | **Dr. Mike Bond** | ~1976–1978 (Cambridge PhD 2004) | Cambridge, UK **UTC+0** | Ross Anderson banking HSM alumnus → Cryptomathic Technical Director; active 2008–2010 publishing EMV "Chip and PIN" attacks (*Phish and Chips* 2009) with high-profile UK press coverage (*The Guardian*); no P2P/e-cash standalone system | **Group 2 / 3 Borderline (High Press Profile & HSM Focus)** |
| **A8** | **Jason Waddle** | ~1978–1981 (UC Berkeley M.S. 2004) | US West CA **UTC-8** | Non-PhD M.S. under David Wagner (CHES 2004 hardware power-analysis side-channels) → Google / Humane security SWE; 0 ePrint papers; specialty diverges from e-cash/P2P/monetary economics | **Group 2 / 3 Borderline (Hardware Side-Channel Focus)** |
| **A9** | **Dr. Tim Deegan** | ~1978–1980 (Cambridge PhD 2006) | Cambridge, UK **UTC+0** | Full-time core **Xen hypervisor x86 shadow-pagetable developer & maintainer** at XenSource/Citrix Cambridge (2006–2015), later Microsoft Research Cambridge; minimal cryptography/e-cash pedigree | **Group 3 (Down-Weighted: Pure Hypervisor Stack & Maintainer Load)** |
| **A10** | **Dr. Joe Leslie-Hurd** | ~1974–1976 (Cambridge PhD 2001) | Portland, OR **UTC-8** (Galois Inc.) | Verified via `gilith.com`: full-time **formal-methods & theorem-proving engineer** (`Metis`, `OpenTheory`, ML/Haskell, verified chess endgames) at Galois Inc., publishing 3 formal-methods papers in 2009–2011; zero C++/Win32/e-cash record | **Group 3 (Down-Weighted: Pure Formal-Methods Stack)** |

---

## 3. Updated Combined Standing Across All 19 Audited Candidates (9 Tier S + 10 Tier A)

Integrating our new **Profile #02 (Bennet Yee 393 NaCl commits)**, **Profile #03 (Todd Parnell 61-page MIT thesis)**, and **10 Tier A primary audits**, the top four retained high-signal analytical dossiers across our 4,960-person supply-side pool now stand as:

1. **Dr. Michael Gregory Szydlo** ([Profile #01](../profiles/01-michael-szydlo-profile.md)) — Sole unchallenged **Group 1 #1 Core Retained Sample** (Windows XP `PCTeX` + C/C++ NTL + hedge-fund ZKP/quant finance + Merkle trees + 2007 RSA→Akamai pivot + near-zero social footprint);
2. **Jeffrey Robert Burstein** (**Newly Upgraded Group 1B**) — Exact `1975` birth + MIT Rivest 1998 **Windows 95/NT 32-bit DLL hash-collision coin minter & local wallet (`CoinMint` / `NPMM32.DLL`)** + complete 28-year disappearance;
3. **Michael J. Wiener** (**Newly Upgraded Group 1B**) — Ottawa UTC-5 + hash/ECC parallel collision search + Entrust PKI + Irdeto white-box C/C++ + **85.9%–97.6% double-space & Canadian UK/US hybrid spelling across 98 primary 2009–2010 finance blog posts** (offset by ~1963–64 birth edge and blogging/Irdeto load);
4. **Dr. Bennet S. Yee (余仕斌)** ([Profile #02](../profiles/02-bennet-yee-profile.md), **Group 1B / 2 Borderline**) — Microsoft untraceable e-cash patent + 1997 Haber & Stornetta citation + 95% double-space, offset by 393 NaCl commits revealing a `10:00–14:59 UTC = 0/393` Silicon Valley circadian shift and 212 full-time 2009–2011 commits.
