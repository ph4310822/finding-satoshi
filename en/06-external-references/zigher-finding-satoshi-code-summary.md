# Zigher Research "Finding Satoshi" Work Summary (Focus: `#code` Source Code & Build Forensics Module)

- **Source URL**: https://satoshi.zigher.xyz/#code (Main site: https://satoshi.zigher.xyz/)
- **Version & Date**: `Edition 20 · 28 Dec 2026` (Prose model: `Unified Champion v27`; Code model: `v34 / v35 Framework-Blind & Full-50`)
- **Compiled Date**: 2026-12-29
- **Core Conclusion**: Among **20,798** pre-2009 public archive authors (Waves 1–21) and **305** deduplicated non-Satoshi pre-2009 C/C++ codebases (307 total including the Bitcoin Nov 2008 pre-release and Jan 2009 `0.1.0`), **0 candidates reached the decision threshold (all ABSTAIN)**; a global-scale search for 17 rare Bitcoin 0.1.0 macros/idioms (~1,007 pre-2009 codebases + GitHub + Debian + tutorial sites + Usenet) likewise yielded **0 non-Bitcoin origin hits**.

---

## 1. Overall Project Positioning & Scale

Zigher Research's "Finding Satoshi" is a cross-modal attribution research platform centered on the core principles of **strict confound control (confound-controlled), low false alarms (zero-FA calibrated), and reproducible auditing**, covering two main tracks and an accompanying diagnostic suite:

1. **Prose Stylometry (`01 / The comparison` · `Unified Champion v27`)**: Compares Satoshi Nakamoto's emails and forum posts (deliberately not relying solely on the formal whitepaper to avoid register confounding) against **20,798** pre-2009 Usenet/mailing-list/forum authors (18 feature views `V0–V18`, with `V8` line-wrapping formatting weight zeroed out to eliminate interference from legacy 68-column email client auto-wrapping).
2. **Source Code Style & Build Artifact Forensics (`02 / Source code` · `#code`)**: Conducts coding DNA comparison across **305 strictly deduplicated pre-2009 C/C++ repositories**, MFC vs. wxWidgets framework-stripping experiments, web-wide scans for rare macros/idioms, cross-project same-author benchmark validation on 25 pairs, cross-modal code comment bridge audits, and 6 independently reproduced binary/PGP/PDF build forensics investigations.
3. **Methodological Boundaries & Control Experiments (`03–09`)**: Includes 11 unsolved cryptographic pseudonyms, 8 known real-identity controls, a review of 12 prominent Satoshi suspects, the Saberhagen/Sarang formal-specification register confounding case study, and 10 "Confound X-Ray" diagnostics.

---

## 2. Deep Dive into the `#code` Module (Overview of 7 Sub-tabs)

### 2.1 Corpus Scale & Bitcoin 0.1.0 Coding DNA

- **Codebase Scale**: 307 repositories in total (removing 7 duplicate tags from v33, enabling cross-repo SHA-256 deduplication protection, and excluding 3 high-overlap fork/version controls: `TightVNC 1.3.9`, `StrongDC++ 2.21`, `eMule 0.49b`):
  - Reference Baseline: **Bitcoin Nov 2008 pre-release** (4 files) + **Bitcoin 0.1.0 Jan 2009** (22 clean files, 12,209 LOC)
  - Non-Satoshi pre-2009 repositories: **305** (by category: `Win/MFC/wx 67`, `P2P/Net 36`, `Boost 20`, `Crypto/Unix 36`, `Games/Sys 146`; directory breakdown: `systems c cpp 115`, `windows mfc wx 67`, `p2p net cpp 36`, `crypto unix c 36`, `game gfx cpp 31`, `boost modern cpp 20`)
- **Measured Coding Features of Bitcoin 0.1.0**:
  - Naming & Layout: True Hungarian `24.9%`, `m_/kLOC` `23.9`, Allman braces `82.3%`, Tab indentation `0.0%`, 4-space indentation `99.2%`, `if( x )` inner spacing `0.0%`, `//` comment share `99.0%`, left-leaning pointer (`T* p`) `91.1%`, `printf / kLOC` `18.0`, `snake_case` identifiers `5.1%`.
  - Framework-agnostic pure typing micro-habits: `T& x` left-leaning reference `99.6%`, `const T` `91.3%`, `} else` same-line `0.0%`, `goto/kLOC` `0.0`, explicit `std::` `12.5%`, postfix `i++` `86.4%`, `#pragma once` `0.0%`.

