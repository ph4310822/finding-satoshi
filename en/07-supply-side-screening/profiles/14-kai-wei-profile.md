# Candidate Forensic Profile #14: Kai Wei (UC Berkeley *WhoPay*)

> **Language / 语言**: [中文](../../../07-supply-side-screening/profiles/14-kai-wei-profile.md) | English  
> **Profile Date**: 2026-12-30  
> **Sample Origin**: Upstream Supply-Side Screening (UC Berkeley EECS E-Cash / P2P Cohort) → Group 2 Wave 2 Deep-Forensic Profiling (`#14`–`#19`)  
> **Primary Provenance**: [`wei_whopay_tr.pdf`](../../../07-supply-side-screening/raw/tier_a/wei_whopay_tr.pdf), [`wei_wb_berkeley_2006.html`](../../../07-supply-side-screening/raw/profiles/group2_wave2/wei_wb_berkeley_2006.html), [`wei_crossref.json`](../../../07-supply-side-screening/raw/tier_a/wei_crossref.json), [`provenance_manifest_group2_wave2.json`](../../../07-supply-side-screening/raw/profiles/group2_wave2/provenance_manifest_group2_wave2.json)  
> **Evidentiary Discipline**: Compiled strictly from public UC Berkeley EECS technical reports (`UCB/CSD-05-1386`), IEEE ICDCS 2006 publication records, and public Wayback Machine snapshots. Contains zero private PII (no home addresses or phone numbers) and **makes zero Satoshi Nakamoto identity attribution claims**. Following our core methodological rule — *absence of public evidence of a capability ≠ absence of capability* — unverified technical domains are logged strictly as observability gaps.

---

## 1. Identity & Core Anchors

| Field | Verified Fact | Source & Confidence |
|---|---|---|
| **Academic Name & Affiliation** | **Kai Wei** (Computer Science Division, EECS, UC Berkeley, 481 Soda Hall) | `UCB/CSD-05-1386` / `wei_wb_berkeley_2006.html` (**Very High**) |
| **Estimated Birth Year** | **~1976–1981** (Ph.D. student at UC Berkeley in 2005–2006; ~27–32 in 2008) | 2005 Berkeley homepage (`Ph.D. student`) (Medium — younger edge of core window) |
| **Collaborators & Mentorship Circle** | Co-authors **Alan J. Smith** (UC Berkeley), **Yih-Farn Robin Chen** (AT&T Labs Research), **Binh Vo** (MIT); explicitly acknowledges **J. D. Tygar** (advisor to both Bennet Yee `#02` and Michael Harkavy `#12`) | `wei_whopay_tr.pdf` pp. 1 & 13 (**Very High**) |
| **Signature Work** | ***WhoPay: A Scalable and Anonymous Payment System for Peer-to-Peer Environments*** (Technical Report `UCB/CSD-05-1386`, May 2005; published at **IEEE ICDCS 2006**) | `wei_whopay_tr.pdf` / `wei_crossref.json` (**Very High**) |
| **Verified Timezone (2005–2006)** | **US Pacific Time (UTC-8 PST / UTC-7 PDT, Berkeley, CA)**; homepage timestamp explicitly reads `Monday, 03-Jan-2005 17:00:13 PST` | `wei_wb_berkeley_2006.html` (**Very High**) |
| **Post-2006 Academic Output & Disambiguation** | Zero subsequent e-cash/P2P payment papers under this Berkeley attribution after ICDCS 2006; because `Kai Wei` is a high-frequency name, public web/corporate profiles cannot be reliably linked without a primary chain of custody | Crossref / OpenAlex / OSINT disambiguation (**High**) |

---

## 2. Social Media & Open-Web Digital Footprint

