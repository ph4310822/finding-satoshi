# cypherpunks (1992–1998) + hashcash Mailing Lists: Empirical Scan of Stylometric Fingerprints and Terminology

> **Nature of this round**: Independent empirical measurement. All figures were downloaded and computed live in this round using `curl` / `python3`; both the raw corpus and reproducible indices have been persisted to disk.
> **No identity attribution**. This document provides only facts, statistical definitions, sample sizes, and candidate rankings. A high score on any single axis does not constitute proof of the same person.
> Working directory: `/Users/daniel/workspace/satoshi/cypherpunks-hashcash-stylometry/`

---

## 0. One-Sentence Conclusion

After running **the exact same scanner used for the Satoshi baseline** across the 1992–1998 cypherpunks + 2004–2012 hashcash corpus of **23,423,538 words / 99,426 emails / 9,194 addresses**:

1. **Of the 3 "hard-indicator" textual features in the Satoshi profile, only 1 has discriminative power in this era's population**:
   - **em dash**: Across the entire 23.4 M-word corpus, **U+2014 occurs 0 times** (also 0 at the raw-byte level, and the `max` across 2,883 authors is also 0) → this item gives a full score to 100% of people and provides zero discrimination.
   - **`I_share` (I vs we)**: The population **median = 0.7143**, while Satoshi's measured value is **0.7143** → he sits right on the median line, yielding **zero discriminative power**.
   - **`e-mail` rather than `email`**: p50 = 0.25, 25.66% of addresses use only `e-mail`, and 41.83% use only `email` → an intermediate score is attainable by almost everyone.
