# Round 2 Full-Pool Rescue Re-Screening Under the "No Missing-Evidence Penalty" Model (5,666 Unique Persons)

> **Language / 语言**: [中文](../../../07-supply-side-screening/reports/rescreen-no-missing-penalty-round2-report.md) | English  
> **Report Date**: 2026-12-30  
> **Reproducible Script & Structured Outputs**: [`rescreen_no_missing_penalty.py`](../../../07-supply-side-screening/scripts/rescreen_no_missing_penalty.py), [`rescreen_no_missing_penalty_summary.json`](../../../07-supply-side-screening/data/rescreen_no_missing_penalty_summary.json), [`rescreen_no_missing_penalty_top60.csv`](../../../07-supply-side-screening/data/rescreen_no_missing_penalty_top60.csv) (full merged CSV: `rescreen_no_missing_penalty_full.csv`)  
> **Core Methodological Shift**: Strictly enforces ***"missing public evidence = 0 (zero penalty), treated as an active possibility"*** — removing prior Stage 2–4 penalties against `UNKNOWN_REGION`, `SINGLE_CHANNEL`, `DOMAINS <= 1`, and `SPARSE_VANISHING_1_2_WORKS` (only 1–2 pre-2008 works before disappearing), filtering out *only* verified hard conflicts, biology keyword collisions, and prolific career academics, followed by first-pass OSINT verification of **14 top newly rescued candidates** across 4 parallel tracks.  
> **Evidentiary Discipline**: Strictly public archives and open-web records; zero private PII and **zero Satoshi Nakamoto identity attribution claims**.

---

## 1. How Many Quiet Candidates Were Buried by Missing-Evidence Penalties?

Merging `stage2_filtered.csv` (4,864 rows), `phase2_expansion_pool.csv` (182), `phase3_expansion_pool.csv` (364), and `phase4_expansion_pool.csv` (562) yields **`5,666` unique individuals**. Auditing prior filter tags reveals that the vast majority were sidelined not by counter-evidence, but by sparse metadata:

| Full-Pool Audit Dimension | Count | Share / Methodological Meaning |
|---|---:|---|
| **Total Merged Unique Persons** | **5,666** | Spanning 13 top universities, IACR venues, MIT non-PhD theses, Putnam & patents |
| **Biology / Medical Keyword Collisions Removed** | 178 | Removes bacterial `quorum-sensing` / `biofilm` false positives from OpenAlex `quorum` matches |
| **Hard Verified Exclusions (Age / East Asia–AU)** | **Only 6** | Genuine verified demographic/timezone disqualifications are rare |
| **Already Audited / Known Prolific Faculty** | 722 + 121 = **843** | Includes all 19 full profiles (`#01`–`#19`), prior audits, and prolific active professors |
| **Surviving Unverified Rescue Pool** | **4,639** | **Clean, un-falsified silent pool under zero-penalty rules** |
| — Previously dumped into `TIER3 / RESERVE / SINGLE_DOMAIN` | **4,182** | **90.1%** of survivors — sidelined solely for single-domain or single-channel footprints |
| — Previously tagged `UNKNOWN_REGION` | **3,804** | **82.0%** of survivors |
| — Sparse pre-2008 vanishers (only 1–2 works, `last_year <= 2007`) | **3,190** | **68.8%** of survivors — precisely the quietest pre-Bitcoin exit archetype |

---

## 2. Four Parallel Zero-Penalty Rescue Tracks

To prevent high-signal single-work vanishers from being drowned out, the `4,639` surviving candidates are partitioned into four parallel rescue tracks (missing fields scored `0`, never negative):

| Track | Definition | Pool Size | Target Blind Spot |
|---|---|---:|---|
| **Track R1** | **E-Cash / Proof-of-Work / Micropayment Vanishers** | **41** | Authors with even 1–2 pre-2008 e-cash, PoW, blind-signature, or micropayment papers who vanished |
| **Track R2** | **Non-PhD Engineering Degree (M.Eng. / S.B. / M.S.) Vanishers** | **38** | MIT and peer non-PhD engineers who wrote one payment/BFT/P2P thesis and exited academia (Burstein archetype) |
| **Track R3** | **Timestamp / Merkle / BFT / P2P / DHT Vanishers** | **451** | High-impact P2P/BFT/DHT designers previously sidelined as single-domain |
| **Track R4** | **Elliptic-Curve / Hash / Patent / Putnam Silent Geniuses** | **972** | UCL Louvain ECC Ph.D.s, Putnam top finishers, and closed-source industrial security inventors |
| **Track R5** | Other Sparse Pre-2008 Silent Reserve | 3,137 | Retained for broad longitudinal sweeps |