### 2.2 `2D Map (307 Repos)` & `Compare Any Two`: Baseline Top-3 and the "Windows MFC Dialect Trap"

- **Baseline 30-Feature S-Norm Rankings (305 Non-Satoshi Repositories)**:
  1. **#1 Password Safe 3.15** · Rony Shapiro / Schneier (MFC Crypto): `+2.249` (`+2.25`)
  2. **#2 Shareaza 2.0** · Michael Stokes (MFC): `+2.206` (`+2.21`)
  3. **#3 KeePass 1.14** · Dominik Reichl (MFC Crypto): `+2.179` (`+2.18`)
  - Other notable project references: `#4 Eraser 5.82 (+2.162)`, `#5 WinMerge MFC (+2.045)`, `#6 eMule 0.29c (+2.028)`, `#11 TortoiseGit (+1.888)`, `#13 MPC-HC (+1.797)`, `#14 Gnucleus 0.9.1b (+1.794)`, `#20 BOINC wxWidgets (+1.677)`, `#23 FileZilla 3.1.6 wx (+1.534)`, `#29 aMule wx (+1.408)`, `#33 FileZilla 2.2.4 MFC (+1.351)`, `#46 Paul Le Roux E4M 1999 (+1.084)`, `#68 Wei Dai Crypto++`, `#77 Jason Rohrer MUTE wx (+0.713)`, `#128 Hal Finney RPOW`, `#203 Adam Back Hashcash`.
- **Decision Result**: The lead margin of #1 over #2 is only `+0.043`, far below the calibrated `0%-FA` threshold of `1.888` → **Strict ABSTAIN**.
- **Core Finding (Windows MFC P2P Dialect Trap)**: The top candidates are uniformly Microsoft MFC applications, reflecting a **shared 1990s–2000s MSVC/MFC programming dialect** rather than evidence of a single common author.

### 2.3 `MFC vs. wx ★` (`#mfcwx` — Edition 20 Core Breakthrough: `v35` Two-Layer Stripping Experiment)

This is the most critical methodological breakthrough in Edition 20, directly dissecting "why Bitcoin is written using wxWidgets, yet its code similarity aligns entirely with MFC projects":

1. **Ecosystem Clustering Differences (305-Repository Baseline)**:
   - **Microsoft MFC (N=13)**: Median rank `#11` (median score `+1.89`, **10/13 in Top-20**)
   - **wxWidgets Applications (N=18)**: Median rank `#51.5` (median score `+1.05`, only `1/18` in Top-20, namely `#20 BOINC`)
   - **Other Win32/WTL (N=36)**: Median rank `#77` (`+0.75`)
2. **Same-Author Cross-Framework Rewrite Control: Tim Kosse (`FileZilla 2.2.4 MFC` ↔ `FileZilla 3.1.6 wxWidgets`)**:
   - Against Bitcoin 0.1.0: `FileZilla 2` ranks `#33` (`+1.351`), and `FileZilla 3` ranks `#23` (`+1.534`).
   - Compared against each other: `FZ2 → FZ3` ranks `#2/304` (`+2.799`), `FZ3 → FZ2` ranks `#1/304` (`+2.787`); under `v35 Pure Framework-Blind`, this surges to **`+3.16 / +3.21`**.
   - **Implications**: On one hand, this proves that GUI frameworks significantly skew raw code similarity; on the other hand, it shows that Satoshi Nakamoto wrote wxWidgets code with a heavy MFC dialect, pointing to an **early MSVC 6.0 / MFC working background**, though this cannot point to any specific MFC author.
