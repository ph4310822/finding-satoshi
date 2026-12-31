# Satoshi Research Workspace — Directory Navigation (English)

**Language**: [中文](README.md) | English

This repository organizes all research into six logical modules. Original Chinese documents remain intact in the root module directories (`01`–`04`, `06`), and complete English translations of all 240 Chinese Markdown documents are mirrored under [`en/`](en/) (plus this root [`README.en.md`](README.en.md)). Documents that were already written in English (`05-experiments-and-data/` provenance records and `06-external-references/references/01`–`10`) remain in their original paths and are linked directly.

## Directory Overview

```text
satoshi/
├── README.md                          # Chinese root index
├── README.en.md                       # This English root index
├── en/                                # Complete English translation mirror of all Chinese docs
│   ├── 01-profile-and-synthesis/
│   ├── 02-p2p-candidates/
│   ├── 03-phd-directory-audits/
│   ├── 04-pre2008-oss-and-stylometry/
│   └── 06-external-references/
├── 01-profile-and-synthesis/          # Original Chinese: core profile, scorecards & synthesis
├── 02-p2p-candidates/                 # Original Chinese: pre-2008 P2P project & developer audits
├── 03-phd-directory-audits/           # Original Chinese: 1990–2008 university PhD catalog audits + raw snapshots
├── 04-pre2008-oss-and-stylometry/     # Original Chinese: pre-2008 OSS hypotheses, blind-scan & stylometry
├── 05-experiments-and-data/           # Scripts, metrics, provenance & derived datasets (English)
└── 06-external-references/            # External articles + already-English primary references (01–10)
```

---

## 1. [`en/01-profile-and-synthesis/`](en/01-profile-and-synthesis/) — Core Profile and Synthesis Conclusions

Recommended starting point for reading; contains the baseline profile, synthesis report, scorecards, longlists, and main research dossier:

- [`satoshi-profile.md`](en/01-profile-and-synthesis/satoshi-profile.md) — Satoshi Nakamoto baseline profile (writing fingerprint, communication persona, code style)
- [`satoshi-confidence-synthesis-and-pool-estimation.md`](en/01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md) — Project-wide high-confidence synthesis, Fermi estimation algorithm for target population size, and reassessment of active style obfuscation
- [`satoshi-full-stack-engineering-capability-audit.md`](en/01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md) — Satoshi Nakamoto full-stack engineering capability audit (all 6 Bitcoin v0.1.0 subsystems × 10 contemporaneous 2000–2008 OSS benchmarks & prior-work index)
- [`satoshi-fingerprint-comparison.md`](en/01-profile-and-synthesis/satoshi-fingerprint-comparison.md) — Three-axis comparison: code fingerprint × text fingerprint × cypherpunk participation
- [`profile-vs-candidates.md`](en/01-profile-and-synthesis/profile-vs-candidates.md) — Axis-by-axis comparison between the profile and candidate list
- [`candidate-scorecard.md`](en/01-profile-and-synthesis/candidate-scorecard.md) — Quantitative candidate scorecard
- [`p2p-developer-shortlist.md`](en/01-profile-and-synthesis/p2p-developer-shortlist.md) — Pre-2008 P2P developer longlist (v2)
- [`top-profile-candidates-comparison.md`](en/01-profile-and-synthesis/top-profile-candidates-comparison.md) — Comparison of top-profile candidates (Kevin Hearn vs Jed McCaleb vs John Marshall)
- [`birth-record-audit.md`](en/01-profile-and-synthesis/birth-record-audit.md) — Birth-year sources and namesake collision audit
- [`bitcoin-prehistory-findings/`](en/01-profile-and-synthesis/bitcoin-prehistory-findings/) — Bitcoin prehistory and topical in-depth assessments:
  - [`current-findings-and-conclusions.md`](en/01-profile-and-synthesis/bitcoin-prehistory-findings/current-findings-and-conclusions.md) — Main synthesis research document
  - [`intelligence-hypothesis-factcheck.md`](en/01-profile-and-synthesis/bitcoin-prehistory-findings/intelligence-hypothesis-factcheck.md) — Intelligence agency hypothesis fact-check
  - [`yasushi-saito-dossier-and-satoshi-assessment.md`](en/01-profile-and-synthesis/bitcoin-prehistory-findings/yasushi-saito-dossier-and-satoshi-assessment.md) — Yasushi Saito dossier and assessment

