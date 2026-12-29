# Phase 4 Final Upstream Blind-Spot Expansion Report: Oxford / UCL / Princeton / Toronto / NYU / UIUC (1990–2008 Crypto & P2P/BFT Pool)

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/reports/phase4-upstream-expansion-report.md)  
> **Date**: 2026-12-29  
> **Status**: Complete (cumulative supply-side pool expanded from **5,227** to **5,423 direct-affiliated / 5,669 total unique persons**, spanning **13 premier global universities** + Putnam + IACR/crypto venues + arXiv + industrial patents)  
> **Scripts**: [`phase4_upstream_fetch.py`](../../../07-supply-side-screening/scripts/phase4_upstream_fetch.py), [`phase4_build_pool.py`](../../../07-supply-side-screening/scripts/phase4_build_pool.py)  
> **Structured Outputs**: [`provenance_manifest_phase4.json`](../../../07-supply-side-screening/raw/provenance_manifest_phase4.json), [`phase4_expansion_summary.json`](../../../07-supply-side-screening/data/phase4_expansion_summary.json), [`phase4_expansion_pool.csv`](../../../07-supply-side-screening/data/phase4_expansion_pool.csv), [`phase4_shortlist.csv`](../../../07-supply-side-screening/data/phase4_shortlist.csv)

---

## 1. Phase 4 Scope & 6-University Harvest Summary

Following Stage 1–4 (MIT, etc.), Phase 2 (Cambridge, UC Berkeley, Putnam 1989–1993, industrial patents), and Phase 3 (Stanford, CMU, ETH Zurich, Cornell), Phase 4 sweeps the final **6 premier Western cryptography, distributed-systems, and mathematics hubs** across 1990–2008 (12/12 HTTP 200, zero rate-limit gaps, **9.31 MB** raw JSON):

| Target University | OpenAlex ID & Time Zone | Fetch Status & Raw Size | Strictly Relevant CS/Crypto Works (1990–2008) |
|---|---|---|---:|
| **University of Oxford** | `I40120149` (UK UTC+0) | ✅ 2/2 HTTP 200 (1.72 MB) | **18** |
| **University College London (UCL)** | `I45129253` (UK UTC+0) | ✅ 2/2 HTTP 200 (1.50 MB) | **34** |
| **Princeton University** | `I20089843` (US East UTC-5) | ✅ 2/2 HTTP 200 (1.69 MB) | **81** |
| **University of Toronto** | `I185261750` (Canada UTC-5) | ✅ 2/2 HTTP 200 (1.72 MB) | **69** |
| **New York University (NYU)** | `I57206974` (US East UTC-5) | ✅ 2/2 HTTP 200 (0.89 MB) | **32** |
| **Univ. of Illinois Urbana-Champaign (UIUC)** | `I157725225` (US Central UTC-6) | ✅ 2/2 HTTP 200 (1.79 MB) | **82** |
| **Total (deduplicated)** | **6 universities, 12 snapshots (9.31 MB)** | Byzantine archaeology/history & pure algebraic-geometry false positives strictly purged; SHA-256 logged in [`provenance_manifest_phase4.json`](../../../07-supply-side-screening/raw/provenance_manifest_phase4.json) | **312 core works** |

---

## 2. Deduplication Yield & Final Cumulative Pool (5,669 Unique Persons)

[`phase4_build_pool.py`](../../../07-supply-side-screening/scripts/phase4_build_pool.py) deduplicates all authors against the prior **5,227-person** pool (Stage 1 + Phase 2 + Phase 3) while enforcing per-author direct affiliation:

| Metric | Count | Notes |
|---|---:|---|
| Prior Cumulative Pool (Stage 1 + Phase 2 + Phase 3) | **5,227** | All prior channels |
| Unique Authors Parsed in Phase 4 | **562** | Across 312 relevant 1990–2008 works |
| — **Net-New Direct-Affiliated Authors** | **300** | Brand-new researchers from the 6 target universities |
| — Total Net-New Authors (incl. coauthors) | **442** | Including external collaborators |
| — `P4_TIER1_NETNEW_MULTIDOMAIN` | **69** | Net-new direct-affiliated non-faculty multi-domain candidates |
| — `P4_TIER2_CROSS_INTERSECTION` | **41** | Cross-channel hits (e.g., `Chris Hall` Counterpane ∩ Princeton; `Prashant Puniya` NYU ∩ CryptoVenue; `Douglas Stebila` Oxford ∩ Stage 1) |
| — `P4_CONTROL_FACULTY` | **43** | Senior tenured faculty controls |
| **Final Cumulative Supply-Side Pool (Direct-Affiliated)** | **5,423** | `5,123 + 300` |
| **Final Cumulative Supply-Side Pool (All Authors)** | **5,669** | `5,227 + 442` |

---

## 3. Phase 4 Top 8 Verified Candidate Matrix