3. **`v35` Model Upgrade & Two-Layer Stripping Results**:
   - Added 20 framework-agnostic personal typing micro-habits + identifier-only syntactic 3-grams.
   - Across **21 real single authors × bidirectional = 42 cross-project trials**:
     - `v34 Baseline`: Top-1 `23/42`, Top-3 `30/42 (71.4%)`, MRR `0.647`
     - `v35 Pure Framework-Blind` (pure framework-stripped version): Top-1 `25/42`, Top-3 `33/42 (78.6%)`, MRR `0.700`
     - `v35 Full-50` (including naming conventions): Top-1 `26/42 (61.9%)`, Top-3 `34/42 (81.0%)`, MRR `0.715`
   - **Two-Layer Comparison Against Bitcoin 0.1.0 (The MFC Wall Vanishes Instantly)**:
     - **Including MFC Naming (`v35 Full-50`)**: **8/10 in the Top-10 are MFC** (MFC median `#7.0`: `#1 Password Safe +2.227`, `#2 KeePass1 +2.188`, `#3 Eraser +2.146`, `#4 Shareaza +2.143`, `#5 WinMerge +2.099`, `#6 MPC-HC +1.980`, `#7 eMule +1.958`, `#8 GDAL +1.942`, `#9 TortoiseGit +1.917`, `#10 AbiWord +1.917`; Lead `+0.039` → ABSTAIN).
     - **Stripping Hungarian/MFC Naming (`v35 Pure Framework-Blind`)**: The MFC median plunges to **`#50.0` (only 1/10 in the Top-10, on par with the wxWidgets median of `#46.5`)**, and the Top-10 shifts across the board to 2000s STL/Boost/3D C++ projects: `#1 Celestia (+1.977)`, `#2 Stellarium (+1.913)`, `#3 OpenSceneGraph (+1.793)`, `#4 qBittorrent (+1.709)`, `#5 MPC-HC MFC (+1.697)`, `#6 MongoDB 2008 (+1.696)`, `#7 FileZilla3 wx (+1.685)`, `#8 FreeOrion Boost (+1.676)`, `#9 Boost ProgramOptions (+1.579)`, `#10 POCO (+1.566)` (Lead `+0.064` → ABSTAIN).

### 2.4 `Rare Idioms ★` (`#idioms` — Rare Idioms and Global 17-Macro Scan)

- **305-Repository Deep Audit**:
  - `vch[A-Z]` (byte-vector prefix, `220×` in Bitcoin): **0 / 305**
  - `CRITICAL_BLOCK(` (lock macro, `89×` in Bitcoin): **0 / 305**
  - `#define loop` (`1×` in Bitcoin): **0 / 305**
  - `strprintf(` (formatting helper function, `58×` in Bitcoin): **1 / 305** (only `Smartmontools CPP`, `14×`, S-Norm `-0.99`)
  - Additional counts: `cs_` lock prefix (`34/305`, Bitcoin `129×`), `foreach/BOOST_FOREACH` (`19/305`, Bitcoin `99×`), `0% Tabs + Allman ≥70%` (`41/305`).