2. **What is genuinely rare is "double space after period"**: the corpus-wide baseline is 59.35%; only **1.08%** of addresses reach Satoshi's level of 0.9772, and **3.36%** are ≥0.95. This is the only individual metric with real discriminative power.
3. **Number of authors satisfying all four hard indicators simultaneously = 0** (not a single one among the 602 individuals with ≥5,000 words).
4. The highest overall similarity scores among authors are around **0.97** (Michael H. Warfield, only 6,310 words; Eric S. Johansson 0.9566 / 46,751 words), yet **the vast majority of top-ranked individuals have zero participation in hashcash / b-money / timestamp terminology**, whereas those with the deepest terminology participation (Adam Back, Wei Dai, Hal Finney, Jonathan Morton) do not rank near the top in similarity score.
5. **Hard fact: "Bitcoin" occurs 0 times in the 1992–1998 cypherpunks archive** (the 7 prior hits were all false-positive `bit\s*coin` matches on "1024-bit coin"). "hashcash" first appears on 1997-03-28 (Adam Back's announcement), and "b-money" first appears on 1998-11-27 (Wei Dai), consistent with known history.

---

## 1. Corpus Acquisition and Transfer Evidence

### 1.1 cypherpunks Annual Archives (GitHub Mirror → Original cryptome.org Layout)

**Repository**: `https://github.com/Famicoman/cypherpunks-mailing-list-archives`
API metadata (`/Users/daniel/workspace/satoshi/github-api/repo.json`, fetched 2026-12-23 UTC):

| Field | Value |
|---|---|
| `full_name` | `Famicoman/cypherpunks-mailing-list-archives` |
| `default_branch` | `master` |
| `created_at` | 2016-10-18T19:11:24Z |
| `pushed_at` | 2026-11-11T14:38:27Z |
| `license` | `null` (no explicit license) |

The repository root contains 4 items: `README.md`, `cryptome.org/`, `cypherpunks.venona.com/`, and `cypherpunks.venona.com.url`.

**The actual annual text files downloaded** are under the `cryptome.org/` directory (i.e., the mirrored layout of the original cryptome.org files), 7 files, with no 1991:

`https://raw.githubusercontent.com/Famicoman/cypherpunks-mailing-list-archives/master/cryptome.org/cyp-<YEAR>.txt`

**HTTP evidence** (response headers for each file are saved in `cypherpunks-hashcash-stylometry/evidence/http-cyp-<YEAR>.headers.txt`):

| File | HTTP | Content-Length (Measured Bytes) | GitHub API Reported size | Match? | ETag (First 16 Chars) |
|---|---|---|---|---|---|
| cyp-1992.txt | 200 | 2,254,089 | 2,254,089 | ✅ | `c8facf1597ae3fb4` |
| cyp-1993.txt | 200 | 21,564,267 | 21,564,267 | ✅ | `f627419f7b3985d9` |
| cyp-1994.txt | 200 | 34,176,952 | 34,176,952 | ✅ | `7d148e86b1bcf91e` |
| cyp-1995.txt | 200 | 29,133,386 | 29,133,386 | ✅ | `eddefbdea32f1012` |
| cyp-1996.txt | 200 | 61,664,183 | 61,664,183 | ✅ | `8d5b057605975634` |
| cyp-1997.txt | 200 | 59,523,642 | 59,523,642 | ✅ | `ccdb2a2dd939e6cf` |
| cyp-1998.txt | 200 | 31,488,001 | 31,488,001 | ✅ | `15d90bf3ac304b46` |

Total **239,805,120 bytes (≈228.7 MiB)**. `content-type` is `text/plain; charset=utf-8` (`application/octet-stream` for 1995/1998).

**Facts regarding "1991"** (this is a boundary that must be noted in this round):

- Under `cryptome.org/`, there are **only 1992–1998**, with no 1991 file.
- The other directory tree in the mirror, `cypherpunks.venona.com/date/`, has a year index containing only `1992 1993 1994 1995 1996 1997 1998 2000` plus several anomalous directory names (`1000 1900 1908 1933 1956 1978 1982 1989 1990 2136`).
- Direct probing of `cypherpunks.venona.com/date/1991/index.html` → **HTTP 404** (`evidence/venona-1992-early-months.txt`).
- Earliest message observed: **1992-09-21** (Russel E. Whitaker, "Long but good: Hammill on encryption").
- Under `1992/` in the venona tree, there are seven months: `03 05 06 09 10 11 12`; among them, `03`/`05`/`06` each contain only **1** message (observed: `msgNNNNN.html` counts 1/1/1, and month `09` has 18 messages) → meaning that outside the cryptome annual files, only about **3 messages from the first half of 1992** are missing, which has no material impact on the statistics.

**Conclusion**: The so-called "1991–1998 cypherpunks archive" actually begins in **1992-09**; no downloadable archive exists for 1991. This is not a fetch failure, but the nature of the archive itself.

### 1.2 hashcash Mailing List (Gmane NNTP, Protocol-Level Empirical Run)

**Available route**: `news.gmane.io:119` (INN NNRP).
**Protocol evidence** (full JSON in `cypherpunks-hashcash-stylometry/evidence/hashcash-nntp-evidence.json`):

```
BANNER: 200 news.gmane.io InterNetNews NNRP server INN 2.7.3 ready (posting ok)
GROUP gmane.mail.spam.hashcash
   → 211 1013 1 1025 gmane.mail.spam.hashcash
XOVER 1-1025
   → 224 Overview information for 1-1025 follows   (1013 lines)
ARTICLE 1..1025 (fetched one by one across the 1013 valid article numbers from overview)
   → fetched 1013 / failed 0   elapsed 462.1s
QUIT → 205 Bye!
```

Fetch script: `fetch_hashcash_nntp.py` (bare pure-socket implementation, with full `..` unescaping and dot-terminated block handling).
Output: `raw/hashcash/hashcash-gmane-nntp.mbox` (**6,626,043 bytes**, 1013 messages, each delimited by a standard mbox `From ` line).
The overview index has been saved to `evidence/nntp-xover-hashcash.tsv` (containing subject/from/date/message-id/bytes/lines).

**Empirical failure log for other routes** (all tested, none available):

| Attempt | Result |
|---|---|
| Full `LIST` (5,424 groups) search for `cypher`/`cypherpunk` | **0 groups** (Gmane has no cypherpunks group) |
| `GROUP gmane.comp.security.hashcash` | `411 No such group` |
| `http://news.gmane.io/gmane.mail.spam.hashcash/` | **HTTP 404** (Gmane web interface not restored) |
| `http://www.freelists.org/archives/hashcash` | **HTTP 403** (Cloudflare "Just a moment..." human verification challenge, non-empty page) |
| `https://gmane.org/` | DNS resolution failed (`Could not resolve host`) |
| `http://www.hashcash.org/list/` | **HTTP 200**; the page explicitly points to `news.gmane.org/gmane.mail.spam.hashcash` and `freelists.org/archives/hashcash` (`evidence/hashcash-org-mlist.html`) |

**Temporal boundary of the hashcash list archive**: The earliest message in the Gmane group is **2004-03-04** (Jason R. Mastaler, "hashcash list on Gmane"), and the list itself is `hashcash@freelists.org`.
→ **1997–2003 hashcash discussions are not in this mbox** (for that period one must rely on the cypherpunks archive itself; this round already covers hashcash leads starting from 1997-03 in the cypherpunks corpus).

> Note: On INN, `XOVER` takes `XOVER low-high`; `XOVER 1 5` (with a space) returns `501 Syntax is: XOVER [range]` — encountered in practice during testing.

---

## 2. Statistical Definitions (Exact, Reproducible)

### 2.1 Parsing and Cleaning

| Step | Method |
|---|---|
| mbox splitting | Line-start `^From \S+.*\d{4}\s*$` as delimiter; cypherpunks MHonArc delimiters look like `From cypherpunks@MHonArc.venona  Wed Dec 17 23:17:14 2003` |
| Spurious delimiter audit | Reconciled file by file using `grep -cE '^From \S+.*[0-9]{4}[[:space:]]*$'` against the parser's yield count, **matching identically**: 1992 **976** / 1993 **9,484** / 1994 **15,087** / 1995 **13,029** / 1996 **27,240** / 1997 **22,096** / 1998 **10,552**. Also spot-checked lines starting with `From `: only ~0.4% were body text rather than delimiters (e.g., `From the …`), and none satisfied the "4 digits at end of line" condition, so none were falsely split |
| Transfer encoding | Decoded quoted-printable / base64 according to `Content-Transfer-Encoding` (in the hashcash list, 231/1013 messages are QP, **must be decoded**; cypherpunks is only about 0.2%) |
| Quote removal | Dropped quoted lines starting with `>` |
| Signature removal | Truncated upon encountering signature delimiter lines such as `--` / `__` |
| Line-wrap unwrapping | First stripped trailing whitespace, then replaced line breaks with a **single space** (MHonArc archives are hard-wrapped at ~72 columns; failing to unwrap lines hides a large number of sentence boundaries) |
| Author key | Extracted lowercase e-mail address from `From:` as the primary key; display name stored separately |

### 2.2 Metric Definitions

| Metric | Defined as | Notes |
|---|---|---|
| **Double-space rate** `double_space_rate` | Sentence boundary candidate = `[.!?]` + `(1 or more spaces)` + non-space character; excludes `...`, abbreviations like `e.g.`/`i.e.`/`etc.`, single-letter initials `J.`, and decimals `3.5`. Denominator = number of sentence boundaries passing the filter; numerator = number of those followed by ≥2 spaces | **This follows the same approach as `satoshi-profile.md`, but is an independent implementation**, so baseline figures will differ slightly from the older document (see §4) |
| **em dash** | U+2014 count; U+2013 also recorded | A value of 0 indicates no em dashes used |
| **`e-mail` vs `email`** | Counts of `\be-mail` and `\bemail`; `email_hyphen_share = hyphen/(hyphen+plain)`, expected value for the Satoshi profile is 1.0 | |
| **Sentence length** | Sentences split on filtered sentence boundaries, words = `[A-Za-z][A-Za-z'\-]*`; mean + histogram median | |
| **`I` vs `we`** | `I` uses `(?<![A-Za-z'/-])I(?![A-Za-z'/])`; we-group = `we|us|our|ours|ourselves` (including capitalized forms). `I_share = I/(I+we-group)` | |
| **Contractions** | Fixed 30-item list (it's / don't / I'm / can't / …), per thousand words | |

### 2.3 Sample Size Thresholds

- Total addresses **9,194**; ≥1,000 words **2,205**; ≥5,000 words **670**; ≥20,000 words **178**.
- Rankings/distributions uniformly require **≥5,000 words and ≥100 sentence boundaries** (the sentence-boundary threshold prevents the double-space rate from fluctuating due to small samples).
- After merging addresses by display name (multiple addresses for the same person): **602 individuals** (≥5,000 words).

Full address-level statistics are in `derived/author_stats.csv`; the message-by-message index is in `derived/message_index.csv`.

---

## 3. Corpus Scale and Year Coverage

| Corpus | Files | Messages | Words (after quote removal) | Mean Words/Message | Addresses |
|---|---|---|---|---|---|
| cypherpunks | cyp-1992..1998.txt (7 files) | **98,413** | **23,075,261** | 234.5 | 9,117 (this corpus only) |
| hashcash | hashcash-gmane-nntp.mbox | **1,013** | **348,277** | 343.8 | 75 (this corpus only) |
| Total | | **99,426** | **23,423,538** | | **9,194** |

**Year distribution (measured, `derived/keyword_timeline.json`)**:

| Year | Messages | Words |
|---|---|---|
| cypherpunks 1992 | 975 | 257,083 |
| 1993 | 9,457 | 2,276,973 |
| 1994 | 15,059 | 3,430,427 |
| 1995 | 12,966 | 2,750,222 |
| 1996 | 27,258 | 5,618,065 |
| 1997 | 22,086 | 5,639,727 |
| 1998 | 10,555 | 3,080,904 |
| 1999 | 52 | 20,228 | ← **Archive artifact** (see below) |
| hashcash 2004 | 713 | 175,600 |
| 2005 | 114 | 123,570 |
| 2006 | 102 | 34,704 |
| 2007 | 24 | 4,980 |
| 2008 | 1 | 161 |
| 2011 | 53 | 8,276 |
| 2012 | 6 | 986 |

**Archive artifact note**: The 52 messages with `Date:` like `Tue Sep 07 12:37:41 1999` (mostly in cyp-1993.txt, stamped when Clipper Chip messages from that era were re-ingested into MHonArc) do not represent real 1999 traffic. In addition, there are **no** real 2012/2017 dates; an earlier version of the date parser misread `Sep 07 12:36:54` as the year 2012, which has been fixed (`timeline.py` now uses a 4-digit-year-first parser).

---

## 4. Satoshi Baseline (**Same Scanner, Same Definitions**)

To avoid "comparing numbers from an old document against newly written code," this round re-ran the **exact same set of counters** in `stylometry.py` on the local metzdowd "cryptography" list mbox (`pilot-mailfilter/*.txt.gz`, 60 months, 8,410 messages, 654 authors, 2004-04 → 2008-10), extracting Satoshi Nakamoto's own 15 messages:

| Metric | Measured This Round (Same Scanner) | Old `satoshi-profile.md` Value |
|---|---|---|
| Messages / Words | 15 messages / **4,275 words** | 18 messages / 5,199 words (includes 2009; no local 2009 files) |
| **Double-space rate** | **0.9772** (214/219) | 96.1% (forum) / 94.8% (email) |
| em dash | **0** | 0 |
| `e-mail` / `email` | 1 / 0 (share **1.0**) | 9 / 0 |
| Mean sentence length | **19.52** words (median 17) | 17.1 words (forum) |
| `I_share` | **0.7143** (I=20, we-group=8) | I 513 vs we-group 195 → 0.725 |
| Contractions / 1k words | **15.67** (67 occurrences) | 28.3 (forum, different definition) |
| Keywords | hashcash 3, timestamp 1, P2P 6, bitcoin 15 | — |

**Methodological differences must be noted**:

- The old document's double-space rate of 94.8% was "counted only within the same physical line"; this round unwraps line breaks first, so the number of sentence boundaries rises from 132 to **219**, and the rate rises to 97.72%. This definition is **closer to actual typing habits** (line breaks compress genuine double spaces into single spaces), and since everyone is treated identically, the figures remain comparable.
- Contractions 28.3 vs 15.67 are two different things: the old document used the bitcointalk forum register + a different word list; this round uses a fixed 30-item list + email register. **Do not mix across definitions**.
- Therefore, the "composite proximity score" below sets Satoshi himself to 1.000 (by construction), and **both components and weights are explicitly given**, so you can change the weights and recalculate yourself.

---

## 5. Population Distribution: Which Features Truly Have Discriminative Power

This is the most informative section of this round. Data is from `derived/population_distribution.json`.

> Two different sample thresholds—do not confuse them: **the quantile table in §5.1** uniformly uses "sentence boundaries ≥30" (n is 2,883 / 2,003 / 2,862); in **the discriminative power statistics in §5.2**, `ds_*` uses "sentence boundaries ≥30" (n=2,883), whereas `emdash_*` / `I_*` / `email_*` use "words ≥1,000" (n is 2,205 / 2,195 / 1,621, respectively). This is why the "25.66% use only e-mail" cited in §0 and the quantiles with n=2,003 in the §5.1 table do not come from the exact same group of people.

### 5.1 Distribution (Address Level, Threshold: Sentence Boundaries ≥30)

| Metric | n Authors | min | p10 | p25 | p50 | p75 | p90 | p99 | max | mean |
|---|---|---|---|---|---|---|---|---|---|---|
| **Double-space rate** | 2,883 | 0.0 | 0.2839 | 0.4025 | **0.6364** | 0.8466 | 0.9157 | 0.9792 | 1.0 | 0.6137 |
| **em dash / 10k words** | 2,883 | 0.0 | 0.0 | 0.0 | **0.0** | 0.0 | 0.0 | 0.0 | **0.0** | 0.0 |
| **`e-mail` share** | 2,003 | 0.0 | 0.0 | 0.0 | **0.25** | 1.0 | 1.0 | 1.0 | 1.0 | 0.4225 |
| Mean sentence length (words) | 2,883 | 0.42 | 14.45 | 17.31 | **20.83** | 24.35 | 29.24 | 59.73 | 4,138 | 24.41 |
| **`I_share`** | 2,862 | 0.0 | 0.1111 | 0.4615 | **0.7143** | 0.8621 | 0.9615 | 1.0 | 1.0 | 0.6327 |
| Contractions / 1k words | 2,883 | 0.0 | 1.43 | 4.32 | **8.74** | 13.83 | 19.51 | 31.00 | 50.75 | 9.78 |
| Median sentence length | 2,883 | 2 | 11 | 13 | **16** | 19 | 21 | 27 | 46 | 16.15 |

**Three "hits" are immediately visible in this table**:

- **Satoshi's `I_share` = 0.7143 equals this population's median of 0.7143 exactly** (`min` 0.0 → `max` 1.0, p25 0.46 / p75 0.86). → **Pronoun ratio has zero discriminative power in this corpus**; Satoshi is simply "average."
- Satoshi's double-space rate of 0.9772 falls **near p99 = 0.9792** (slightly below p99) → rare, yet still within the natural distribution, **not an anomaly**.
- Satoshi's em dash = 0 equals the population's **max = 0** (**all** 2,883 authors are 0) → completely uninformative.

The `max = 1.0` of `double_space_rate` and `max = 4,138` of `avg_sent_len` show that the right tail of the distribution contains extreme values (small samples + large blocks of code/tables), which is why the ≥100 sentence boundaries threshold is set.

### 5.2 Key Discriminative Power Statistics

| Statistic | Value | Meaning |
|---|---|---|
| **Share of authors with em dash = 0** | **1.0000 (2,205/2,205)** | **Zero variance; completely unable to distinguish individuals** |
| Occurrences of U+2014 (`E2 80 94`) / U+2013 (`E2 80 93`) / curly quotes in raw corpus bytes | **0 / 0 / 0** (246,430,563 bytes scanned) | 1992–1998 was the era of 7-bit ASCII email; **the em dash feature simply does not exist in this corpus** |
| Double-space rate ≥0.90 | 13.70% | |
| Double-space rate ≥0.95 | 3.36% | |
| **Double-space rate ≥0.9772 (Satoshi level)** | **1.08%** | Rare, yet **not unique**: approximately 31 addresses |
| Double-space rate ≤0.50 | 37.63% | Conversely, roughly 38% of authors almost never double-space |
| **Corpus-wide weighted double-space rate** | **0.5935** (621,196 / 1,046,616 sentence boundaries) | High baseline (typewriter-era habit), yet still provides discriminative power |
| `e-mail` exclusive (share=1.0) | 25.66% | |
| `email` exclusive (share=0.0) | 41.83% | By the late 1990s, `email` already exceeded half |
| `I_share` falling in 0.60–0.85 | ~33% | Non-discriminative |

**Summary**: Of the 3 textual features listed as "hard indicators" in `satoshi-profile.md` (double-spacing, no em dashes, writing e-mail rather than email), **only double-spacing is usable** on this 1992–1998 corpus; the other two are era defaults. This finding alone warrants inclusion in the methodology documentation.

---

## 6. Aggregation by From/Author and Candidate Ranking

### 6.1 Composite "Profile Proximity Score" (Explicit Formula, Adjustable Weights)

Six components are computed for each author and normalized to [0,1], using the measured values from §4 on a like-for-like basis as the Satoshi baseline:

```
s_double_space = clip(1 - |r - 0.9772| / 0.9772)
s_emdash       = clip(1 - em_per_10k / 2.0)
s_email_style  = email_hyphen_share            # Satoshi = 1.0
s_sent_len     = clip(1 - |L - 19.52| / 19.52)
s_first_person = clip(1 - |I_share - 0.7143| / 0.7143)
s_contraction  = clip(1 - |ab - 15.67| / 15.67)

Weights: double-space 0.30 / em dash 0.15 / e-mail 0.15 / sentence length 0.15 / first-person pronoun 0.15 / contraction 0.10
Missing components are re-normalized across the remaining weights
```

> Note: Because `s_emdash` is identically 1.0 for everyone, it simply adds a constant 0.15 to each person's score and **has no effect on ranking**; the actual ranking is determined by double-spacing + e-mail + sentence length + first-person pronoun usage.

### 6.2 Strict Intersection (All Four Hard Indicators Satisfied Simultaneously)

Criteria: `double-space ≥0.95` **and** `em dash = 0` **and** `e-mail share = 1.0` **and** `I_share ∈ [0.60, 0.85]`, with word count ≥5,000.

**Result: 0 individuals.**

Funnel (602 name-merged authors with ≥5,000 words):

| Step | Remaining Authors |
|---|---|
| Baseline (≥5,000 words, name-merged) | 602 |
| Double-space ≥0.95 | **10** |
| ...and em dash = 0 | 10 (because everyone is 0) |
| ...and `e-mail share = 1.0` | **1** |
| ...and `I_share ∈ [0.60, 0.85]` | **0** |

The 10 individuals with double-space ≥0.95 are:

| Double-Space Rate | Author | Words | e-mail share | I_share | Sentence Length | Proximity |
|---|---|---|---|---|---|---|
| 0.9805 | Jon 'Iain' Boone | 5,377 | (no occurrences of e-mail/email) | 0.741 | 26.23 | 0.9144 |
| 0.9791 | RYAN Alan Porter | 5,645 | (none) | 0.871 | 29.55 | 0.8096 |
| 0.9787 | Graham-John Bullers | 6,798 | 0.000 (uses `email`) | 0.512 | 48.21 | 0.5571 |
| 0.9761 | Lefty | 7,710 | 0.000 | 0.864 | 20.45 | 0.7729 |
| 0.9756 | Xcott Craver | 5,224 | 0.000 | 0.592 | 21.24 | 0.7958 |
| 0.9647 | (no display name, address only) | 5,012 | 0.000 | 0.862 | 14.74 | 0.7371 |
| 0.9622 | Eric Hollander | 5,412 | (none) | 0.736 | 18.60 | 0.9561 |
| 0.9572 | (no display name, address only) | 6,866 | 1.000 | 0.570 | 18.36 | 0.9085 |
| 0.9554 | John Draper | 9,749 | 0.000 | 0.752 | 21.76 | 0.7738 |
| 0.9520 | Jonathan Morton | 60,428 | 0.941 | 0.843 | 48.34 | 0.7560 |

**Interpretation**: Among those meeting the double-spacing threshold, the vast majority write `email` rather than `e-mail` (or do not use the word at all), and their pronoun ratios frequently diverge as well. **Not a single person matches multiple criteria simultaneously.**

### 6.3 Proximity Ranking TOP 40 (Name-Merged, ≥5,000 Words + ≥100 Sentence Boundaries)

Full file: `derived/ranking_name_merged_ge5000w.csv` (602 authors).
`pctds` = percentile of double-space rate within the cohort.

| # | Proximity | Author | Words | Double-Space | e-mail share | Sentence Length | I_share | Contractions/1k | pctds |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **0.9711** | Michael H. Warfield | 6,310 | 0.9496 | 1.000 | 18.72 | 0.647 | 15.69 | 97.1% |
| 2 | **0.9566** | Eric S. Johansson | 46,751 | 0.9177 | 0.909 | 18.67 | 0.692 | 15.72 | 90.7% |
| 3 | **0.9561** | Eric Hollander | 5,412 | 0.9622 | — | 18.60 | 0.736 | 12.38 | 97.9% |
| 4 | 0.9423 | Brad Huntting | 6,275 | 0.9340 | 1.000 | 19.73 | 0.815 | 12.27 | 94.9% |
| 5 | 0.9383 | Lee Tien | 7,420 | 0.8564 | 1.000 | 19.03 | 0.700 | 18.46 | 76.0% |
| 6 | 0.9357 | Shaen Bernhardt | 5,429 | 0.8384 | 1.000 | 18.28 | 0.761 | 15.29 | 73.3% |
| 7 | 0.9281 | John Deters | 12,200 | 0.8893 | 0.941 | 21.44 | 0.625 | 16.07 | 83.9% |
| 8 | 0.9249 | Frank Willoughby | 7,685 | 0.9202 | 1.000 | 21.89 | 0.762 | 11.06 | 91.6% |
| 9 | **0.9248** | Carl Ellison | 50,881 | 0.8995 | 0.925 | 23.67 | 0.699 | 14.88 | 86.3% |
| 10 | 0.9192 | Mark Aldrich | 6,620 | 0.8825 | 1.000 | 19.94 | 0.611 | 11.48 | 82.1% |
| 11 | 0.9144 | Jon 'Iain' Boone | 5,377 | 0.9805 | — | 26.23 | 0.741 | 13.39 | 99.1% |
| 12 | 0.9114 | Ben | 6,408 | 0.9066 | 1.000 | 19.30 | 0.587 | 21.69 | 88.2% |
| 13 | 0.9093 | David L Womack | 5,394 | 0.9212 | 0.750 | 16.35 | 0.767 | 15.76 | 91.9% |
| 14 | 0.9085 | (no display name) | 6,866 | 0.9572 | 1.000 | 18.36 | 0.570 | 8.45 | 97.7% |
| 15 | 0.9083 | John Kelsey | 9,632 | 0.8561 | 1.000 | 24.32 | 0.764 | 14.53 | 76.0% |
| 16 | 0.9073 | (no display name) | 13,748 | 0.8998 | 1.000 | 25.04 | 0.612 | 16.44 | 86.3% |
| 17 | 0.9052 | Eli Brandt | 17,472 | 0.8702 | 1.000 | 17.58 | 0.832 | 19.17 | 79.4% |
| 18 | 0.9021 | Claborne, Chris | 5,643 | 0.8981 | 1.000 | 17.97 | 0.644 | 8.33 | 86.1% |
| 19 | 0.9018 | Peter Hendrickson | 34,144 | 0.8965 | 1.000 | 15.92 | 0.658 | 10.34 | 85.7% |
| 20 | 0.9018 | Joey Grasty | 5,732 | 0.9269 | 1.000 | 19.04 | 0.848 | 7.68 | 93.0% |
| 21 | 0.9013 | Mark O. Aldrich | 11,424 | 0.9441 | 1.000 | 23.65 | 0.556 | 19.35 | 96.4% |
| 22 | 0.9012 | (no display name) | 9,159 | 0.8193 | 1.000 | 18.81 | 0.787 | 11.03 | 70.2% |
| 23 | 0.9011 | Joel McNamara | 9,057 | 0.8602 | 1.000 | 21.46 | 0.917 | 14.80 | 77.2% |
| 24 | 0.9004 | strick at Jihad | 6,407 | 0.9189 | — | 21.65 | 0.886 | 13.42 | 91.1% |
| 25 | 0.9001 | Joe Thomas | 9,169 | 0.8807 | 0.875 | 23.27 | 0.805 | 16.25 | 81.5% |
| 26 | 0.8984 | Jim Miller | 36,515 | 0.8951 | 0.971 | 18.16 | 0.820 | 9.50 | 85.3% |
| 27 | 0.8902 | Jim Gillogly | 31,364 | 0.7970 | 0.800 | 20.74 | 0.765 | 16.36 | 67.3% |
| 28 | 0.8886 | Against Moderation | 7,949 | 0.7852 | 1.000 | 18.97 | 0.934 | 15.35 | 65.6% |
| 29 | 0.8869 | andrew fabbro | 6,325 | 0.8598 | 1.000 | 23.96 | 0.865 | 13.91 | 77.0% |
| 30 | 0.8850 | Mark Shewmaker | 6,804 | 0.8489 | — | 20.56 | 0.516 | 17.05 | 74.9% |
| 31 | 0.8827 | M. Stirner | 5,488 | 0.8571 | 1.000 | 20.10 | 0.849 | 8.20 | 76.1% |
| 32 | 0.8805 | Zooko Journeyman | 7,486 | 0.8931 | 0.889 | 19.05 | 0.917 | 10.82 | 84.9% |
| 33 | 0.8799 | Andrew Loewenstern | 16,733 | 0.9322 | 0.714 | 23.14 | 0.739 | 10.88 | 94.2% |
| 34 | 0.8795 | Ryan Russell/SYBASE | 10,031 | 0.7267 | 1.000 | 22.29 | 0.626 | 16.25 | 58.1% |
| 35 | 0.8795 | Brian A. LaMacchia | 8,165 | 0.7814 | 1.000 | 22.31 | 0.670 | 11.02 | 65.1% |
| 36 | 0.8793 | Blake Coverett | 5,338 | 0.8008 | — | 21.27 | 0.873 | 15.92 | 67.8% |
| 37 | 0.8788 | Scott Collins | 25,213 | 0.8867 | 0.900 | 19.04 | 0.808 | 7.02 | 83.1% |
| 38 | 0.8760 | Murdering Thug | 11,008 | 0.7747 | 1.000 | 21.75 | 0.799 | 11.45 | 64.2% |
| 39 | 0.8743 | henry strickland | 5,754 | 0.7387 | — | 20.05 | 0.622 | 14.08 | 59.5% |
| 40 | 0.8741 | Mike McNally | 37,747 | 0.8960 | 1.000 | 23.94 | 0.862 | 21.30 | 85.6% |

**Looking solely at double-spacing** (≥20,000 words, name-merged), the top-ranked individuals are: Jonathan Morton 0.9520 (60,428 words), Alex Strasheim 0.9379 (35,627), (no display name) 0.9222 (31,431), Nathaniel Borenstein 0.9201 (29,807), Jeff Weinstein 0.9192 (25,257), Eric S. Johansson 0.9177 (46,751), jim bell 0.9169 (271,375), Hal 0.9168 (269,491), Robert A. Costner 0.9127 (24,183), Eric Hughes 0.9099 (202,776).

### 6.4 Did the Candidates Engage with the Terminology? (High Score ≠ On Topic)

Among the TOP 40 by proximity, only **6** individuals had **any** hit on `hashcash / b-money / bit gold / timestamp / P2P / bitcoin`:

| Author | Proximity | Word Count | Term Hits |
|---|---|---|---|
| Eric S. Johansson | 0.9566 | 46,751 | hashcash 108, timestamp 1, P2P 3 |
| Eric Hollander | 0.9561 | 5,412 | timestamp 7 |
| John Kelsey | 0.9083 | 9,632 | e-cash 2 |
| Peter Hendrickson | 0.9018 | 34,144 | e-cash 14, timestamp 2 |
| (No display name, 13,748 words) | 0.9073 | 13,748 | timestamp 21 |
| Joe Thomas | 0.9001 | 9,169 | timestamp 3 |

Conversely, there are **29** individuals with **double-space ≥0.90 and engagement with the above terms** (merged by name, ≥5,000 words; reproducible via `derived/ranking_name_merged_ge5000w.csv`):

| # | Author | Primary Address | Word Count | Double-Space | Proximity | Term Hits |
|---|---|---|---|---|---|---|
| 1 | Eric S. Johansson | `esj@harvee.org` | 46,751 | 0.9177 | **0.9566** | 112 |
| 2 | Eric Hollander | `hh@soda.berkeley.edu` | 5,412 | 0.9622 | **0.9561** | 7 |
| 3 | Andrew Loewenstern | `andrew_loewenstern@il.us.swissbank…` | 16,733 | 0.9322 | 0.8799 | 5 |
| 4 | Scott Brickner | `sjb@universe.digex.net` | 17,177 | 0.9287 | 0.8410 | 7 |
| 5 | Eric Hughes | `hughes@ah.com` | 202,776 | 0.9099 | 0.8202 | 54 |
| 6 | jim bell | `jimbell@pacifier.com` | 271,375 | 0.9169 | 0.8053 | 10 |
| 7 | Douglas R. Floyd | `dfloyd@io.com` | 5,838 | 0.9136 | 0.7936 | 4 |
| 8 | ghsvax! Hal Finney | `hal@uunet.uu.net` | 5,338 | 0.9305 | 0.7898 | 1 |
| 9 | Hubert Chan | `hubert@uhoreg.ca` | 11,162 | 0.9198 | 0.7889 | 103 |
| 10 | (No display name) | `marc.ringuette@gs80.sp.cs.cmu.edu` | 6,829 | 0.9096 | 0.7860 | 1 |
| 11 | Robert J. Woodhead | `trebor@foretune.co.jp` | 5,183 | 0.9184 | 0.7796 | 1 |
| 12 | Robert A. Costner | `pooh@efga.org` | 24,183 | 0.9127 | 0.7732 | 60 |
| 13 | Kent Borg | `kentborg@world.std.com` | 9,164 | 0.9364 | 0.7724 | 1 |
| 14 | Jonathan Morton | `chromi@chromatix.demon.co.uk` | 60,428 | 0.9520 | 0.7560 | **384** |
| 15 | Hal (Finney primary address) | `hfinney@shell.portal.com` | 269,491 | 0.9168 | 0.7510 | 128 |
| 16 | (No display name) | `nospam-seesignature@ceddec.com` | 13,217 | 0.9125 | 0.7509 | 10 |
| 17 | Nathan Zook | `nzook@bga.com` | 18,271 | 0.9024 | 0.7460 | 11 |
| 18 | (No display name) | `tzeruch@ceddec.com` | 9,957 | 0.9326 | 0.7411 | 2 |
| 19 | (No display name) | `jonwienke@aol.com` | 5,217 | 0.9292 | 0.7321 | 1 |
| 20 | Bill Sommerfeld | `sommerfeld@orchard.medford.ma.us` | 9,389 | 0.9177 | 0.7210 | 1 |
| 21 | (No display name) | `aba@dcs.exeter.ac.uk` | 31,431 | 0.9222 | 0.7114 | 20 |
| 22 | Mike Duvos | `mpd@netcom.com` | 74,602 | 0.9027 | 0.7112 | 9 |
| 23 | Nathaniel Borenstein | `nsb@nsb.fv.com` | 29,807 | 0.9201 | 0.7091 | 17 |
| 24 | Ryan Lackey | `rdl@mit.edu` | 25,441 | 0.9029 | 0.7080 | 11 |
| 25 | Alex Strasheim | `cp@proust.suba.com` | 35,627 | 0.9379 | 0.7022 | 8 |
| 26 | Tom Weinstein | `tomw@netscape.com` | 6,181 | 0.9314 | 0.6715 | 1 |
| 27 | (No display name) | `aba@atlas.ex.ac.uk` | 8,535 | 0.9278 | 0.6671 | 7 |
| 28 | Jim McCoy | `mccoy@ccwf.cc.utexas.edu` | 40,599 | 0.9034 | 0.6098 | 6 |
| 29 | Nickey MacDonald | `i6t4@jupiter.sun.csd.unb.ca` | 8,462 | 0.9468 | 0.5859 | 1 |

**Note on rows 21 and 27**: The display names for `aba@dcs.exeter.ac.uk` / `aba@atlas.ex.ac.uk` are empty, so automatic merging did not consolidate them under "Adam Back" (see §9.5).

**This is not a "suspect list."** The correct way to read it is: **these two axes (stylistic similarity vs. topical relevance) are largely non-overlapping on this corpus** — only 6 people in the top 40 by proximity have any hits on the target terms, while those with the most term hits (Adam Back 921, Robert Hettinga 509, Jonathan Morton 384, Anonymous 139, Hal Finney 128, Eric S. Johansson 112) are mostly not near the top in proximity (only Eric S. Johansson appears near the top of both). This is consistent with the previous round's conclusion that "the code axis vs. prose axis do not overlap" (see `satoshi-fingerprint-comparison.md` §II.3).

---

## 7. Term Scanning

### 7.1 Corpus-Wide Totals (Quoted Text Stripped, Body Only; `derived/keyword_totals.json`)

| Term | Hits | Notes |
|---|---|---|
| `digicash` | 2,033 | The main focus in the 1990s was Chaum's DigiCash |
| `chaum` | 1,416 | |
| `e-cash` | 2,649 | Includes `ecash` / `e cash` |
| `hashcash` | **2,427** | Includes `hash cash` |
| `timestamp` | 718 | |
| `adam back` | 752 | |
| `double spend` | 444 | |
| `wei dai` | 303 | |
| `P2P` / `peer-to-peer` | 64 | Rarely used in the 1990s |
| **`b-money`** | **58** | |
| `bit gold` | **2** | Both occurrences are on the hashcash list (2004) |
| **`bitcoin` (strict `\bbitcoins?\b`)** | **3** | **All in the 2012 hashcash list; cypherpunks 1992–1998 = 0** |
| `bit coin` (with space, `\bbit\s+coin\b`) | 5 | Refers to cryptographic currency denominations such as "1024-bit coin," **unrelated to Bitcoin** |

### 7.2 First Appearances (Measured; `derived/keyword_timeline.json`)

| Term | First Appearance Date | Author | Subject |
|---|---|---|---|
| timestamp | **1992-10-06** | Fen Labalme | crypto bibliography |
| e-cash | **1992-12-07** | Hal Finney (`ghsvax! Hal Finney`) | Anonymous address problems, etc. |
| P2P / peer-to-peer | **1993-04-29** | Nickey MacDonald | A link encryption protocol to crytique ;-) |
| **hashcash** | **1997-03-28** | **Adam Back** | `[ANNOUNCE] hash cash postage implementation` |
| **b-money** | **1998-11-27** | **Wei Dai** | `PipeNet 1.1 and b-money` |
| bit gold | **2004-08-25** | Jonathan Morton | A summary of the state of play (hashcash list) |
| bitcoin | **2012-06-16** | Bas Steendijk | Re: Hashcash and GPGPU (hashcash list) |

