# New Hypothesis Investigation: Did Satoshi Nakamoto Participate in Other Open-Source Projects Before 2008?

> Hypothesis (proposed by the user): **Before developing Bitcoin, Satoshi Nakamoto should have participated in other open-source projects**; therefore, we can first examine what tools people used for open-source collaboration before 2008 (especially forums/communities such as P2P Foundation), and then see whether we can **trace potential authors backwards through code repository search**.
>
> Approach in this round: first map "what collaboration tools were used in that era + whether those archives still exist today," then empirically test "whether the code repository/archive search path can actually trace authors backwards." All numbers were produced by our own runs in this round; the methodology and statistical definitions are listed at the end of the document.
>
> Related files: `satoshi-profile.md` (profile and screening criteria), `candidate-scorecard.md` (candidate scorecard), `p2p-code-audit-round1.md` (P2P code audit round 1).

---

## 0. First Framing the Hypothesis in a Testable Form

"He participated in other open-source projects" is not directly testable on its own; what can be tested are the **three types of traces** it would leave in public materials, each with different prerequisites for searching:

| Trace Type | What It Specifically Is | What Must Be Known First to Search It | Pre-2008 Carriers |
|---|---|---|---|
| **A Code style** | 4-space indentation, `if (x)`, `//` comments, `C`-prefixed class names, `f`-prefixed booleans, `NULL`, C++98, wxWidgets/Win32 | **The project or author must already be known** (no public backend today supports "search by style") | CVS/SVN repositories on various forges, source tarballs |
| **B Commit metadata** | Committer name, email address, account name | **The name/email must already be known** to trace backwards (otherwise one can only search forwards) | Forge commit logs, `AUTHOR`/copyright lines in tarballs |
| **C Discussion-area text** | Double space after a period, hyphenated `e-mail`, no em dashes, short sentences, `I think`/`probably` | **Only the community/list needs to be known**; statistics can be run across the entire archive | Mailing list mbox files, forums, wikis |

**This determines the capability boundaries of the two paths**:
- A and B are targeted weapons for "**suspect already identified → verify**," not search weapons for "finding someone from scratch."
- C is the only path that can "**start from scratch and scan an entire community**" — in this round, we therefore turned it into an empirical test (§4 Pilot B).

---

## 1. Taxonomy of Pre-2008 Open-Source Collaboration Tools (Mapping)

For the full empirical test, see `pre2008-collab-tooling-archive-map.md` (321 lines, sections A–D + searchability summary table + list of unreached targets). **Key points directly relevant to this hypothesis**:

### 1.1 What "Contributing Together" Actually Relied On in That Era

| Layer | Mainstream Form Before 2008 | Searchable Today? |
|---|---|---|
| **Primary arena for discussion/collaboration** | **Mailing lists** (Mailman/pipermail, eZmlm, Majordomo, SourceForge lists), not forums | ✅ Most archives still exist; see 1.2 |
| Forums/BBS | Slashdot, Kuro5hin, Advogato, Usenet, later Ning communities | ⚠️ Old Slashdot posts + comments can be fetched with curl (on-site search returns 403); Kuro5hin is parked; Advogato **302 redirects to Wayback** |
| Wikis | **P2P Foundation Wiki** (MediaWiki, first version 2006-06-30), Wikipedia | ✅ **`api.php` works, CirrusSearch full-text search works** (46,204 pages / 152,090 edits / 2,292 users) |
| Code hosting | **SourceForge (CVS/SVN mainstay)**, Gna!, Savannah, BerliOS, Alioth, later Google Code (2006) | ⚠️ See §2; SWH covers origins from these old forges |
| Version control | **Mainly CVS / SVN**; git only appeared in 2005 | ✅ Verifiable data point: in the 2018 static archive of Debian Alioth, `svn 545 / cvs 471 / git 496 / bzr 54 / hg 25 / darcs 5` |
| Release announcements | Freshmeat/Freecode, SourceForge project emails | ❌ Freecode ceased updates (2014-06-18), live site returns 403 |

### 1.2 Four Entry Points Most Useful for "Scanning Textual Fingerprints" (All Empirically Tested in This Round)