- **Global 17-Macro Scan Across Six Sources (from `util.h` & `serialize.h`, validated with positive controls)**:
  1. **522 strictly pre-2009-01-01 Debian Lenny upstream source packages** (182 SourceForge C++ + 340 wxWidgets/Boost/BDB/OpenSSL, 94,274 files / 991.8 MB) → **0 / 522**;
  2. **252 pre-2009 Windows C++ SourceForge source packages** (33,756 files / 360.7 MB) + 7 classic Win32/MFC projects recommended by community member `0xPurp` (TrueCrypt 6.1a, Password Safe 3.15, VirtualDub 1.8.8, Eraser 5.82, TightVNC 1.3.9, StrongDC++ 2.21, eMule 0.49b; totaling 781 packages = 131,263 files / 1.38 GB; ~**1,007** deduplicated pre-2009 independent codebases) → **0 hits across all 15 custom lock/serialization/byte-vector macros** (only 2 generic single-item hits: `strprintf` in `smartmontools` and the generic Win32 `OutputDebugStringF` in `axpipe 2002`);
  3. **20,798 pre-2009 Usenet authors** (including 324,442 Wave-21 `comp.lang.c` / GCC / Windows / PGP messages) → **0 / 17**;
  4. **Authenticated GitHub Code Search** (excluding cryptocurrency and seeder derivative repositories) → **0 hits** for all custom lock/serialization/`vch` macros (only generic `OutputDebugStringF` and 52 non-crypto `#define loop for (;;)` occurrences);
  5. **Debian Code Search (~30,000 packages)** → **0 packages**;
  6. **Pre-2009 Windows/MFC tutorial sites (CodeProject, CodeGuru, Dr. Dobb's)** → **0 non-Bitcoin origins** across `CRITICAL_BLOCK` / `CCriticalBlock` / `IMPLEMENT_SERIALIZE` / `UBEGIN` / `vch[A-Z]`.

### 2.5 `Build Forensics ★` (6 Independently Reproduced and Audited Build/Binary/Document Forensic Findings)

All artifacts were independently reproduced from `bitcoin-0.1.0.tgz` (SHA-256 `ce9da46516e3042741224a7f9061e3181a5a4d17abba72b6e82922af3753d756`) and public archives:

1. **Custom Stripped-Down OpenSSL 0.9.8h DLL (`libeay32.dll`)**:
   - Timestamp: `2008-08-28` (64 days before the whitepaper release), `buildinf.h` (`01:18:38`) → PE Export (`01:23:08`) → PE COFF (`01:23:15 UTC`), a 277-second custom MinGW32 build.
   - Symmetric ciphers (AES/DES/RC4/BF, etc.), RSA, DH, SSL2/3, and Kerberos were stripped out, retaining only ECDSA/SHA/Bignum; however, it was not stripped of symbols (retaining 12,959 COFF symbols) and was packaged alongside `mingwm10.dll` (`2007-08-03`).
2. **OpenPGP Key (`satoshinakamoto.asc`)**:
   - Created on `2008-10-30 18:19:19 UTC` (23 hours and 50 minutes before the whitepaper release email), using `GnuPG v1.4.7 (MingW32)` (an older March 2007 Windows binary, even though 1.4.9 had been released in March 2008). The DSA-1024 primary key and ElGamal-2048 subkey share the same creation timestamp.
3. **Windows Client (archive labeled `0.1.0` actually contains `0.1.1 Alpha`) and Subsequent Versions**:
   - Internal `VERSION = 101`; PE `.rsrc` compiled at `2009-01-10 23:08:02 UTC`, COFF linked at `23:16:00 UTC` (`wxWidgets 2.8.9 Debug`).
   - `0.1.3` link timestamp is `2009-01-12 05:20:24 UTC` (showing there was no narrow, fixed UTC compilation schedule window).
   - `src/readme.txt` mixes MSVC 6.0 SP6 and MinGW GCC 3.4.5, with all dependency paths placed at the disk root (`\wxWidgets`, `\OpenSSL`, `\DB`, `\Boost`).
   - **Correction Audit**: The recurring `GCC 4.3.3-5ubuntu4` comment section in Linux `0.2.0` and `0.3.19` comes from statically linked Ubuntu `libdb_cxx` and cannot be treated as a fingerprint of Satoshi Nakamoto's sole development machine.
4. **wxFormBuilder UI Blueprint (`src/uiproject.fbp`, wxFormBuilder v1.9)**:
   - 16 dialogs in total, including **7 disabled built-in Marketplace and Online Poker UIs**: `CProductsDialogBase`, `CEditProductDialogBase`, `CViewProductDialogBase`, `CViewOrderDialogBase`, `CEditReviewDialogBase`, `CPokerLobbyDialogBase`, `CPokerDialogBase`.
   - Hardcoded Windows classic gray background RGB `(240,240,240)` and Tahoma font overrides.
5. **Whitepaper PDF Metadata, `d:\tmp` `/ID` Crack Reproduction, and Font Fingerprints (`bitcoin.pdf`, `2009-03-24 11:33:15 -06:00`)**:
   - Exported from OpenOffice.org 2.4 Writer, US Letter paper, `en-GB` language tag, with timezone offsets changing sequentially across the three draft versions (`-07:00` → `-08:00` → `-06:00`); embedded fonts reproduce the WizSec/COPA findings (Times New Roman/Arial v3.00 from Windows XP SP2/SP3 + Century Schoolbook Bold v2.35 from MS Office + OpenSymbol v1.10).
   - **Independent local 128/128-bit reproduction** of Conor Grogan's (2026-12-27) crack of Sergio Demian Lerner's 2014 MD5 `/ID` puzzle: `MD5 /ID = CA1B0A44BD542453BEF918FFCD46DC04` ← `file:///d:/tmp/sv32m.tmp/sv33g.tmp` (tick 13 of a 64 Hz clock = 203 ms, zero username leakage).
   - Caveat: The 3 shared 1/64s ticks in the `0.1.0` and `0.1.3` RAR directories cannot by themselves prove a single unique physical machine.
6. **Audit of 4 CryptoNote Whitepaper PDFs (v1.0 & v2.0)**:
   - Reveals two distinct 2014 Windows W32TeX + Acrobat Pro signed re-releases (Group A in May/July: TeX Live 2013 + Acrobat 11 + Key A; Group B in August–October: downgraded to TeX Live 2012 + Acrobat 9 + Key B, yet reusing the same custom certificate serial number and signature second-of-minute, deleting 7 v1 citations, and embedding signed hidden tooltips on pages 18/20). Also points out that TeX automatically widens inter-sentence spacing (~1.51×), making it methodologically invalid to compare "double spaces after periods" between a TeX PDF and an OpenOffice PDF.

### 2.6 `Cross-Project (25 Pairs)`: Cross-Project Same-Author Benchmark Validation

- After stripping all copied files, porting filters, vendored libraries, and license headers, **21 genuine single-author pairs (42 bidirectional trials) + 4 team controls** (Tcpdump, Apache Core, NLnet Labs, Tcl/Tk) were tested:
  - **21 single-author pairs (42 trials)**: under `v34`, `23/42` Top-1 and `30/42` Top-3 (`v35 Full-50` rises to `26/42` Top-1 and `34/42 = 81.0%` Top-3).
  - **Strict threshold pass rate**: at Bitcoin's actual `0%-FA` threshold (`1.888`), only **1/42** passes (D. Richard Hipp: `Fossil → SQLite`, Lead `+2.568` / S-Norm `+5.10`); at the exploratory cross-project threshold (`0.890`), `11/42` pass.
  - **Counterexamples (the same author can also rank very low)**: Daniel Stenberg (`curl ↔ libssh2` ranked `#83/#86`), Nikos Mavrogiannopoulos (`GnuTLS ↔ libmcrypt` ranked `#48/#55`), Nick Mathewson (`Tor ↔ libevent` ranked `#39/#48`).
  - **Core methodological conclusion**: **Code attribution abstention (ABSTAIN) must never be used to rule out an author.**

### 2.7 `Bitcoin 0.1.0 & Comments`: Pure Code-Comment Cross-Modal Bridging and Honest Disclosure

- After stripping license headers and 8-gram overlaps, pure English code comments from 297 repositories are projected directly into the 21,083-author text pool:
  - Both Bitcoin `Jan09` and `Nov08` comments rank `#1 / 21,083` on the email baseline (`+0.48` / `+2.74`); Werner Koch (3 C repositories), Vadim Zeitlin (wxWidgets), Eran Ifrah (CodeLite), and Jari Sundell (`rakshasa/libtorrent`, `+2.29`, though using `0%` Allman braces vs. Satoshi Nakamoto's `82%`) all also hit `#1`.
- **Independent Audit Disclosure (Honest Downgrade)**: `Jan09` and `Nov08` comments share `55.5%` of Nov08 8-grams; once lines in `Jan09` touching Nov08 8-grams are removed, Satoshi Nakamoto's ranking on the email anchor drops from `#1` to `#155` (whereas equal-length random subsets remain `#1` in `30/32` runs), and the forum anchor never ranks `#1`. Therefore, single-query code-comment scores serve **for descriptive reference only**, and the dual-query text thresholds do not apply.

---

## III. Quick Overview of Key Findings from Remaining Core Modules (Text, Suspects, and Methodological Diagnostics)

1. **Network-Wide Ranking of 20,798 Pre-2009 Text Authors (`#rankings` · `v27`)**:
   - Thresholds: Review `4.5651`, High (`@1%`) `7.1276`, Strict Zero False Positive (`@0%`) `9.427`.
   - **Main Pool (W1–W21, 20,798 authors)**: `#1 Andy F.` (Wave-4 Economics, Combined `+0.849` / Pure `+1.389` / Lead `+0.5581`), `#2 Dr Tormento (+0.291)`, `#3 Nicolas Capens (-0.017)` → all far below the thresholds, **ABSTAIN**.
   - **Wave-21 Dedicated Pool (C/GCC/Win/PGP, 1,129 authors)**: `#1 Archive profile 07` (`comp.lang.c`, Combined `+2.808` / Pure `+3.052` / Lead `+2.3956`) → still **ABSTAIN**.
2. **Known Suspects and Controls (`#mini`)**:
   - **12 Known Suspects**: Michael Stokes (Shareaza `#2/305` is an MFC trap; text `#1,944`), Kevin Hearn (closed-source modern C++ CRTP/variant; web text `#736`, forum `#49`), Hal Finney (RPOW `#128/305`), Nick Szabo (self-controlled blog `#1/497 +6.468`, against Satoshi Nakamoto `#351–#383/500`, timezone trough opposite to Satoshi Nakamoto), Paul Le Roux (E4M `#46/305`, comments `#8,834`, Philippines UTC+8), Wei Dai (Crypto++ `#68/305`), Adam Back (Hashcash `#203/305`), Len Sassaman (never entered Top-10 across 41 searches), Craig Wright (2024 UK High Court COPA ruling), Jack Dorsey / Ari Juels / Sergey Nazarov (no pre-2009 C++ or long-form informal prose corpus, cannot be screened).
   - **11 Unresolved Pseudonyms** (`jrandom`, `Cobra`, `Nicolas van Saberhagen`, `Sunny King`, `Ignotus Peverell`, `Tom Elvis Jedusor`, `thankful_for_today`, `ZmnSCPxj`, `ArtForz`, `NewLibertyStandard`, `The Madhatter`): all ABSTAIN on `v27`.
   - **8 Ground-Truth Controls**: `Pr0duct Cypher → Mike Ingle (+9.84)`, `BCNext → Come-from-Beyond (#1)`, `slush (#1)`, `coblee (#1)`, `Gavin Andresen (#1)`, `cdecker (#2)`, `fluffypony (#131)`, etc., demonstrating both the model's effectiveness and its blind spots.
3. **Register Confounding and Blind Spots (`#sarang`, `05 / Scope`, `09 / Diagnostics`)**:
   - **Formal Specification Confounding (Sarang Case)**: After adding 6 non-Sarang formal cryptographic specifications into the forum corpus pool, the `Saberhagen → Sarang` lead score plummeted by **-89.4%** (`+4.54 → +0.48`); upon switching to informal prose, it dropped to `#25/4,578`, while the real Sarang still self-matched at `#2`. This proves that formal whitepapers strongly pull scores by `+4.3~+6.6` toward any formal specification.
   - **Cross-Decade Drift Blind Spot**: Replaying 21 real authors spanning 6–15 years in the live full archive pool, only `4/21 (19.0%)` passed the high threshold (`13/21` Top-1, 0 false positives)—roughly **70–81% of real authors fall into the abstention zone due to era and platform migration**.
   - **2025–2026 AI/LLM GitHub Contamination Safeguard**: Strictly restricted to `created:<2023-01-01`, stripping 112 AI/Claude tags and template boilerplate from modern PRs.

---

## IV. Direct Insights and Cross-Checks for Existing Research in This Repository

1. **Cross-validates multiple conclusions in our [02-p2p-candidates/](../02-p2p-candidates) and [04-pre2008-oss-and-stylometry/](../04-pre2008-oss-and-stylometry)**:
   - We had previously ruled out Michael Stokes (Shareaza MFC stack and timezone/birth-year conflicts) and excluded public projects such as eMule/aMule/FileZilla/BOINC/Gnucleus; Zigher's 305-repo `v35` two-tier decomposition and network-wide scan of 17 macros quantified "MFC similarity is merely shared dialect, and rare macros have zero external occurrences network-wide" to the highest level of rigor.
2. **Key Methodological Constraints for Subsequent Research**:
   - **Non-matches in code or stylometry must NOT be used as proof of exclusion** (cross-project code `1/42` passing the strict threshold, cross-decade text `19%` passing the strict threshold).
   - **One must distinguish "framework naming dialect" from "pure typing micro-habits"** (MFC naming pulls almost every old-school Windows C++ application into the Top-10).
   - **Formal texts such as whitepapers must not be mixed directly into forum/email style comparisons**, and inter-sentence spacing in TeX-typeset PDFs must not be compared against double spaces in OpenOffice PDFs.
   - **Blind spots outside public repositories still remain**: closed-source commercial C++ projects, lurkers with `<1,500` words, unscraped regional forums, and deliberate disguise/cross-decade stylistic drift.
