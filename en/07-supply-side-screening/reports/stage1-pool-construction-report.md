# Stage 1 Report: Multi-Channel Supply-Side Pool Construction & Raw Provenance Audit

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/reports/stage1-pool-construction-report.md)  
> **Date**: 2026-12-29 | **Status**: Completed  
> **Upstream Plan**: [`methodology-and-plan.md`](../methodology-and-plan.md)  
> **Core Artifacts**:
> - Scripts: [`stage1_fetch.py`](../../../07-supply-side-screening/scripts/stage1_fetch.py), [`stage1b_enrich.py`](../../../07-supply-side-screening/scripts/stage1b_enrich.py), [`stage1_build.py`](../../../07-supply-side-screening/scripts/stage1_build.py)
> - Raw Provenance Manifest (90 successful snapshots + 35 API rate-limit/error logs): [`provenance_manifest.json`](../../../07-supply-side-screening/raw/provenance_manifest.json)
> - Structured Outputs: [`stage1_summary.json`](../../../07-supply-side-screening/data/stage1_summary.json), [`stage1_pool.csv`](../../../07-supply-side-screening/data/stage1_pool.csv)

---

## 1. Stage 1 Summary Metrics

Stage 1 archived **93 raw files (15.22 MB)** from independent public APIs and official conference/archive pages, logging URL, HTTP status, byte size, UTC timestamp, and SHA-256 checksum for every fetch, and merged them with the repository's existing 11-university PhD and P2P baselines for strict deduplication.

Using conservative entity normalization (preserving raw name variants and refusing to merge single-letter initial names like `J. Smith` into full first names):

| Metric | Count | Notes |
|---|---:|---|
| Parsed primary works / theses / competition awards | **4,738** | Strictly bounded to **≤ 2008** (MIT/PhD theses 1988–2008) |
| Unique normalized persons | **4,864** | Conservative key `(first_lower, last_lower)` or `(f., last_lower)` |
| **Net-new persons** (absent from prior repo audits) | **4,356** | Cross-checked against `01`/`02`/`03` dossiers |
| Overlap with existing repository dossiers | **508** | Tagged `in_existing_repo = True` |
| **Exact Library of Congress / Repo verified birth years** | **42** | Primarily from MIT DSpace `dc.contributor.author` authority fields (e.g. `1976-`) |
| **Putnam undergraduate tight 4-year birth windows** | **446** | From 11 official Putnam competitions (1985–1988, 1994–2000; undergrad age 18–22) |
| Persons hitting **≥ 2 independent macro channels** | **189** | 4 channels: 1; 3 channels: 25; 2 channels: 163 |

---

## 2. Per-Channel Collection Scale & Sources

| Channel | Source & Window | Raw Files | Works | Persons | Evidence Notes |
|---|---|---:|---:|---:|---|
| `CH1_CITATION` | OpenCitations COCI + Meta (23 batches) + Semantic Scholar (Haber 1991 supplement) | 29 | **255** | **490** | All resolvable pre-2009 works citing **Haber–Stornetta (1991)**, **Bayer–Haber–Stornetta (1993)**, **Haber–Stornetta (1997)**, or **Merkle (1980)** |
| `CH2_EPRINT` | IACR Cryptology ePrint Archive 1996–2008 full paginated index | 27 | **2,079** | **1,999** | Full 13-year archive; tracks both `eprint_total` and topic-matched `eprint_topic` |
| `CH2_VENUE` | Official FC (2002/2005/2007/2008) + Official PET (2007/2008) + strictly filtered Crossref IEEE S&P / PST | 16 | **311** | **707** | Whitelist-filtered Crossref container titles strictly to `Security and Privacy` / `Privacy, Security and Trust` |
| `CH3_MIT_DSPACE` | MIT DSpace REST API (e-cash / P2P / timestamping / Byzantine, 1988–2008) | 4 | **121** | **127** | Specifically captures non-PhD **`S.B.` / `M.Eng.` / `S.M.`** theses missed by PhD-only audits, with exact LC birth years |
| `CH3_PUTNAM` | Putnam Competition official archive (1985–1988, 1994–2000; 11 years) | 12 | **922** | **446** | Winning Teams, Putnam Fellows, Next Highest, Honorable Mention Teams & Individuals |
| `CH3_REPO_PHD` | Existing 11-university PhD master table + P2P shortlist | Local baseline | **508** | **508** | Header-aware parser across all ~60 audit tables in `current-findings-and-conclusions.md` |
| `CH5_ARXIV` | arXiv Atom API (≤ 2008: `cs.CR` cash/P2P/ECC/anon + `math.PR`/`q-fin`/`cs.GT`) | 3 | **542** | **918** | Interdisciplinary cryptography × probability × quantitative finance preprints |

---

## 3. Pairwise Cross-Channel Overlap Matrix

| Channel Intersection | Persons | Strategic Signal |
|---|---:|---|
| `CH1_Citation ∩ CH2_CryptoVenue` | **86** | Published in crypto/FC/PET/S&P venues AND directly cited Haber–Stornetta / Merkle seeds |
| `CH2_CryptoVenue ∩ CH3_11Univ_PhD` | **47** | Elite 11-university PhDs overlapping crypto preprints/venues (calibration baseline) |
| `CH2_CryptoVenue ∩ CH5_arXiv` | **39** | Cross-disciplinary crypto + arXiv probability/economics/systems authors |
| `CH1_Citation ∩ CH3_11Univ_PhD` | **16** | Elite PhDs directly citing timestamping/Merkle seeds |
| `CH2_CryptoVenue ∩ CH3_MIT_Thesis` | **16** | MIT thesis authors active in IACR ePrint / FC / PET |
| `CH1_Citation ∩ CH5_arXiv` | **8** | Cited timestamping/Merkle seeds AND posted interdisciplinary arXiv preprints |
| `CH1_Citation ∩ CH3_MIT_Thesis` | **6** | MIT thesis authors citing Haber–Stornetta / Merkle seeds |
| `CH2_CryptoVenue ∩ CH3_Putnam` | **6** | **Ultra-high signal**: Elite Putnam math undergrads (tight birth window) publishing pre-2009 crypto |
| `CH3_Putnam ∩ CH5_arXiv` | **4** | Elite Putnam math undergrads posting pre-2009 arXiv crypto/probability/econ papers |
| `CH3_11Univ_PhD ∩ CH3_Putnam` | **3** | Putnam undergrads entering elite security/crypto PhD programs (e.g. Ian Goldberg, Yevgeniy Dodis) |

---

## 4. Transparent Coverage Gaps & API Limitations

All failed/rate-limited requests are explicitly logged in [`provenance_manifest.json`](../../../07-supply-side-screening/raw/provenance_manifest.json):
1. **OpenAlex (`api.openalex.org`)**: Returned `HTTP 503`; replaced by **OpenCitations COCI + Meta (23/23 batches succeeded)** plus Semantic Scholar cache.
2. **DBLP (`dblp.org`)**: Triggered `HTTP 202` WAF queue; replaced by direct official FC/PET pages, full IACR ePrint 1996–2008 index, and Crossref IEEE S&P/PST.
3. **Putnam 1989–1993 Gap**: Kiran Kedlaya's HTML archive only hosts HTML winner pages for `1985–1988` and `1994–2001` (`1989–1993` hosts exam PDFs only). *(Addressed in Phase 2 blind-spot expansion.)*
4. **Channel 4 (PatentsView API) & WEIS 2006–2008**: Unresponsive/403 during Stage 1 batch fetch; addressed via Stage 3/4 targeted patent verification and Phase 2 expansion.