The dates 1997-03-28 for hashcash and 1998-11-27 for b-money match the public historical record — serving as a positive validation of corpus fidelity.

### 7.3 Year-by-Year Distribution (`derived/keyword_timeline.json`)

| Corpus:Year | Messages | hashcash | b-money | bit gold | e-cash | timestamp | P2P | bitcoin |
|---|---|---|---|---|---|---|---|---|
| cyp:1992 | 975 | 0 | 0 | 0 | 1 | 16 | 0 | 0 |
| cyp:1993 | 9,457 | 0 | 0 | 0 | 2 | 107 | 6 | 0 |
| cyp:1994 | 15,059 | 0 | 0 | 0 | 283 | 216 | 9 | 0 |
| cyp:1995 | 12,966 | 0 | 0 | 0 | 823 | 99 | 9 | 0 |
| cyp:1996 | 27,258 | 0 | 0 | 0 | 896 | 122 | 16 | 0 |
| cyp:1997 | 22,086 | **335** | 0 | 0 | 497 | 93 | 7 | 0 |
| cyp:1998 | 10,555 | 30 | **56** | 0 | 139 | 40 | 7 | 0 |
| hc:2004 | 713 | 1,400 | 2 | 2 | 1 | 3 | 10 | 0 |
| hc:2005 | 114 | 301 | 0 | 0 | 1 | 20 | 0 | 0 |
| hc:2006 | 102 | 194 | 0 | 0 | 0 | 2 | 0 | 0 |
| hc:2007 | 24 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| hc:2011 | 53 | 136 | 0 | 0 | 0 | 0 | 0 | 0 |
| hc:2012 | 6 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |

