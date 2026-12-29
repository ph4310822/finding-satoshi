# Stage 2 Report: Hard-Field Filtering, Age/Region Anchoring & Academic Vanishing-Node Stratification

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/reports/stage2-hard-filter-and-vanishing-nodes.md)  
> **Date**: 2026-12-29 | **Status**: Completed  
> **Script**: [`stage2_filter.py`](../../../07-supply-side-screening/scripts/stage2_filter.py)  
> **Structured Outputs**: [`stage2_summary.json`](../../../07-supply-side-screening/data/stage2_summary.json), [`stage2_filtered.csv`](../../../07-supply-side-screening/data/stage2_filtered.csv)

---

## 1. Filtering Principles (Revised Anti-Camouflage Discipline)

Following [`satoshi-confidence-synthesis-and-pool-estimation.md`](../../01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md), Stage 2 applies **only non-spoofable hard bounds and structural exposure stratification**—never excluding candidates on surface writing or coding style:

1. **Age / Era Window**: Primary birth target `1965–1978` (buffer `1962–1981`), anchored directly where Library of Congress authority dates (42 persons) or Putnam undergraduate years (446 persons) exist, and via first pre-2009 publication year otherwise.
2. **Region / Timezone**: Confirmed North American / Western European institutions tagged `VERIFIED_WEST` (996 persons); unambiguous East Asia / Australia-only affiliations excluded (`EXCLUDED_REGION`, 4 persons); unlabelled records kept as `UNKNOWN_REGION` (3,864) for Stage 3 lookup.
3. **Separating Career Professors from Academic Vanishing Nodes**: High-output career cryptographers (`eprint_total >= 8` or `work_count >= 10` pre-2009) and famous public figures (177 persons) are moved into `CONTROL_ACADEMIC_OR_PUBLIC` (retained for calibration), isolating low-exposure multi-channel nodes (`Tier 1`), non-PhD MIT engineering graduates (`Tier 2A`), and interdisciplinary citation nodes (`Tier 2B`).

---

## 2. Stage 2 Stratification Funnel (4,864 → 444 Priority / 398 Net-New)

| Stage 2 Tier | Total | Net-New | Definition & Strategic Role |
|---|---:|---:|---|
| **`TIER_1_MULTI_CHANNEL_VANISHING`** | **137** | **92** | Hit ≥ 2 independent macro channels AND not a prolific career academic / famous public figure |
| **`TIER_2A_MIT_ENG_MASTERS_BLINDSPOT`** | **45** | **45** | MIT `S.B.` / `M.Eng.` / `S.M.` non-PhD engineering theses (e-cash, micropayments, P2P, Byzantine, anonymity) — **100% missed by PhD-only audits** |
| **`TIER_2B_INTERDISCIPLINARY_VANISHING`** | **262** | **261** | Single-channel Haber–Stornetta/Merkle citing authors (≥ 2 domains, ≤ 4 works) or ≥ 3-domain low-exposure authors |
| `TIER_3_BROAD_RESERVE` | 4,237 | 3,796 | Remaining single-channel in-window reserve |
| `CONTROL_ACADEMIC_OR_PUBLIC` | 177 | 156 | Famous cryptographers & prolific career faculty (recall calibration control) |
| `EXCLUDED_REGION` | 4 | 4 | Unambiguous East Asia / Australia-only affiliations |
| `EXCLUDED_AGE_OR_SENIOR` | 2 | 2 | Verified birth year outside `1962–1981` buffer |
| **Total** | **4,864** | **4,356** | **Core Priority Pool (Tier 1 + 2A + 2B) = 444 persons (398 net-new)** |

---

## 3. Calibration Validation: Putnam ∩ Crypto / arXiv / PhD Cold Intersection

Taking the cold intersection of the 11-year Putnam undergraduate honor rolls with pre-2009 cryptography/arXiv/PhD channels yields exactly **10 persons** across the entire 4,864-person pool:
- **4 Calibration Controls**: **Ian A. Goldberg** (1994 Waterloo Putnam → Berkeley PhD / OTR / Cypherpunk), **Daniel J. Bernstein** (1986–1988 Putnam → Curve25519 / ECC / qmail), **Yevgeniy Dodis** (1994 Putnam → NYU Crypto PhD), **Robert D. Kleinberg** (1994 Cornell Putnam → algorithmic pricing).
- **6 Tier 1 Candidates**: **David Y. Jao** (1995–1997 MIT Putnam → ECC/SIDH), **Eric H. Kuo** (1995–1997 MIT Putnam), **Hoeteck Wee** (1998–2000 MIT Putnam), **Eric M. Smith** (homonym flagged for Stage 3 check), **David R. Steinsaltz** (1985 Yale Putnam), **George J. Lee** (MIT Putnam + MIT PhD 2007).

> Automatically surfacing **Ian Goldberg** and **Daniel J. Bernstein** from a blind math-undergrad intersection confirms that the upstream supply-side channels accurately capture the true talent distribution.

---

## 4. Highlights of Net-New Tier 1 & Tier 2A Discoveries

- **Tier 1 Top Net-New Multi-Channel Nodes**: **Moses Liskov** (LC birth **1975**, 3 channels, all 4 domains, *Amortized E-cash*), **Zulfikar Amin Ramzan** (LC birth **1975**, 3 channels, *Group blind digital signatures*), **David Y. Jao** (Putnam 1995–1997), **Bryan Ford** (LC birth **1973**, P2P NAT traversal), **Sattam S. Al-Riyami** (*Renewing Cryptographic Timestamps*, vanished post-2006), **Michael J. Wiener** (Entrust/Irdeto), **Stuart G. Stubblebine** (Stubblebine Research Labs), **Aleksandr Yampolskiy** (*Data Entanglement*), **Bennet S. Yee** (CMU/UCSD/Google).
- **Tier 2A MIT Non-PhD Engineering Blind Spot (all 45 net-new)**: **Jeffrey Burstein** (`M.Eng.` 1998, LC birth **1975**, *An implementation of MicroMint*), **William Robert Schneider** (`S.B./M.Eng.` 1999, LC **1976**, *Enforcing honest behavior in agent economics*), **Todd C. Parnell** (`S.B./M.Eng.` 1999, LC **1977**, *Anonymous authentication of membership in dynamic groups*), **Xavier F. Brucker** (`S.M.` 2002, LC **1976**, *Primitive-based payment systems*), **Josh Cates** (`M.Eng.` 2003, LC **1977**, DHT), **Ariel Lauren Rideout** (`M.Eng.` 2005, Hashcash/micro-bonds spam proxy), **Binh D. Vo** (`M.Eng.` 2007, *A fair payment system with online anonymous transfer*).
