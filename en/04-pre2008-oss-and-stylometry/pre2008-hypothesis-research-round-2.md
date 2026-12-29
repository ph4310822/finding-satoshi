# New Hypothesis Follow-Up Research Round 2: cypherpunks / hashcash and Stylometric Fingerprint Scan

> Objective: Continue testing the hypothesis that "Satoshi Nakamoto participated in other open-source/cryptography projects before Bitcoin." The previous round demonstrated that no integrated "content + era + language" search exists for code repositories; this round turns to two historical discussion corpora that can be acquired in bulk, and audits three wxWidgets projects.
>
> Related reports: `pre2008-hypothesis-research-round.md`, `pre2008-collab-tooling-archive-map.md`, `code-search-backend-feasibility.md`.

## 0. Conclusions of This Round

1. **The cypherpunks 1992–1998 + hashcash 2004–2012 corpora have been completely fetched and scanned**: 99,426 emails, 23,423,538 words, 9,194 addresses.
2. Among the stylometric features, only "double space after period" has clear discriminative power; em dash, `I/we` ratio, and `e-mail/email` cannot independently support reverse author attribution.
3. When computed with the same scanner used for Satoshi, addresses whose double-space rate reaches the Satoshi baseline (approx. 97.72%) account for approx. **1.08%**; in the 602-person funnel of ≥5,000 words merged by display name, **0** candidates simultaneously satisfy all four hard stylometric criteria.
4. **Bitcoin does not appear in the 1992–1998 cypherpunks archives**; `hashcash` first appears on 1997-03-28, and `b-money` first appears on 1998-11-27. All 5 hits for `satoshi` are texts related to `Masatoshi Shima`; `nakamoto`, `vistomail`, and `gmx.com` all have 0 hits.
5. Terminology participation and writing style do not overlap: Adam Back, Robert Hettinga, Wei Dai, Hal Finney, and others are deeply involved in relevant terminology, yet do not simultaneously rank at the top of writing-style similarity. Therefore, "writing most like Satoshi" cannot be used directly to infer "most likely involved in the prehistory of Bitcoin."
6. 1999–2003 remains the critical gap: the available cypherpunks archives end in 1998, and Gmane's hashcash only starts from 2004. This period is closer to the eve of Bitcoin's development than 1992–1998 covered in this round, and should be prioritized as the primary target for the next round.

## 1. Corpus Acquisition

### 1.1 cypherpunks