### 7.4 Authors with the Most Term Hits (Address-Level, `derived/keyword_authors.csv`)

| Author | Total Target Term Hits | hashcash | b-money | bit gold | e-cash | timestamp | P2P | bitcoin |
|---|---|---|---|---|---|---|---|---|
| Robert Hettinga | 920 | 6 | 0 | 0 | 476 | 6 | 21 | 0 |
| **Adam Back** (`adam@cypherspace.org`) | 624 | **599** | 2 | 0 | 1 | 15 | 5 | 2 |
| Jonathan Morton | 381 | **377** | 0 | **2** | 0 | 1 | 1 | 0 |
| **Adam Back** (`aba@dcs.ex.ac.uk`) | 327 | 181 | 15 | 0 | 67 | 32 | 0 | 0 |
| Hal (Finney, `hfinney@shell.portal.com`) | 185 | 0 | 0 | 0 | 122 | 5 | 1 | 0 |
| Lucky Green | 136 | 0 | 0 | 0 | 82 | 0 | 0 | 0 |
| Eric S. Johansson | 112 | 108 | 0 | 0 | 0 | 1 | 3 | 0 |
| Atom 'Smasher' | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bill Stewart | 104 | 3 | 0 | 0 | 12 | 14 | 2 | 0 |
| Hubert Chan | 103 | 102 | 0 | 0 | 0 | 0 | 1 | 0 |
| Wei Dai | 92 | 1 | **23** | 0 | 24 | **43** | 0 | 0 |
| Timothy C. May (`tcmay@got.net`) | 94 | 1 | 0 | 0 | 25 | 6 | 0 | 0 |