---

## 2. [`en/02-p2p-candidates/`](en/02-p2p-candidates/) — Item-by-Item Verification of Pre-2008 P2P Projects and Developers

- [`p2p-code-audit-round1.md`](en/02-p2p-candidates/p2p-code-audit-round1.md) — P2P code/dossier audit Round 1 summary
- [`bitcoin-vs-p2p-engineering-capability-audit.md`](en/02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md) — Source-code-level P2P engineering capability audit: Bitcoin v0.1.0 vs. Shareaza, aMule 2.1.3, DC++, and libtorrent `RC_0_14`
- [`deep-dives/`](en/02-p2p-candidates/deep-dives/) — Multi-file topical dossiers on key candidates and core ecosystems:
  - [`winmx-kevin-hearn/`](en/02-p2p-candidates/deep-dives/winmx-kevin-hearn/) — Kevin Hearn / WinMX / Frontcode / Tixati (10 files)
  - [`gnutella-ecosystem/`](en/02-p2p-candidates/deep-dives/gnutella-ecosystem/) — Gnutella core, LimeWire, Gnucleus, WASTE, and related developers (18 files)
  - [`edonkey-emule/`](en/02-p2p-candidates/deep-dives/edonkey-emule/) — eDonkey2000 / Jed McCaleb / Sam Yagan / eMule (6 files)
  - [`napster-ecosystem/`](en/02-p2p-candidates/deep-dives/napster-ecosystem/) — Napster / OpenNap and core members (5 files)
  - [`bearshare-falco/`](en/02-p2p-candidates/deep-dives/bearshare-falco/) — Vincent Falco / BearShare (3 files)
  - [`shareaza-stokes/`](en/02-p2p-candidates/deep-dives/shareaza-stokes/) — Michael Stokes / Shareaza (3 files)
  - [`rohrer-mute/`](en/02-p2p-candidates/deep-dives/rohrer-mute/) — Jason Rohrer / MUTE (2 files)
  - [`morpheus-imesh/`](en/02-p2p-candidates/deep-dives/morpheus-imesh/) — Morpheus / StreamCast / iMesh (2 files)
  - [`soulseek/`](en/02-p2p-candidates/deep-dives/soulseek/) — Nir Arbel / Sean Delaney / Soulseek (2 files)
- [`other-verifications/`](en/02-p2p-candidates/other-verifications/) — Independent single-project/single-person verifications (23 files, including Ares, BitTorrent, DC++, Entropy, Freenet, GNUnet, I2P, Mojo Nation/Zooko, µTorrent, Winny, etc.)

---

## 3. [`en/03-phd-directory-audits/`](en/03-phd-directory-audits/) — University PhD Thesis Repository Audits (1990–2008)

Incremental deduplicated audit reports organized by target university:

- Single-university directories: [`berkeley/`](en/03-phd-directory-audits/berkeley/), [`caltech/`](en/03-phd-directory-audits/caltech/), [`cambridge/`](en/03-phd-directory-audits/cambridge/), [`cornell/`](en/03-phd-directory-audits/cornell/), [`eth-saarland-mpi/`](en/03-phd-directory-audits/eth-saarland-mpi/), [`exeter/`](en/03-phd-directory-audits/exeter/), [`mit/`](en/03-phd-directory-audits/mit/), [`nyu/`](en/03-phd-directory-audits/nyu/), [`oxford/`](en/03-phd-directory-audits/oxford/), [`stanford/`](en/03-phd-directory-audits/stanford/), [`uw/`](en/03-phd-directory-audits/uw/)
- [`cross-university/`](en/03-phd-directory-audits/cross-university/) — Cross-university joint verifications and summaries (21 files)
- [`03-phd-directory-audits/raw-snapshots/`](03-phd-directory-audits/raw-snapshots/) — Raw directory HTML/XML snapshots (22 files, shared across languages)

---

