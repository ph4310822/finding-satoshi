# Source Code Availability Audit of Three Projects from the wxWidgets Application List: BitWise Chat/IM, Shinkuro, Difro

> Audit targets: Three names "never seen in the dossier" unearthed in the previous round (`pre2008-hypothesis-research-round.md` §3.2) from the official wxWidgets website application list (Wayback snapshots of `wxwidgets.org/apps2.htm`): **BitWise Chat / BitWise IM**, **Shinkuro**, and **Difro**.
> Audit objectives: ① Whether they already existed before 2008 (historical existence); ② Whether they were open-source and under what license; ③ Whether the source code can actually be obtained (or only binaries); ④ Who the project authors/companies are (identity layer).
> Methodology: All conclusions were empirically verified in this round using `curl` (web/Wayback/SourceForge/SWH/GitHub/Google Code/archive.org) and `web_search`, with URLs, HTTP status codes, byte counts, or verbatim page text attached. All raw forensic files are saved in `wx-three-audit/raw/`.
> **Boundary statement: This report performs fact-checking only. It does not perform authorship attribution, does not propose any project author, company, or contributor as Satoshi, and does not evaluate their "similarity" to the profile.**
> **Status: This round has been wrapped up and closed. Verified conclusions are in §0–§5; remaining unverified items are consolidated in §0.1 and labeled item-by-item as "Unverified / Partially Verified", and are not used as confirmed facts.**

---

## 0. One-Page Summary

| Project | Historical Existence (≤2008) | Open-Source License | Pre-2008 Source Code Available | Author / Company | One-Sentence Characterization |
|---|---|---|---|---|---|
| **BitWise Chat / BitWise IM** | ✅ First public release 2002-03-17 (self-reported); v1.0 on 2004-03-02; listed on wxWidgets list starting 2004-04 | ❌ **Never open-sourced**. Proprietary EULA, granting license only for "binary code version" | ❌ **Binaries only** (installers/zip/dmg/"Linux tarball" are all binaries) | Individuals: **Kevin Hock, Jon McKenzie**; Company: **BitWise Communications, LLC** (founded 2003, Oxford, OH) | Defunct freemium closed-source IM product; source code unavailable |
| **Shinkuro** | ✅ Company founded early 2002; product 2.0.2.1110 (2004-03 page) → 2.0.2.1580 (2006–2008); listed on wxWidgets list starting 2004-04 | ❌ **No open-source license observed**. Commercial/preview software; download requires accepting an export control statement; features unlocked via registration key | ❌ **Binaries only** (Windows/Mac/Linux/FreeBSD installers) | Company: **Shinkuro, Inc.** (Washington DC area); Founders: **Steve Crocker (CEO), Jeffrey Kay (CTO)** | R&D company product with clear founder profiles; closed-source, source code unavailable |
| **Difro** | ✅ Registered on SourceForge **2001-01-28**; 0.0.1 on 2001-02-03, 0.2 on 2001-06-27, wxDifro 1.0 on 2002-11-10; listed on wxWidgets list starting 2004-10 | ✅ **Is an open-source project**: SourceForge project license labeled **GNU GPL (current page states GPLv2)** | ✅ **Has source release packages** (`Fullsource/0.0.1`, `Fullsource/0.2`, `Fullsource/1.0/wxDifro-src-1.0.zip`, 24.4 KB, 2002-11-10); ⚠️ **Source bytes themselves unverified**—download in this round was blocked by Cloudflare (403), see §0.1 U1 | SourceForge accounts: **afroplex = J.R. Wessels**, **diginux = Jordan Wilberding**, **madelinegmm = Madeline Gabeline Milligan Mase** | The **only genuinely open-source** project of the three and the only one with pre-2008 source code, and extremely small in size (source package on the 24 KB scale) |

**Three Points Most Prone to Misjudgment (All Ruled Out)**
1. **Difro's Linux "tarball" is not source code**—`LinuxGUI/0.2/difro-linux-0.2.tar.gz` and `.zip` belong to the LinuxGUI (graphical user interface) binary distribution directory; source code is placed separately in the `Fullsource/` directory, explicitly named `*-src-*` or `*Fullsource*`.
2. **difro.com is unrelated to the Difro encryption project**—Wayback's 2005-01-31 snapshot shows `difro.com` was a German pet food company, "Difro Heimtiernahrung" (currently parked on a domain trading page).
3. **Lots of same-name noise**—`bitwise*`, `shinkuro*`, and `Difro*` on GitHub/Software Heritage are all unrelated modern repositories (see §2.4 / §3.4 / §4.5 for details).

---

## 0.1 Unverified / Partially Verified Items (Wrap-Up Checklist; Do Not Treat as Confirmed Facts)