---

## 3. First-Pass OSINT Verification of the Top 14 Newly Rescued Candidates

### Tier A: 6 High-Priority Newly Rescued Leads (Completely Missed by Prior Filters!)

| # | Candidate | Track & Prior Status | Verified Background & 2007–2011 Trajectory | Why Previously Missed / Why High Priority Now |
|---:|---|---|---|---|
| **1** | **Ellis Y. Chi** | **Track R2** (MIT 1997 non-PhD, unaudited) | **MIT 1997 Engineering Master's**: Authored both ***Clearinghouse: A Payment Framework for Distributed Object Systems*** and MIT/HP Labs ***Evaluation of Micropayment Schemes*** (analyzing Millicent, MicroMint, PayWord), co-invented distributed data patent `US 6,202,060`; **vanished from academic publishing for ~25 years post-1998/2001!** | Only 1–2 papers, zero public C++/social accounts; nearly identical non-PhD MIT e-cash archetype to Jeffrey Burstein (`#10`) |
| **2** | **Daniel Evans Stine** | **Track R2** (MIT 1995 non-PhD, unaudited) | **MIT EECS 1995 M.S.** (advisor Stephen A. Ward): thesis ***Digital Signatures for a Byzantine Resilient Computer System***; **completely absent from open academia for ~30 years since 1995!** | Single thesis then total silence; pure zero-counter-evidence vanishing node under the new rule |
| **3** | **Dr. Tomas Sander** | **Track R1** (`UNKNOWN_REGION`, unaudited) | Co-authored with Amnon Ta-Shma the landmark **CRYPTO '99** paper ***Auditable, Anonymous Electronic Cash*** (**pioneering Merkle hash-tree publicly auditable anonymous e-cash!**) & *Signature-Free E-Cash*; STAR Lab (Intertrust Silicon Valley) → **14 years at HP Labs (Princeton, NJ, US East UTC-5, covering 2007–2010)** with minimal public social exposure. | Previously tagged `UNKNOWN_REGION`; combines hash-tree auditable e-cash + UTC-5 + 14-year closed corporate research lab |
| **4** | **Dr. Mathieu Ciet** | **Track R4** (Old `P4_TIER2` / `UNKNOWN_REGION`) | **UCL Louvain Ph.D. (2003)** (**the exact UCL Crypto Group lab of Bitcoin whitepaper Reference `[5]`!**), thesis on **fast & secure elliptic-curve arithmetic** → **Gemplus / Gemalto** smart-card/side-channel cryptography → **Apple Inc. (Cupertino, CA, US West UTC-8)** core security & **white-box cryptography**! | Missing region + sparse 2003–2004 output; hits **UCL Louvain lab + ECC arithmetic + closed white-box crypto + US West UTC-8** *(soft tension: French/Belgian native background)* |
| **5** | **Reuben Marbell Sterling** | **Track R2** (MIT 2006 M.Eng., unaudited) | **MIT EECS 2006 M.Eng.**: thesis ***A Synchronous Communication System for a Software-Based Byzantine Fault Tolerant Computer*** (BFT & clock synchronization over COTS hardware); **vanished from academia after 2006**. | Single non-PhD thesis, zero public code/social accounts; zero counter-evidence (minor younger-edge birth estimate ~1981–83) |
| **6** | **Thomas J. (T. J.) Giuli** | **Track R3** (Stanford 2005, unaudited) | **Stanford CS**: Core co-author of **LOCKSS** (P2P attrition/Sybil-resistant preservation consensus, SOSP '03 / USENIX '05 / ACM TOCS '05, 282 cit.) and ***2 P2P Or Not 2 P2P?***; faded from academic publishing after 2006–2007. | Previously tagged `UNKNOWN_REGION`; US West UTC-8 + deep practical P2P anti-Sybil & consensus engineering |

### Tier B: 4 Secondary Rescued Watchlist Leads (Noted Soft Tensions, Retained for Observation)

| # | Candidate | Track | Verified Findings & Soft Tensions |
|---:|---|---|---|
| **7** | **Dr. Mårten Trolin** | Track R1 | **KTH Stockholm** Ph.D. (Dec 2006, *Electronic Cash and Hierarchical Group Signatures*, *A Universally Composable Scheme for Electronic Cash*) — **left academia in 2007!** Main constraints: Swedish **UTC+1** timezone & Swedish native (European vanishing-node control alongside Markus Stadler `#13`). |
| **8** | **Petar Maymounkov** | Track R3 | **NYU 2002 Kademlia P2P DHT co-creator** (3,565 cit., buried in `P4_TIER3` as single-domain!). Verified at **MIT CSAIL (UTC-5)** during 2006–2011 pursuing applied theory/probability Ph.D. (*Blendenpik* 2010), later Google / Protocol Labs; soft tensions: Bulgarian background + prolific later Go OSS identity. |
| **9** | **Michael Abd-El-Malek** | Track R3 | **CMU 2005 Q/U BFT protocol lead author** (511 cit.). Verified still a CMU ECE Ph.D. student through May 2010, publicly maintaining and distributing the Q/U 1.3 codebase during 2007–2009. |
| **10** | **Aaron F. Archer** | Track R4 | **Putnam 1995 Top ~25** + Cornell 2004 Ph.D. in mechanism design / auctions (Éva Tardos). Verified at **AT&T Shannon Labs (NJ, UTC-5)** from 2004–2013 (published *Truthful germs are contagious*, 2008), later Google NYC; elite math + mechanism design with unverified crypto/e-cash (scored `0`, no penalty). |

### Tier C: 4 Rapidly Clarified / Disambiguated Controls

| Candidate | Verification Outcome | Objective Basis |
|---|---|---|
| **Fabien Coelho** | **Excluded (Active French Professor)** | Despite 2005/2008 Merkle-tree PoW papers, verified as tenured professor / CRI Deputy Director at **Mines ParisTech (France, UTC+1)**, publishing PoW work through 2017+ |
| **Yacov Yacobi** | **Excluded (Older Cohort)** | Microsoft Research e-cash cryptographer active since early 1980s (Technion/Bellcore), born ~1950s (well outside 1965–1978) |
| **Jeffrey Steven Cohen** | **Younger Edge (~1983–84)** | MIT 2007 M.Eng. (*FlowerPot: an anonymous BitTorrent client*); ~23–25 in 2008 |
| **David Margrave & Eric M. Smith** | **Metadata / Homonym Cleanup** | *Probabilistic Escrow* belongs to Jarecki & Shmatikov (not Margrave); *Continuous Double Auction* author Eric Smith is a Santa Fe Institute physicist, distinct from the 1994 Putnam student |

---

## 4. Methodological Validation & Recommended Next Wave

This zero-penalty full-pool rescue immediately validated our core hypothesis:
1. **Prior "single-domain / unknown-region" filters demonstrably discarded premier silent nodes**: Lifting those penalties instantly surfaced **Ellis Y. Chi** (MIT 1997 micropayment evaluation & distributed payment framework), **Daniel Evans Stine** (MIT 1995 digital signatures for Byzantine-resilient systems, 30-year silence), **Dr. Tomas Sander** (CRYPTO '99 Merkle-tree auditable e-cash + HP Labs Princeton UTC-5), and **Dr. Mathieu Ciet** (UCL Louvain 2003 ECC Ph.D. → Apple Cupertino UTC-8).
2. **Next Wave Recommendation**: Promote the **6 Tier A rescued leads** (especially `Ellis Y. Chi`, `Daniel Evans Stine`, `Dr. Tomas Sander`, `Dr. Mathieu Ciet`) to full primary PDF / Wayback / stylometry auditing and 6-section bilingual profiling (`#20`–`#25`), while continuing down `rescreen_no_missing_penalty_top60.csv`.