**Top 12 by Term Hits After Merging by Display Name (`derived/ranking_name_merged_ge5000w.csv`)**:

| Rank | Person | Word Count | Total Term Hits | hashcash | b-money | bit gold | e-cash | timestamp | P2P | Double-Space | Proximity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Adam Back** | 314,480 | **921** | **782** | 17 | 0 | 68 | 47 | 5 | 0.8869 | 0.7535 |
| 2 | Robert Hettinga | 715,362 | 509 | 6 | 0 | 0 | 476 | 6 | 21 | 0.4768 | 0.6613 |
| 3 | Jonathan Morton | 60,428 | 384 | 380 | 0 | **2** | 0 | 1 | 1 | 0.9520 | 0.7560 |
| 4 | Anonymous (merged pool, do not treat as one person) | 767,544 | 139 | 6 | 18 | 0 | 100 | 15 | 0 | 0.5529 | 0.6955 |
| 5 | Hal (Finney primary address) | 269,491 | 128 | 0 | 0 | 0 | 122 | 5 | 1 | 0.9168 | 0.7510 |
| 6 | Atom 'Smasher' | 10,729 | 113 | 113 | 0 | 0 | 0 | 0 | 0 | 0.5202 | 0.4985 |
| 7 | **Eric S. Johansson** | 46,751 | 112 | 108 | 0 | 0 | 0 | 1 | 3 | 0.9177 | **0.9566** |
| 8 | Hubert Chan | 11,162 | 103 | 102 | 0 | 0 | 0 | 0 | 1 | 0.9198 | 0.7889 |
| 9 | **Wei Dai** | 32,795 | 91 | 1 | **23** | 0 | 24 | **43** | 0 | 0.7833 | 0.7857 |
| 10 | Lucky Green | 99,294 | 87 | 0 | 0 | 0 | 87 | 0 | 0 | 0.3867 | 0.5765 |
| 11 | Kyle Hasselbacher | 7,131 | 82 | 82 | 0 | 0 | 0 | 0 | 0 | 0.7441 | 0.6612 |
| 12 | Ian Goldberg | 27,628 | 68 | 0 | 0 | 0 | 67 | 1 | 0 | 0.8202 | 0.7247 |