- **Wayback Machine Recovery of UC Berkeley Homepage**: Retrieved the archived 2006 snapshot of `http://www.cs.berkeley.edu/~kwei/` ([`wei_wb_berkeley_2006.html`](../../../07-supply-side-screening/raw/profiles/group2_wave2/wei_wb_berkeley_2006.html)), confirming his status as `Ph.D. student, Computer Science Division, University of California, Berkeley, 481 Soda Hall`, featuring minimal hand-coded HTML (`Home / Courses / Projects / Readings / Research / Personal`), a Nedstat Basic hit counter, and a last-modified timestamp of **`2005-01-03 17:00:13 PST`**.
- **Anti-Scraping & Desktop Imaging Habit**: Both his name header and email address were rendered as Windows bitmap files (`images/KaiWei.bmp`, `images/email.bmp`) rather than plaintext or PNG/GIF — a classic early anti-harvesting pattern consistent with Windows desktop graphics tools.
- **Open-Source & Social Accounts (GitHub / X / LinkedIn)**: Under strict disambiguation standards, no verified GitHub repositories, cryptography mailing-list posts, or public social accounts can be definitively linked to the *WhoPay* lead author. Post-2006 career trajectory remains an **observability gap caused by high-frequency name collision**.

---

## 3. Career Trajectory & 2007–2011 Critical Window

| Period | Verified Academic & Public Output | Evidence Source |
|---|---|---|
| **~2003–2005-01** | Ph.D. student in **UC Berkeley Computer Science Division** (481 Soda Hall); maintained a bare-bones hand-coded HTML homepage last updated `2005-01-03 PST`. | `wei_wb_berkeley_2006.html` |
| **2005-05** | Lead author of UC Berkeley Technical Report **`UCB/CSD-05-1386`** (15 pp.): *WhoPay: A Scalable and Anonymous Payment System for Peer-to-Peer Environments*, with Yih-Farn Chen (AT&T Labs), Alan J. Smith (UCB), and Binh Vo (MIT), acknowledging **Doug Tygar**. | `wei_whopay_tr.pdf` |
| **2006-07** | Peer-reviewed conference version published at the **26th IEEE International Conference on Distributed Computing Systems (ICDCS 2006)** (25 citations in Crossref). | `wei_crossref.json` |
| **2007–2011 (Core Window)** | **Public academic & open-source observability vacuum**: no further e-cash or distributed-payment publications appear under this Berkeley attribution on IACR ePrint or major IEEE/ACM venues; exact 2007–2011 employer and city remain unverified due to name collision. | OpenAlex / Crossref / OSINT sweep |

---

## 4. Publications, Collaborator Network & Conceptual Lineage

### 1. Verified Core Publications
1. **Kai Wei, Yih-Farn Chen, Alan J. Smith & Binh Vo** (May 2005). *WhoPay: A Scalable and Anonymous Payment System for Peer-to-Peer Environments*. UC Berkeley Technical Report `UCB/CSD-05-1386`, 15 pp. ([`wei_whopay_tr.pdf`](../../../07-supply-side-screening/raw/tier_a/wei_whopay_tr.pdf))
2. **K. Wei, A. J. Smith, Y.-F. R. Chen & B. Vo** (2006). *WhoPay: A Scalable and Anonymous Payment System for Peer-to-Peer Environments*. Proceedings of the 26th IEEE International Conference on Distributed Computing Systems (**ICDCS 2006**).

### 2. Striking Conceptual Alignment with Bitcoin's Architecture
*WhoPay* (2005) is one of the rare pre-2008 papers in our entire dataset combining **"public keys as coins" + peer-to-peer double-spending defense + Poisson stochastic modeling**:
- **Coins Represented by Public Keys**: Each WhoPay coin is identified by a keypair `(pk_C, sk_C)`, with transfers authenticated via digital signatures to the recipient's key — closely echoing Bitcoin whitepaper Section 2 (*"We define an electronic coin as a chain of digital signatures"*), though WhoPay retains an offline broker for coin issuance/redemption.
- **DHT Public Coin Binding List for Real-Time Double-Spending Detection**: Uses a globally readable Distributed Hash Table (DHT) to store coin-ownership bindings so peers — rather than a centralized online bank — detect double-spending in real time.
- **Poisson & Exponential Modeling**: Section 5 explicitly models transaction arrivals via **independent Poisson processes** and peer session lifetimes via exponential distributions.
- **Cross-Cohort Citation Bridge**: *WhoPay* directly cites **Markus Stadler (`#13`) [5, 6]** (Camenisch–Piveteau–Stadler fair payment systems), **Rivest & Shamir [24]** (PayWord/MicroMint — the MIT lineage of Burstein `#10`), and **Beverly Yang's PPay [30]**, while thanking **Doug Tygar** (advisor to Bennet Yee `#02` and Michael Harkavy `#12`).