| Rank | Name | Institution & Channel | Est. Birth Cohort | 2008–2010 Time Zone | Industry Pivot / Vanishing Profile | Phase 4 Tier | Primary Evidence Summary |
|---:|---|---|---|---|---|---|---|
| **1** | **Dr. Prashant Puniya** | **NYU** ∩ Stage 1 CryptoVenue | ~**1977–1981** (NYU Courant Ph.D. Summer 2007) | **US East UTC-5** (Deutsche Bank / Citigroup NYC) | **Exited academia Summer 2007 → Wall Street quant finance (Citigroup 2007 → Deutsche Bank 2008–2012)** | **Phase 4 Tier S (Group 2 Quant-Crypto Vanishing Node)** | Yevgeniy Dodis Ph.D.; co-authored ***Merkle-Damgård Revisited*** (`CRYPTO 2005`, 635 citations, diagnosing iterative SHA vulnerabilities) & ***What if We Are Stuck with SHA?*** (`ACNS 2008`); worked inside Wall Street quant risk analytics throughout the 2008 crisis (soft constraints: Indian origin + quant role + no P2P/Win32 trace) |
| **2** | **Dr. Chris Hall** | **Princeton** ∩ Stage 1 Counterpane | ~**1973–1976** (Princeton Math Ph.D. 2003) | **Canada East UTC-5** (Univ. of Western Ontario) | **Counterpane applied cryptographer → Princeton Math Ph.D. → Canadian math faculty** | **Phase 4 Tier S (Group 2 Applied Crypto + ECC Math)** | Co-designer of **Twofish** (AES finalist) & PRNG cryptanalysis at Counterpane with Schneier/Kelsey/Ferguson/Wagner; Princeton Math Ph.D. (Nicholas Katz) in arithmetic geometry & elliptic curves; Canadian UTC-5 university faculty track |
| **3** | **Dr. Matthew John Leslie** | **Oxford** (Net-New) | ~**1978–1981** (Oxford DPhil 2005–2006) | **UK UTC+0** (Oxford / UK) | **Academic vanishing node post-2006** | **Phase 4 Tier A (UK DHT/P2P Vanishing Node)** | Oxford Computing Lab DPhil work on ***Reliable Data Storage in Distributed Hash Tables*** & ***Replication Strategies for Reliable Decentralised Storage*** (`ARES 2006`, British `-ised` spelling) for CERN SAM-Grid; vanished from academic publishing post-2006 (lacks crypto/e-cash trace) |
| **4** | **Dr. Samuel M. Weber** | **Toronto** (Net-New) | ~**1966–1972** (Toronto BSc/MSc → Cornell Ph.D.) | **US East UTC-5** (IBM T.J. Watson / NSF) | Toronto → Cornell → **IBM T.J. Watson Research Staff** | **Phase 4 Tier A (Canadian BFT & Systems)** | Co-authored binary Byzantine agreement message complexity with Vassos Hadzilacos; IBM Research dependable/secure software architecture & program monitoring (lacks e-cash/ECC trace) |
| **5** | **Dr. A. Murat Fiskiran** | **Princeton** (Net-New) | ~**1975–1980** (Princeton EE) | US East / Industry | Left Princeton hardware/ECC academia post-2005 | **Phase 4 Tier A (ECC Hardware Vanishing Node)** | Princeton Ruby B. Lee lab researching ECC workload characterization & binary finite-field instruction extensions (hardware architecture focus, no P2P/monetary trace) |
| **6** | **Dr. Antonio R. Nicolosi** | **NYU** ∩ Stage 1 | ~**1977–1980** (NYU Ph.D. 2007) | US West/East (Stanford → Stevens) | Academic faculty track (Stevens Inst. of Technology) | **Phase 4 Tier B (Faculty Track)** | Advised by David Mazières & Yevgeniy Dodis; built `P2PCast` decentralized P2P multicast; remained on university faculty track |
| **7** | **Dr. Gregory A. Koenig** | **UIUC** (Net-New) | ~**1974–1980** (UIUC PPL) | US Central UTC-6 (UIUC / HPC) | Supercomputing / HPC runtime fault tolerance | **Phase 4 Tier B (HPC Hardware Scope)** | UIUC `Charm++` C++ Byzantine hardware anomaly testing (*ByzwATCh*); strictly HPC cluster reliability without crypto/e-cash overlap |
| **8** | **Dr. Douglas Stebila** | **Oxford** ∩ Stage 1 | ~**1980–1982** (Oxford MSc 2004 → Waterloo Ph.D. 2009) | **Brisbane, Australia UTC+10** (QUT 2009–2010) | Academic faculty track (QUT → McMaster → Waterloo) | **Phase 4 Tier B (Timezone & Mid-PhD Exclusion)** | Oxford MSc 2004 (ECC in TLS) + Waterloo Ph.D. 2009; relocated to **QUT Brisbane, Australia (`UTC+10`)** in 2009–2010 across Bitcoin's core window |

---

## 4. Phase 4 Convergence Assessment (Diminishing Marginal Returns)

Across four successive institutional waves covering **13 top global universities and 5,669 unique individuals**, clear diminishing marginal returns have now emerged:
- **Stage 1–4 & Phase 2** (MIT, Cambridge, UC Berkeley, Putnam, industrial patents) surfaced almost all top Group 1A/1B candidates (Michael Szydlo, Bennet Yee, Jeffrey Burstein, Michael J. Wiener);
- **Phase 3** (Stanford, CMU, ETH Zurich, Cornell) added 1 strong Group 1B upgrade (**Michael Harkavy**) and 1 benchmark European Group 2 vanishing node (**Markus A. Stadler**);
- **Phase 4** (Oxford, UCL, Princeton, Toronto, NYU, UIUC) added 442 net-new individuals and surfaced two interesting Group 2 quant/math crossovers (**Prashant Puniya** & **Chris Hall**), but produced **zero new Group 1A/1B upgrades**—signaling that the open academic/patent supply-side frontier has reached natural empirical saturation.