The source is `master/cryptome.org/cyp-YYYY.txt` from [Famicoman/cypherpunks-mailing-list-archives](https://github.com/Famicoman/cypherpunks-mailing-list-archives):

- 7 plain-text files covering 1992–1998; every one returned HTTP 200; measured `Content-Length` matches the repository metadata file by file.
- Totaling 239,805,120 bytes.
- There is no 1991 file; `cypherpunks.venona.com/date/1991/index.html` returned 404 in live testing.
- The earliest observed email date is 1992-09-21; early monthly directories in 1992 contain only very few emails, indicating archive gaps, though this does not alter the overall statistics.

Raw corpus, HTTP headers, SHA-256 hashes, and scanning scripts are located at:

`cypherpunks-hashcash-stylometry/`

### 1.2 hashcash

The source is the NNTP group `gmane.mail.spam.hashcash` on `news.gmane.io:119`:

```text
GROUP gmane.mail.spam.hashcash
211 1013 1 1025 gmane.mail.spam.hashcash
```

Fetched article by article via `ARTICLE`: **1013/1013 succeeded, 0 failed**, saved as standard mbox, covering 2004-03-04 to 2012-06-17. Note: this Gmane group does not contain hashcash discussions from 1997–2003.

## 2. Stylometric Fingerprint Results

### 2.1 Baseline Using the Same Scanner as Satoshi

Satoshi's 2008 metzdowd email sample (15 emails, 4,275 words) yields:

| Metric | Satoshi Baseline |
|---|---:|
| Double-space rate | **0.9772** |
| em dash | 0 |
| `e-mail` share | 1.0 |
| Sentence length | 19.52 |
| `I_share` | 0.7143 |

### 2.2 Overall Distribution

| Metric | Result |
|---|---|
| em dash | 0 occurrences across the entire corpus; cannot distinguish authors |
| `I_share` | Population median is 0.7143, exactly equal to the Satoshi baseline; cannot distinguish |
| `e-mail/email` | Population median is 0.25; only some authors consistently write `e-mail`, weak discriminative power |
| Double space | Corpus-wide baseline approx. 59.35%; approx. 1.08% of addresses reach Satoshi's 0.9772 level, 3.36% ≥0.95 |

In the 602-person funnel of ≥5,000 words merged by display name, layer-by-layer filtering across the four hard criteria yields:

```text
602 → 10 → 10 → 1 → 0
```

This shows that "multi-axis stylometric fingerprinting" can rule out many candidates, but this round did not yield a single author who simultaneously satisfies all criteria.

### 2.3 Style and Terminology Are Two Distinct Axes

Top candidates by proximity include Michael H. Warfield, Eric S. Johansson, Eric Hollander, Brad Huntting, Lee Tien, etc., but only a few among the top 40 had hits for target terminology.

Conversely, the authors with the deepest terminology participation include:

- Adam Back: heavy hits on terms such as hashcash, timestamp, and electronic cash;
- Robert Hettinga: heavy hits on electronic cash/payment-related terms;
- Wei Dai: `b-money` 23 times, `timestamp` 43 times;
- Hal Finney: hits on multiple related terms.

These authors do not simultaneously sit in the highest tier of writing-style similarity. **"Writing similarly" and "having discussed related topics" cannot be combined into a single score and directly interpreted as authorship.**

## 3. Timeline and Name Search

Cross-checked in the 1992–1998 cypherpunks files:

| Term | First Hit |
|---|---|
| `timestamp` | 1992-10-06 |
| `e-cash` | 1992-12-07 |
| `P2P` / `peer-to-peer` | 1993-04-29 |
| `hashcash` | 1997-03-28, Adam Back announcement |
| `b-money` | 1998-11-27, Wei Dai |
| `Bitcoin` | **0 times** (previous `bit\s*coin` mistakenly counted “1024-bit coin”; corrected) |
| `satoshi` | 5 times, all content related to `Masatoshi Shima` |
| `nakamoto` | 0 |
| `vistomail` | 0 |
| `gmx.com` | 0 |

Therefore, this round found no traces of Satoshi's signature, email address, or pseudonym, nor any earlier appearance of the name Bitcoin in the 1992–1998 cypherpunks archives.

## 4. Related Figures: Statistics Only, No Identity Judgment

Caution is required when aggregating by address/display name: the same person may use multiple addresses, and `Anonymous` would also be erroneously merged into a single "mega-author." Per-address statistics have been preserved in the report.

Observed summary:

| Person / Address Group | Word Count / Email Count | Double-Space Rate | Notes |
|---|---:|---:|---|
| Adam Back (multiple addresses) | Approx. 357,406 words / 1,058 emails | 0.8895 | Differs from Satoshi on both double-space and `e-mail`; statistics recorded here only |
| Hal Finney primary address | 229,613 words | 0.9182 | Below Satoshi baseline |
| Wei Dai | — | 0.7833 | `b-money` and timestamp terminology prominent |
| Nick Szabo | — | I_share 0.418 | Represents no identity conclusion whatsoever |
| Timothy May | — | 0.3528 | Represents no identity conclusion whatsoever |

## 5. Source Code Audit of Three wxWidgets Projects

For complete evidence, see `wxwidgets-three-projects-source-audit.md` (331 lines; raw forensics in `wx-three-audit/raw/`). This item advances the "new names" from the previous round from directory leads to the source-availability layer:

| Project | Pre-2008 Existence | Open Source / License | Source Status | Conclusion Boundary |
|---|---|---|---|---|
| **BitWise Chat / IM** | Initial release 2002, v1.0 in 2004 | Proprietary EULA, licenses binary code version only | Binary only | Authors/company are Kevin Hock, Jon McKenzie, BitWise Communications; no source code, does not enter code-fingerprint analysis |
| **Shinkuro** | Company/product since 2002, continuous archives from 2004–2008 | No open-source license observed; downloads/registration keys/export-control materials point to a proprietary product | Binary only | Steve Crocker and Jeffrey Kay are company-level facts; wxWidgets currently has only a single self-reported entry on the official application list, marked as partially verified |
| **Difro** | Registered on SourceForge 2001-01-28; releases in 2001–2002 | **GNU GPL v2**; `LICENSE` inside source is GPL v2 | **Actually downloaded and extracted** `wxDifro-src-1.0.zip`: 24,440 bytes, 10 C/C++/header files, SHA-256 `b0d67d77ad2c90f6e4683516a634c8a6a6eeefb864ea1b6e25eff57c386281a0` | The only project among the three eligible for blind code screening; actual code clearly deviates from the Satoshi profile (tabs, mostly `if(x)`, no C-prefixed classes, no `f` booleans, no OpenSSL), see §5.1 for details |

One date in the previous round's report requires correction: these three entries are **not** in the 2004-02-23 `apps2.htm` snapshot; the first observed entry for BitWise/Shinkuro is 2004-04-16, and for Difro is 2004-10-10. This correction has been recorded in `wxwidgets-three-projects-source-audit.md`.

### 5.1 Difro Actual Code Profile

Running `blind-scan/code_fingerprint.py` on the extracted 10 source files (1,056 lines):

| Metric | Difro | Satoshi v0.1 Profile | Assessment |
|---|---:|---:|---|
| Source code scale | 10 files / 1,056 lines | 26 files / 19,846 lines | Small GUI encryption tool, scale not comparable |
| Tab-indented lines | 333 | 0 | **Clear conflict** |
| 4-space lines | 77 | Dominant | Weak |
| Total `if` statements | 28 | — | — |
| `if (x)` (with space) | 0 | Dominant | **Clear conflict** |
| `if(x)` | 28 | Opposite profile preference | **Clear conflict** |
| Same-line braces `) {` | 31 | Rare | Conflicting tendency |
| Next-line braces | 30 | Common | Partial similarity |
| `//` comments | 39 | Overwhelming majority | Only weak similarity |
| `/*` comments | 15 | 25 occurrences / 26 files | Not a decisive metric |
| C-prefixed class names | 0 | 76 | **Clear conflict** |
| `bool fFoo` | 0 | 139 occurrences | **Clear conflict** |
| `NULL` | 2 | Used | Partial similarity |
| `namespace` / `nullptr` | 0 / 0 | 0 / 0 | Consistent with C++98 era |
| wxWidgets | 260 API/config occurrences | 3,671 references | **Consistent technology stack** |
| OpenSSL markers | 0 | 133 | **No OpenSSL usage observed** |
| STL container markers | 3 | 355 | Very few |

The copyright header in the source files explicitly states: `Copyright (C) 2001 J.R. Wessels and Jordan Wilberding`; the email addresses are `jwessels@cse.unl.edu` and `reter7@hotmail.com`. This establishes source provenance, rather than a conclusion regarding identity similarity.

**Blind-screening conclusion**: Difro matched the project-level entry criteria of "early wxWidgets + Windows/Linux encryption tool + C++98"; however, on the most discriminative code axes, all four indicators—tabs, `if(x)`, absence of C-prefixed classes, and absence of `f`-prefixed booleans—conflict simultaneously. Therefore, the Difro authors do not qualify as high-similarity candidates; this exclusion is based on the actual source code rather than on their names.

These three projects did not yield direct leads for Satoshi: two are closed-source, and Difro's author accounts are named and clearly conflict on the code axes. Therefore, they cannot be elevated to candidate evidence.

## 6. Updated Assessment of the Original Hypothesis

### 6.1 Supported Aspects

- Pre-2008 cryptography/P2P communities indeed left behind substantial emails, terminology, and author metadata;
- Verifiable historical connections exist among cypherpunks, hashcash, b-money, e-cash, and timestamping discussions;
- Stylometric scanning can be used to construct candidate rankings, especially given that the double-space rate exhibits a degree of rarity in older technical emails;
- Code repository search remains valuable, but must be conducted only after first narrowing down target projects/authors.

### 6.2 Unsupported Aspects

- This round found no direct trace of Satoshi in the 1992–1998 cypherpunks or 2004–2012 hashcash archives;
- No name, email address, account, or commit record was found that directly links Satoshi to a pre-Bitcoin open-source project;
- Authors with high textual similarity are not automatically authors in the e-cash/P2P domain, nor do authors using relevant terminology necessarily possess Satoshi's textual baseline.

### 6.3 Largest Gap

**1999–2003**. This is the time window with the thinnest coverage in the current corpus, yet the most critical for determining "whether there was project participation prior to Bitcoin":

- cypherpunks annual mirrors only go up to 1998;
- Gmane hashcash only starts from 2004;
- P2P Research Wayback archives only begin in 2007-11;
- Many projects of that era migrated to SourceForge CVS/SVN, personal mailing lists, Gmane, or Usenet, which cannot be resolved through a single code search API.

## 7. Execution Order for the Next Round

1. Prioritize filling the 1999–2003 gap for mailing lists such as hashcash, cypherpunks, e-cash, P2P-hackers, freenet-dev, and gnutella-dev, prioritizing MARC, Gmane NNTP, Mail Archive, Wayback mbox, and annual text mirrors.
2. Perform entity resolution at the **address level** rather than the display-name level, paying special attention to Adam Back, multi-address authors, and Anonymous remailers.
3. Stratify the calculation of `e-mail/email` and double spaces by year to avoid mistaking clear chronological shifts for individual differences.
4. Only when an author simultaneously satisfies "relevant topic + rare textual style + low exposure" in the discussion corpus should they proceed to the SWH/SourceForge/Google Code code-verification stage.
5. Project-level verification for the three new wxWidgets projects has been completed; Difro's source code has been retrieved and blind-screened, while BitWise/Shinkuro are excluded from code-fingerprint ranking because only binaries are available.

## 8. Reproducible Files

- `cypherpunks-hashcash-stylometry-round.md`
- `cypherpunks-hashcash-stylometry/`: raw corpus, scripts, HTTP/NNTP evidence, per-address and per-email indices
- `hashcash.mbox`: Gmane hashcash mbox downloaded to the main directory in this round (complete, 1013 messages)
- `cypherpunks-archives/`: 1992–1998 annual text files downloaded to the main directory in this round
- `blind-scan/code_fingerprint.py`: code profile scanner newly created in this round; outputs reproducible metrics including indentation, braces, comments, C-prefixed classes, `f`-prefixed booleans, and wx/OpenSSL/STL
- `blind-scan/difro/wxDifro-src-1.0.zip`: actually downloaded Difro 2002 source package, SHA-256: `b0d67d77ad2c90f6e4683516a634c8a6a6eeefb864ea1b6e25eff57c386281a0`
- `blind-scan/difro/metrics.json`: Difro code profile metrics
