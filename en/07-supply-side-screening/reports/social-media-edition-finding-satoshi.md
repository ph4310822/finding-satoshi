# Finding Satoshi Nakamoto: A Real-World Puzzle Game

First things first: **our entire investigation — methodology, reproducible Python scripts, Fermi probability model, and all 19 forensic dossiers — is completely open-source on GitHub:**
👉 **https://github.com/ph4310822/finding-satoshi**
(Disclaimer: Strictly public archives only; zero private PII; zero claim or implication of Satoshi Nakamoto identity attribution.)

## 1. Foreword

For over a decade, public attempts to identify Satoshi Nakamoto followed two paths.

The first track is X / social-media celebrity speculation, recycling the same 20–30 famous cypherpunks:

- **Adam Back (Hashcash inventor)**: UK timezone offset, Unix/C + tab coding habits, high-visibility speaking persona, and repeated denials;
- **Hal Finney (first Bitcoin recipient)**: well-documented 2009 timeline (marathon / email interplay) and coding discrepancies fitting earliest collaborator/tester;
- **Nick Szabo (Bit Gold inventor)**: lacks verified independent Win32 C++98 systems record, unstable under strict blind stylometry, denies being Satoshi;
- **Wei Dai (b-money creator)**: 2008 emails show Satoshi had to be introduced to him via Adam Back; `Crypto++` uses tabs and `b-money` has only 23% double-spacing (vs. Satoshi's 96.1%);
- **Len Sassaman**: born 1980 (younger edge), Unix/C stack, explicitly denied by his widow;
- **Peter Todd**: age ~23 in 2008, multiple timeline and technical-history contradictions;
- **Craig Wright**: formally ruled a forger by the UK High Court in COPA v. Wright (2024).

The fatal flaw is **streetlight bias**: if Satoshi was not one of those 30 public figures, the answer was never in the pool.

The second track is Archive-First public code and mailing-list blind scanning. Zigher Research showed its power by cracking the 32-year-old pseudonym Pr0duct Cypher → Mike Ingle (summary: **https://github.com/ph4310822/finding-satoshi/blob/main/en/06-external-references/zigher-archive-first-pool-methodology-pr0duct-cypher.md** ).

Yet scaling that exact engine to **20,798** pre-2009 public authors, **99,426** cypherpunks/hashcash emails, and **~1,007** pre-2009 open-source C/C++ repositories returned a global **zero-hit (`ABSTAIN`)** — even Bitcoin's 15 custom macros had zero external open-source hits (summary: **https://github.com/ph4310822/finding-satoshi/blob/main/en/06-external-references/zigher-finding-satoshi-code-summary.md** ). Why? Because code scanning requires the true author to have published real-name open-source code or emails before 2008 — a dead end if Satoshi was a closed-source silent lurker.

## 2. A New Path: Hard Constraints × Probability Modeling

Instead of hunting downstream for public code, we pivoted to constraints that are hardest to fake:

- **Circadian biology (humans must sleep)**: 539 posts + 169 commits + emails reveal a rock-solid sleep trough in `05:00–10:59 UTC` (broadly `05–13 UTC`), ruling out East Asia/Australia and locking residence to North America through the UK (`UTC-8` to `UTC+0`).
- **Native-level English**: ~80,000 words switching effortlessly between terse academic prose and crisp engineering dialogue.
- **Rare interdisciplinary mastery**: deep command of cryptography + probability theory (citing Feller 1957) + monetary economics + distributed/systems engineering, centered on a `~1965–1978` cohort.

Our Conditional Probability Chain (Fermi model) across two independent paths converged cleanly:

- Path A (top-down from 80M Western native-English residents): median **90 people** (broad variant 270)
- Path B (bottom-up from 35K pre-2008 e-cash readers/lurkers): median **138 people**
- Both converge on the **low hundreds (100–300 people worldwide)**.

Multiplying just two empirically measured fingerprints (≥95% double-spacing `3.4%` × `0% Tab + Allman` `12%`) compresses natural expectation to **0.4–1.1 people** — while public code and email archives yield **0 hits**. **This mathematical inversion strongly suggests Satoshi never published in open-source pools and/or deliberately obscured identifying fingerprints.**

👉 Full probability model & derivation: **https://github.com/ph4310822/finding-satoshi/blob/main/en/01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md**

## 3. First Execution: From 5,669 Initial Candidates to 19 Full Profiles — Funnel, Scoring Process & Results

Rather than searching downstream for public code, we went upstream to the institutions training interdisciplinary cryptography/math/systems minds across **13 top Western universities (1990–2008)** (MIT incl. non-PhD `S.B./M.Eng.`, Cambridge, UC Berkeley, Stanford, CMU, ETH Zurich, Cornell, Oxford, UCL, Princeton, Toronto, NYU, UIUC), IACR venues, Putnam math winners, and industrial ECC/e-cash patents.

### 1. Four-Stage Funnel & Six-Dimension Scoring Process

- **Stage 1 Multi-Channel Pool Construction (5,669 unique persons)**: Merged and deduplicated public works across all four upstream channels, deliberately covering non-PhD MIT engineering theses and industrial patent blind spots.
- **Stages 2–3 Six-Dimension Scoring & Cleanup (5,669 → 444 priority pool → 36 primary audits)**: Scored and tiered candidates across six dimensions — (1) `1965–1978` core cohort fit; (2) Western `UTC-8..UTC+0` timezone compatibility; (3) cross-domain overlap across cryptography, probability, e-cash/monetary, and P2P/systems; (4) academic-vanishing / closed-industry pivot signal; (5) non-PhD engineering & C++/Windows indicators; (6) hard physical exclusions & homonym cleanup (e.g., verifying MIT developer Josh Cates passed away in 2004, removing namesake collisions).
- **Stage 4 & Primary Forensic Calibration (36 primary audits → 19 standardized 6-section bilingual dossiers `#01`–`#19`)**: Pulled primary PDFs, Git commit logs, IETF RFC revision histories, patents, Wayback snapshots, and RDAP domain records to recalibrate every candidate into four empirical tiers.

### 2. Tiered Shortlist & Calibrated Results from Round 1

- **Group 1A (Sole #1 Initial Composite Score, 1 person)**:
  - **Dr. Michael Gregory Szydlo (#01)**: Highest initial four-domain composite score (Harvard elliptic-curve Ph.D. + RSA Labs Merkle-tree authority + Aetna Windows GUI/C++ & \$4B mortgage-default models + US East UTC-5 + 2006–2011 frozen site) — yet primary deep-forensics exposed the decisive counter-signal detailed in Section 4.
- **Group 1B & 1B/2 Borderline (High-Fit Retained, 4 persons)**:
  - **Michael J. Wiener (#11)**: Waterloo non-PhD industrial crypto architect (Entrust PKI + Irdeto C/C++ white-box), Ottawa UTC-5; primary audit verified **`05–10 UTC = 1.1%` across 187 live replies**, plus 242,578 words with **0 unintentional doubled words, 100% `cannot`, 91.0% double-spacing, and authentic Canadian UK/US hybrid spelling**; placed in Group 1B in Round 1 due to unverified public P2P/e-cash and uninterrupted 2008–2011 blog cadence;
  - **Michael Harkavy (#12)**: CMU → UC Berkeley, all four domains (anonymous atomic e-cash + mechanism economics + fault-tolerant MPC + probability bounds); Wayback pins his Berkeley exit to 2000–2001 followed by **25 years of complete disappearance**, leaving zero primary counter-evidence;
  - **Jeffrey Robert Burstein (#10)**: Born 1975, MIT 1998 Ron Rivest M.Eng.; built `MicroMint` using native Win32 `NPMM32.DLL`, Windows Registry, and a local hard-drive wallet before exiting academia permanently;
  - **Dr. Bennet S. Yee (#02)**: 1996 *Anonymous Atomic Transactions* + cryptographic postage + 94%–100% double-spacing, recalibrated to 1B/2 after 393 Google NaCl commits and 38 blog posts jointly confirmed a 4–5h circadian phase shift.
- **Group 2 & 2/3 Borderline (High-Signal Vanishing Nodes & Watchlist, 11 persons)**: **Dr. Markus Stadler (#13**, 20 yrs Swiss closed hardware crypto, UTC+1), **Stefano D'Amiano (#15**, 30 yrs Wall Street silence post-EUROCRYPT '94–'95), **Kai Wei (#14**, *WhoPay* P2P public-key coins, non-native syntax in primary PDF), **Dr. Prashant Puniya (#16**, *What if We Are Stuck with SHA?* → FX options), **Dr. Chris Hall (#17**, Twofish co-designer → pure arithmetic geometry), **Dr. Daniel R. L. Brown (#05**, `secp256k1` editor, 39 IETF RFC events in 2008–2010), **Dr. Moses Liskov (#04**, MITRE), **Dr. Andrei Serjantov (#06**, 2005 HTML only 17.6% double-spacing), **Todd C. Parnell (#03)**, **Dr. Stuart Stubblebine (#18**, ~1961 cohort & active 2008 patent/litigation load), and **Dr. Sattam Al-Riyami (#19**, resolved via UNIDIR as Oman's Director of National Cyber Policy, hard UTC+4 deviation).
- **Group 3 (Empirically Down-Weighted, 3 persons)**: **Dr. Sean Rhea (#07)** (300 named 2009–2010 GoldenCheetah C++/Qt commits with four-way coding divergence), **Niels Ferguson (#08)** (same-day `2008-10-31` Skein SHA-3 submission + 4 papers + book + Microsoft), and **Dr. Jonathan Herzog (#09)** (explicitly omits C++ from 9 languages + 61 low-double-space blog posts).

👉 Grand Synthesis Report: **https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md**

👉 All 19 Forensic Profiles Index: **https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/profiles/README.md**

## 4. Startlingly Close, Yet Logically Falsified: Our Group 1A Lead & the Romantic "1999 Leuven Coincidence"

One candidate initially stood at #1 in Group 1A: **Dr. Michael Gregory Szydlo (#01)**.

First, the most complete resume in our dataset: Harvard math/elliptic-curve Ph.D. + RSA Labs cryptographer (Merkle trees, hashes, ring signatures) + 1990s Aetna Windows GUI / C++, \$4B mortgage-default & quasi-Monte Carlo models + teenage rare-stamp dealership with custom PC software + 35 years in US East UTC-5 (`0/10` UTC timestamps in trough) + `szydlo.com` frozen 2006–2011 + minimal social footprint.

Second, a romantic "1999 Leuven Coincidence": Bitcoin's whitepaper cites only 8 references; Reference `[2]` is a niche 1999 timestamping paper (Massias, Avila & Quisquater, 1999) from the Louvain/Leuven cryptography circle. Szydlo didn't write it — and it was already indexed on CiteSeer by 2007, so nobody needed to live in Belgium to find it. Yet recovering his removed 2006 CV via Wayback revealed that in 1999–2000, right when that paper appeared, Szydlo lived and worked for a full year in Leuven, Belgium (and lectured at KU Leuven in 2001). Less a smoking gun than archival serendipity — a romantic coincidence that briefly makes you wonder.

Yet rigorous logic compels excluding him. Auditing all 16 of his papers (12/12 solo/lead papers `0/12` clean) and both CVs uncovered lifelong **typographical carelessness**:

- **All 12 solo/lead papers, `0 / 12` clean**: even his peer-reviewed *J. Number Theory* (2004) article is packed with `extention`, `the the`, `of of`, `be still be`;
- Even his two-page 2006 job resume contains `mortage`, `derivataves`, `patent panding`, `quantatative`, `serveral line`;
- Plus consistent 100% two-word `can not` (vs. Satoshi's ~100% `cannot`), pure US spelling, 0%–27% double-spacing, and frequent exclamation marks in formal math papers.

Here stands an irreversible arrow-of-time disproof: someone might disguise their style *after* creating Bitcoin, but nobody travels back ten years before Bitcoin existed to plant `mortage` and `quantatative` in their own job resume to fake carelessness — nor does a chronically careless writer suddenly produce ~80,000 solo, typo-free, 100%-`cannot`, 96%-double-spaced Satoshi words.

👉 Full Szydlo Deep-Forensics Report: **https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md**

## 5. Next Step: Removing "Missing Evidence" as a Hard Filter and Re-Screening the 5,669-Person Pool

Szydlo's falsification exposed a critical blind spot in conventional screening:

> Candidates with abundant public records earn the highest positive scores — yet also expose the clearest disproofs. Meanwhile, quiet candidates penalized or dropped for lacking public C++ repos, 2008 activity logs, or region metadata were sidelined not by counter-evidence, but solely by the absence of public evidence.

For an author who practiced extreme operational security, **absence of public evidence never equals absence of capability — on the contrary, it very likely reflects deliberate concealment.**

Our next step is therefore unmistakable: **stop treating missing public evidence as a hard filter, and return directly to the full 5,669-person initial pool for a fresh, person-by-person re-screening.**

- **Eliminate "missing = excluded"**: Stop sidelining candidates merely for lacking open-source code, geographic metadata, or having only 1–2 early papers — unless hard counter-evidence exists (e.g., verified East Asia/Australia timezone or severe age mismatch), keep every possibility open;
- **Avoid crude keyword cutoffs**: Audit the full 5,000+ pool's year-by-year public trajectories without premature pre-filtering, tracking both early-exit silent engineers and unusual 2008–2010 publication dips;
- **Treat "no visible trail" as a high-priority observation state**: Focus finer-grained archival checks (Wayback snapshots, original theses, non-academic public filings) on interdisciplinary minds who vanished from the public web after early training.

## 6. Epilogue: Why This Investigation Will Probably Never "Find Satoshi"

One sober truth belongs at the end: our investigation will very likely never identify Satoshi Nakamoto.

Because he concealed his identity with extreme discipline, he almost certainly maintains no public social-media accounts — especially after releasing Bitcoin in 2008–2009. Any unintentional traces that still exist must date from before Bitcoin's release, or even earlier (the late 1990s to early 2000s). And short of an unmistakable cryptographic signature from an early key, direct, conclusive proof from public records alone will remain extraordinarily hard to obtain.

**This feels like a vast real-world puzzle game unfolding quietly in plain sight.**

**It requires no installer, has no central server, no tutorial, and no rules. Thirty years of internet history form its map — yellowed 1990s mailing lists, long-dead 404 university homepages, expired CVs preserved by chance on the Wayback Machine, idiosyncratic naming habits in legacy code, timezone offsets buried in PDF metadata, and even an extra space typed after a period. You need no ticket and no permission; with an internet connection and stubborn curiosity, anyone can press "Start" on any late night.**

**It is also the game with history's most paradoxical reward. The rule sounds brutally simple: uncover Satoshi Nakamoto from public clues alone and you step instantly into the global spotlight, greeted by awe and applause — yet almost just as certainly, by an equal torrent of skepticism, anger, and backlash.**

If you are interested in open, reproducible empirical research, explore the repository and help close the remaining blind spots:

- Open-Source Repository: **https://github.com/ph4310822/finding-satoshi**
- Full Technical Chronicle: **https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md**

## References

- **Satoshi Nakamoto (2008). Bitcoin: A Peer-to-Peer Electronic Cash System**: https://bitcoin.org/bitcoin.pdf
- **H. Massias, X. S. Avila & J.-J. Quisquater (1999). Design of a Secure Timestamping Service with Minimal Trust Requirements (2007 CiteSeer Wayback Archive)**: https://web.archive.org/web/20070520140921/http://citeseer.ist.psu.edu/massias99design.html
- **Zigher Research — Finding Satoshi (Edition 20, Code & Stylometry Forensics)**: https://satoshi.zigher.xyz/#code
- **@zectrillionaire (2026-12-24). Zigher Research Archive-First Pool & Pr0duct Cypher → Mike Ingle Methodology**: https://x.com/zectrillionaire/status/2136036567458431140
- **KarenZ / Foresight News (@KarenZh30739159). Crypto Storytime ④ — Satoshi OpSec**: https://x.com/KarenZh30739159/status/2137525764543467536
- **KarenZ / Foresight News. Crypto Storytime ③ — Satoshi's Wallet Mystery**: https://foresightnews.pro/article/detail/102241
- **Martti Malmi (Sirius). Satoshi - Sirius Emails 2009–2011 Archive**: https://mmalmi.github.io/satoshi/
- **Open-Source Repository (Scripts, Probability Model, 5,669-Person Pool & 19 Profiles)**: https://github.com/ph4310822/finding-satoshi
- **Repo | High-Confidence Synthesis & Fermi Pool Estimation Model**: https://github.com/ph4310822/finding-satoshi/blob/main/en/01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md
- **Repo | Supply-Side Interdisciplinary Screening Grand Synthesis (5,669 Persons × 13 Universities × 19 Profiles)**: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md
- **Repo | Dr. Michael Gregory Szydlo Full-Spectrum Forensic Report**: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md
- **Repo | External References Full Archive Index (Conor Grogan PDF ID, Bitslog, Bitcoin Institute IP Analysis, COPA v. Wright, etc.)**: https://github.com/ph4310822/finding-satoshi/blob/main/en/06-external-references/README.md