> "Anonymous" is the result of multiple anonymous sender addresses being merged under the same name, **not one person**; this row is included specifically as a reminder that name merging blurs anonymous identities together.

---

## 8. Key Figures Fact Sheet (Numbers Only, No Assertions)

All figures are from `derived/ranking_name_merged_ge5000w.csv` (name-merged) and `derived/watchlist.csv` (address-level). **These numbers are merely statistical features of the text and cannot establish anyone's identity.**

| Person | Name-Merged Word Count | Address Count | Double-Space | e-mail share | em dash | Sentence Length | I_share | Abbreviations/1k Words | Proximity |
|---|---|---|---|---|---|---|---|---|---|
| **Adam Back** | 314,480 (auto name-merged, 3 addresses)<br>**357,406 / 1,058 messages** (manually verified union of 6 addresses) | 3 → **6** | 0.8869<br>**0.8895** | **0.0068**<br>**0.0099** | 0 | 22.31<br>23.14 | 0.778<br>**0.7830** | 10.18<br>10.09 | 0.7535 |
| **Wei Dai** | 32,795 | 1 | 0.7833 | 0.7895 | 0 | 27.86 | 0.732 | 6.98 | 0.7857 |
| **Hal Finney** | Primary address `hfinney@shell.portal.com` alone: **229,613 words / 635 messages** (display name is only "Hal"); display name "Hal Finney" matches 3 other addresses totaling 26,101 words | 4 | 0.9182 (primary)<br>0.883 (name-merged) | **0.0122** (primary)<br>0.0 | 0 | 22.42 (primary)<br>20.36 | 0.735 (primary)<br>0.722 | 6.26 (primary)<br>8.16 | 0.7471 (primary)<br>0.7651 |
| **Nick Szabo** | 27,102 | 2 | 0.7914 | 0.7778 | 0 | 25.35 | **0.418** | 7.67 | 0.7515 |
| Timothy C. May | 1,327,145 | 6 | **0.3528** | 0.9227 | 0 | 23.25 | 0.641 | 12.45 | 0.7322 |
| Eric Hughes | 202,776 | 8 | 0.9099 | 0.2027 | 0 | **15.87** | 0.702 | 14.26 | 0.8202 |
| John Gilmore | 95,531 | 3 | 0.6922 | 0.4444 | 0 | 21.29 | 0.416 | 6.23 | 0.6927 |
| Perry E. Metzger | 186,935 | 8 | **0.4274** | 0.1667 | 0 | 18.66 | 0.727 | 15.74 | 0.6965 |
| Zooko Journeyman | 7,486 | 2 | 0.8931 | 0.8889 | 0 | 19.05 | 0.917 | 10.82 | 0.8805 |
| John Kelsey | 9,632 | 1 | 0.8561 | 1.000 | 0 | 24.32 | 0.764 | 14.53 | 0.9083 |
| Duncan Frissell | 185,634 | 2 | 0.8828 | 0.2708 | 0 | 20.54 | 0.551 | 10.00 | 0.7832 |
| Jim McCoy | 40,599 | 4 | 0.9034 | 0.000 | 0 | 35.00 | 0.761 | 1.77 | 0.6098 |
| Bill Stewart | 355,037 | 6 | 0.6717 | 0.1254 | 0 | 33.30 | 0.612 | 21.22 | 0.6121 |
| Robert Hettinga | 715,362 | 1 | 0.4768 | 0.5606 | 0 | 24.76 | 0.536 | 9.17 | 0.6613 |
| Jonathan Morton | 60,428 | 2 | 0.9520 | 0.9412 | 0 | 48.34 | 0.843 | 7.76 | 0.7560 |

