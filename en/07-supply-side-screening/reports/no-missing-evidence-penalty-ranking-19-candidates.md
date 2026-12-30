# Symmetric Re-Ranking of All 19 Profiled Candidates Under the "No Missing-Evidence Penalty" Rule (#01 – #19)

> **Language / 语言**: [中文](../../../07-supply-side-screening/reports/no-missing-evidence-penalty-ranking-19-candidates.md) | English  
> **Report Date**: 2026-12-30  
> **Methodological Purpose**: Having completed all **19** standardized 6-section bilingual forensic profiles (`#01`–`#19`) and two primary-source deep-forensics waves, this report directly answers a pivotal analytical question: **If we strictly enforce *"absence of public evidence of a capability ≠ absence of capability"* (scoring unverified domains as `0` with zero penalty), awarding points only for verified positive matches and deducting points only for primary-verified counter-evidence, who ranks highest?**  
> **Evidentiary Discipline**: Every score derives exclusively from public primary artifacts archived in this repository (PDFs, source code, Git logs, Wayback snapshots, RDAP, UNIDIR/USPTO). Contains zero private PII and **makes zero Satoshi Nakamoto identity attribution claims**.

---

## 1. Transparent Symmetric Scoring Rubric (Missing Evidence = 0, No Penalty)

### 1. Verified Positive Evidence Score (Max `+100`)
- **A. Hard Anchors (Max `+20`)**:
  - Birth Cohort (max `+10`): `+10` inside `1965–1978` core; `+6` inside `1962–1964` / `1979–1981` buffer; `0` outside.
  - 2008–2011 Timezone (max `+10`): `+10` verified in `UTC-8..UTC+0`; `+7`–`+8` verified US/UK earlier with post-exit unconfirmed location; `0` verified outside `UTC-8..UTC+0` (e.g., Switzerland UTC+1, Oman UTC+4).
- **B. Five Core Capability Domains (Max `+45`)**:
  - Cryptography / Elliptic Curves / Hash Primitives (max `+12`)
  - Probability / Stochastic / Quantitative Modeling (max `+10`)
  - Electronic Cash / Monetary Mechanics / Inflation Finance (max `+11`)
  - P2P / Byzantine Fault Tolerance / Distributed Consensus (max `+6`)
  - Win32 / C / C++ Systems Engineering (max `+6`)
- **C. High-Signal Forensics & Low Exposure (Max `+35`)**:
  - Primary-measured UTC circadian alignment with `05–10 UTC` trough (max `+10`)
  - Stylometry & precision (double-space, single-word `cannot`, UK/US hybrid, near-zero copy-edit errors; max `+15`)
  - 2008–2011 low visibility / frozen domain / non-management independence / prolonged academic silence (max `+10`)

### 2. Verified Counter-Evidence Deductions (Primary Disproof Only; Missing = `0`)
- Hard timezone inversion or measured circadian phase offset (up to `-25`);
- Birth-cohort boundary friction (`-2` to `-10`);
- Verified stylometric, copy-editing, toolchain, or C++ coding-style divergence (up to `-25`);
- Verified 2008–2011 high-frequency public output, executive/managerial load, or federal litigation workload (`-2` to `-20`).

---

## 2. Full 19-Candidate Symmetric Ranking Table (Sorted by Net Verified Score)

