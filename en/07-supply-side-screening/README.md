# 07 · Supply-Side Interdisciplinary Screening

> **Language / 语言**: English | [中文](../../07-supply-side-screening/README.md)

This directory documents the **supply-side capability-profile screening methodology**, reproducible collection and stratification scripts, SHA-256 raw primary-source provenance manifest, and Stage 1–4 audit reports.

## Core Idea

Instead of starting from public e-cash/P2P figures or public writing/code stylometry (which suffers from survivorship bias and fails if Satoshi was a closed-source industry engineer, a silent lurker, or practiced active stylistic isolation), this track starts from **upstream supply-side constraints**: individuals who **before 2008** possessed the verifiable interdisciplinary capability to read and integrate **cryptography + probability theory (Feller 1957) + monetary/payment literature**, born roughly **1965–1978**, in **Western time zones (UTC-8 to UTC+0)**—with specific focus on **"academic vanishing nodes"** (researchers who left academia for closed-source industry, or non-PhD `M.Eng.`/`S.M.`/`S.B.` engineering graduates).

## Directory & Deliverables Index

| Path | Description |
|---|---|
| [`methodology-and-plan.md`](methodology-and-plan.md) | Full methodology, 5 upstream supply channels, Stage 1–4 funnel, and evidence discipline |
| [`../../07-supply-side-screening/raw/provenance_manifest.json`](../../07-supply-side-screening/raw/provenance_manifest.json) | Provenance manifest (URL, HTTP status, UTC timestamp, SHA-256) for 93 raw primary-source snapshots (15.22 MB; raw blobs gitignored and reproducible via scripts) |
| [`../../07-supply-side-screening/scripts/`](../../07-supply-side-screening/scripts/) | Reproducible Stage 1–3 fetch, parse, filter, and shortlist scripts |
| [`../../07-supply-side-screening/data/stage1_pool.csv`](../../07-supply-side-screening/data/stage1_pool.csv) / [`stage1_summary.json`](../../07-supply-side-screening/data/stage1_summary.json) | Stage 1 supply-side pool (**4,864 unique persons**, including **4,356 net-new** relative to prior repo audits) |
| [`../../07-supply-side-screening/data/stage2_filtered.csv`](../../07-supply-side-screening/data/stage2_filtered.csv) / [`stage2_summary.json`](../../07-supply-side-screening/data/stage2_summary.json) | Stage 2 stratified pool (**444 priority candidates**: **92 net-new multi-channel vanishing nodes** + **45 MIT non-PhD engineering blind spots** + **261 three-domain/citation nodes**) |
| [`../../07-supply-side-screening/data/stage3_shortlist.csv`](../../07-supply-side-screening/data/stage3_shortlist.csv) / [`stage3_shortlist.json`](../../07-supply-side-screening/data/stage3_shortlist.json) | Stage 3 cross-tagged shortlist (34 evaluated net-new candidates → Top 10 advancing to Stage 4) |
| [`reports/stage1-pool-construction-report.md`](reports/stage1-pool-construction-report.md) | **Stage 1 Report**: Multi-channel collection scale, pairwise overlap matrix, and transparent API gap log |
| [`reports/stage2-hard-filter-and-vanishing-nodes.md`](reports/stage2-hard-filter-and-vanishing-nodes.md) | **Stage 2 Report**: Putnam cold-intersection calibration, hard-field stratification funnel, and MIT M.Eng. blind-spot discoveries |
| [`reports/stage3-cross-tagging-and-shortlist.md`](reports/stage3-cross-tagging-and-shortlist.md) | **Stage 3 Report**: Hard-exclusion & homonym cleanup and Top 10 net-new shortlist |
| [`reports/stage4-dossier-verification.md`](reports/stage4-dossier-verification.md) | **Stage 4 Final Verification Report**: Primary-source dossiers for Top 10 candidates, Tier S/A triage, and Phase 2 expansion roadmap |
| [`reports/phase2-blind-spot-expansion-report.md`](reports/phase2-blind-spot-expansion-report.md) | **Phase 2 Blind-Spot Expansion Report**: Cambridge `UCAM-CL-TR` (591 reports), UC Berkeley `1990–2008` (2,695 reports), Putnam `1989–1993` peak cohort & industrial ECC/e-cash patents (combined pool **4,960 persons**; +5 Tier S / +7 Tier A net-new dossiers) |
| [`reports/tier-s-deep-forensic-audit.md`](reports/tier-s-deep-forensic-audit.md) | **Tier S Deep Forensic Audit (9 Core Candidates)**: Exact birth years, 2008–2011 OSS commit/RFC/ePrint/conference timeline overlaps & hard-conflict checks (Group 1 Top 3 retained) |
| [`reports/tier-a-10-candidate-forensic-audit.md`](reports/tier-a-10-candidate-forensic-audit.md) | **Tier A 10-Candidate Forensic Audit**: 46-pp. MIT 1998 `MicroMint` Win32 DLL thesis (Burstein 1975) & 98 primary 2009–2010 blog posts with 85.9%–97.6% double-space & Canadian UK/US spelling (Michael J. Wiener); 2 new Group 1B upgrades |
| [`reports/phase3-upstream-expansion-report.md`](reports/phase3-upstream-expansion-report.md) | **Phase 3 Upstream Channel Expansion Report**: Stanford / CMU / ETH Zurich / Cornell (1990–2008 crypto, e-cash & P2P/BFT, 173 core works; combined pool expanded to **5,123 direct-affiliated / 5,227 total unique persons**; +4 Phase 3 Tier S & +5 Tier A net-new samples) |
| [`profiles/README.md`](profiles/README.md) | **Master Index of All 9 Tier S Candidate Profiles (#01–#09 Complete)** |
| [`profiles/01-michael-szydlo-profile.md`](profiles/01-michael-szydlo-profile.md) | **Candidate Comprehensive Profile #01: Dr. Michael Gregory Szydlo** (social-media OSINT sweep, homonym cleanup, full career/patents/publications, Windows XP PDF metadata & stylometry audit) |
| [`profiles/02-bennet-yee-profile.md`](profiles/02-bennet-yee-profile.md) | **Candidate Comprehensive Profile #02: Dr. Bennet S. Yee (余仕斌)** (GitHub/Mastodon/10-year blog silence, Microsoft untraceable e-cash patent, 1997 Haber & Stornetta citation & 94%–100% double-space forensics) |
| [`profiles/03-todd-parnell-profile.md`](profiles/03-todd-parnell-profile.md) | **Candidate Comprehensive Profile #03: Todd C. Parnell** (1977-born MIT non-PhD M.Eng., FC '99 anonymous group auth, Apache JIRA `tparnell@vecna.com` Pascal distribution patch & post-2006 disappearance audit) |
| [`profiles/04-moses-liskov-profile.md`](profiles/04-moses-liskov-profile.md) | **Candidate Comprehensive Profile #04: Dr. Moses D. Liskov** (1975-born Harvard/MIT Ph.D., *Amortized E-Cash* & BFT storage reconfiguration, 2009 MITRE NSA/DHS advisory transition & theory-vs-systems tension) |
| [`profiles/05-daniel-brown-profile.md`](profiles/05-daniel-brown-profile.md) | **Candidate Comprehensive Profile #05: Dr. Daniel R. L. Brown** (SECG `secp256k1` editor, Waterloo Putnam champion, 2008–2010 39-event IETF RFC timeline audit & *Bitcoin Magazine* quote) |
| [`profiles/06-andrei-serjantov-profile.md`](profiles/06-andrei-serjantov-profile.md) | **Candidate Comprehensive Profile #06: Dr. Andrei Alekseevich Serjantov** (Feb 1979 Cambridge anonymity/P2P Ph.D., London BNP Paribas credit quant & Nym CFO, 162-pp. thesis hybrid UK/US spelling forensics) |
| [`profiles/07-sean-rhea-profile.md`](profiles/07-sean-rhea-profile.md) | **Candidate Comprehensive Profile #07: Dr. Sean Christopher Rhea** (1976–2025 Berkeley P2P/BFT Ph.D., Meraki `LittleTable`, 300 GoldenCheetah 2009–2010 commits & C++/Qt code-style down-weighting) |
| [`profiles/08-niels-ferguson-profile.md`](profiles/08-niels-ferguson-profile.md) | **Candidate Comprehensive Profile #08: Niels T. Ferguson** (DigiCash / `SHA256d` / BitLocker / `Dual_EC_DRBG`, 1993 PGP-signed Cypherpunks email & `2008-10-31` Skein SHA-3 quadruple-workload down-weighting) |
| [`profiles/09-jonathan-herzog-profile.md`](profiles/09-jonathan-herzog-profile.md) | **Candidate Comprehensive Profile #09: Dr. Jonathan Herzog** (explicitly omits C++ from 9 languages, 2009–2011 MIT Lincoln Lab + 61 blog posts & primary `metzdowd`/blog low-double-space down-weighting) |
| [`../../07-supply-side-screening/data/phase2_expansion_pool.csv`](../../07-supply-side-screening/data/phase2_expansion_pool.csv) / [`phase2_shortlist.csv`](../../07-supply-side-screening/data/phase2_shortlist.csv) / [`tier_s_deep_audit.csv`](../../07-supply-side-screening/data/tier_s_deep_audit.csv) / [`tier_a_deep_audit.csv`](../../07-supply-side-screening/data/tier_a_deep_audit.csv) / [`phase3_expansion_pool.csv`](../../07-supply-side-screening/data/phase3_expansion_pool.csv) / [`phase3_shortlist.csv`](../../07-supply-side-screening/data/phase3_shortlist.csv) | Phase 2/3 expansion pools, shortlists & Tier S/A deep-audit CSVs |

## Execution Progress

- [x] Methodology & plan documented (`methodology-and-plan.md`)
- [x] Stage 1: Multi-channel candidate pool built with SHA-256 provenance (4,738 works / 4,864 unique persons / 93 raw snapshots)
- [x] Stage 2: Hard-field filtering & academic vanishing-node stratification (444 priority pool / 398 net-new)
- [x] Stage 3: Capability & industry cross-tagging, homonym/hard-exclusion cleanup, and Top 10 shortlist
- [x] Stage 4: Primary-source dossier verification (4 Tier S + 3 Tier A net-new high-fit retained samples)
- [x] Phase 2 Blind-Spot Expansion: Cambridge/Berkeley Tech Reports + Putnam 1989–1993 + Industrial Patents (combined pool **4,960 persons**; +5 Tier S / +7 Tier A net-new samples)
- [x] Tier S Deep Forensic Audit across all 9 core candidates (35 SHA-256 primary fetches; Group 1 Top 3 retained: Michael Szydlo, Bennet S. Yee, Todd C. Parnell)
- [x] All 9 bilingual Tier S comprehensive OSINT & primary-source forensic profiles completed ([`profiles/README.md`](profiles/README.md), `#01`–`#09`, each with SHA-256 provenance manifest)
- [x] Targeted primary-source deep audits (Bennet Yee 393 Google NaCl commits circadian analysis + Todd Parnell 61-pp. MIT thesis + 10 Tier A net-new candidates, upgrading Burstein & Wiener to Group 1B)
- [x] Phase 3 Upstream Channel Expansion: Stanford / CMU / ETH Zurich / Cornell (1990–2008; cumulative pool expanded to **5,123 direct-affiliated / 5,227 total unique persons**; +4 Phase 3 Tier S & +5 Tier A net-new samples)