1. **MARC (marc.info) — the only entry point for 1990s mailing lists that is "curl-accessible + supports full-archive body text search"**: `cypherpunks` goes back to **1991-02**, `cryptography` to **1996-12**, `linux-kernel` to **1994-04**; search via `?l=<list>&s=<term>&q=b`, and raw single-message text via `&q=mbox` is `text/plain`. **Date-range filtering is not supported.**
2. **Wayback is the sole channel for dead sites**: the original `p2pfoundation.net/backups/p2p_research-archives/` URL now returns 404, but Wayback preserved **42 months from 2007-11 → 2011-05** (41 `.txt.gz` mbox files), empirically verified to return real emails (used in §4.7 of this round).
3. **Gmane has degraded to NNTP-only** (38,220 groups can still be pulled): `gmane.mail.spam.hashcash` has **1,013 messages / 2004-03-04 → 2012-06-17**; `gmane.network.peer-to-peer.p2p-hackers` covers **2006-03 → 2020-08**; however, `gmane.comp.security.cypherpunks` only starts from **2013-07** (the 1990s segment is not there).
4. **P2P Foundation Wiki's `api.php`**: supports full-text search + fetching by title/revision + enumeration (used in this round to inspect the first revision of the Bitcoin page; see §4.8).

### 1.3 Three "Gap" Facts Confirmed Along the Way

- **The active P2P-Foundation mailing list (Mailman3 + HyperKitty, lists.ourproject.org) has no 2008 data**: empirical mbox export for the entire year 2008 was **0 bytes**, with the earliest data starting 2011-01 — to obtain pre-2008 P2P Foundation discussions, **the only route is those 42 months on Wayback**.
- **The p2pfoundation.ning.com community has been taken offline by the site owner** (page text verbatim: "This social network has been taken offline by its owner"), leaving only Wayback.
- **`p2p-hackers` (the core P2P research circle mailing list from 2000–2005) is not a searchable resource today** (the original site is behind Cloudflare/parked, and the Gmane copy only starts from 2006-03) — meaning "the P2P corpus most worth scanning" is missing its most critical first half.

### 1.4 Two Measurement Pitfalls to Keep in Mind (Empirically Observed During Mapping)

1. **Cloudflare blocks by UA**: sourceforge / slashdot returned **403** with a browser UA, but returned **200** when switched to `curl/8.7.1`. Using the wrong UA will cause an "accessible archive" to be misjudged as "dead."
2. **In this environment, TCP/TLS connections to savannah.gnu.org / tigris.org / java.net / lists.cpunks.org failed directly** (other sites on the same network segment returned 200) — so these four are marked "unreached in testing," and **cannot be judged as dead sites based on this**.

---

## 2. Feasibility of Code Search Backends (Audit)

For the full empirical test, see `code-search-backend-feasibility.md` (476 lines, 12 service-by-service sections, all based on real curl runs on the same day). **Below are the verdicts that need to be cited in this report**:

### 2.1 Decisive Empirical Tests (Directly Answering "Can We Find the Author via Code Repository Search?")