| # | Item | Status | How Far Verified | What Is Missing / How to Supplement |
|---|---|---|---|---|
| U1 | **Actual bytes of Difro's source packages** | ⚠️ **Unverified** | Only confirmed "file entries exist + dates + sizes + GPL license"—cross-supported by three sources: live project page (200), live file RSS (200, 18 entries, including `Fullsource/1.0/wxDifro-src-1.0.zip` 2002-11-10), and Wayback 2010 file list (200, 24.4 KB / 376 downloads) | Local egress IP was hit by site-wide SourceForge Cloudflare challenge (`cf-mitigated: challenge`; even positive control `projects/amule/` returned 403); **zip was not downloaded and not verified to actually contain wx GUI source files and GPL headers**. Switch network/browser session and re-fetch `https://sourceforge.net/projects/difro/files/Fullsource/1.0/wxDifro-src-1.0.zip/download` |
| U2 | **Technical details of the "Difro encryption program" itself from Difro's source code** (algorithm, meaning of key derivation "one key 64-bit", lines of code) | ⚠️ **Unverified** | Only have the project's self-description "one key 64-bit encryption" and file size (source zip 24.4 KB) | Depends on U1 to obtain the source code; `Docs/0.2/difro-doc-0.2.zip` in the directory was also not fetched |
| U3 | **Whether Shinkuro actually used wxWidgets** | ⚠️ **Partially Verified** | Sole source is the official wxWidgets website application list (self-reported starting 2004-04-16); the project's own products/about/download/faq pages **never mention** wxWidgets/wxWindows | No source code, no README, and no release notes available to check. Retain "single self-reported source" characterization |
| U4 | **Whether Shinkuro ever had any license text / was ever open-sourced** | ⚠️ **Partially Verified (by negative evidence)** | Judged as "no open-source license observed": `license.php` was historically 404 (Wayback), download page only has an export control statement, activation relies on a registration key; SWH / GitHub / Google Code / SourceForge all have zero code for it | Full end-user license text not obtained (may be embedded in the installer's EULA; requires finding the installer binary in archives) |
| U5 | **Final status of Shinkuro's domain/site** | ⚠️ **Partially Verified** | Currently `curl` returns 000 / (52) Empty reply across the board, DNS A record is still 70.88.139.92; last valid archive is 2014 (pivoted to DNSSEC; file sharing "new version in development") | No archives available after 2014; whether the company was dissolved or the domain changed hands is unverified |
| U6 | **Whether BitWise was ever open-sourced or had a source leak after 2008** | ⚠️ **Partially Verified** | Both 2002 and 2008 license versions are proprietary ("binary code version"); GitHub 0 results, no Google Code project, no relevant items on archive.org; site operated until 2016, domain expired in 2019 | No web-wide code corpus search (such as Sourcegraph/grep.app) conducted; cannot 100% rule out unofficial copies |
| U7 | **Strength of negative evidence for "non-existent" on SourceForge/Google Code** | ⚠️ **Partially Verified** | Google Code archive 403 = non-existent (verified using a random name as negative control); `sourceforge.net/projects/{shinkuro,bitwisechat,bitwise-im,bitwiseim}` have no crawl records in Wayback CDX | Internet Archive CDX returned 503/offline pages multiple times in this round, so empty-result queries may have missed crawls; furthermore, SourceForge directory search itself was blocked by Cloudflare 403, making live "project name does not exist" verification impossible |
| U8 | **Association between DTIC_ADA437851 (DyCER, 2005) and Shinkuro** | ⚠️ **Unverified** | Only related at the level of an archive.org full-text search hit; Shinkuro does not appear in that item's metadata description | Need to download and verify its full PDF page by page |
| U9 | **Submission source of the three entries in the wxWidgets list** | ⚠️ **Unverified** | Can only confirm verbatim page body content and appearance dates (BitWise/Shinkuro first seen 2004-04-16, Difro 2004-10-10) | Submitter (self-submitted by project vs. entered by wx maintainers) cannot be determined from the archives |

> The above U1–U9 **do not alter the three main conclusions in §0** (BitWise is closed-source binaries only; Shinkuro is closed-source binaries only; Difro is GPL open-source with pre-2008 source release packages); they only mark the boundaries of each conclusion and the remaining forensic work.

---

## 1. Starting Point Correction: Exact Appearance Times of the Three Entries in the wxWidgets List

The previous round's report stated "Wayback snapshot `wxwidgets.org/apps2.htm`, 2004 edition." Actual verification found: **the 2004-02-23 edition did not yet contain these three entries**; BitWise / Shinkuro first appeared in the 2004-04-16 snapshot, and Difro first appeared in the 2004-10-10 snapshot. This does not change the conclusion, but the timestamps in the dossier should be corrected.

| Snapshot Timestamp (CDX Measured) | Fetch Result | BitWise | Shinkuro | Difro |
|---|---|---|---|---|
| `20040223092723` | HTTP 200, 63,415 B | 0 | 0 | 0 |
| `20040416045424` | HTTP 200, 69,286 B | **9 (first seen)** | **5 (first seen)** | 0 |
| `20041010015911` | HTTP 200, 95,177 B | 9 | 5 | **2 (first seen)** |
| `20041119023729` / `20050204232528` / `20050702021208` / `20051102091042` / `20051223083818` / `20060111100701` | All HTTP 200 | Non-zero | Non-zero | Non-zero |
| `20060406030538` | HTTP 200, 129,004 B (253 `<dt>` entries in full text) | 9 | 5 | 2 |

(Counting method: `grep -o -i "<kw>" <file> | wc -l` = number of string occurrences, not line count.)

Forensic command (example):
```
curl -sS -L -o apps2-20040416045424.html -w "%{http_code} %{size_download}\n" \
  "https://web.archive.org/web/20040416045424id_/http://www.wxwidgets.org/apps2.htm"
# → 200 69286
```

Original text of list entries (`apps2-20040416045424.html`, verbatim):

- **BitWise Chat**: `BitWise is available from www.bitwisechat.com for Windows, Linux and Mac OS X. BitWise is an encrypted, full-featured, ad-free instant messaging network built with wxWidgets. The Professional version, with additional security and privacy, is available from www.bitwisecommunications.com.` (Two external links: `http://www.bitwisechat.com`, `http://www.bitwisecommunications.com`)
- **Shinkuro**: `Shinkuro allows secure file sharing across enterprise boundaries. Shinkuro also includes secure instant messaging and secure screen sharing, to give you a complete collaboration environment. Available for Windows, Linux and MacOS X.` (External link: `http://www.shinkuro.com/products.php`)
- **Difro** (first appeared in `20041010015911`, remaining verbatim unchanged thereafter through the 2006 edition): `A one key 64-bit encryption program designed for Linux and Windows. There is a console version, and also a GUI version provided by wxWidgets.` (External link: **`http://sourceforge.net/projects/difro/`** — this is the key lead: Difro's official site is the SourceForge project page itself)

> Note: On the official wxWidgets website, these three entries belong to a "self-reported/recommended list"; the page describes itself as *a selection*, meaning **submitted by the project owners or maintainers**, and is not in itself independent technical evidence. Difro's use of wxWindows is corroborated by the project's own description and news entries (see §4.1); BitWise's use of wx is corroborated by its license page listing the *wxWindows license* as an included third-party license (see §2.2); Shinkuro's use of wx has **only this single self-reported piece of evidence** (see §3.5).

---

## 2. BitWise Chat / BitWise IM

### 2.1 Historical Existence (Timeline, All from Archived Original Texts)

| Date | Fact | Evidence |
|---|---|---|
| 2002-02-17 | Project conceived ("conceived on February 17, 2002 in a car trip back to school over President's Day weekend") | Wayback `bitwisechat.com/about.php` 2003 snapshot (`raw/bitwisechat-about-2003.html`, HTTP 200) |
| 2002-02-24 | First client-to-client message (Perl prototype) | Wayback `bitwiseim.com/history.php` 2008 snapshot (`raw/bwim-history-2008.html`, HTTP 200) |
| 2002-03-17 | First public release (then called BitWise Chat) | Same as above; 2008 `about.php` also writes "the first public release of [what was then called] BitWise Chat was on March 17th, 2002" |
| 2002-12-08 | 0.2.0 complete rewrite, introducing full automatic encryption | `bwim-history-2008.html`: "on December 8th, 2002, a completely revamped service was released, offering security and privacy through automatic encryption of all messages and file transfers" |
| 2003 | BitWise Communications, LLC founded | `raw/bwim-about-2008.html`: "BitWise Communications, LLC was founded in 2003, but BitWise IM began in 2002" |
| 2004-03-02 | Version 1.0 released (Windows/Linux/Mac OS X) | Same as above |
| 2008-07-03 | Site still operating; product tiers Personal (formerly BitWise Chat) / Plus / Professional (formerly BitWise Communications) | Wayback `bitwisechat.com/` 2008 snapshot (`raw/bitwisechat-2008.html`, HTTP 200, 15,901 B) |
| 2008 download page | Version 1.7.3: Windows installer 3.32 MB / Windows zip 2.82 MB / Mac disk image 8.34 MB / Linux **tarball 3.20 MB** / Routing Server 363 KB | Wayback `bitwiseim.com/download.php?directlinks` 2008 snapshot (`raw/bwim-directlinks-2008.html`, HTTP 200) |
| 2012-02-20 | Official website still active (news item on server maintenance) | Wayback `bitwiseim.com/` 2012 snapshot (`raw/bwim-root-2012.html`, HTTP 200, 16,878 B) |
| 2016 | Official website still online (page structure same as before) | Wayback `bitwiseim.com/` 2016 snapshot (`raw/bwim-root-2016.html`, HTTP 200, 17,993 B) |
| 2019 | **Domain expired**, returning Hover's "bitwiseim.com is expired" page | Wayback `bitwiseim.com/` 2019 snapshot (`raw/bwim-root-2019.html`, HTTP 200, 6,081 B) |

Live probing:
- `http://www.bitwisechat.com/` → **HTTP 403**, redirecting to `https://www.hugedomains.com/domain_profile.cfm?d=bitwisechat.com` (domain has been acquired and listed for sale by HugeDomains)
- `http://www.bitwisecommunications.com/` → **HTTP 200**, 217,869 B, title `BitwiseCommunications.com is for sale - Premium  Domain` (DomainMarket listing page, asking price **$500**) — the original company site no longer exists
- `http://www.bitwiseim.com/` → **HTTP 403** (153 B, block page); already expired in Wayback 2019

### 2.2 Open-Source Status: **Never Open-Sourced** (Decisive Original Texts)

**2002 Client License** (Wayback `bitwisechat.com/cgi-bin/download.cgi` 2002-04-14 snapshot, `raw/bitwisechat-download-2002.html`, HTTP 200, 12,292 B):

> "BitWise CLIENT LICENSE AGREEMENT … This product is experimental, and is provided to you free of charge… **Jon McKenzie and Kevin Hock ("Authors")** don't owe anything to you… even though the software is free, **you may not give it to anybody else**… if we find that you are distributing your copy of the program, you will be excluded from the service in the future."

**2008 License Page** (Wayback `bitwiseim.com/license.php` 2008 snapshot, `raw/bwim-license-2008.html`, HTTP 200, 29,841 B; page states "License Agreement last updated November 16th, 2005"):

> "BitWise Communications, LLC ("Authors") grants Licensee a non-exclusive and non-transferable license to reproduce and use for personal or internal business purposes **the binary code version of the Software** for use with the Service, provided any copy must contain all of the original proprietary notices."
> Short version: "The Software may not be used for commercial or business purposes without also purchasing BitWise IM Professional… Even though the Software is free, **it may not be redistributed without written permission of the authors**."

The same page explicitly lists the included third-party licenses: **The wxWindows license**, JPEG, TIFF, PortAudio, Speex, Vovida Software License — this is **independent corroboration** that the BitWise client was indeed built on wxWidgets (mutually corroborating the wxWidgets official website list).

**Source Code Availability Determination: Binary-Only.** All artifacts offered on the download page are installers / zip / dmg / tarball (all binary distribution packages, and subject to the "binary code version" clause above). Additionally, the archived record for `bitwisechat.com/cgi-bin/license.html` (CDX `20020805103950`) has status **404** and cannot serve as a supplemental source.

A piece of corroborating evidence regarding the paid/licensing policy change (the author's own blog): Wayback `kevinhock.com/blog/archives/2004/07/releases_licens.html` (2005-04-11 snapshot, HTTP 200) — 2004-07-06 "Releases, Licenses, and Reality": "One very important change… is the new license agreement with 1.0.2 (retroactive after 30 days to previous versions). Until now, the free BitWise could be used for any purpose, but we can no longer offer such generous usage. Now, non-personal usage of BitWise will require purchasing a Professional Group."

### 2.3 Authors / Company (Identity Layer; Verifiable Facts Only)

- **Two individual authors**: `Jon McKenzie` and `Kevin Hock`. They appear on the 2002 official homepage ("BitWise Chat is a pioneer effort by Kevin Hock and Jon McKenzie") and in the 2002 client license text ("Jon McKenzie and Kevin Hock (\"Authors\")").
- **Company**: `BitWise Communications, LLC`, founded in 2003, mailing address **P.O. Box 331, Oxford, OH 45056, USA**, toll-free phone 1-800-647-6573; the page states © 2007.
- **Important disambiguation notice (explicitly stated on the original site)**: `raw/bwim-contact-2008.html` (Wayback 2008, HTTP 200): "**We are not associated with the BitWise Communications based in Peoria, Illinois.**"
- Author's personal site: `kevinhock.com/blog/` ("the finger-keyboard synapse"), archived from 2004–2006 (e.g., `/blog/archives/2004/07/the_first_bitwi.html` on 2004-07-24 records building a voice chat prototype using PortAudio + Speex); **this domain now fails to resolve** (`curl: (6) Could not resolve host: www.kevinhock.com`).

### 2.4 Search Results from Other Submission Channels

| Channel | Query | Result |
|---|---|---|
| GitHub API | `search/repositories?q=bitwisechat` | HTTP 200, `total_count: 0` |
| Software Heritage | `origin/search/bitwise/` (limit 50) | HTTP 200; all 50 results are unrelated modern repositories (`BitWiseAshu`, `bitwisesingh`, …), **no BitWise IM** |
| Google Code Archive | `…/v2/code.google.com/bitwisechat/project.json`, `bitwiseim` | Both HTTP 403 (this archive returns 403 for non-existent projects; verified with a random name as a negative control), **no Google Code project** |
| SourceForge | Archive CDX lookup for `sourceforge.net/projects/bitwisechat`, `bitwise-im`, `bitwiseim` | No crawl records at all (by comparison, Difro has multiple crawls from 2001–2022), **no SF project** |
| archive.org Item Search | `q=bitwise im` | All 4 hits are unrelated (mechanical calculator, 3D-printed parts, Macintosh Mania, Romanian CHIP DVD-ROM 2006-04; checked the DVD's table-of-contents page `CHIP DVD 04-2006.html` word for word, **no mention of BitWise**) |
| Wikipedia | `en.wikipedia.org/wiki/BitWise_IM` | HTTP 404 (no article) |

---

## 3. Shinkuro

### 3.1 Historical Presence (Timeline)

| Date | Fact | Evidence |
|---|---|---|
| Early 2002 | Company founded ("Shinkuro was founded in early 2002 by Internet veterans Steve Crocker and Jeffrey Kay", located in the Washington, DC area, privately funded) | Wayback `shinkuro.com/about.php` 2004 snapshot (`raw/shinkuro-about-2004.html`, HTTP 200) |
| 2002-07-23 | Domain first seen in archive | CDX `shinkuro.com` → `20020723010257 … /  200` |
| 2003-02 | Site already had about/contact/discuss forums | CDX: `20030203205210 /about.htm 200`, `20030215100318 /contact.php 200` |
| 2004-03-24 | Products page: **Latest version 2.0.2.1110**; secure file sharing + secure IM + secure screen sharing; "runs on Windows 2000 and XP and Mac OS X Panther"; "Linux coming soon!" | `raw/shinkuro-products-2004.html` (HTTP 200, 4,859 B) |
| 2006-06-20 | Products page: **2.0.2.1580**; "runs on Windows 2000 and XP, Mac OS X, Linux, and FreeBSD" | `raw/shinkuro-products-2006.html` (HTTP 200, 5,326 B) |
| 2007 | Download page requires checking agreement to an **export control notice**; FAQ explains 2048-bit RSA key pairs + 256-bit AES, message-level encryption (not over SSL), relay servers, and LAN auto-discovery | `raw/shinkuro-download-2007.html` (HTTP 200, 5,522 B), `raw/shinkuro-faq-2007.html` (HTTP 200, 14,835 B) |
| 2008-02-10 | About page still states founded in early 2002 by Crocker & Kay; latest version 2.0.2.1580; © 2003-2008 | `raw/shinkuro-about-2008.html` (HTTP 200, 6,116 B) |
| 2014 | Site reduced to About/Contact only; focus shifted to **DNSSEC deployment (DHS-funded project)**; file-sharing software "new version in development"; © 2003-2014 | `raw/shinkuro-root-2014.html` (HTTP 200, 4,866 B) |
| Present | `http://shinkuro.com/`, `https://shinkuro.com/`, and `https://www.shinkuro.com/` all return **curl (52) Empty reply / HTTP 000**; DNS A record still points to `70.88.139.92` (NS is domaincontrol.com) | Live measurement in this audit |

### 3.2 Open Source Status: **No Open Source License Found** (Commercial / Preview Binary Distribution)

- The products, download, and registration pages have **no** source code download, no link to a full license text, and no code/browse entry point; the download mechanism is "check agreement to export control → Continue", and the activation mechanism is a **registration key**:
  > "There are several advanced features of Shinkuro that are not enabled in the unregistered version… Sharing of subdirectories / Unlimited relay users (limited to 5 in unregistered version) / Screen broadcasting… **Registration during the open beta period is free.**" — `raw/shinkuro-register-2007.html` (HTTP 200, 4,691 B)
- Export control terms (verbatim from download page):
  > "Shinkuro file sharing software contains cryptography and is subject to export control… you cannot export or reexport the software to any other user without receiving a license or other authorization… Prohibited entities include any end-user in a restricted country (Cuba, Iran, Iraq, Libya, North Korea, Sudan, and Syria)…"
- A speculative probe of a license page at `http://www.shinkuro.com/license.php` → Wayback **HTTP 404** (i.e., no standalone license page exists).
- Therefore, the determination is: **closed-source commercial software (free registration during the open beta period); source code is unavailable**. Note: the full text of its license was not found, so it can only be confirmed that "no open source license was publicly disclosed and no source code was provided."

### 3.3 Authors / Company (Identity Layer)

- **Company**: `Shinkuro, Inc.` (United States, Washington DC area, "privately funded"). The company name comes from the Japanese word for "synchronize": `Shinkuro is from the Japanese word for synchronize` (`shinkuro-about-2008.html`).
- **Founders**: **Steve Crocker** (CEO, `steve!shinkuro.com`) and **Jeffrey Kay** (CTO, `jeff!shinkuro.com`). The 2004 about page includes biographies for both (Crocker: worked on ARPANET protocols as a UCLA graduate student, 2002 IEEE Internet Award, ARPA program manager, USC/ISI, Aerospace, TIS, co-founder and CTO of CyberCash, Executive DSL, Longitude Systems; Kay: founder and CTO of Engenia Software, architect of IBM NewsTicker and Cryptolope, W3C Advisory Committee representative).
- The 2008 edition additionally states that Crocker served as Chair of the ICANN Security and Stability Advisory Committee (SSAC).
- The 2014 edition of the site shifted toward DNSSEC deployment work (funded by DHS, publishing final reports, quarterly reports, and papers) and listed Crocker's participation in technical opinion papers related to PROTECT IP.

### 3.4 Search Results from Other Channels

| Channel | Query | Result |
|---|---|---|
| Software Heritage | `origin/search/shinkuro/` | HTTP 200; all 20 results are unrelated modern repositories (`shinkurohoshi`, `shinkurosawa`, npm package `shinkuro`, etc.); **no Shinkuro, Inc. code** |
| GitHub API | `search/repositories?q=shinkuro` | HTTP 200, 13 results, all unrelated repositories/personal names from 2022–2026 |
| Google Code Archive | `…/code.google.com/shinkuro/project.json` | HTTP 403 (does not exist) |
| SourceForge | Archive CDX lookup for `sourceforge.net/projects/shinkuro` | No crawl records |
| archive.org Item Search | `q=shinkuro` | 13 hits; the most relevant are interviews involving Steve Crocker and the 2005 DTIC report `DTIC_ADA437851` (*Distributed Collaboration Environment for Research (DYCER)*, 2005-08-01); the word "Shinkuro" **does not appear** in that DTIC entry's metadata description, and its full PDF text was not verified page by page in this audit (noted as a limitation) |
| Wikipedia | `en.wikipedia.org/wiki/Shinkuro` | HTTP 404 (no article) |

### 3.5 Strength of Evidence Regarding "Shinkuro Uses wxWidgets"

There is only **a single self-reported entry on the wxWidgets official application list** (`apps2.htm` from 2004-04-16). The project's own pages (products/about/download/faq) **never mention wxWidgets/wxWindows**; the FAQ only discusses protocols and encryption, not the GUI toolchain. → This item should be marked as "single self-reported source, not independently corroborated."

---

## 4. Difro (The Only Truly Open-Source One of the Three, and the Only One with Pre-2008 Source Code)

### 4.1 Historical Existence and Project Attributes (Official SourceForge Fields)

Live source (the only successful direct fetch in this round, before being blocked site-wide by Cloudflare):
`https://sourceforge.net/projects/difro/` → **HTTP 200, 96,864 B**, `<title>Difro Encryption download | SourceForge.net` (archived `raw/sf-difro.html`). Self-description on the page:

- **Project Name**: Difro Encryption (UNIX name `difro`)
- **Summary**: `A one key 64-bit encryption program designed for Linux and Windows. There is a console version, and also a GUI version provided by wxWindows.`
- **Categories**: Cryptography / Desktop Environment / Scientific/Engineering / Encryption
- **License**: **`GNU General Public License version 2.0 (GPLv2)`**
- **Registered**: **2001-01-28**
- **Brought to you by**: **afroplex, diginux, madelinegmm**
- **Operating Systems**: BSD, Linux, Mac, Windows; **Language**: C++; **User Interface**: Win32, X11
- **Last Update**: 2013-04-02; 3 downloads this week

Historical fields in the archives (every version is marked GPL, confirming the pre-2008 license status):
- `raw/sf-difro-20010801011648.html` (HTTP 200, 32,046 B): `License: GNU General Public License (GPL)`; `Project Admins: afroplex diginux`; `Developers: 2`; `Registered: 2001-01-28 12:29`; `Latest File Releases: Win32 0.2 / LinuxGUI 0.2 / Linux-Console 0.0.1 / Docs 0.2 / Fullsource 0.2 / DOS 0.0.1` (all June 26, 2001 or February 3, 2001)
- `raw/sf-difro-20050122022347.html` (HTTP 200, 43,366 B): Summary already changed to "…both console and GUI… a GUI version provided by **wxWindows**"
- `raw/sf-difro-20080121164454.html` (HTTP 200, 32,136 B, **January 2008**): `License: GNU General Public License (GPL)`; `Project UNIX name: difro`; `Registered: 2001-01-28 12:29`; `Project Admins: afroplex, diginux, madelinegmm`; `Developers: 4`; **`CVS Repository: 0 commits, 2 reads`**; news item **`Difro Encryption uses wxWindows! 2001-06-26`**
- `raw/sf-difro-20091018113252.html` (HTTP 200, 32,513 B): `by afroplex, diginux, madelinegmm`; `Download Now! wxDifro-1.0.zip (360.9 KiB)`; project URL `http://difro.sourceforge.net`

### 4.2 Source Code Availability: **Source Code Explicitly Present in Release Packages** (Payloads Blocked in This Round; Requires Re-fetching by Others)

Live `https://sourceforge.net/projects/difro/rss?files=1` → **HTTP 200, 18,546 B** (`raw/sf-difro-files-rss.xml`), 18 file entries in total, including **4 source packages**:

| File | Date (RSS pubDate) |
|---|---|
| `Fullsource/0.0.1/Difro-Fullsource-0.0.1.zip` / `.tar.gz` | 2001-02-03 |
| `Fullsource/0.2/difro-src-0.2.zip` / `.tar.gz` | 2001-06-27 |
| `Fullsource/1.0/wxDifro-src-1.0.zip` | **2002-11-10** |

The Wayback snapshot of the SourceForge file list also recorded sizes and download counts (`raw/sf-difro-files-2010.html`, HTTP 200, 57,908 B):

```
Newest Files
  wxDifro-src-1.0.zip   24.4 KB   2002-11-10   376 downloads
  wxDifro-1.0.zip      369.6 KB   2002-11-10   632 downloads
Fullsource 1.0: wxDifro-src-1.0.zip  24.4 KB  2002-11-10
Fullsource 0.2: difro-src-0.2.zip 11.6 KB / difro-src-0.2.tar.gz 8.4 KB  2001-06-27
Fullsource 0.0.1: Difro-Fullsource-0.0.1.zip 213.0 KB / .tar.gz 192.0 KB  2001-02-03
Win32 1.0: wxDifro-1.0.zip 369.6 KB (2002-11-10) | Win32 0.2 (2001-06-27) | Win32 0.0.1 (2001-02-03)
LinuxGUI 0.2: difro-linux-0.2.zip 51.8 KB (2001-06-27)
```
`raw/sf-difro-files-2022.html` (HTTP 200, 163,848 B) shows that the 2022 directory structure remained unchanged: 6 items in total (`Fullsource / Win32 / LinuxGUI / Docs / Linux-Console / DOS`).

**Payload Retrieval Failure (Must Be Recorded Truthfully)**: In this round, 11 SourceForge download endpoints were attempted on the **same machine**, and all returned 403:
```
https://downloads.sourceforge.net/project/difro/Fullsource/1.0/wxDifro-src-1.0.zip        → 403
  headers: cf-mitigated: challenge / server: cloudflare / page title "Just a moment..."
https://sourceforge.net/projects/difro/files/                                              → 403
https://sourceforge.net/rest/p/difro, /rest/p/difro/basic                                 → 403
https://phoenixnap.dl / cfhcable.dl / gigenet.dl / excellmedia.dl / pilotfiber.dl .sourceforge.net/...  → 403
https://sourceforge.net/projects/amule/   (positive control, project known to exist)       → 403
https://sourceforge.net/projects/difro/   (earlier request to the same URL)                → 200
https://difro.sourceforge.net/                                                            → 403
```
→ Conclusion: **SourceForge triggered a Cloudflare challenge site-wide for this egress IP**, so the zip contents could not be verified locally; however, the fact that "the source package exists, is GPL, and is dated 2002-11-10" is supported by **three mutually independent empirically observed sources** (live RSS 200, live project page 200, Wayback 2010 file list 200). Obtaining the actual bytes requires a different network environment or browser session.

Note: `prdownloads.sourceforge.net/difro*` and `downloads.sourceforge.net/project/difro*` have **no crawl records at all** in Wayback (CDX empty), and the `difro.sourceforge.net` project homepage only has **404** records from 2001-10-19 / 2001-12-04 in the archive — i.e., historically there was no standalone project webpage, and the SourceForge project page constituted the entire official site (consistent with that external link in the wxWidgets list).

### 4.3 Authors / Company (Identity Layer, from Archived SourceForge Developer Profiles)

| Account | Profile Display Name | SF Registration | User ID | Other |
|---|---|---|---|---|
| `afroplex` | **J.R. Wessels** | **1999-12-02 22:13** | 1310 (very early user) | Co-participated in: Rogue Process Terminator, Difro Encryption, Logcorr, Wars of Destiny |
| `diginux` | **Jordan Wilberding** | 2000-02-19 21:49 | 14921 | Co-participated in: Tilda, Wars of Destiny, Madeline: A Mathematica Clone, GNAHB, jGo, Secure Back Door, Aztec 3D Modeller, Difro Encryption, etc. |
| `madelinegmm` | **Madeline Gabeline Milligan Mase** | 2003-03-06 07:16 | 727830 | Co-participated in: Difro Encryption, Madeline: A Mathematica Clone, Wars of Destiny, Secure Back Door |

Archived files: `raw/sfuser-afroplex.html`, `raw/sfuser-diginux.html`, `raw/sfuser-madelinegmm.html` (all Wayback 2006 snapshots, HTTP 200, ~29–31 KB). The email addresses in the profiles are SourceForge forwarding addresses in the form `… at users.sourceforge.net`.

Note: `madelinegmm`'s registration date (2003-03) is later than Difro's registration date (2001-01), and "Project Info" in `sfuser-madelinegmm.html` lists this account in only 4 projects — consistent with the 2001/2002 archives listing only two admins, `afroplex diginux`, indicating that the third admin joined later. This is an **account-joining timeline** and does not involve real-world identity inference.

### 4.4 Exclusion of difro.com (Avoiding False Merging)

`http://www.difro.com/` has archives from 2000-12 to 2016; the 2005-01-31 snapshot (`raw/difro-com-2005.html`, HTTP 200, 8,542 B) is for a German pet food company:
> "Difro Heimtiernahrung … Guten Tag, und Willkommen auf der neuen Internetpräsenz von DIFRO, dem Tiernahrungsspezialisten von der Oder." (catalog of dog/cat/rodent/bird/fish products, participating in the IAW Hannover and Posten-Center trade fairs)

Live status: `difro.com` → HTTP 403 redirecting to `www.GrandName.com/name/Difro.com` (domain for sale); `difro.org` does not resolve; `difro.net` → 403. → **Unrelated to the encryption tool Difro**.

### 4.5 Search Results from Other Channels

| Channel | Query | Result |
|---|---|---|
| Software Heritage | `origin/search/difro/` (limit 30) | HTTP 200, all unrelated repositories (`Difroz`, `DiFronzo`…) |
| Software Heritage | `origin/https://sourceforge.net/projects/difro/visit/latest/` | **HTTP 404** (`{"exception":"NotFoundExc","reason":"Origin with url https://sourceforge.net/projects/difro not found!"}`) |
| Software Heritage | `origin/https://difro.sourceforge.net/visit/latest/` | **HTTP 404** |
| Software Heritage | `origin/search/sourceforge.net%2Fprojects%2Fdifro/` | HTTP 200, `[]` |
| GitHub API | `search/repositories?q=wxDifro` / `q=difro+encryption` | Both HTTP 200, `total_count: 0` |
| Google Code Archive | `difro/project.json` | HTTP 403 (does not exist) |
| Third-party SF Mirrors | `ftp.heanet.ie/mirrors/sourceforge/d/difro/`, `ftp.nluug.nl/.../sourceforge/d/difro/` | Both HTTP 404 |
| freecode.com (formerly freshmeat) | Archive CDX query for `freecode.com/projects/difro` | No records |

---

## 5. Separated Conclusions Across the Four Assessment Layers (Four Questions Requested by the User)

### 5.1 Historical Existence (≤2008)
- **BitWise**: Established, with the most complete chain of evidence (cross-aligned archives across official site pages about/history/contact/license/download + official wxWidgets list + the author's own blog). **Active throughout 2002–2008**. Note: This round did not independently verify third-party media (a ComputerWorld report linked from the official website itself and an Ars Technica forum thread appeared in search results, and were not used as a basis for determination).
- **Shinkuro**: Established, with corporate notices, product version numbers (2.0.2.1110→2.0.2.1580), and archived download/register/FAQ pages, continuous from 2002–2014.
- **Difro**: Established, with a SourceForge registration date (2001-01-28), 6 release directories, 3 batches of source code, and 5 batches of binaries; however, **the project's active period was extremely short**: 0.0.1 (2001-02) → 0.2 (2001-06) → 1.0 (2002-11) → 0 CVS commits thereafter, and the latest page activity date is 2013-04-02 (a page/automated record, not representing code updates).

### 5.2 Open-Source License
- **Difro: Yes**—The SourceForge project license field is GNU GPL (all three snapshots from 2001, 2005, and 2008 show GPL; the live page states GPLv2). This is the **only** project among the three with an explicit open-source license.
- **BitWise: No**—Proprietary EULA, expressly granting **binary**-only usage rights, prohibiting redistribution, and requiring purchase of Professional for commercial use.
- **Shinkuro: Not observed**—No open-source license text found; distribution was governed by export control notices and registration keys.

### 5.3 Source Code Availability
- **Difro: Available by design (pre-2008 source packages clearly exist)**, but in this round **bytes could not be downloaded** from this network (Cloudflare 403, see §4.2). The combined size of the three source packages indicates this is an **extremely small** codebase (the 1.0 source zip is only 24.4 KB).
- **BitWise: Unavailable** (source code never released; official website dead, domain expired).
- **Shinkuro: Unavailable** (source code never released; site unresponsive since after 2014).

### 5.4 Authorship Identity
- BitWise: Two individual authors, **Kevin Hock / Jon McKenzie**, + their company BitWise Communications, LLC (Oxford, OH).
- Shinkuro: **Shinkuro, Inc.**, founders **Steve Crocker** (CEO) and **Jeffrey Kay** (CTO)—both have complete public biographies and company email addresses (`steve!shinkuro.com` / `jeff!shinkuro.com`) on the 2004 about page; clear corporate identity, non-anonymous project.
- Difro: SourceForge accounts **afroplex / diginux / madelinegmm**, corresponding respectively to **J.R. Wessels / Jordan Wilberding / Madeline Gabeline Milligan Mase** in the archives; the three shared multiple small hobbyist open-source projects and form an account cluster of people who knew one another.

---

## 6. Limitations and Unfinished Items (Recorded Verbatim)

1. **SourceForge download chain unreachable**: The egress IP used in this session triggered Cloudflare challenges (`cf-mitigated: challenge`), causing `projects/difro/files/`, `rest/p/difro`, and `dl.sourceforge.net` to all return 403; even the positive control `projects/amule/` returned 403, so **403 cannot be used to infer that the project does not exist**. The existence of Difro's source packages is cross-supported by 3 successful sources, but **the bytes are unverified** (it has not been confirmed whether the zip actually contains wxWidgets GUI source files and GPL text).
2. **Intermittent Internet Archive 503 / "Temporarily Offline"**: The CDX API failed multiple times during this round (returning HTTP 503 + an offline page), so partial enumeration had to be completed using "direct fetch by known timestamp." The "no records" conclusion for `sourceforge.net/projects/shinkuro|bitwisechat|bitwise-im|bitwiseim` is based on successful empty-result queries, but because the Internet Archive was unstable at the time, **missed captures are theoretically possible**.
3. **Shinkuro's use of wxWidgets is self-reported only**: No third-party or project-internal corroborating evidence (such as source code, README, job postings, or release notes) was found. Likewise, the full text of Shinkuro's license was not obtained (`license.php` was historically already 404), so it can only be confirmed that "no public source code / no public open-source license" was found.
4. **DTIC_ADA437851 (DyCER, 2005)**: Its association with Shinkuro is only at the archive.org full-text search hit level; the PDF was not verified page by page.
5. **No Wikipedia entries**: Both `BitWise_IM` and `Shinkuro` return 404; thus, there are no encyclopedia-level secondary sources available for cross-referencing (which also indicates these three projects have very low visibility in public knowledge bases).
6. **Items not performed**: No reverse engineering or hash comparison was conducted on BitWise/Shinkuro/Difro binaries; 1990s BBS/Usenet archives were not searched; historical hosting platforms outside Google Code (such as BerliOS, Alioth, tigris) were not checked—however, the official sites of all three already stated their respective sole distribution channels (two corporate websites + one SourceForge project).

---

## 7. Evidence File Inventory (All in `wx-three-audit/raw/`)

**wxWidgets List Snapshots**: `apps2-20040223092723.html`, `apps2-20040416045424.html`, `apps2-20041010015911.html`, `apps2-20041119023729.html`, `apps2-20050204232528.html`, `apps2-20050702021208.html`, `apps2-20051102091042.html`, `apps2-20051223083818.html`, `apps2-20060111100701.html`, `apps2-20060406030538.html`
**BitWise**: `bitwisechat-2002.html`, `bitwisechat-about-2003.html`, `bitwisechat-download-2002.html` (contains verbatim 2002 client license), `bitwisechat-2008.html`, `bitwisechat-2018.html`, `bwim-about-2008.html`, `bwim-contact-2008.html`, `bwim-license-2008.html`, `bwim-history-2008.html`, `bwim-download-2008.html`, `bwim-directlinks-2008.html`, `bwim-docs-2008.html`, `bwim-press-2008.html`, `bwim-privacy-2008.html`, `bwim-versions-2008.html`, `bwim-root-2012.html`, `bwim-root-2016.html`, `bwim-root-2019.html`, `bitwisecomm-live.html`, `bitwiseim-live.html`, `kh-releases-licenses.html`, `kh-first-bitwise.html`, `kh-next-release.html`, `cdx-bitwisechat-all.txt`
**Shinkuro**: `shinkuro-products-2004.html`, `shinkuro-products-2006.html`, `shinkuro-about-2004.html`, `shinkuro-about-2008.html`, `shinkuro-download-2007.html`, `shinkuro-faq-2007.html`, `shinkuro-register-2007.html`, `shinkuro-root-2014.html`
**Difro**: `sf-difro.html` (live project page 200), `sf-difro-files-rss.xml` (live files RSS 200), `sf-difro-20010801011648.html`, `sf-difro-20020322020220.html`, `sf-difro-20050122022347.html`, `sf-difro-20060528185033.html`, `sf-difro-20080121164454.html`, `sf-difro-20091018113252.html`, `sf-difro-files-2010.html`, `sf-difro-files-2022.html`, `dl-difro-403.html`, `dl-difro-403.headers` (Cloudflare challenge headers), `sfuser-afroplex.html`, `sfuser-diginux.html`, `sfuser-madelinegmm.html`, `difro-com-2005.html`, `difro-sfnet.html`
**Cross-Channel Negative Evidence**: `swh-difro.json`, `swh-bitwise.json`, `swh-shinkuro.json`, `swh-difro-sf.json`, `swh-difro-sfvisit.json`, `swh-difro-origin.json`, `gh-wxDifro.json`, `gh-difro+encryption.json`, `gh-shinkuro.json`, `gh-bitwisechat.json`, `gc-bitwise.json`, `wiki-bitwise.html`, `ia-*.json`, `chip-dvd-0406.html`
**Helper Scripts**: `wx-three-audit/cdx.sh` (CDX wrapper with retries and offline page detection), `wx-three-audit/wbget.sh` (`id_` snapshot fetcher with retries)

**Actual Forensics Directory Contents**: `wx-three-audit/raw/` contains 102 files in total, including the list above as well as **failed artifacts** (`dl-*.bin`, `sf-difro-rest.json`, `sf-difro-code.html`, `sfsearch-*.html`, etc. with 403 / 2-byte responses; `shinkuro-license-2007.html`, `shinkuro-exe.html`, `shinkuro-datasheet.pdf` returned 404; `shinkuro-products-2014.html`, `bwim-root-2021.html` are 0 bytes). Also note that `apps2-20061201000000.html` is a **miscapture**: that timestamp request was redirected to `wxcommunity.com`, and its content is not apps2.htm (therefore its "0 hits" cannot be used and has been removed from the §1 table).

---

## 8. One-Sentence Case Closure (for Archive Continuity)

**Difro** is the only project among the three names that is "truly open-source + has a pre-2008 source code release package" (SourceForge `difro`, GPL, source packages 2001/2002, 1.0 source 24.4 KB, discontinued), authored by a real-name-identifiable SourceForge trio; **BitWise IM** and **Shinkuro** are both **closed-source proprietary products** (the former an individual/small-company freemium product, the latter an R&D company product by Steve Crocker and Jeffrey Kay), **never released their source code publicly**, and both official websites are now defunct. As for "whether pre-2008 code can be obtained," there is only one viable path among the three projects (Difro's SourceForge source package), which could not be saved locally as a file during this round due to Cloudflare blocking. **None of the above constitutes directional evidence regarding Satoshi's identity, and this report makes no such inference.**

**Wrap-Up Status for This Round**: The report has been finalized and saved. All unverified items are consolidated in **§0.1 U1–U9** and individually marked as "Unverified / Partially Verified"; all other statements are supported by URLs + status codes + original page text or archived files empirically tested via curl/web_search in this round (see §7 for evidence files).
