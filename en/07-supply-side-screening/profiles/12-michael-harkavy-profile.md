# Candidate Comprehensive Profile #12: Michael Harkavy

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/profiles/12-michael-harkavy-profile.md)  
> **Profile Date**: 2026-12-29 (**2026-12-30 Deep Forensic Expansion**, see [`harkavy-deep-osint-vs-satoshi.md`](../reports/harkavy-deep-osint-vs-satoshi.md))  
> **Source Channel**: Phase 3 Upstream Expansion (CMU) → Phase 3 Tier S 4-Candidate Forensic Audit (**Upgraded to Group 1B**)  
> **Primary Provenance Manifest**: [`provenance_manifest_phase3_tier_s.json`](../../../07-supply-side-screening/raw/provenance_manifest_phase3_tier_s.json), [`provenance_manifest_harkavy_deep.json`](../../../07-supply-side-screening/raw/profiles/michael_harkavy_deep/provenance_manifest_harkavy_deep.json) (Wayback CDX for `cs.berkeley.edu/~harkavy`, USENIX EC '96 index, `harkavy.com` RDAP, full 14-page audit)  
> **Evidence & Ethics Discipline**: Compiled strictly from public USENIX proceedings, OpenAlex, Crossref, and IACR ePrint records. Zero private PII, and **zero claim or implication of Satoshi Nakamoto identity attribution**.

---

## 1. Core Identity Card (Identity & Anchors)

| Field | Verified Fact | Evidence Source & Confidence |
|---|---|---|
| **Full Name & Handle** | **Michael Harkavy** (CMU CS email **`bif@cs.cmu.edu`**; occasionally misspelled `Michael Hakavy` in OpenAlex) | `harkavy_ec98_auctions.pdf` p. 2 (**Very High**) |
| **Estimated Birth Cohort** | ~**1972–1976** (CMU CS graduate student 1996–1998; won USENIX Best Student Paper Award in 1998) | USENIX EC '96 / '98 proceedings (High — dead-center of 1965–1978 cohort) |
| **Academic Trajectory** | **Carnegie Mellon University (CMU)** CS → **Transferred September 1, 1998 with J. D. Tygar to University of California, Berkeley (CS Division)** | `harkavy_ec98_auctions.pdf` p. 2 footnote (**Very High**) |
| **Verified Time Zones** | **US East UTC-5 (CMU, 1996–Aug 1998) → US West UTC-8 (UC Berkeley, Sept 1998+)**; post-1999 industry location unindexed | `harkavy_ec98_auctions.pdf` p. 2 (High) |
| **Advisor & Collaborators** | **J. D. (Doug) Tygar** (NetBill / e-commerce security pioneer), **Dr. Bennet S. Yee** (Tier S #02), **L. Jean Camp**, **Hiroaki Kikuchi** | Primary USENIX EC '96 / '98 papers (**Very High**) |
| **Post-1999 Academic Output** | **0 publications** (IACR ePrint = `0`, Crossref = `0`, OpenAlex post-1999 = `0`; **27-year complete academic disappearance**) | `harkavy_cr.json` / `harkavy_eprint.html` (**Very High**) |

---

## 2. Social Media & Open-Web Digital Footprint (OSINT Sweep)

### 1. Strict Homonym Disambiguation
- **Unrelated Homonym A (Major Collision)**: **Michael David Harkavy**, longtime **Warner Bros. Entertainment** publishing/music/interactive executive and author of career guides (*101 Careers*) and encyclopedias — completely distinct from the CMU/UC Berkeley computer-science researcher.
- **Unrelated Homonym B (Crossref Surname Hits)**: All 50 raw Crossref hits for `Harkavy` belong to unrelated scholars (Joseph Harkavy, Jonathan Harkavy, Oscar Harkavy, Ira Harkavy, Albert Harkavy, Robert Harkavy).

### 2. Target's Public Digital Footprint
- **GitHub / SourceForge / X (Twitter) / Mastodon / Blogs**: Queries for `Michael Harkavy`, `bif@cs.cmu.edu`, and `bif@cs.berkeley.edu` return **zero open-source repositories, zero social-media accounts, and zero technical blogs** after 1999 — an archetypal closed-source vanishing node.

---

## 3. Complete Career Trajectory & 2007–2011 Timeline

| Period | Verified Academic / Migration Milestones | Source |
|---|---|---|
| **1996** | At CMU CS, co-authored ***Anonymous Atomic Transactions*** (`USENIX EC '96`) with **L. Jean Camp, J. D. Tygar, and Tier S #02 Dr. Bennet S. Yee**, resolving the tension between untraceable e-cash anonymity and ACID transactional atomicity; also contributed to CMU **NetBill** and *Token and Notational Money in Electronic Commerce*. | USENIX EC '96 / CMU archives |
| **Aug 1998** | Lead author of ***Electronic Auctions with Private Bids*** (3rd USENIX Workshop on Electronic Commerce, **Best Student Paper Award**) with J. D. Tygar and Hiroaki Kikuchi. | `harkavy_ec98_auctions.pdf` |
| **Sept 1, 1998** | Paper footnote confirms both **Michael Harkavy and J. D. Tygar relocated to the Computer Science Division, UC Berkeley (Berkeley, CA 94720, US West UTC-8)**. | `harkavy_ec98_auctions.pdf` p. 2 |
| **1999** | Published extended journal version *Multi-round Anonymous Auction* in *IEICE Transactions on Information and Systems*. | IEICE / OpenAlex |
| **2000–2011 (Core Window)** | **Total silence across scholarly, patent, and open-source indexes** (no indexed UC Berkeley Ph.D. dissertation — strongly consistent with leaving grad school for closed-source industry; **zero observable 2007–2011 timeline conflicts**). | Crossref / OpenAlex / ePrint |

---

## 4. Publications, Co-Author Network & Patents

1. **L. Jean Camp, Michael Harkavy, J. D. Tygar & Bennet Yee** (1996). *Anonymous Atomic Transactions*. 2nd USENIX Workshop on Electronic Commerce, pp. 123–133.
2. **L. Jean Camp, Marvin Sirbu, J. D. Tygar & Michael Harkavy** (1995/1996). *Token and Notational Money in Electronic Commerce* (token vs. notational money taxonomy, CMU NetBill).
3. **Michael Harkavy, J. D. Tygar & Hiroaki Kikuchi** (1998). *Electronic Auctions with Private Bids*. 3rd USENIX Workshop on Electronic Commerce (**Best Student Paper**), 14 pp. (archived: `harkavy_ec98_auctions.pdf`).
4. **Hiroaki Kikuchi, Michael Harkavy & J. D. Tygar** (1999). *Multi-round Anonymous Auction*. IEICE Transactions on Information and Systems.
- **Patents**: No primary granted patents found under `Michael Harkavy` (though his 1998 paper is cited in commercial eBay/e-commerce marketplace patents).

---

## 5. Primary-Source Forensic Audit: Interdisciplinary Depth, Toolchain & Stylometry

Page-by-page analysis of `harkavy_ec98_auctions.pdf` (14 pp., August 1998) reveals an unusually tight four-domain synthesis:
1. **Economic Theory & Mechanism Design (Refs. [5, 9, 10, 11, 13, 14])**: Directly cites **Mas-Colell, Whinston & Green** (*Microeconomic Theory*), Nobel laureate **William Vickrey (1961)**, **Paul Milgrom (1985)**, and **Robert Wilson (1987)**; Section 4.6.1 (p. 12) explicitly analyzes the **opportunity cost and foregone interest of locking anonymous digital-cash deposits**, while Section 5 (p. 14) discusses continuous-time double-auction market-clearing equilibrium prices.
2. **Byzantine / Fault-Tolerant Distributed Computation (Sections 3–4)**: Applies **Ben-Or, Goldwasser & Wigderson (BGW 1988)**, **Shamir (1979)** finite-field polynomial secret sharing, primitive roots of unity error-correcting codes, and **`3t < m` Byzantine fault tolerance** (*t*-resilience + *t*-privacy under an honest majority).
3. **Pseudonymous Keys & Digital Cash Accountability (Sections 4.1, 4.6)**: Designs accountability for **pseudonymous public keys** backed by **anonymous digital-cash deposits** and verifiable signature sharing, explicitly noting the need for anonymous network-layer forwarding.
4. **Probabilistic Error Bounds (Section 4.8)**: Derives tight union bounds for accidental zero sums over $\mathbb{Z}_p$ ($\le 1/(p-1)$ per test, cumulative bound $6d/(p-1)$) to calibrate 64–128-bit prime field sizes.
5. **Stylometry & Engineering Caveat**:
   - Predominantly American spelling (`behaviors` p. 4, `behavior` p. 5, `flavor` p. 4), with one notable British double-L form on p. 13 (**`totalling`** `6d/(p-1)`).
   - Contains several unproofread LaTeX typos (`poilicies`, `particpants`, `crytographically`, `Thew`, `biddders`, `compressesd`, `communicaiton`, `constaints`).
   - **Key Gap**: The 1998 paper provides asymptotic and byte-level bandwidth budgets (Section 4.5.2) and states *"We plan to build a prototype system,"* but **no C/C++ or Windows source-code artifacts exist publicly**.

---

## 6. Objective Multi-Dimensional Evaluation

| Dimension | Assessment | Empirical Basis |
|---|---|---|
| **Hard Bound 1: Birth Cohort (1965–1978)** | **Strong Match** | CMU/UC Berkeley grad student 1996–1998 → born ~**1972–1976** |
| **Hard Bound 2: Time Zone (UTC-8..UTC+0)** | **Strong Match** | CMU (US East UTC-5) → relocated Sept 1998 to **UC Berkeley (US West UTC-8)** |
| **Core Capability: E-Cash + Economics + Fault-Tolerant MPC + Probability** | **Exceptional Match (Rare 4-Domain Convergence)** | Directly integrates **anonymous atomic e-cash (with Bennet Yee) + Vickrey/Mas-Colell economics + `3t < m` fault-tolerant distributed computation + pseudonymous keys & probabilistic bounds** |
| **Vanishing-Node Signal** | **Very High (27-Year Silence)** | Zero indexed publications, patents, or OSS activity after 1999; zero 2007–2011 timeline conflicts |
| **Primary Evidence Gap** | **No Post-1999 Systems / C++ Trace** | Public record ends at 1999 protocol papers; post-1999 coding stack and employer remain unverified |

**Overall Classification**: **Group 1B (Top Net-New Phase 3 Retained Candidate · 2026-12-30 Deep Forensic Update)**. Wayback CDX archaeology pinned his UC Berkeley CS departure (`~harkavy` blank 0-byte `2000-08-15` page → permanent `404` by `2001-05-01`) to **August 2000 – April 2001** and surfaced an additional USENIX EC '96 co-authored technical report (*Reports on the Technical Presentations*; see [`harkavy-deep-osint-vs-satoshi.md`](../reports/harkavy-deep-osint-vs-satoshi.md)). Strictly honoring *absence of evidence ≠ evidence of absence*, his post-2001 silence represents an observability vacuum rather than proof of lacking engineering skills; retained firmly in **Group 1B**.