## 4. [`en/04-pre2008-oss-and-stylometry/`](en/04-pre2008-oss-and-stylometry/) — Pre-2008 Open-Source Hypotheses, Code Blind-Scan, and Stylometry Reports

- Hypothesis research & searchability mapping: [`pre2008-hypothesis-research-round.md`](en/04-pre2008-oss-and-stylometry/pre2008-hypothesis-research-round.md), [`pre2008-hypothesis-research-round-2.md`](en/04-pre2008-oss-and-stylometry/pre2008-hypothesis-research-round-2.md), [`pre2008-collab-tooling-archive-map.md`](en/04-pre2008-oss-and-stylometry/pre2008-collab-tooling-archive-map.md), [`code-search-backend-feasibility.md`](en/04-pre2008-oss-and-stylometry/code-search-backend-feasibility.md)
- Mailing-list stylometry scan: [`cypherpunks-hashcash-stylometry-round.md`](en/04-pre2008-oss-and-stylometry/cypherpunks-hashcash-stylometry-round.md)
- wxWidgets & source-code blind-scan series: [`wxwidgets-three-projects-source-audit.md`](en/04-pre2008-oss-and-stylometry/wxwidgets-three-projects-source-audit.md), [`batch-source-projects.md`](en/04-pre2008-oss-and-stylometry/batch-source-projects.md), [`pre2008-batch-blind-scan.md`](en/04-pre2008-oss-and-stylometry/pre2008-batch-blind-scan.md), [`pre2008-version-blind-scan.md`](en/04-pre2008-oss-and-stylometry/pre2008-version-blind-scan.md), [`pre2008-file-level-blind-scan.md`](en/04-pre2008-oss-and-stylometry/pre2008-file-level-blind-scan.md), [`pre2008-history-layer-amule.md`](en/04-pre2008-oss-and-stylometry/pre2008-history-layer-amule.md), [`pre2008-author-purity-amule.md`](en/04-pre2008-oss-and-stylometry/pre2008-author-purity-amule.md)

---

## 5. [`05-experiments-and-data/`](05-experiments-and-data/) — Experiment Scripts, Metrics, Provenance, and Derived Datasets

Preserves internal script relative paths (already in English; large re-downloadable raw corpora/tarballs are excluded via `.gitignore`):

- `blind-scan/` — C++/wxWidgets blind-scan scripts, provenance manifests ([`PROVENANCE-filezilla-amule-2008.md`](05-experiments-and-data/blind-scan/batch/PROVENANCE-filezilla-amule-2008.md)), checksums, and metrics
- `cypherpunks-hashcash-stylometry/` — Stylometry scripts, derived CSV/JSON outputs, and HTTP/NNTP evidence logs
- `pilot-mailfilter/` — Double-space discriminability experiment scripts and metrics
- `probe/`, `wx-source-candidates/`, `wx-three-audit/`, `github-api/` — Probing scripts, structured JSON/JSONL logs, and API snapshots

---

## 6. [`en/06-external-references/`](en/06-external-references/) — External Articles and Primary References

- [`README.md`](en/06-external-references/README.md) — Master index of external articles and primary references (English)
- [`karenz-crypto-stories-04-satoshi-opsec.md`](en/06-external-references/karenz-crypto-stories-04-satoshi-opsec.md) — *Crypto Storytime ④ | Satoshi Nakamoto, Master of Internet Counter-Surveillance?* (KarenZ / Foresight News, X Article)
- [`karenz-crypto-stories-03-satoshi-wallet-mystery.md`](en/06-external-references/karenz-crypto-stories-03-satoshi-wallet-mystery.md) — *Crypto Storytime ③ | The Mystery of Satoshi Nakamoto's Wallets: Are the Million Bitcoins Really His?*
- [`zigher-finding-satoshi-code-summary.md`](en/06-external-references/zigher-finding-satoshi-code-summary.md) — Summary of Zigher Research *Finding Satoshi* (Edition 20) and `#code` module
- [`zigher-archive-first-pool-methodology-pr0duct-cypher.md`](en/06-external-references/zigher-archive-first-pool-methodology-pr0duct-cypher.md) — Zigher Research's Archive-First candidate pool construction & adversarial falsification methodology (Pr0duct Cypher → Mike Ingle)
- Primary English references in [`06-external-references/references/`](06-external-references/references/) (`01`–`10`, original English texts) plus translated [`en/06-external-references/references/11-unfetched-references.md`](en/06-external-references/references/11-unfetched-references.md)