| Rank | Candidate | A Anchors (+20) | B Domains (+45) | C Forensics (+35) | **Verified Positive** | Unverified Gaps (Scored `0`) | **Verified Deductions** | **Net Score** | Profile |
|---:|---|---:|---:|---:|---:|---|---:|---:|---|
| **1** | **Michael J. Wiener (`#11`)** | 16 | 35 | 33 | **+84** | Public P2P / e-cash | **-13** (~1963–64 `-3`; 18–27 posts/mo 2008–11 `-8`; BTC skepticism `-2`) | **+71** | [`#11`](../profiles/11-michael-wiener-profile.md) |
| **2** | **Michael Harkavy (`#12`)** | 17 | 37 | 10 | **+64** | Post-2001 C++/Win32, prose, UTC | **0** (**Sole zero-counter-evidence candidate**) | **+64** | [`#12`](../profiles/12-michael-harkavy-profile.md) |
| **3** | **Jeffrey Robert Burstein (`#10`)** | 18 | 31 | 15 | **+64** | Post-1998 P2P, prob., UTC, spacing | **-7** (pure US `-3`; minor thesis slips `-2`; VeriSign PM scenario `-2`) | **+57** | [`#10`](../profiles/10-jeffrey-burstein-profile.md) |
| **4** | **Dr. Michael Gregory Szydlo (`#01`)** | 20 | 42 | 20 | **+82** | Large public forum prose corpus | **-29** (chronic typos/doubled words in 12/12 solo/lead papers `-12`; 100% `can not` + 0%–27% spacing + pure US `-8`; Word/PCTeX `-3`; 2009–11 Akamai Manager `-6`) | **+53** | [`#01`](../profiles/01-michael-szydlo-profile.md) |
| **5** | **Stefano D'Amiano (`#15`)** | 20 | 32 | 9 | **+61** | Post-1995 P2P, C++, prose, UTC | **-9** (2008–09 BofA–Merrill Lynch merger MD load `-6`; Italian background `-3`) | **+52** | [`#15`](../profiles/15-stefano-damiano-profile.md) |
| **6** | **Dr. Bennet S. Yee (`#02`)** | 16 | 37 | 17 | **+70** | Post-2008 Win32 C++ | **-25** (393 NaCl + 38 blog dual-source 4–5h circadian shift `-14`; 2009–11 212 Google commits `-6`; ~1962–63 `-3`; pure US `-2`) | **+45** | [`#02`](../profiles/02-bennet-yee-profile.md) |
| **7** | **Kai Wei (`#14`)** | 13 | 35 | 8 | **+56** | Post-2006 code, career, UTC | **-15** (non-native Chinese-English transfer in 15-pp. PDF `-10`; pure US `-3`; ~1976–81 edge `-2`) | **+41** | [`#14`](../profiles/14-kai-wei-profile.md) |
| **7** | **Dr. Chris Hall (`#17`)** | 20 | 19 | 13 | **+52** | E-cash, P2P, C++, spacing, UTC | **-11** (full post-1999 pure-math pivot + 2008–09 *Duke Math. J.* & Wyoming move `-8`; pure US `-3`) | **+41** | [`#17`](../profiles/17-chris-hall-profile.md) |
| **9** | **Dr. Moses D. Liskov (`#04`)** | 20 | 34 | 12 | **+66** | Win32 C++, UTC | **-26** (2009 MITRE NSA/DHS/DoD transition `-10`; pure formal-theory stack `-8`; pure US / low double-space `-8`) | **+40** | [`#04`](../profiles/04-moses-liskov-profile.md) |
| **10** | **Dr. Markus A. Stadler (`#13`)** | 10 | 37 | 10 | **+57** | Public P2P, Win32 C++, English prose | **-22** (Swiss UTC+1/+2 6–7h offset `-12`; Swiss-German native `-5`; Crypto AG hardware director `-5`) | **+35** | [`#13`](../profiles/13-markus-stadler-profile.md) |
| **11** | **Dr. Prashant Puniya (`#16`)** | 16 | 27 | 11 | **+54** | E-cash, P2P, proprietary trading code | **-20** (primary PDF `"they is doing"` / `"Since..., so..."` non-native traces `-10`; 2008–12 Deutsche Bank FX desk `-6`; pure US `-2`; younger edge `-2`) | **+34** | [`#16`](../profiles/16-prashant-puniya-profile.md) |
| **12** | **Dr. Daniel R. L. Brown (`#05`)** | 20 | 21 | 11 | **+52** | E-cash, P2P, C++ | **-19** (39 public IETF RFC revisions in 2008–10 `-15`; pure standards focus `-4`) | **+33** | [`#05`](../profiles/05-daniel-brown-profile.md) |
| **13** | **Todd C. Parnell (`#03`)** | 20 | 23 | 9 | **+52** | Post-2006 whereabouts, UTC, spacing | **-21** (self-described "only foray into original crypto" `-8`; 1999–2006 Java/K&R stack `-7`; frequent US phonetic typos `-6`) | **+31** | [`#03`](../profiles/03-todd-parnell-profile.md) |
| **14** | **Dr. Andrei A. Serjantov (`#06`)** | 16 | 32 | 6 | **+54** | Win32 C++, UTC | **-24** (2005 hand-coded HTML measured `17.6%` double-space `-10`; high-visibility exec/podcast/YouTube persona `-10`; 2008 BNP credit quant + age 29 `-4`) | **+30** | [`#06`](../profiles/06-andrei-serjantov-profile.md) |
| **15** | **Dr. Stuart G. Stubblebine (`#18`)** | 10 | 38 | 2 | **+50** | Public C++ code, UTC | **-25** (~1961 cohort outside buffer `-8`; June 2008 ad patents + 2009–10 papers + federal expert witness `-10`; US-gov R&D commercialization ethos `-4`; pure US `-3`) | **+25** | [`#18`](../profiles/18-stuart-stubblebine-profile.md) |
| **16** | **Niels T. Ferguson (`#08`)** | 20 | 39 | 6 | **+65** | No major gaps | **-44** (same-day `2008-10-31` Skein SHA-3 + 4 papers + book + full-time Microsoft `-20`; 0% double-space in 1993 email & distinct prose `-14`; Dutch native / public profile `-10`) | **+21** | [`#08`](../profiles/08-niels-ferguson-profile.md) |
| **17** | **Dr. Sattam S. Al-Riyami (`#19`)** | 10 | 20 | 6 | **+36** | E-cash, P2P, C++ | **-32** (hard Oman UTC+4 ~10h timezone inversion `-22`; Oman ITA Director of National Cyber Policy / UNIDIR `-10`) | **+4** | [`#19`](../profiles/19-sattam-al-riyami-profile.md) |
| **18** | **Dr. Jonathan Herzog (`#09`)** | 20 | 17 | 2 | **+39** | E-cash, P2P | **-36** (explicitly omits C++ from 9 languages `-12`; 0%–25% double-space colloquial US across 61 posts `-12`; 2009–11 Lincoln Lab defense work + blogging `-12`) | **+3** | [`#09`](../profiles/09-jonathan-herzog-profile.md) |
| **19** | **Dr. Sean C. Rhea (`#07`)** | 20 | 24 | 2 | **+46** | E-cash | **-48** (300 named GoldenCheetah commits in 2009–10 `-20`; four-way C++ divergence Qt/K&R/zero-Hungarian/GPLv2 `-20`; high-visibility OSS identity `-8`) | **-2** | [`#07`](../profiles/07-sean-rhea-profile.md) |