**Observations Recorded Without Interpretation**:

- **Adam Back has 6 addresses** in the corpus (`aba@dcs.ex.ac.uk` 267,783 words / 732 messages, `adam@cypherspace.org` 46,478 / 232, `aba@dcs.exeter.ac.uk` 31,431 / 70, `aba@atlas.ex.ac.uk` 8,535 / 21, `aba@exe.ex.ac.uk` 2,960 / 2, `adam@hashcash.org` 219 / 1). Automatic "name merging" only merged the first 3 (314,480 words), because the `From:` display name for the other 3 was empty. **After merging all 6 addresses**: **357,406 words / 1,058 messages**, double-space **0.8895** (13,737/15,444), em dash 0, `e-mail` share **0.0099** (6 vs 602, almost exclusively writing `email`), sentence length 23.14, `I_share` 0.7830, abbreviations/1k words 10.09; term hits: hashcash **782**, b-money 17, e-cash 95, timestamp 47, P2P 5, bitcoin 2. **Differs from this round's Satoshi baseline (0.9772 / share 1.0) on both double-space and `e-mail` share.**
- Hal Finney's primary address `hfinney@shell.portal.com` has **229,613 words / 635 messages** (one of the largest authors in this corpus), double-space 0.9182, but an `e-mail` share of only **0.0122** (also almost exclusively writing `email`).
- Wei Dai has high hits for both b-money and timestamp (23 / 43), double-space 0.7833, `e-mail` share 0.7895.
- Nick Szabo's `I_share` is only **0.418** (noticeably skewed toward `we`), the single feature with the largest difference from Satoshi's 0.714.
- Timothy C. May's double-space rate is only **0.3528** (1.33 M words), one of the lowest tiers in this round.
- In the corpus, **`satoshi` appears only 5 times, all in "Masatoshi Shima" (designer of the Z-80)**; `vistomail` / `nakamoto` / `gmx.com` / `tutanota` appear **0 times** across both corpora. That is: **there is no trace of any known address of Satoshi himself in this round's corpora**.

---

## 9. Limitations and Biases (Must Be Read Together)

1. **The em dash feature fails on these corpora**: scanning all 246,430,563 bytes, `E2 80 94` (U+2014) appears **0 times**. The corpora are not pure ASCII (there are 100,557 high bytes in total), but after inspecting them one by one:
   - The vast majority are **binary attachments/garbled bytes** (uuencode, gzip, x86 machine code; e.g., `E2 80 B9` 3,567 times, `E2 80 B0` 1,596 times, in contexts like byte strings such as `ÿÿ‹ƒÃ`);
   - A small portion are UTF-8 accented letters (`0xC3` 27,124 times);
   - The only proper typographic character is 87 occurrences of `•` (`E2 80 A2`), from a 1997 **spam email** ("•50% Discount for the month of July").
   
   That is: **nobody on these two lists typed em dashes back then at all** (nor could 7-bit mail links transmit them). **"Not using em dashes" cannot be used to screen candidates among this group**, which is the most important methodological correction of this round. Side cost: this binary noise was counted as text into word counts and sentence lengths, which is one reason some authors' "average sentence length" is artificially inflated (recorded in §9.7).