---

## 7. [`en/07-supply-side-screening/`](en/07-supply-side-screening/) — Supply-Side Interdisciplinary Screening & 19 Full Profiles (Stage 1–4 & Phase 2–4)

Shifts from Archive-First public stylometry to **upstream supply-side capability screening** across **13 top global universities and 5,669 unique persons**, producing **19 standardized 6-section bilingual forensic dossiers** (`#01`–`#19`):

- **Flagship Investigation Chronicle**: [`reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md`](en/07-supply-side-screening/reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md) — *Breaking Out of the Dead Ends in the Search for Satoshi Nakamoto* (**Recommended Start**)
- [`reports/grand-synthesis-supply-side-screening.md`](en/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md) — Grand Synthesis Report (5,669 Persons × 13 Universities × 19 Profiles)
- [`reports/no-missing-evidence-penalty-ranking-19-candidates.md`](en/07-supply-side-screening/reports/no-missing-evidence-penalty-ranking-19-candidates.md) — **Symmetric Re-Ranking of All 19 Profiled Candidates Under the "No Missing-Evidence Penalty" Rule**
- [`reports/rescreen-no-missing-penalty-round2-report.md`](en/07-supply-side-screening/reports/rescreen-no-missing-penalty-round2-report.md) — **Round 2 Full-Pool Zero-Penalty Rescue Re-Screening** (4,639-person survivor pool across 4 tracks + first-pass OSINT on 14 newly rescued leads, yielding 6 Tier A discoveries)
- [`profiles/README.md`](en/07-supply-side-screening/profiles/README.md) — Master Index of All 19 Core Candidate Profiles (`#01`–`#19`)
- [`README.md`](en/07-supply-side-screening/README.md) & [`methodology-and-plan.md`](en/07-supply-side-screening/methodology-and-plan.md) — 5-channel supply-side methodology and Stage 1–4 funnel
- [`reports/stage1-pool-construction-report.md`](en/07-supply-side-screening/reports/stage1-pool-construction-report.md) — Stage 1 pool construction (**4,864 unique persons / 4,356 net-new** across 93 SHA-256 archived primary sources)
- [`reports/stage2-hard-filter-and-vanishing-nodes.md`](en/07-supply-side-screening/reports/stage2-hard-filter-and-vanishing-nodes.md) — Stage 2 hard-field filtering (**444 priority pool**: 92 net-new multi-channel vanishing nodes + 45 MIT non-PhD engineering blind spots)
- [`reports/stage3-cross-tagging-and-shortlist.md`](en/07-supply-side-screening/reports/stage3-cross-tagging-and-shortlist.md) — Stage 3 capability/industry cross-tagging, homonym & hard-exclusion cleanup, and Top 10 shortlist
- [`reports/stage4-dossier-verification.md`](en/07-supply-side-screening/reports/stage4-dossier-verification.md) — Stage 4 primary-source dossier verification (**4 Tier S + 3 Tier A** net-new high-fit retained samples)
- [`reports/phase2-blind-spot-expansion-report.md`](en/07-supply-side-screening/reports/phase2-blind-spot-expansion-report.md) — **Phase 2 Blind-Spot Expansion** (Cambridge `UCAM-CL-TR`, UC Berkeley 1990–2008, Putnam 1989–1993 peak cohort & industrial ECC/e-cash patents; combined pool **4,960 unique persons**; **+5 Tier S / +7 Tier A** net-new dossiers)
- [`reports/tier-s-deep-forensic-audit.md`](en/07-supply-side-screening/reports/tier-s-deep-forensic-audit.md) — **Tier S Deep Forensic Audit (9 Core Candidates)**: exact birth years, 2008–2011 OSS commit/RFC/ePrint/conference timeline overlaps & hard-conflict verification
- Reproducible scripts & structured CSVs in [`07-supply-side-screening/scripts/`](07-supply-side-screening/scripts/) and [`07-supply-side-screening/data/`](07-supply-side-screening/data/)