| Backend | Usable Anonymously? | Content Search | Upper Date Filter | Pre-2008 Coverage |
|---|---|---|---|---|
| GitHub `/search/code` | ❌ Requires a PAT (the 403 in this run was due to shared-IP core quota exhaustion, not auth rejection; "authentication required" comes from official documentation) | ✅ | ❌ **No date qualifiers whatsoever** | ❌ `created:<2008-01-01` has **1** repository across the entire site (Ruby), `+ language:C++` = **0** |
| GitHub web code search | ❌ Login gate (`logged_in:false`) | ✅ | ❌ | ❌ |
| Sourcegraph public instance | ✅ Anonymous | ✅ + regex | ⚠️ `repo:has.commit.before(...)` **empirically always returns empty** (cannot even find already-indexed wxWidgets) | ⚠️ Only old projects migrated to GitHub |
| grep.app | ❌ 100% `429` + Vercel challenge from local egress (even robots.txt is blocked) | ✅ (one successful payload obtained via proxy) | ❌ | ⚠️ Biased toward high-star repositories (wxWidgets/amule/audacity are present; small DC++ mirrors have 0 hits) |
| searchcode.com | ❌ Legacy API returns `404` (both hosts return 404) | New API is usable anonymously, but **searches only one repository at a time** | ❌ | ❌ |
| Debian codesearch | ✅ Anonymous (`/api/v1/search` 200) | ✅ + RE2 regex | ❌ **Indexes sid only** (verbatim from FAQ) | ❌ Current Debian source packages, not 2008 snapshots |
| **Software Heritage** | ✅ Anonymous, **hard rate limit of 10 requests/minute** | ❌ **No content search** (`content/search` 404) | ⚠️ Can only enumerate origins and then fetch revision `date` (SF CVS empirically goes back to 2003-06-15) | ✅ Broadest coverage, including `rsync://a.cvs.sourceforge.net/…`, gna.org, berlios.de, alioth, code.google.com |
| Google Code Archive | ⚠️ Objects are fetchable, **no full manifest** (bucket list 401, `downloads*.json` 403, `/archive/search` returns only an HTML shell) | ❌ | ❌ | ⚠️ Final-state zip per project (empirically contains only `.svn` working copy, **no history**) |
| SourceForge | ⚠️ REST is challenged by Cloudflare; downloads section works | ❌ | ❌ | ✅ Empirically verified 2001 `DCPlusPlus-0.02-src.zip` (76,328 bytes) is downloadable |
| Internet Archive | ⚠️ CDX works, but **4+ occurrences of 503 Temporarily Offline in this run** | ❌ | ⚠️ Crawl timestamp ≠ code era | Web page / download link layer only |
| Open Hub / Freecode | ❌ 403 Cloudflare / merged into SF then 403 | — | — | — |
| GH Archive / BigQuery | GH Archive is anonymous but **starts 2011-02-12**; BQ requires a GCP project | — | — | ❌ No 2008 events |

### 2.2 Three-Sentence Conclusions

1. **No backend simultaneously supports "content search + date upper bound + language."** Therefore, "scanning all pre-2008 C++ code in a single query" is impossible today.
2. The most intuitive route via GitHub **fails on sheer volume**: across the entire site, there is only 1 repository created before 2008, and 0 in C++ — that cohort of Windows C++ code from the CVS/SVN era is **simply not on GitHub**, leaving only SWH's offline pipeline of "enumerate origins → fetch dated revisions → bundle → local grep."
3. **The cost of the offline route is a hard constraint**: SWH allows 10 requests/minute (the 10th call in the same minute gets 429, `Expected available in 48 seconds`), which at 4–6 calls per origin yields roughly **100–150 origins/hour**; covering the entire web requires ingesting the 19 GB annex dataset (`revisions-until-2018-02-13.txt.gz`) → a **week-scale engineering effort**. The tiering given by the audit: targeted retrieval of known candidates = hour-scale; building a local corpus of a "CVS-era target subset" = day-scale; full archive = week-scale.

### 2.3 How This Audit Revises This Round's Assessment

- The style-selectivity measurement previously performed in §3.3 using Debian codesearch is **valid, but does not cover 2008** (it only has sid) — what it measures is "how much code in today's Debian still looks like this," not "how much existed in 2008."
- Therefore, the proper positioning of "reverse lookup by style" is: **verifier + ranker**, and it can only be used when the search has "already narrowed down to specific candidates/projects."

---

## 3. Pilot A: Whether Reverse Lookup via GUI Toolchain Can Establish the "Full Set of Pre-2008 C++ Projects"

### 3.1 Rationale

One of the hardest technical features in the profile is **wxWidgets (3,671 references in the v0.1 source code)**. In the 2000s, native Windows C++ open-source projects defaulted to MFC; those using wxWidgets were a minority. Thus, "pre-2008 wxWidgets projects" form a small universe that **can be enumerated externally**. This round walked through this route for the first time.

### 3.2 Enumeration Results

**(a) Official application list on the wxWidgets website** (Wayback snapshot `wxwidgets.org/apps2.htm`, 2004 edition, verified retrievable; the page is a frameset, with the main body in `apps2.htm`)

The page describes itself as "a selection," i.e., **incomplete**, totaling 46,377 characters. Among them, entries related to P2P/cryptography/networking that have **never appeared in existing candidate dossiers**:

| Project | Official Description | Relevance to Profile |
|---|---|---|
| **BitWise Chat** | "an encrypted, full-featured, ad-free instant messaging network built with wxWidgets", including a Professional edition | **Encryption + P2P instant messaging + wxWidgets**; the only new entry unearthed from this page in this round that "matches on all three axes simultaneously"; 0 mentions in existing dossiers |
| **Shinkuro** | Cross-enterprise-boundary "secure file sharing", "secure instant messaging", "secure screen sharing" | Secure file sharing / IM; need to check whether it is open source |
| **Difro** | "one key 64-bit encryption program" for Linux/Windows, with GUI provided by wxWidgets | Cryptography tool + wx |
| **aMule** | "P2P filesharing… compatible with the eMule/eDonkey network" | Already covered in the dossier (`edonkey-verification.md`) |
| **ShareDaemon** | "Linux port of the eDonkey2000 file sharing client" | eDonkey ecosystem; already covered |
| **wxCheckSums** | Checksum (SFV/MD5) tool | Cryptographic tool, but not P2P |
| **BOINC** | Distributed computing client | Distributed, but not a P2P protocol itself |

→ **This single page yielded 3 names not in existing dossiers**, showing that "enumerating by GUI toolchain" genuinely expands the candidate universe rather than spinning wheels.

**(b) "Packages using wxWidgets" in the Debian archive** (Debian Code Search internal API verified working; see §2)

`#include <wx/wx.h>` hits **121 source packages** in the current Debian archive. Overlap with existing dossier candidates: `amule`, `boinc`, `filezilla`, `poedit`, `wxmaxima`, etc. In other words: **this enumeration is complete and reproducible on the open-source Unix side, but it cannot capture Windows-only closed-source/small projects from that era** — which is precisely what the profile most closely resembles.

### 3.3 Upper-Bound Test: How Finely Style Markers Can Filter a Real C++ Corpus

Running the profile's style markers one by one on Debian Code Search (**note: it only indexes sid, i.e., current unstable, not a 2008 snapshot** — see §2.1) and taking their intersection:

| Query | Matching Packages |
|---|---:|
| `bool f[A-Z][a-zA-Z0-9_]*` (`f`-prefixed booleans) | 228 |
| `#include <wx/wx.h>` (wxWidgets) | 121 |
| `class C[A-Z][a-zA-Z0-9_]* *:` (`C`-prefixed classes) | 1,241 |
| `f` booleans ∩ wxWidgets | 23 |
| **`f` booleans ∩ wxWidgets ∩ `C`-prefixed classes** | **16** |

**How to read this number**: intersecting the three axes compresses ~30,000 source packages down to 16 (≈0.05%), which is **technically very sharp**; however, all 16 remaining packages are massive multi-origin codebases (firefox, thunderbird, ceph, audacity, wxwidgets itself…), because **style statistics are at the "package level" rather than the "author level,"** plus large projects bundle third-party code. That is to say: **this funnel only makes sense after already narrowing down to a handful of candidate projects; it cannot be used to trawl the entire web for individuals.**

---

## 4. Pilot B (Most Critical): Discriminative Power of Textual Fingerprints in a Contemporaneous Community Archive — Using Satoshi Nakamoto as Positive Control

### 4.1 Why Run This Control

One of the strongest criteria in the profile is "**double-spacing after periods 96%**." Yet no one had ever measured: **in a real community, what proportion of active authors write this way?** If half of people double-space, this criterion has no search value; if only a few percent do, then it is a usable scanner. Moreover, there is a natural **positive control** here: Satoshi Nakamoto himself posted on the `metzdowd.com` cryptography mailing list in 2008-10/11; running the same pipeline **must elevate him to the top ranks for the method to be credible**.

### 4.2 Corpus and Methodology

- Source: `https://www.metzdowd.com/pipermail/cryptography/`, **60 monthly mboxes from 2004-01 → 2008-12** (`.txt.gz`, verified directly downloadable, 6.1 MB total)
- Scale: **8,418 emails**, **595 distinct `From` identities**; among them, **74 authors accumulated ≥100 sentence boundaries** (the threshold for statistical inclusion)
- Methodology: body text only; strip `>`-quoted lines and signatures; sentence boundary = `[.!?]` (optionally followed by a quote/parenthesis) followed by ≥1 space and non-whitespace after the space; **double space = ≥2 spaces after that sentence boundary**; decimals (e.g., `1.5`) excluded

