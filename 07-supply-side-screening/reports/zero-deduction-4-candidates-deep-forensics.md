# Four Formerly Zero-Deduction (`Neg = 0`) Candidates — Deep Primary-Source Forensic Audit (Pass 2 Final — Remediated After Independent Critic Audit)

> **Date**: 2026-12-30  
> **Revision Status**: **Pass 2 Final**. Independently audited by Critic Agent #1 (`7e32106d`, *Zero-Neg 4 Forensic Auditor*); 100% of all 14 audit findings and 6 remediation items have been verified against newly archived primary sources (`kappasigma.mit.edu`, `api.github.com/users/dstine`, `news.mit.edu/1994/awards3-0504`) and corrected below.  
> **Methodology**: Strict symmetric `Missing = 0` scoring (`scripts/unified_top10_scoring.py`), zero negative deductions without primary-source evidence, zero double-counting of narrow domains already reflected in `B`, mandatory visual `page_image` verification of every cited typo/code defect, and official USPTO PDF verification of all patent claims.  
> **Ethics & Privacy Statement**: Exclusively public academic archives (MIT DSpace, MIT News, MIT Kappa Sigma public alumni directory), official USPTO patent PDFs, public GitHub profiles, and public corporate pages (`veraxiom.io`). No private residential addresses, private phone numbers, or unarchived third-party family/obituary details are included. This report evaluates technical/stylometric/historical fit only and makes **zero** attribution of Satoshi Nakamoto's identity to any real individual.

---

## Executive Summary & Final Verdict Table

All four candidates originally carried `Neg = 0` solely because only their MIT DSpace titles/metadata had been screened. After full-text + visual `page_image` inspection of all 460 thesis pages, official USPTO PDF verification, and Independent Critic Agent #1's post-MIT OSINT breakthrough on Daniel Evans Stine, **all four are now decisively eliminated from the Top 10 active tier (Group 3)**:

