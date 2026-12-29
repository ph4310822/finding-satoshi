# Supply-Side Interdisciplinary Screening Plan: Building a Candidate Pool from Capability + Age + Timezone (Stage 1–4 Roadmap)

> **Language / 语言**: English | [中文](../../07-supply-side-screening/methodology-and-plan.md)
>
> **Motivation**: Both prior work in this repository and Zigher Research's Edition 20 Archive-First stylometric blind scan (20,798 pre-2009 public authors + 305/1,007 open-source repositories) returned **ABSTAIN** for Satoshi Nakamoto. The structural blind spot is clear: **Archive-First stylometry requires Satoshi to have left abundant unmasked public prose or open-source code**. If Satoshi was a closed-source industry engineer, a silent lurker on mailing lists, or practiced deliberate stylistic compartmentalization, style-first blind scans fail by construction (see [`satoshi-confidence-synthesis-and-pool-estimation.md`](../01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md) and [`zigher-archive-first-pool-methodology-pr0duct-cypher.md`](../06-external-references/zigher-archive-first-pool-methodology-pr0duct-cypher.md)).
>
> **Core Pivot**: Rather than hunting backward from public prose/code style, start from **upstream supply-side hard bounds**—enumerating individuals who before 2008 verifiably possessed the interdisciplinary capacity to read and integrate **cryptography + probability theory (Feller 1957) + monetary/game-theoretic literature**, within the **1965–1978 birth cohort** and **Western time zones (UTC-8 to UTC+0)**—then funneling down with full reproducible provenance.
>
> **Date**: 2026-12-29

---

## 1. Why Not Pull Full University Undergraduate/Graduate Rosters Directly?

| Approach | Feasibility | Assessment |
|---|---|---|
| Complete university undergraduate / taught-master's rosters | ❌ Infeasible | Protected by privacy laws (US FERPA, UK DPA); no public complete rosters exist; Top-50 US/UK/CA CS+Math+EE+Econ cohorts (1987–2005) span 500k–1.5M people with very low signal-to-noise. |
| **Citation Graphs + Interdisciplinary Venues + Research Theses/Tech Reports + Patent Inventors + Math Competition Honor Rolls** | ✅ Highly Feasible | 100% publicly enumerable, naturally compresses to a high-density pool of **3,000–8,000 people**, and explicitly captures research-trained engineers who exited academia into closed-source industry. |

---

## 2. Five Upstream Supply-Side Channels

1. **Channel 1: Whitepaper Reference Citation Graph (1990–2008)**
   - Enumerate pre-2009 citing works of Satoshi's core bibliography: **Haber & Stornetta (1991, 1997)**, **Bayer, Haber & Stornetta (1993)**, **Massias, Avila & Quisquater (1999)**, **Adam Back (2002)**, **Wei Dai (1998)**, and **Ralph Merkle (1980)**.
   - Captures applied mathematicians, operations-research/probability researchers, financial engineers, and silent readers who never posted to Cypherpunks.
2. **Channel 2: Interdisciplinary Venues & Preprints (1996–2008)**
   - **Financial Cryptography (FC)**, **IPTPS**, **PET/PETS**, **WEIS**, **ACM EC**, **IEEE S&P / PST**, and **IACR Cryptology ePrint Archive (1996–2008)**—especially low-output authors (1–5 preprints) who subsequently vanished from academia.
3. **Channel 3: Non-PhD Research Master's (`M.Eng.`/`S.M.`/`S.B.`), Technical Reports & Math Competitions**
   - Closes the PhD-only blind spot of [`03-phd-directory-audits/`](../03-phd-directory-audits/) by adding **MIT `M.Eng.`/`S.M.`** (and expanding to Waterloo, Cambridge, Berkeley, Stanford, CMU), plus **Putnam Mathematical Competition** honor rolls (1985–2000), which directly anchor undergraduate birth windows to ~1965–1978.
4. **Channel 4: Western Patent Inventors (USPTO, 1995–2008)**
   - Targets closed-source industry engineers in `G06Q 20` (electronic payments), `H04L 9` (cryptographic protocols), and `G06F 21` (security) covering digital cash, timestamping, hash chains, elliptic curves, P2P, and proof-of-work—carrying real names, cities (time zones), and corporate assignees.
5. **Channel 5: Probability Theory & Quantitative Finance Cross-Pool (`arXiv`)**
   - Pre-2009 `cs.CR`, `math.PR`, `q-fin`, and `cs.GT` preprints combining probabilistic modeling, auction/incentive design, and cryptographic systems.

---

## 3. Four-Stage Execution Funnel (Stage 1 – Stage 4)

- **Stage 1 (Multi-Channel Pool Construction)**: Reproducible fetch/parse scripts (`scripts/`), raw snapshots with SHA-256 hashes (`raw/provenance_manifest.json`), deduplicated person-centric pool (`data/stage1_pool.csv`), and audit report.
- **Stage 2 (Hard-Field Filtering & Academic Vanishing-Node Stratification)**: Apply only non-spoofable structural bounds (age/era cohort, Western vs. East Asia/AU region, prolific career academic vs. low-exposure/vanishing node stratification) into Priority Tiers (`Tier 1`, `Tier 2A`, `Tier 2B`, `Tier 3`, `Control`).
- **Stage 3 (Capability, C++/Industry & Exposure Cross-Tagging)**: Deduplicate against existing repository dossiers, clean homonym collisions and hard physical exclusions, cross-tag industry pivot, C++/Windows systems evidence, verified timezone, and 2007–2011 exposure, and select the Top 10 shortlist.
- **Stage 4 (Primary-Source Dossier Verification)**: Deep primary-source audit of the Top 10 shortlist separating verified facts, open verification gaps, and hard physical/timeline exclusions—never using surface writing/code style as a hard veto, and never claiming Satoshi identity attribution.