### 4.3 Results

| Double-Space Rate Threshold | Passing Authors (Base 74) | Share |
|---|---:|---:|
| ≥90% | 5 | **6.8%** |
| ≥85% | 9 | 12.2% |
| ≥80% | 12 | 16.2% |
| ≥75% | 22 | 29.7% |
| ≥60% | 33 | 44.6% |

**Positive control passed**: **Satoshi Nakamoto = 94.7% (132 sentence boundaries, 4,275 words, 15 emails), ranking 3rd among the 74 authors.** Ahead of him are David Wagner (97.9%) and John Kelsey (97.3%).

### 4.4 Four Reproducible Conclusions from This Empirical Test

1. **The criterion works, but is not sharp enough**: used alone, the strongest textual criterion retains **6.8%** of authors in this type of community (the ≥90% tier). Applied to a community of over a thousand people like P2P Foundation, dozens of people would still remain — it can only serve as a **ranker**, not a **filter**.
2. **Criteria are "register-dependent"**: the **median post length of this same cohort on this mailing list is 130–300 words**, whereas Satoshi Nakamoto's median post length on bitcointalk in the profile is **52 words** (his own median here is 263 words). → **Length-based criteria such as "short posts, 35% of posts ≤25 words" fail completely across registers**; forum data cannot be used to threshold mailing lists, and vice versa. This is a methodological pitfall discovered in this round.
3. **Some axes carry no signal at all in this corpus**: across all 8,418 emails over 5 years, **U+2014 (em dash) appears 0 times**. Technical mailing lists in the 1990s–2000s were generally written in pure ASCII, with `--` substituting for `——`. Thus, criteria such as "does not use em dash" have **zero discriminative power** in email corpora (in the profile, it was measured from forum posts / the whitepaper).
4. **The corpus itself has engineering pitfalls**: pipermail mboxes **obfuscate email addresses with ` at `, drop `Content-Transfer-Encoding` headers, and leave small amounts of residual quoted-printable escapes in the body**. A cleaning protocol must be fixed before computing these statistics, otherwise "non-ASCII character counts" will silently read as 0 (measured in this round: only 10 non-ASCII characters across the entire corpus, originating from residual escapes in a few messages).

---

### 4.5 Supplementary Verification: Double-Spacing Measured in the Same Email Across Two Independent Archives

The same 2008-10-31 announcement email preserves this feature in two mutually independent archives:

| Archive | Raw Form | Sentence Boundaries in Email | Double Spaces | Word Count |
|---|---|---:|---:|---:|
| `metzdowd.com` pipermail monthly mbox | Plaintext mbox | 7 | **7 (100%)** | 277 |
| `marc.info/?l=cryptography&m=122558139832010&b=2` | Raw message inside HTML `<pre>` | 7 | **7 (100%)** | 288 |

→ **Conclusion: This fingerprint is not a rendering artifact of a single archive; it is reproducible across archives.** Two caveats apply: ① MARC's `b=2` raw page mixes `List:/Subject:/From:/Date:/Message-ID:` **in front of the body** along with a `[Download RAW message or body]` line; failing to strip them causes the headers to be counted as body text (the same email would be counted as 8 sentence boundaries and 318 words); ② even after stripping the headers, an 11-word difference remains between the two archives (277 vs 288), indicating that axes like "word count" are unstable across archives, and **only structural features such as double-spacing are stable across archives**.

### 4.6 Another Gap: The First Half of the Core P2P Research Mailing List `p2p-hackers` Is Unavailable