| Candidate | Original (`Pos/Neg = Net`) | Pass 2 Final (`Pos/Neg = Net`) | Primary-Source Proven Verdict | Status |
| :--- | :---: | :---: | :--- | :--- |
| **Zheng Yang** (born 1973, MIT 1999 S.M.) | `+48 / 0 = +48` (`#10`) | **`+45 / -15 = +30`** | Strong PBFT systems engineer under Barbara Liskov & Miguel Castro (`zyang@mit.edu`, post-1999 career genuinely unresolved; 2011–26 ePrint hits confirmed homonym). **Eliminated by prose/platform**: pervasive Mainland Chinese L1 transfer survives on virtually every page *even after* 4 proofreaders (Liskov, Castro, Boyapati, ChonChon), plus pure US spelling + Unix/DEC Alpha OSF/1. | **Group 3 (Eliminated from Top 10)** |
| **Daniel Evans Stine** (MIT 1994/1995 S.B./S.M.) | `+48 / 0 = +48` (`#11`) | **`+38 / -10 = +28`** | **Critic #1 Breakthrough — Verified Non-Vanisher**: MIT Kappa Sigma alumni directory (`kappasigma.mit.edu/alumni` & `/careers`) confirms `Dan E Stine`, Class of 1994, `Platform Manager at CCC` (Copyright Clearance Center, Danvers/Boston MA — Principal Software Architect / Director of Platform Engineering since ~2009), public GitHub `dstine` (created `2011-02-23`, Boston MA, 39 public repos in Java/Python/Groovy/HCL/Ruby/Go, **zero C/C++ repos**), and JUC Boston 2014 Jenkins/Chef speaker. Thesis contains zero printed C source code and uses a non-cryptographic 32-bit additive checksum mod $2^{32}$ for Draper flight-control hardware, plus pure US spelling (`amongst` x2 vs `among` x1). | **Group 3 (Eliminated from Top 10)** |
| **Shih-Yu Wang** (born 1976, MIT 1999 S.B./M.Eng.) | `+42 / 0 = +42` (`#13`) | **`+35 / -15 = +20`** | **Non-technical banking/management survey + elementary crypto errors**: Full 174-page audit (incl. pp. 31–128) confirms zero lines of source code, zero distributed systems/P2P, and affirmative crypto blunders (misspelling MIT's own Kerberos as `"Koboros"` p. 161 / `"Kerboros"` p. 174; digital signature without hashing), plus severe grammar/typo density & pure US spelling. *(Bain/PRTM/MIT Sloan MBA match remains unconfirmed -> `c_opsec = 10` preserved strictly under `Missing = 0`.)* | **Group 3 (Eliminated from Top 10)** |
| **Joseph N. Figueroa** (MIT 1996 S.B., 1997 M.Eng.) | `+49 / 0 = +49` (`#9`) | **`+34 / -21 = +13`** | **Verified Non-Vanisher + Severe Technical/Prose Flaws**: Full-time Microsoft employee in Kirkland/Redmond, WA actively filing USPTO patents across **Jun 2008 – Dec 2010** (`US 8,116,971`, `US 8,150,741`, `US 8,560,839` verified via USPTO PDFs), now founder of `veraxiom.io` (Texas). Thesis contains visually verified `== malloc(...)` C bugs duplicated across pp. 63–64 AND pp. 80–81 (with UROP caveat noted), `"Breaking RSA would imply solving an NP-complete problem"` (p. 49), `"3000% decrease"` (p. 48), and `"pubic key"` (p. 32). | **Group 3 (Eliminated from Top 10)** |

---

## Primary-Source Corpus & Provenance Manifest

All artifacts are archived under `/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_4/`:

- **MIT DSpace Theses & Metadata** (`provenance_manifest_zero_neg_4.json`; word counts reported as *alpha-token / whitespace-split*):
  - `joseph_figueroa/thesis_38144905-MIT.pdf` (97 pp., 5.14 MB, `1721.1/43500`, 18,527 alpha / 19,326 whitespace words) + `dspace_item.json` + `extracted_text.txt`
  - `zheng_yang/thesis_43609801-MIT.pdf` (91 pp., 4.55 MB, `1721.1/80575`, 26,320 alpha / 28,647 whitespace words) + `dspace_item.json` + `eprint.html` + `extracted_text.txt`
  - `daniel_stine/thesis_33342519-MIT.pdf` (98 pp., 5.24 MB, `1721.1/36578`, 22,109 alpha / 23,982 whitespace words) + `dspace_item.json` + `extracted_text.txt`
  - `shih_yu_wang/thesis_43622522-MIT.pdf` (174 pp., 12.09 MB, `1721.1/57963`, 35,893 alpha / 37,158 whitespace words) + `dspace_item.json` + `extracted_text.txt`
- **Primary Post-MIT Verification & Pass 2 Remediation Archives** (`primary_verify/` & `remediation/`):
  - **Figueroa**: `figueroa_veraxiom_home.html`, `figueroa_veraxiom_about.html`, `figueroa_US8116971.pdf`, `figueroa_US8150741.pdf`, `figueroa_US8560839.pdf`, and **`figueroa_mit_news_1994.html`** (`https://news.mit.edu/1994/awards3-0504`, 90,981 bytes, HTTP 200).
  - **Stine (Critic #1 Breakthrough)**: **`stine_kappasigma_alumni.html`** (`sha256: 411de803850f99d8`), **`stine_kappasigma_careers.html`** (`sha256: 574fba8eb86e23bc`), **`stine_kappasigma_family.html`** (`sha256: 806a1a4534a9d133`), **`stine_github_user.json`** (`dstine`, created `2011-02-23T20:23:42Z`, Boston MA, 39 public repos), and **`stine_github_repos.json`** (201,110 bytes).

---

## Candidate 1: Joseph N. Figueroa (`Pos +34 / Neg -21 = Net +13`, Group 3)

### 1.1 Verified Biographical & Post-MIT Career Timeline
- **Identity & Origin**: Male, **Joseph N. Figueroa**, hometown **Santurce, Puerto Rico** — directly verified in archived MIT News article `figueroa_mit_news_1994.html` (*May 4, 1994*: *"Mr. Figueroa, a sophomore, ... majoring in computer science and mathematics, received Microsoft Minority Technical Scholarships of \$26,075"*). Thesis p. 3 acknowledges parents Joan Figueroa and Nadir Figueroa.
- **Education**: MIT S.B. (1996) & M.Eng. (May/June 1997) in EECS; Athena handle **`joesurf@athena.mit.edu`** (thesis Appendix B p. 54; MIT 6.033 roster; scribed MIT 6.857 Fall 1996 Lecture 2 under Ron Rivest). Actual M.Eng. advisor: Nishikant Sonwalkar, mentored by Dr. Amar Gupta (PROFIT Initiative). *(Disambiguation: active web domains `joesurf.io`/`joesurfio.com` belong to an unrelated engineer, Joseph Ong; `veraxiom.io`'s phrase "studied under Ronald Rivest" refers to taking 6.857, not thesis supervision.)*
- **Verified Non-Vanisher (Microsoft 2008–2010 + Veraxiom)**:
  - Archived `figueroa_veraxiom_about.html` (`https://veraxiom.io/about`): early advisor to Brazil's Ministry of Education; long career at **Microsoft Corporation** (engineering, global strategy, regional Asia dev center, M&A due diligence, MSR tech transfer, SDL/STRIDE cybersecurity, 10 U.S. patents); currently co-founder of **Veraxiom** (The Woodlands, TX, with son Matthew Figueroa).
  - **Official USPTO Patent PDFs Verified (Kirkland/Redmond WA, UTC-8 across 2008–2010)**:
    - `US 8,116,971 B2` (Filed **Jun 26, 2008**, w/ Wei Tzu Chen): Inventor *Joseph Figueroa, Kirkland, WA (US)*; Assignee *Microsoft Corporation, Redmond, WA (US)*.
    - `US 8,150,741 B2` (Filed **Mar 15, 2010**, w/ Mike Hall): Inventor *Joseph Figueroa, Kirkland, WA (US)*; Assignee *Microsoft Corporation*.
    - `US 8,560,839 B2` (Filed **Dec 20, 2010**, w/ Paul Barham): Inventor *Joseph N. Figueroa, Kirkland, WA (US)*; Assignee *Microsoft Corporation*.

### 1.2 Technical, Code & Prose Forensics (100% Visually Verified)
- **Win32 C / CryptoAPI Code Bugs (with UROP Caveat)**: Appendices A–D implement Win32 C + Winsock + Microsoft CryptoAPI (`c:\inetpub\wwwroot\netbank\...`) adapted from Microsoft SDK samples (Ref. [19]). *Authorship caveat*: p. 3 thanks two UROPs (Shawn Nicholson and Shiu-chung Au) without specifying exact code-file ownership, though Figueroa submitted and signed off on all appendices. In both **Appendix D.1 Server (pp. 63–64)** AND copy-pasted in **Appendix D.2 Client (pp. 80–81)**, converting Microsoft SDK `BYTE *` pointers to stack arrays (`BYTE pbSignKeyBlob[BLOB_SIZE]`) produced four visually verified `== malloc(...)` bugs (`pbSignKeyBlob == malloc(...)`, `FileHash == malloc(...)`, `FileName == malloc(...)`, `FilePublicKey == malloc(...)`), leaking heap memory on every verification without assigning pointers.
- **Unmistakably Author-Written Conceptual & Math Blunders (Visually Verified)**:
  - **p. 49**: *"Breaking RSA would imply solving an NP-complete problem in polynomial time which is believed by many mathematicians to be impossible [10]."* (Integer factorization is not known to be NP-complete.)
  - **p. 48**: Computing 336h -> 1h latency drop as *"more than a 3000% decrease"* (mathematically impossible >100% decrease).
  - **p. 39**: Text states certificate data *"is encrypted with the public key of an entity called a certifying authority (CA)"* — contradicting Figure 12 (`CA = CA's private key`) immediately below.
- **Stylometry**: Pure US English (`organization` 4, `center` 6, `program` 11, `check` 163, `acknowledgment` 1; `cannot` 1 / `can not` 0); visually confirmed `"pubic key"` (p. 32), `"Department of Electric Engineering"` (p. 2), `"Three Phase Session Key Exchange Protoco"` (p. 4), `"Futhermore"` (7), `"carholder"` (3), `"cryptographical"` (8), `"the value that was send"`, `"These exchanges are showed"`, `"a overview"`.

### 1.3 Final Score (`+13`, Group 3)
- `A = 20` (`10 + 10`), `B = 14` (`crypto 3, prob 0, ecash 7, p2p 0, cpp 4`), `C = 0` (`utc 0, style 0, opsec 0`) -> **`Pos = +34`**.
- `Neg = -21`: `-8` (verified Microsoft 2008–2010 non-vanisher + Veraxiom founder), `-6` (visually confirmed `== malloc` x2 + RSA-NP-complete + `3000% decrease` + CA key confusion), `-7` (pure US + bilingual transfer & high typo density).

---

## Candidate 2: Zheng Yang (`Pos +45 / Neg -15 = Net +30`, Group 3)

### 2.1 Verified Biographical & Post-MIT Status
- **Identity & Origin**: Male (*"proud of their son"*, p. 3), **verified birth year `1973`** (`Yang, Zheng, 1973-`), married to **Shuyi** (p. 3). MIT S.M. EECS June 1999 (`zheng.lcs.mit.edu` on **p. 23**, `zyang@mit.edu` on **p. 24**), Programming Methodology Group under **Prof. Barbara Liskov** & **Miguel Castro** (cited in Castro's 2001 MIT-LCS-TR-817 PhD thesis). Uses `.cn`, `.edu.cn`, `pku.edu.cn` (11 total occurrences; `www.pku.edu.cn` specifically **4** times), and `tsinghua` (2) as default DNS examples, writing `".edu.cn, for examples, is for educational institutions in the China."` (p. 14).
- **Post-1999 Status & Homonym Check**: Remains genuinely unresolved in public records (`missing = 0`, `c_opsec = 10`). Note: `zheng_yang/eprint.html` contains 31 unique papers spanning **2004–2026**, where `2004/050` and `2004/142` are substring noise and **`2011/050–2026/1517`** belong to the homonym Prof. Zheng Yang (PhD 2013 Bochum / Southwest Univ. / SUTD), NOT our 1973-born subject.

### 2.2 Technical & Stylometric Forensics (100% Visually Verified)
- **Technical Scope**: Competent Unix/DEC Alpha OSF/1 systems implementation of BFT-DNS integrating Miguel Castro's pre-built PBFT replication library with TIS/DNSSEC (RSA-512 `e=3`), incremental AdHash/MD5 state digests, copy-on-write checkpoints, and session-key caching; explicitly omits view change, failure recovery, packet retransmission, and multi-threading (p. 85). Zero Windows/Win32, zero ECC/custom crypto, zero e-cash/economics, zero probability/Feller.
- **Severe, Pervasive Mainland Chinese L1 Transfer (Visually Verified in Ink)**: Survives across virtually every page of the 91-page thesis **even after four proofreaders** (Liskov, Castro, Chandrasekhar Boyapati, and ChonChon, p. 3):
  - p. 2 (Abstract): `"This DNS also support secure dynamic update operations."`
  - p. 14: `".edu.cn, for examples, is for educational institutions in the China."`
  - p. 61: `"We uses an incremental collision-resistant one-way hash functions called AdHash"`
  - p. 83–85 (Conclusion): `"everyone who need it"`, `"interact each other"`, `"serious damages"`, `"the final answer it got thought an authentication chain"`, `"In both case"`, `"Our new designed BFT-DNS"`, `"We shows"`, `"much works is left to be done"`, `"in our BFT-DNS, This will affect"`.
- **Spelling**: Pure US English (`analyze*` 11 vs 1 random typo `analyses` p. 83; `behavior` 4, `favorite` 4, `organization*` 12 [`organization` 4], `optimiz*` 6 [`optimize` 1], `synchronize` 3, `center` 2, `Acknowledgments` 1). `cannot`: 15 / `can not`: 0.

### 2.3 Final Score (`+30`, Group 3 — Symmetric Split Aligned with Ellis Chi)
- `A = 18` (`10 + 8`), `B = 17` (`crypto 6, prob 0, ecash 0, p2p 6, cpp 5`), `C = 10` (`utc 0, style 0, opsec 10`) -> **`Pos = +45`**.
- `Neg = -15`: **`-10`** (severe Mainland Chinese L1 grammatical transfer surviving 4 proofreaders), **`-3`** (pure US spelling), **`-2`** (pure Unix/DEC Alpha OSF/1 environment).

---

## Candidate 3: Daniel Evans Stine (`Pos +38 / Neg -10 = Net +28`, Group 3)

### 3.1 Critic Agent #1 Breakthrough — Verified Non-Vanisher in Greater Boston Enterprise Java/DevOps
- **Identity & MIT Lineage**: Male (signed `"Daniel E Stine"`, p. 5), MIT S.B. & S.M. EECS June 1995 (undergraduate **Class of 1994**, estimated birth ~1972; thesis prepared at Charles Stark Draper Laboratory IR&D Project No. 521 under Dr. Richard E. Harper & Prof. Stephen A. Ward; copyright printed as `© 1995 Daniel E. Stine` on p. 1 and formally assigned to Draper Laboratory on p. 5).
- **Verified Post-1995 Career (Directly Archived Primary Sources)**:
  1. **MIT Kappa Sigma Gamma Pi Official Alumni & Careers Pages** (`stine_kappasigma_alumni.html`, `stine_kappasigma_careers.html`, `stine_kappasigma_family.html`): Lists **`Dan E Stine`**, **`Class of 1994`** (initials `DES`, ID `1994_12`, big brother `CBR_1992` Clifford Bruce Rotenberg), current role: **`Platform Manager at CCC`**.
  2. **Copyright Clearance Center (CCC, Danvers/Boston MA — UTC-5)**: Corporate/conference records (`slideshare.net`, `theorg.com`) confirm **Dan Stine** as **Principal Software Architect / Director of Platform Engineering at Copyright Clearance Center since ~2009** (previously Nevo Technologies & HP), delivering public talks including **Jenkins User Conference Boston (June 2014)** (*"Jenkins and Chef: Infrastructure CI and Automated Deployment"*).
  3. **Public GitHub Profile (`stine_github_user.json` & `stine_github_repos.json`)**: `github.com/dstine` (`Dan Stine`, `location: Boston, MA`, account created **`2011-02-23T20:23:42Z`**, 39 public repositories) — language breakdown across all 39 repos is **Java (11), Python (3), Groovy (3), HCL (3), Ruby (2), Go (2), JavaScript (2), Shell (2), PureBasic (1)** with **ZERO C/C++ repositories** (focused on Chef, AWS CloudWatch, Deeplearning4j, Alexa Skills).

### 3.2 Technical & Stylometric Forensics (Corrected Counts & Visual Verification)
- **Technical Scope**: Compiled MS-DOS 6.2 executables via **Borland Turbo C++ 4.0 (`BCC`)** on a Compaq 386/33 (pp. 91–94), **but the thesis contains ZERO printed lines of C source code** (only pseudocode pp. 46–47, `MAKE`/`BCC` console output pp. 92–93, and a 32-bit hex inverse table pp. 95–96) and zero Athena handles. Despite the title *"Digital signatures for a Byzantine resilient computer system"*, Section 4.1.3–4.1.5 (pp. 38–39, visually verified) implements a **non-cryptographic 32-bit additive checksum multiplied by an odd 32-bit integer mod $2^{32}$** for Draper aerospace flight-control hardware over 19,200 bps RS-232 — intentionally non-adversarial against malicious attackers. Zero ECC/real crypto, zero internet P2P, zero e-cash/economics, zero probability/Feller.
- **Stylometry (Corrected Exact Token Counts)**:
  - Clean, disciplined native American English overall, with only **2 minor printed typos** visually verified (`"modular multiplication of with the signature"` p. 38; `"existence of a error"` p. 65).
  - **`amongst` (2) vs `among` (1)**: Visually verified `amongst` on p. 22 & p. 93 vs `among` once on p. 68 (prefers `amongst` 2:1!).
  - **Otherwise Pure US Spelling**: `neighbor*` (36), `behavior` (10), `synchronize*` (178 total: 13 verb forms + 165 `synchronization*`), `analyzer` (4 — hardware noun *logic analyzer*), `favorably` (1), `gray` (1), `utilized` (1), `realized` (1), `Acknowledgments` (1); zero British `-our`/`-ise`/`-re` forms. `cannot`: 6 / `can not`: 0.

### 3.3 Final Score (`+28`, Group 3 — Double-Count Removed, Non-Vanisher Deduction Applied)
- `A = 20` (`a_cohort=10`, `a_tz=10` confirmed Boston/Danvers MA UTC-5), `B = 10` (`crypto 2, prob 0, ecash 0, p2p 4, cpp 4`), `C = 8` (`utc 0, style 6, opsec 2` public GitHub/SlideShare/CCC/Kappa Sigma) -> **`Pos = +38`**.
- `Neg = -10`: **`-7`** (verified non-vanisher: Principal Software Architect / Platform Manager at Copyright Clearance Center since ~2009 + public GitHub `dstine` in enterprise Java/Chef/DevOps with zero C/C++ repos + public conference talks; invalid `-3` hardware double-count removed), **`-3`** (pure US spelling across 98 pages, symmetric with Burstein/Hall).

---

## Candidate 4: Shih-Yu Wang (`Pos +35 / Neg -15 = Net +20`, Group 3)

### 4.1 Verified Biographical & Post-MIT Status (`Missing = 0` Strictly Preserved)
- **Identity**: **Verified birth year `1976`** (`Wang, Shih-Yu, 1976-`), MIT S.B. & M.Eng. EECS May/June 1999 under **Dr. Amar Gupta** (MIT Sloan PROFIT Initiative; Section 6.5 pitches **Cheqvision Technologies**, citing Figueroa's `"briefcase"` protocol & Shiu-Chung Au's diagram p. 164).
- **External Profiles (Disambiguated & NOT Deducted)**:
  - A **Shih-Yu Wang** with an MIT Sloan MBA worked at **PRTM** and **Bain & Company** (co-authoring Bain's 2017 *Restoring a Founder's Mentality Culture*), **but no indexed profile confirms undergraduate degree or 1999 EECS graduation**. Strictly adhering to `Missing = 0` (remediating Pass 1's rubric drift), **`c_opsec = 10` is preserved without silent deduction**.
  - A younger 2020s MIT CSAIL SuperUROP student **Shih-Yu "Leo" Wang** is a confirmed distinct homonym.

### 4.2 Technical & Stylometric Forensics (Full 174 Pages Audited, Visually Verified)
- **Complete 174-Page Audit (including pp. 31–128 & pp. 169–174)**: Confirms **zero lines of source code**, zero cryptographic engineering, zero P2P/BFT, and zero probability/mathematics — purely a commercial banking/management survey of US check clearing, MICR, ECP, ACH, cards, home banking, G10 & Thailand payment systems, OCR vendor brochures, and Cheqvision's business case.
- **Affirmative Elementary Crypto Blunders (Visually Verified)**:
  - Paraphrases RSA FAQ 1998 in 2 paragraphs (pp. 139–140), defines digital signatures as encrypting the raw message with the private key without hashing, and misspells MIT's own iconic authentication protocol Kerberos as **`"Koboros"`** (p. 161 fn. 113 — directly beneath `Kerberos™` copied from USC ISI NetCheque!) and **`"Kerboros"`** (p. 174).
- **Stylometry (Visually Verified)**: Pure US English (`check` 767, `program` 28, `organization` 21, `gray` 8, `center` 7, `canceled` 6, `color` 6; `cannot` 2 / `can not` 1 on p. 101; `Acknowledgement` p. 7) with severe grammar/typo density across all chapters: `"the amount of the of the transaction"` (p. 131), `"one of the most promising project"` (p. 82), `"in the recent years"` & `"to cope of this economical boom"` (p. 118), `"ninty-five"`, `"machinary"`, `"Assocaition"`, `"Novermber 2 3rd"`, `"subjugated to fatigue"`, `"BacTec"`, `"DocuSacn"`, `"reasonble"` (p. 154), `"Cannon"`, `"Data Archieval and Retrival"`, `"Chacarter"` (p. 155), `"CheckSafe is an imagining system"`, `"Window 3.1"`.

### 4.3 Final Score (`+20`, Group 3 — Double-Count & Unconfirmed-Lead Penalty Removed)
- `A = 18` (`10 + 8`), `B = 7` (`crypto 0, prob 0, ecash 7, p2p 0, cpp 0`), `C = 10` (`utc 0, style 0, opsec 10`) -> **`Pos = +35`**.
- `Neg = -15`: **`-5`** (affirmative elementary crypto errors: `Koboros`/`Kerboros` + no-hash digital signature; double-counted missing-code penalty removed), **`-10`** (severe non-native grammar & careless typo density across 174 pages + pure US spelling).