2. **`e-mail` vs `email` has temporal drift**: in 1992–1994 it was almost always written `e-mail` (the standard spelling at the time), and after 1996 `email` became mainstream. Overall `email` accounts for 41.83%. **Comparing this feature across eras requires stratification by year**, which was not done in this round (a candidate for the next round).
3. **Line wrapping dilutes the double-space rate**: after merging wrapped lines, they are joined with a single space, so **sentence boundaries that fall at a line wrap are counted as single-spaced**. Estimated at ~72 characters per line, roughly 1–2% of sentence boundaries are affected. This bias applies uniformly to everyone, but depresses the overall rate.
4. **Handling of quotes**: only quoted lines starting with `>` were stripped. In cypherpunks, a large amount of **non-`>` quoting** of the "So and so writes:" style was not removed, causing other people's text to be attributed to the author. This is a source of noise, especially for frequent debaters.
5. **Author merging is unreliable (empirically showing how off it can be)**: out of 9,194 addresses, roughly 30–40% represent one person with multiple addresses (Adam Back has 6 addresses, Eric Hughes 8, Timothy May 6, Bill Stewart 6, mostly due to era/institution changes). This round's "name merging" is heuristic (display-name normalization), **producing both over-merging (different people with the same name) and under-merging**. A typical empirically observed under-merge: **Adam Back's `aba@dcs.exeter.ac.uk` (31,431 words) and `aba@atlas.ex.ac.uk` (8,535 words) have empty display names, so automatic merging completely failed to group them under him** (rows 21 and 27 in §6.4 are precisely two such "(no display name)" entries). Conversely, there is also the risk of merging different people together (for example, multiple generic names like "Anonymous", "Ben", "Bill"). Rows marked "(no display name)" in the tables retain only the address and cannot be reliably merged. **Conclusion: for any per-author row-level numbers, first check whether its address count and display names have been manually verified.**
6. **The archives themselves have corruption**: some `From:` headers were mangled by MHonArc (e.g., `From: whitakerNeternity.demon.co.uk.demon.co.uk`), leading to erroneous address extraction or missing addresses. Empirically, **51** cypherpunks messages yielded no usable address (1993: 12, 1994: 20, 1995: 16, 1997: 3) and were skipped in the statistics. Also: the two corpora **share only 2 overlapping addresses** (`ben@algroup.co.uk` Ben Laurie 1,202 words, `rdump@river.com` Richard Johnson 870 words), so the two corpora represent essentially independent populations—which also means this round cannot perform a "cross-corpus consistency check for the same person."
7. **MIME / attachment noise was not stripped**: only quoted-printable / base64 decoding was performed; `multipart/*`, HTML bodies, PGP ciphertext blocks, and attached binary files are still in the message bodies (empirically, the entire corpus contains 100,557 high bytes, the vast majority being garbled binary attachments). In the cypherpunks archive, messages with `Content-Transfer-Encoding` account for about 0.2% (37/15,087 in 1994), and hashcash 23% (QP, decoded). **PGP blocks / code / machine code get counted into word counts and sentence lengths, inflating some authors' "average sentence length"** (e.g., Graham-John Bullers 48.21 and Jonathan Morton 48.34 are clearly caused by technical text).
8. **Uneven coverage across years**: 1992 has only 975 messages (starting in September), whereas 1996–1997 have 22,000–27,000 messages each. **1991 does not exist**. The hashcash list archive only starts from 2004-03, so **hashcash list discussions from 1997–2003 are missing**.
9. **Sensitivity to sample-size thresholds**: I used "name-merged ≥5,000 words + ≥100 sentence boundaries", yielding 602 people. Changing the threshold (e.g., ≥1,000 words → 1,318 people) changes the ranking. Authors on the list with 5,000–7,000 words (such as #1 Michael H. Warfield with only 6,310 words) have very wide confidence intervals for their double-space rate.
10. **The proximity score is heuristic**: the weights were set by me, and the components are normalized absolute distances. **Changing the weights changes the ranking** (the same criticism as in `satoshi-fingerprint-comparison.md` §II.1: non-uniform denominators/weights → unstable rankings). All components are in the CSV and can be recalculated independently.
11. **Baselines from different measurement definitions must not be mixed**: this round's double-space baseline of 0.9772 comes from the "after merging wrapped lines" definition, whereas the 96.1%/94.8% in `satoshi-profile.md` comes from the "within physical lines only" definition; the abbreviation rates of 15.67 and 28.3 also come from different corpora + different word lists. **Cross-document citations must specify the measurement definition.**
12. **Coverage stops at 1998 / 2012**: there is no cypherpunks data for 1999–2003, nor hashcash data after 2008-10. The window truly close to 2008 (1999–2008) is **empty** in this round's corpora—this is the gap most in need of filling in the next round.
13. **No identity assertions are made**: all results are statistical similarities and term co-occurrences. The conclusion of the previous round still stands—stylometry alone cannot be conclusive in an era of short texts, deliberate style switching, and writing conventions shared by many people.

---

## 10. Recomputation Method

```bash
cd /Users/daniel/workspace/satoshi/cypherpunks-hashcash-stylometry

# 1) Re-download cypherpunks 1992-1998 (7 files, ~228 MiB)
bash fetch_cypherpunks.sh

# 2) Re-download hashcash mbox (Gmane NNTP, ~8 minutes)
python3 fetch_hashcash_nntp.py

# 3) Full stylometric measurement (~80 seconds, both corpora combined)
python3 stylometry.py            # -> derived/author_stats.csv, message_index.csv, summary.json

# 4) Recompute Satoshi baseline on the same basis (using local pilot-mailfilter's metzdowd mbox)
python3 baseline_satoshi.py      # -> derived/metzdowd_satoshi_baseline.json

# 5) Population distribution, proximity ranking, keyword authors, watchlist table
python3 ranking.py               # -> derived/ranking_*.csv, population_distribution.json, keyword_*.csv, watchlist.csv

# 6) Annual timeline and keyword first appearances
python3 timeline.py              # -> derived/keyword_timeline.json
```

### Persisted File Inventory

| Path | Contents |
|---|---|
| `cypherpunks-hashcash-stylometry/raw/cypherpunks/cyp-{1992..1998}.txt` | Raw annual archives (239,805,120 bytes) |
| `cypherpunks-hashcash-stylometry/raw/hashcash/hashcash-gmane-nntp.mbox` | Raw mbox (6,626,043 bytes, 1,013 messages) |
| `.../raw/hashcash/…` + `evidence/nntp-xover-hashcash.tsv` | NNTP overview index |
| `.../evidence/http-cyp-*.headers.txt` | HTTP response headers for each annual file (200 / Content-Length / ETag) |
| `.../evidence/hashcash-nntp-evidence.json` | NNTP banner / GROUP / XOVER / fetch results |
| `.../evidence/freelists-hashcash-archives.html` | freelists 403 page (proving unavailability) |
| `.../evidence/gmane-web-hashcash.html` | Gmane web 404 page |
| `.../evidence/hashcash-org-mlist.html` | hashcash.org/list page (pointing to Gmane and freelists) |
| `.../evidence/venona-1992-early-months.txt` | Measured counts for 1 message each from 1992/03, 05, and 06 |
| `.../evidence/ranking-run.log` | Full output of the ranking script |
| `cypherpunks-hashcash-stylometry/derived/author_stats.csv` | **All metrics and counts for 9,194 addresses** |
| `.../derived/message_index.csv` | **Message-by-message index of 99,426 emails** (author/date/word count/sentence boundary/keywords) |
| `.../derived/ranking_name_merged_ge5000w.csv` | Merged ranking of 602 author names (with percentiles) |
| `.../derived/ranking_ge20000w.csv` / `ge5000w` / `all_ge1000w` | Three sample-size tiers of address-level rankings |
| `.../derived/population_distribution.json` | Quantiles for each metric + discriminative power statistics |
| `.../derived/strict_signature_authors.csv` | Strict intersection (empty in this round) |
| `.../derived/keyword_authors.csv` / `keyword_totals.json` / `keyword_timeline.json` | Keyword aggregation, totals, year-by-year breakdown, and first appearances |
| `.../derived/watchlist.csv` | Address-level details for watchlist figures |
| `.../derived/metzdowd_satoshi_baseline.json` | Same-basis Satoshi baseline + metzdowd population comparison |

### Corpus Fingerprints (First 16 hex digits of SHA-256, for verifying re-download consistency)

| File | Bytes | SHA-256[:16] |
|---|---|---|
| cyp-1992.txt | 2,254,089 | `0c2e56ee7b88326c` |
| cyp-1993.txt | 21,564,267 | `5034da979828fa24` |
| cyp-1994.txt | 34,176,952 | `376e93b215fa49cc` |
| cyp-1995.txt | 29,133,386 | `f0417eb3c4291eda` |
| cyp-1996.txt | 61,664,183 | `2ac28e6c545573a9` |
| cyp-1997.txt | 59,523,642 | `e6b23de800de07a2` |
| cyp-1998.txt | 31,488,001 | `f36ec73f4ce3eafe` |
| hashcash-gmane-nntp.mbox | 6,626,043 | `84bc4f369d0ee2dc` |

---

## 11. Top Two Additions Needed for the Next Round

1. **Fill the 1999–2003 window**. In this round, cypherpunks only goes up to 1998 and the hashcash list only starts in 2004, leaving **the intervening 5 years empty**, whereas 1999–2003 happens to be the period when b-money / bit gold / hashcash discussions were densest and closest to 2008. Candidate sources: the successor list to cypherpunks (`cryptography@metzdowd.com` is already available locally for 2004–2008; 1999–2003 must be sourced separately), later archives such as `cypherpunks@al-qaeda.net`, and files from other years on cryptome.
2. **Redo `e-mail` vs `email` with year-by-year stratification**. This feature exhibits strong temporal drift (in 1992 almost everyone wrote `e-mail`, whereas after 1998 `email` exceeded half); failing to stratify gives a misleading impression. Once stratified, it may regain discriminative power.