(Note: P2P Foundation's own `p2p_research` list is **not** in this situation — it was recovered via Wayback, see §4.7. This section refers to a different list.)

Measured results for `p2p-hackers` (the core mailing list of the P2P research community from 2000–2005):

- `lists.zooko.com/pipermail/p2p-hackers/` → Blocked by Cloudflare (cannot curl directly)
- `zooko.com/pipermail/p2p-hackers/` → Domain parked (redirects to a lander page)
- `metzdowd.com` / `mailman.stanford.edu` → 404

In other words: **the 2000–2005 P2P research community corpus is not a searchable resource today** (the Gmane copy only starts from 2006-03). This directly weakens the feasibility of "performing textual fingerprint scanning on the P2P research community" — which is also why §4.7 could only scan those 42 months of P2P Foundation.

### 4.7 Supplementary Run on Target Community: The P2P Research Mailing List (The Community Named by the User)

Mapping (§1) revealed that the original archive path of P2P Foundation's `p2p_research` list returns 404 today, but **Wayback preserved 42 months from 2007-11 → 2011-05**. Based on this, this round downloaded **26 monthly mboxes from 2007-11 → 2009-12** (`pilot-mailfilter/p2presearch/`, 14 MB) and ran the same pipeline (lowering the threshold to ≥60 sentence boundaries because the list volume is small).

| Metric | Value |
|---|---:|
| Number of `From` identities | **106** |
| Those reaching ≥60 sentence boundaries | **41** |
| Double-space rate ≥90% | **1 person** (2.4%) |
| ≥80% | 3 people |
| ≥75% | 5 people |

Top of the ranking (full table is in `analyze2.py` output / `author_multiaxis.json`):

| Double-Space Rate | Sentence Boundaries | Word Count | Author |
|---:|---:|---:|---|
| 97.1% | 69 | 2,769 | Matt Cooperrider (**very small sample**) |
| 88.1% | 1,031 | 30,545 | Stan Rhodes |
| 85.0% | 5,762 | 153,025 | Ryan Lanham |
| 76.7% | 1,328 | 51,611 | Andy Robinson |
| 63.4% | 93 | 4,315 | Alex Rollin |
| … | | | |
| 4.6% | 22,849 | 931,829 | Michel Bauwens (founder of P2P Foundation) |
| 1.7% | 18,024 | 587,435 | Paul D. Fernhout |

**Three Conclusions:**

1. **In this community, double-spacing is a rare feature (1/41 ≈ 2.4%)** — sharper than the cryptography list's 6.8%. The reason is straightforward: the P2P Foundation circle consisted of post-2007 Gmail/webmail client users, whereas the metzdowd crowd were veteran engineers trained on typewriters. → **The selectivity of the exact same criterion differs by 3x across different communities; baselines must be measured before scanning.**
2. **All 5 people on the list are public-identity, verifiable, real-name community members**, with no hidden "anonymous yet stylistically similar" authors. In other words: **performing a full-archive textual fingerprint scan on this community produced no new candidates in this round** — which in itself is an accountable interim conclusion (and this was the starting-point community of the user's hypothesis).
3. **The corpus only starts from 2007-11**: everything prior to that was deleted. Therefore, "the collaboration history on P2P Foundation forums before 2008" **cannot be traced back at all** at the mailing-list layer, and can only rely on the wiki (starting 2006-06-30) and Wayback's `p2pfoundation.net/Wiki*` paths.

### 4.8 Two Verifiable Facts on the P2P Foundation Wiki Side (Directly Queried via `api.php` in This Round)

| Page | First Revision | Author | Notes |
|---|---|---|---|
| `Bitcoin` | **2009-02-12T02:19:41Z** | **Mbauwens** (Michel Bauwens) | **One day later** than Satoshi Nakamoto's P2P Foundation registration date (2009-02-11); not written by Satoshi Nakamoto |
| `Nakamoto Satoshi` | **2023-12-04T15:07:09Z** | Choiyongkwan | Modern creation, not historical material |
| `Satoshi` site-wide search | — | — | `totalhits = 77`, modern entry references |

→ Conclusion: **There are no editing traces left by Satoshi Nakamoto himself between 2008–2010 in the P2P Foundation wiki**; the earliest action regarding Bitcoin on the wiki was Bauwens creating the page on 2009-02-12.

---

## 5. Overall Assessment: How Far Can This Path Go

### 5.1 Searchability of the Three Types of Traces: Measured Conclusions Differ

| Trace | Can It Be Searched "From Scratch" | Hard Constraints Measured in This Round |
|---|---|---|
| A Code style | **No** | No public backend supports "querying by code style"; style can only be measured on **known candidate files**. Intersecting three axes (wx + `f` booleans + C-prefixed classes) narrows ~30,000 Debian packages down to 16 packages, but **all of them are giant multi-origin projects**, and statistics are at the package level rather than author level — it can only verify, not search for people |
| B Commit metadata | **No** (wrong lookup direction) | Knowing only that "someone has a similar style" without a name/email, commit logs cannot help; conversely, as long as a candidate name can be provided, forges and SWH can look up their pre-2008 commits |
| C Discussion forum text | **Yes, but only as a ranker** | On the most suitable corpus (metzdowd cryptography list 2004–2008, 8,418 messages / 595 identities / 74 qualifying authors), the strongest single criterion "double-spacing ≥90%" still leaves **6.8%** of authors; the positive control (Satoshi Nakamoto himself at 94.7%, ranked 3rd) proves the pipeline works, but also shows **it produces a ranking, not an answer**. Switching to the target community (P2P Research 2007-11→2009-12, 106 identities / 41 qualifying authors), the same criterion leaves only **2.4%** (1 person), **and that 1 person has a sample size of only 69 sentence boundaries and is a real-name public member** |

### 5.2 Can the "Complete Set of Pre-2008 C++ Projects" Be Enumerated?

**Open-source Unix side: Yes.** The Debian archive is enumerable and reproducible (`#include <wx/wx.h>` → 121 source packages).

**Windows-only closed-source/small project side: Cannot be completely enumerated; one can only rely on one-off lists.** In this round, from the wxWidgets official website's applications list (snapshots of the 2004 and 2006 versions; the page describes itself as "a selection"), only **3 new names never seen in the archives** were retrieved: **BitWise Chat** (encrypted IM + wxWidgets), **Shinkuro** (secure file sharing/IM/desktop sharing, download pages existed in 2003–2005), and **Difro** (64-bit encryption tool); plus `wxCheckSums`. The P2P/crypto content on this page saw **no new additions** between the 2004→2006 versions, indicating that this list is already saturated and **further digging will not yield additional volume**.

### 5.3 What Can Be Said About the Hypothesis Itself

- The hypothesis **can neither be confirmed nor falsified**: there is no direct evidence in public materials of "Satoshi Nakamoto's attribution traces in a pre-2008 open-source project," nor was any found in this round.
- However, the hypothesis **is tightly constrained by this round's technical mapping**: if such traces exist, they could only reside in "mailing list/forum text" or "a specific project's repository"; **there is no general-purpose method of "scanning codebases to make candidates surface."**
- **The target community side has already been scanned in this round** (26 months of the P2P Research mailing list + first revisions on the P2P wiki): **no anonymous yet stylistically matching author appeared**, and the first revision of the Bitcoin page on the wiki was written by Bauwens on 2009-02-12, not Satoshi Nakamoto. In other words, within the corpus accessible in this round, the starting community of the user's hypothesis **is empty**.
- Practical implication: **the next round should not "scan codebases," but rather "lock down communities + lock down candidate lists + rank by stylometric fingerprints + verify with code metrics"**; and the corpus feasibility of the "lock down communities" step has already been measured item by item in this round's mapping (§1).

---

## 6. Recommendations for the Next Round (Ordered by Cost-Effectiveness)

| # | Action | Why It Is Worth Doing | Expected Output |
|---|---|---|---|
| 1 | Point the stylometric fingerprint pipeline at **the remaining pre-2008 mailing list archives verified to be retrievable**: MARC's `cypherpunks` (from 1991-02) / `cryptography` (from 1996-12), Gmane NNTP's `hashcash` (1,013 messages, 2004-03→2012-06), the remaining 2010–2011 months of `p2p_research` in Wayback, and cypherpunks 1992–1998 annual plain text (GitHub `Famicoman/cypherpunks-mailing-list-archives`, tested at 264 MB downloadable) | This is the only path for "scanning from scratch"; this section has proven that the pipeline runs, positive controls work, and the criteria are usable | A shortlist of authors matching "double-space rate ≥90% + low exposure + terminology hits (hashcash/b-money/timestamp)," **and a baseline must first be measured for each community** (two baselines measured in this round: cryptography list 6.8%, P2P community 2.4%) |
| 2 | For the shortlist produced by #1, search forges/SWH one by one for **pre-2008 commits** and code, and run the same metrics as Round 1 | Class A/B traces are verification weapons and are only effective on a shortlist | Shortlist narrowed down to single digits, ready for profile comparison |
| 3 | Verify whether the 3 newly uncovered wx entries from this round (BitWise / Shinkuro / Difro) are open source and whether pre-2008 code can be obtained | Zero coverage in existing records; the only new candidate source in this round | Either add measurable candidates, or archive and close as "closed-source, code unobtainable" |
| 4 | P2P Foundation archive side: the wiki side was confirmed queryable in this round (`api.php` available, starting 2006-06-30); the next step is to **compile active wiki contributors for 2006–2008 by user dimension** and list accounts that are "unattributed/low-edit but stylistically distinctive" | This is the only pre-2008 P2P community corpus in this report that has not yet been measured | Wiki contributor shortlist |
| 5 | Apply for a GitHub fine-grained token only if "broader code-side coverage" is needed | `code-search-backend-feasibility.md`: unavailable anonymously; however, even with a token, pre-2008 Windows C++ code is practically absent from GitHub (`created:<2008-01-01` + C++ = **0**) | Low marginal return; not recommended as a priority |

---

## 7. Methodology and Limitations (This Round)

1. **All numbers were self-run in this round**: scripts are at `pilot-mailfilter/analyze.py` and `pilot-mailfilter/analyze2.py`; corpora are at `pilot-mailfilter/*.txt.gz` (metzdowd 2004–2008, 60 monthly mboxes, 6.1 MB) and `pilot-mailfilter/p2presearch/*.txt.gz` (P2P Research 2007-11→2009-12, 26 months, 14 MB); output JSONs: `pilot-mailfilter/funnel_5y.json` (metzdowd 2004–2008 funnel), `pilot-mailfilter/author_doublespace.json` (2008 single year), `pilot-mailfilter/author_multiaxis.json` (metzdowd multi-axis), and `pilot-mailfilter/p2presearch/author_multiaxis.json` (P2P Research multi-axis).
2. **The double-space definition is implemented independently from this project's profile file**: the profile definition comes from bitcointalk posts; this round's definition comes from email mboxes. The two **are not directly interchangeable in cross-register comparisons** (see §4.4 point 2).
3. **No deduplication/merging of "author identity strings"**: the same person appears with multiple variants in `From` (e.g., Leichter has 4 variants in the corpus); this round's counts are based on raw `From` values, so the identity count is inflated and the count of qualifying authors is conservative (the same person may be split into two or three entries).
4. **Subsequent follow-up project verification**: the open-source status and source code availability of BitWise/Shinkuro/Difro have been verified separately in `wxwidgets-three-projects-source-audit.md`; the original pilot sections of this report retain their scope as of the time of writing. What remains undone is compiling P2P wiki contributors for 2006–2008 by user dimension, and the conclusions in §2 regarding historical code retrievability from other forges remain unchanged.
5. **Wayback stability**: across multiple calls to Wayback in this round, two returned **"Internet Archive: Temporarily Offline"**, along with 503/522/empty responses, recovering after retries. Any conclusion relying on Wayback should be treated as **intermittently available**; downloading the 26 monthly mboxes of P2P Research used 3 retries and ultimately succeeded 26/26.
6. **UA pitfalls**: Cloudflare blocks by UA (sourceforge/slashdot returned 403 with a browser UA, 200 with a curl UA); in this environment, TCP/TLS failed directly for some sites. All determinations that "a site is dead" have been re-verified, and any site that could not be reached in testing is uniformly marked as unreachable rather than dead.
7. **References two parallel mapping documents**: `pre2008-collab-tooling-archive-map.md` (tooling/archive surface) and `code-search-backend-feasibility.md` (search backend feasibility), both based on live curl tests on the same day, with raw capture evidence in `probe/`.
8. **This report makes no candidate inferences**: this round produced no new named candidates, so `candidate-scorecard.md` is not updated.
