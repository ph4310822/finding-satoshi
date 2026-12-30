# Searching for Satoshi Nakamoto: Why We Left Celebrity Speculation & Code Scanning Behind to Screen 5,669 People Across 13 Top Universities

**First things first: our entire investigation — methodology, reproducible Python scripts, Fermi probability model, and all 19 forensic dossiers — is completely open-source on GitHub:**  
👉 https://github.com/ph4310822/finding-satoshi

*(Disclaimer: Strictly public archives only; zero private PII; **zero claim or implication of Satoshi Nakamoto identity attribution**.)*

---

## 1. Why Both Mainstream Tracks Hit a Dead End

For over a decade, public attempts to identify Satoshi Nakamoto followed two paths:

**Track 1: X / Social-Media Celebrity Speculation.**  
The same 20–30 famous cypherpunks keep getting recycled: **Adam Back** (UK timezone offset, Unix/C + tab coding habits, public speaker persona, repeated denials), **Hal Finney** (well-documented 2009 race/email timelines and style splits pointing to earliest collaborator), **Nick Szabo** (no verified independent Win32 C++98 systems record, unstable under strict blind stylometry, denials), **Wei Dai** (2008 emails show Satoshi had to be introduced to him; `Crypto++` uses tabs and `b-money` has only 23% double-spacing vs. Satoshi's 96.1%), **Len Sassaman** (born 1980, Unix/C stack, widow denied), **Peter Todd** (age ~23 in 2008), and **Craig Wright** (ruled a forger by the UK High Court in 2024).  
The fatal flaw is classic **streetlight bias**: if Satoshi wasn't one of those 30 public figures, the answer was never in the pool.

**Track 2: Archive-First Public Code & Mailing-List Blind Scanning.**  
Data-driven projects like Zigher Research proved how powerful Archive-First scanning can be — cracking the 32-year-old cypherpunk pseudonym **Pr0duct Cypher → Mike Ingle** automatically out of thousands of archived authors (our methodology summary: https://github.com/ph4310822/finding-satoshi/blob/main/en/06-external-references/zigher-archive-first-pool-methodology-pr0duct-cypher.md ).

Yet when that exact engine scanned **20,798** pre-2009 public authors, **99,426** cypherpunks/hashcash emails, and **~1,007** pre-2009 open-source C/C++ repositories, Satoshi returned a global **zero-hit (`ABSTAIN`)** — even Bitcoin's 15 signature custom macros yielded zero external open-source hits (summary: https://github.com/ph4310822/finding-satoshi/blob/main/en/06-external-references/zigher-finding-satoshi-code-summary.md ).  
Why? Because code scanning has one unforgiving premise: **the author must have published real-name open-source code or prose before 2008.** If Satoshi was a closed-source engineer who lurked silently, you are fishing in an empty pond.

---

## 2. A New Path: Hard Biological & Cognitive Constraints + Probability Modeling

Instead of hunting for public code downstream, we went back to first principles — constraints that are extraordinarily difficult to fake:
1. **Humans must sleep**: Across 539 forum posts, 169 commits, and emails, Satoshi shows a rock-solid sleep trough in **`05:00–10:59 UTC`** (broadly `05–13 UTC`), ruling out East Asia/Australia and locking residence to **North America through the UK (`UTC-8` to `UTC+0`)**.
2. **Native-level dual-register English**: ~80,000 words seamlessly bridging terse academic prose and crisp engineering dialogue.
3. **Rare interdisciplinary foundation**: Deep command of **cryptography + probability theory (citing Feller 1957) + monetary economics + distributed/systems engineering**, centered on a **`~1965–1978`** cohort.

Using a **Conditional Probability Chain (Fermi model)** across two completely independent paths (top-down from 80M Western native-English residents vs. bottom-up from 35K pre-2008 e-cash readers/lurkers), both paths converged on **~90 to 138 people worldwide** (broadly 100–300). Multiplying just two empirically measured fingerprints (95%+ double-spacing `3.4%` × `0% Tab + Allman` `12%`) compresses the natural expectation to **`0.4–1.1` people** — while public archives show **0 hits**. That Bayesian inversion strongly points to a closed-source lurker and/or deliberate obfuscation.

👉 Full probability model & derivation: https://github.com/ph4310822/finding-satoshi/blob/main/en/01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md

---

## 3. First Execution: Supply-Side Screening of 5,669 People Across 13 Top Universities

We pivoted upstream to the institutions training interdisciplinary cryptography/math/systems talent across **13 top Western universities (1990–2008)** (MIT incl. non-PhD `S.B./M.Eng.`, Cambridge, UC Berkeley, Stanford, CMU, ETH Zurich, Cornell, Oxford, UCL, Princeton, Toronto, NYU, UIUC), IACR venues, Putnam math winners, and ECC/e-cash patents:

- **5,669 unique persons → 444 priority pool → 36 primary audits → 19 full 6-section bilingual forensic profiles.**
- We uncovered an entire hidden stratum of **"vanishing nodes"** never discussed in media: **Michael Harkavy (`#12`)** (vanished 25 years after 2001), **Jeffrey Burstein (`#10`)** (built a Win32 `NPMM32.DLL` local hard-drive wallet *MicroMint* at MIT in 1998 then exited academia), **Dr. Markus Stadler (`#13`)** (20 years in Swiss closed hardware crypto), **Stefano D'Amiano (`#15`)** (30 years of academic silence into Wall Street after EUROCRYPT '94–'95), and **Dr. Sattam Al-Riyami (`#19`)** (resolved via UNIDIR records as Oman's Director of National Cyber Policy, hard-excluded by Oman UTC+4).

👉 Grand Synthesis Report: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md  
👉 All 19 Forensic Profiles Index: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/profiles/README.md

---

## 4. Startlingly Close, Yet Logically Falsified: Our Group 1A Lead & the Romantic "1999 Leuven Coincidence"

One candidate initially stood at #1 in Group 1A: **Dr. Michael Gregory Szydlo (`#01`)**.
- **The most complete resume in our dataset**: Harvard math/elliptic-curve Ph.D. + RSA Labs cryptographer (Merkle trees, hashes, ring signatures) + 1990s Aetna **Windows GUI / C++, \$4B mortgage-default & quasi-Monte Carlo models** + teenage rare-stamp dealership with custom PC software + 35 years in US East UTC-5 (`0/10` UTC timestamps in trough) + `szydlo.com` frozen **2006–2011** + minimal social footprint.
- **A romantic "1999 Leuven Coincidence"**: Bitcoin's whitepaper cites only 8 references; Reference `[2]` is a niche 1999 timestamping paper (*Massias, Avila & Quisquater, 1999*) from the Louvain/Leuven cryptography circle. Szydlo didn't write it — and it was already indexed on CiteSeer by 2007, so nobody needed to live in Belgium to find it. Yet recovering his removed **2006 CV** via Wayback revealed that **in 1999–2000, right when that paper appeared, Szydlo lived and worked for a full year in Leuven, Belgium** (and lectured at KU Leuven in 2001). Less a smoking gun than archival serendipity — a romantic coincidence that briefly makes you wonder.

**Yet rigorous logic compels excluding him.** Auditing **all 16 of his papers (12/12 solo/lead papers `0/12` clean)** and both CVs uncovered lifelong typographical carelessness — even his peer-reviewed *J. Number Theory* (2004) and his **two-page 2006 job resume** are packed with `mortage`, `derivataves`, `quantatative`, `extention`, `the the`, `of of`, plus **100% two-word `can not`** (vs. Satoshi's ~100% `cannot`), 0%–27% double-spacing, and pure US spelling.  
**The irreversible arrow of time seals the disproof**: someone might disguise their style *after* creating Bitcoin, but nobody travels back ten years before Bitcoin existed to plant `mortage` and `quantatative` in their own job resume to fake carelessness — nor does a chronically careless writer suddenly produce ~80,000 solo, typo-free, 96%-double-spaced Satoshi words.

👉 Full Szydlo Deep-Forensics Report: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md

---

## 5. Paradigm Shift & Next Steps: Absence of Evidence ≠ Absence of Capability

Szydlo's falsification exposed a hidden flaw in traditional screening: **candidates with abundant public records earn high positive scores — and expose clear disproofs — while quiet candidates with no public C++ repos were penalized simply for leaving no trail.** Yet for an adversary obsessed with operational security, **leaving no public evidence is itself a plausible sign of deliberate concealment.**

Re-scoring all 19 dossiers with **zero penalty for missing evidence** immediately reshuffled the board:
- **#1 Net Verified Score: `#11` Michael J. Wiener (`+71`)** — once the missing P2P/e-cash penalty is removed, his unmatched behavioral fingerprints (**`05–10 UTC = 1.1%` across 187 live replies + 242,578 words with `0` unintentional doubled words / `100% cannot` / `91.0%` double-space / authentic Canadian UK-US hybrid** + lifelong non-management closed C/C++ crypto architect & inflation/money essayist) take #1 (report: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/wiener-deep-osint-vs-satoshi.md ).
- **#1 Zero-Counter-Evidence Survival: `#12` Michael Harkavy (`+64`, `0` deductions)** — four domains verified, vanished 25 years after 2001 (report: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/harkavy-deep-osint-vs-satoshi.md ).

👉 Full 19-Candidate No-Missing-Evidence-Penalty Ranking: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/no-missing-evidence-penalty-ranking-19-candidates.md  
👉 Round 2 Full-Pool Zero-Penalty Rescue Screening (5,666 persons): https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/rescreen-no-missing-penalty-round2-report.md

---

## 6. Epilogue: Why This Investigation Will Probably Never "Find Satoshi"

One sober truth belongs at the end: **this investigation will very likely never identify Satoshi Nakamoto.**

Someone who concealed their identity with that level of discipline **almost certainly has no public social-media accounts at all — especially after releasing Bitcoin in 2008–2009**. Any unintentional traces that still exist must come from **before Bitcoin's release, or even much earlier (the late 1990s to early 2000s)**. And short of an unmistakable cryptographic signature from an early Satoshi key, **direct, conclusive proof from public records alone will remain extraordinarily hard — likely impossible — to obtain.**

Still, replacing hype and coincidence-chasing with open, falsifiable empirical work is worthwhile on its own terms. Everything is open-source on GitHub — explore, critique, and build on it:

- **Open-Source Repository**: https://github.com/ph4310822/finding-satoshi
- **Full Technical Chronicle**: https://github.com/ph4310822/finding-satoshi/blob/main/en/07-supply-side-screening/reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md