---

## 5. Primary Document Forensics: Toolchain, Dialect & Stylometry

Full 15-page forensic audit of [`wei_whopay_tr.pdf`](../../../07-supply-side-screening/raw/tier_a/wei_whopay_tr.pdf) and the archived 2005 homepage yields:

1. **Toolchain & Experimental Stack**:
   - PDF pipeline: `dvips(k)` + `Acrobat Distiller Command 3.01 for Solaris (SPARC)` (standard UC Berkeley Unix/Solaris LaTeX environment).
   - Prototype benchmarks: Implemented DSA-1024 signing/verification using **Java Bouncy Castle** on **RedHat Enterprise Linux ES 3** (dual 2.4 GHz Xeon). *(Note: using Java/Linux for an academic prototype does not imply inability to write Win32 C++.)*
   - Homepage assets: `.bmp` bitmaps (`KaiWei.bmp`, `email.bmp`), suggesting familiarity with Windows desktop tooling.
2. **Spelling & Lexical Habits**:
   - **100% American English**: `flavors`, `analyze`, `anonymize`, `center`, `behavior` — zero British/Commonwealth variants (`colour`, `favour`, `behaviour`).
   - **`cannot` vs `can not`**: `cannot` (3×) and `can not` (1×, p. 2), lacking Satoshi's near-100% single-word `cannot` consistency.
3. **Non-Native (Chinese-to-English Transfer) Syntactic Traces**:
   - Page-by-page reading identifies multiple classic Chinese-native English patterns:
     - Sentence-initial `"Besides, we want our scheme to be..."` (p. 2 — rare in native academic English prose);
     - Uncountable-noun agreement slips: `"Most of these fraud requires..."`, `"these fraud is"` (p. 6);
     - Missing definite articles: `"broker is not involved"` (p. 6), `"As system grows"` (p. 11);
     - Minor spelling slip: `"identitiy"` (p. 7).
   - These syntactic markers diverge sharply from Satoshi Nakamoto's ~80,000-word native-level English corpus, which exhibits virtually zero article omissions or number-agreement errors.

---

## 6. Balanced Objective Assessment Against the Satoshi Profile

| Dimension | Assessment | Objective Basis |
|---|---|---|
| **Hard Constraint 1: Birth Cohort (1965–1978)** | **Younger Edge** | UC Berkeley Ph.D. student in 2005–2006; estimated birth **~1976–1981** (~27–32 in 2008) |
| **Hard Constraint 2: Timezone (UTC-8..UTC+0)** | **Verified Fit (2005–2006 UTC-8)** | Confirmed Berkeley `PST` in 2005–2006; exact 2007–2011 city unverified due to common name |
| **Core Capability 1: E-Cash, P2P & Stochastic Modeling** | **Very High Fit** | *WhoPay* integrates public-key coins, DHT double-spending detection, and independent Poisson transaction modeling |
| **Core Capability 2: Win32 C++ & Systems Engineering** | **Unverified (Observability Gap)** | 2005 prototype used Java Bouncy Castle on Linux; post-2006 engineering footprint unverified — **absence of public evidence ≠ absence of capability** |
| **Stylometry & Native-Language Profile** | **Significant Soft Tension** | Subtle Chinese-English syntactic transfer (article drops, `"these fraud is"`, `"Besides,"`) and 100% US spelling diverge from Satoshi's native-level English |

**Overall Classification**: **Group 2 (High-Signal P2P E-Cash Conceptual Benchmark, Tempered by Non-Native Syntactic Traces & Disambiguation Gap)**. Kai Wei's *WhoPay* represents one of the closest pre-2008 architectural precursors to peer-to-peer public-key electronic cash in our upstream sample; placement in Group 2 reflects objective primary-text non-native linguistic markers, pure US spelling, younger cohort edge, and post-2006 name-collision opacity rather than any assumed lack of unrecorded coding skills.