---

## 3. Comparison Across Three Analytical Views & Key Methodological Takeaways

| Analytical View | Leaders & Top Standing | Underlying Mechanism |
|---|---|---|
| **View 1: Gross Verified Positive Score (Ignoring Deductions)** | **#11 Michael J. Wiener (`+84`)** ≈ **#01 Dr. Michael Szydlo (`+82`)** > `#02` Yee (`+70`) > `#04` Liskov (`+66`) | Candidates with the richest public records naturally accumulate the highest raw count of verifiable positive signals. |
| **View 2: Net Verified Score Under "No Missing-Evidence Penalty" (Core Rule)** | **#11 Michael J. Wiener (`+71`)** > **#12 Michael Harkavy (`+64`)** > **#10 Jeffrey Burstein (`+57`)** > **#01 Dr. Michael Szydlo (`+53`)** > **#15 Stefano D'Amiano (`+52`)** | Removing the penalty for unverified P2P/e-cash immediately lifts **Wiener** to #1 on the strength of his uniquely hard-to-fake behavioral fingerprints (`05–10 UTC = 1.1%` live replies + 242,578 words with `0` doubled words / `100% cannot` / `91.0%` double-space / Canadian UK-US hybrid + closed C/C++ crypto architect), while **Szydlo** drops due to primary-verified chronic typo and `can not` counter-signals across all 12 solo/lead papers. |
| **View 3: Zero-Counter-Evidence Survival** | **#12 Michael Harkavy (`0` deductions)** > **#10 Jeffrey Burstein (`-7`)** > **#15 Stefano D'Amiano (`-9`)** > **#17 Chris Hall (`-11`)** > **#11 Michael Wiener (`-13`)** | **Michael Harkavy** remains the sole candidate in the entire 19-profile cohort with **zero verified negative evidence** across hard anchors, four-domain capability, and timeline; trailing Wiener in View 2 reflects purely the post-2001 observability vacuum rather than any detected flaw. |

### Key Synthesis
1. **Abundant public data is double-edged**: High-data candidates (`#01` Szydlo, `#02` Yee, `#08` Ferguson, `#07` Rhea) earn high gross positive scores early, yet expose irreversible primary counter-evidence under deep forensics (23-year chronic typos, 4–5h circadian shift, same-day Skein submission, Qt/K&R C++ divergence).
2. **Enforcing "no missing-evidence penalty" elevates quiet industrial & vanishing-node profiles**: The largest relative gainers are **`#11` Michael J. Wiener** (#1 Net Score), **`#12` Michael Harkavy** (#1 Zero-Counter-Evidence Survival), **`#10` Jeffrey Burstein** (#3 Net Score), and Wave 2 dark horse **`#15` Stefano D'Amiano** (#5 Net Score).
3. **Cross-References**: See [`wiener-deep-osint-vs-satoshi.md`](wiener-deep-osint-vs-satoshi.md), [`harkavy-deep-osint-vs-satoshi.md`](harkavy-deep-osint-vs-satoshi.md), [`szydlo-deep-osint-vs-satoshi.md`](szydlo-deep-osint-vs-satoshi.md), [`group1b-and-group2-deep-forensics.md`](group1b-and-group2-deep-forensics.md), and [`group2-wave2-6-candidates-deep-forensics.md`](group2-wave2-6-candidates-deep-forensics.md).
