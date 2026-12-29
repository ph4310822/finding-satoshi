# Empirical Mapping of Pre-2008 Open-Source / Cypherpunks / P2P Collaboration Platforms and Archive Searchability

> Factual mapping only: no recommendations, no next-step plans, and no inferences regarding Satoshi candidates.

## 0. Testing Timeframe and Verification Methods for This Round

- **Testing time**: 2026-12-22, UTC 11:49 – 12:14 (completed within a single session).
- **Tools**: `curl 8.7.1` (macOS / LibreSSL), `python3` urllib, `jq`; raw NNTP socket (`news.gmane.io:119`) for Gmane; CDX API and `web.archive.org/web/<ts>id_/` for Wayback.
- **Evidence format**: Each conclusion includes the URL, HTTP status code (or NNTP response line), response body snippet, and testing date.
- **Notation conventions**:
  - ✅ Passed empirical testing in this round (with captured evidence)
  - ⚠️ Empirically partially available / restricted (limitations specified)
  - ❌ Failed empirical testing in this round or confirmed non-existent (failure mode specified)
  - ⛔ Unverified (unreachable or blocked from this environment; no direct evidence obtained)
- **Three states strictly separated**: **Existed historically** / **Still running today** / **Still searchable & exportable today**. These three items are annotated separately in each entry.
- **Measurement pitfalls discovered in this round (must be explained upfront, otherwise sites may be misjudged as "dead")**:
  1. TCP/TLS handshakes fail directly from this environment for certain hosts: `savannah.gnu.org` / `savannah.nongnu.org` (resolving to 209.51.188.113, `SSL_ERROR_SYSCALL`), `tigris.org`, `java.net`, and `lists.cpunks.org`. In the same subnet, `lists.gnu.org` (209.51.188.183) returns 200 and `www.gnu.org` returns 403. → These **cannot** be judged as dead sites on this basis and are uniformly marked ⛔ throughout this document.
  2. **Cloudflare blocking by User-Agent**: For the same URL, a browser UA receives `403` + `"Just a moment..."`, while the `curl/8.7.1` UA receives `200`. This was empirically reproduced in this round on sourceforge.net and slashdot.org. `freelists.org` returns 403 for both UAs.
  3. `diyhpl.us` has enabled the "go-away" JS proof-of-work challenge, directly returning **HTTP 418**.
  4. The Wayback CDX API exhibited multiple transient `Empty reply from server` / `522` errors in this round, requiring retries.

---

## A. Collaboration Platform Genealogy

### A1. Mailing List Archive Layer

| Name (System) | Active Era | Used By | Status Today | Searchability / Bulk Export | Evidence from This Round |
|---|---|---|---|---|---|
| **pipermail / Mailman** (lists.gnu.org) | Still active as of 2026 | GNU projects, GCC, Guile, Emacs… | ✅ 200 | Monthly directories `thread.html` + `msgNNNNN.html`; **bulk mbox channel available**: `/archive/mbox/<list>/` (latest 311–316 months, all starting 2000-09); on-site search broken | `lists.gnu.org/archive/html/` 200; `/archive/mbox/guile-user/` 200, 316 months `2000-09`→`2026-12`; empirically downloaded `.../mbox/guile-user/2008-01` = 200, 85,362 B, **plain-text mbox (not gzip)**, 22 messages; `bug-guile/2024-01/` monthly directory **has no .txt.gz** |
| **lists.gnu.org On-site Search (Namazu)** | — | Same as above | ❌ Broken | Global index missing; per-list index returns 403 | `namazu.cgi?query=hashcash` → 200 but body `"References: [ (can't open the index) ] No document matching your query."`; `?query=guile&idxname=bug-guile` → **403 Forbidden** |
| **metzdowd `cryptography` pipermail** | Index covers 2000-11 → 2026-12 (279 monthly rows) | Cryptography / crypto-policy mailing list | ✅ 200, but **early months are broken links** | **No on-site search**; **monthly gzip mbox bulk download available** (index contains 278 `.txt.gz` links) | Index page 200 (119,502 B); `2001-03/thread.html` 200 (3,212 B) is the **earliest available month**; `2000-11`/`2000-12`/`2001-01`/`2001-02` monthly pages and `2000-November.txt.gz` all **404**; `2008-November.txt.gz` 200, 53,636 B gzip, **68 messages**; `1970-January/` 200 but only 3 misdated messages ("Archived on: Sun Aug 7 18:23:17 EDT 2011", Pipermail 0.09) |
| **MARC (marc.info)** | Includes 1990s onward | Security / kernel / crypto list mirrors | ✅ 200 | **Full-archive body search available** (`?l=<list>&s=<term>&q=b`), paginated via `r=1/2/3`, individual **raw mbox downloadable** (`&q=mbox`, `text/plain`); no date-range filter parameters; no JSON API; no full-archive tarball observed | Monthly row counts: `cypherpunks` **356 rows, earliest 1991-02**; `cryptography` **328 rows, earliest 1996-12**; `linux-kernel` **373 rows, earliest 1994-04**; `hashcash`/`bitcoin`/`p2p-hackers` all **0 rows (lists not hosted on this site)**; `?l=cypherpunks&r=1&b=199802&w=2` 200, showing 1998-02 = 468 messages, 1998-01 = 553 messages |
| **The Mail Archive (mail-archive.com)** | 2003-06 → present | Numerous list mirrors (including metzdowd cryptography, cpunks) | ✅ 200 | Search `search?l=<list>&q=<term>` is server-side rendered, **curl-able**; form has no date field; no full-archive export observed | `cryptography@metzdowd.com/msg00001.html` = **2003-06-06** (Bill Frantz); `search?l=cryptography@metzdowd.com&q=bit+gold` 200 and returns **2004-11-06** hit (Hal Finney thread); `cypherpunks@cpunks.org/msg00001.html` = **2013-07-28** |
| **Gmane** | Since 2002 (per site statement) | Gateway for thousands of mailing lists | ⚠️ Domain `gmane.org` ❌ disconnected; **`gmane.io` 200, but only exposes NNTP** | **No web search**; retrievable only via NNTP (`GROUP`/`HEAD`/`ARTICLE`). **Scriptable in bulk** | `gmane.io` body: "Mailing list archive started in 2002. It currently only allows access to the archive via NNTP on news.gmane.io."; NNTP handshake `200 news.gmane.io InterNetNews NNRP server INN 2.7.3 ready (posting ok)`; `LIST` = **38,220 groups** |
| **Google Groups (Usenet + Groups)** | Pre-1995 Usenet → present | comp.*, alt.* | ✅ 200 (page), but ❌ body/search not curl-able | Pages are JS applications; **legacy feed paths no longer return feeds**; search page only returns an empty shell in HTML | `groups.google.com/g/comp.lang.c%2B%2B` 200 (141 KB / 959 KB are all styles and skeleton, no body content); `/g/comp.lang.c++/search?q=hashcash` body contains placeholder `"No conversations matched your search"`; `/group/comp.lang.c++/feed/rss_v2_0_msgs.xml` returns `text/html` instead of a feed; `/forum/?_escaped_fragment_=` only returns "Redirecting to Google Groups" |
| **eZmlm / Majordomo** (software itself, not archive services) | 1990s–2000s | qmail ecosystem, early major lists | ⚠️ Poor site status | Archives of these two systems are **plain-text mbox/digests**, with no unified full-text search facility | `ezmlm.org` empirically has a **self-signed certificate** (curl reports `self signed certificate`), urllib fetched 200/4,668 B; `majordomo.org` 200 but body only **114 B** (empty page); `greatcircle.com/majordomo/` **502** |
| **P2P Research / p2p_research list** (pipermail-style) | **2007-11 → 2011-05** (42 months, 41 `.txt.gz` files) | P2P Foundation community (Michel Bauwens et al.) | ❌ Original URL **404**; readable only via Wayback | See Section B: Wayback can retrieve index page, monthly `thread.html`, and monthly **`.txt.gz` mbox** | Original URL `p2pfoundation.net/backups/p2p_research-archives/` → 301 to https then **404 WordPress "Page not found"**; Wayback 2013-01-23 index snapshot 200, page states **"This list was deleted on 2011, this pages contains all its archives."**; empirically `2008-February.txt.gz` via Wayback 200, **209,796 B**, decompressed first message `From: Athina Karatzogianni / Date: Fri, 1 Feb 2008` |
| **P2P-Foundation list (Mailman3 + HyperKitty, lists.ourproject.org)** | **2011-01 → present** | P2P Foundation | ✅ 200 | **REST API available** (JSON), **full-archive mbox.gz export available**, monthly views available | API `.../hyperkitty/api/list/p2p-foundation@lists.ourproject.org/threads/?limit=5` 200, `count: 7450`; **2008 window empirically empty**: `.../export/...-2008.mbox.gz?start=2008-01-01&end=2009-01-01` → 200 but gzip only **20 B, decompressed 0 bytes, 0 messages**; `2011-01-01..2011-02-01` → **2,275,722 B, 426 messages** |
| **lists.p2pfoundation.net** | Visible until 2015 | P2P Foundation's own list site | ❌ **DNS does not resolve** (`Could not resolve host`) | Wayback only | CDX first appearance 2015-03-09 (**302**), 2015-04-06 captured `static-sympa/css/style.css` → **Sympa** system |
| **P2P Foundation's Ning community** | Since 2008 | P2P Foundation community | ❌ Taken offline by site owner | Wayback available | `p2pfoundation.ning.com` body: **"Network Offline — This social network has been taken offline by its owner"**; CDX first appearance **20080301235016** |
| **Google Group "p2p-research"** | 4 posts in 2008 | — | ✅ Page 200 but nearly empty group | 4 posts visible on page, all spam from 2008-09 | `groups.google.com/g/p2p-research` body `"P2P Research 1–4 of 4"`, first post `9/9/08` is spam advertisement |
| **Hashcash mailing list** | 2004–2012 (per Gmane) | Moderated by Adam Back | ⚠️ Host freelists.org **403** (blocked by Cloudflare for both UAs) | **Retrievable via Gmane NNTP**: `gmane.mail.spam.hashcash` | `hashcash.org/list/` 200 explicitly states hosted on **freelists.org** (`hashcash-request@freelists.org`); `freelists.org/list/hashcash` and `/archives/hashcash/` both **403 "Just a moment... Enable JavaScript"**; NNTP `GROUP gmane.mail.spam.hashcash` → `211 1013 1 1025`, first message **Thu, 04 Mar 2004** ("hashcash list on Gmane"), last message **Sun, 17 Jun 2012** |
| **P2P-hackers list** | 2006→2020 (per Gmane) | P2P researchers / engineers | ⚠️ Gmane NNTP only | `gmane.network.peer-to-peer.p2p-hackers` | `211 4041 1 4044`; first message **Thu, 09 Mar 2006**, last message **2020-08-25** |
| **lists.riseup.net `p2presearch`** | ? | ? | ⛔ Unverified | — | `lists.riseup.net/www/info/p2presearch` 200 but only returns a generic Sympa login template ("Please activate JavaScript"); **unable to confirm whether this list exists** |

**A1 Key Interpretations (Factual Layer)**:
- For original 1990s `cypherpunks` and `cryptography` mailing list messages, **the only entry point today with "full-archive body search + curl-able access" is MARC** (starting 1991-02 / 1996-12).
- `metzdowd.com`'s own pipermail **only goes back to 2001-03**, and 2000-11→2001-02 in the index are **broken links** (index entries exist, files 404).
- The bulk mbox channel for GNU-series lists **only goes back to 2000-09** (consistent across three sampled lists).
- Gmane has degraded from "web + full-text search" to **NNTP-only**, yet all 38,220 groups remain, and `hashcash`, `cypherpunks(2013+)`, `p2p-foundation`, and `p2p-hackers` can all be pulled.
- The P2P Foundation thread is **split into two segments**: 2007-11→2011-05 is only on Wayback; 2011-01 onward is on HyperKitty. The intermediate and pre-2008 portions reside **as a complete archive in `.txt.gz` files on Wayback**.

---

### A2. Forums / BBS / Wikis

| Name | Active Era | Who Used It | Current Status | Searchability / Bulk Access | Evidence from This Round |
|---|---|---|---|---|---|
| **P2P Foundation Wiki** | From **2006-06-30** (earliest revision of Main Page) → present | P2P Foundation community | ✅ 200, still running | **MediaWiki 1.43.11, `api.php` available**: full-text search (CirrusSearch), fetch by title/revision, enumerable | `wiki.p2pfoundation.net/api.php?action=query&meta=siteinfo` 200: `"generator":"MediaWiki 1.43.11"`, `"wikiid":"p2pwiki"`; earliest revision of `Main Page` **2006-06-30T16:05:51Z (user MDilley)**; statistics: `pages 46204 / articles 15524 / edits 152090 / users 2292 / activeusers 5`, includes `cirrussearch-article-words`; `list=search&srsearch=hashcash` → `totalhits 3` (Proof of Work / Bitcoin / Bitcoin - Discussion) |
| **P2P Foundation main site p2pfoundation.net** | 2006-02 (first seen on Wayback as `301`) → present | Same as above | ✅ 200, **WordPress 7.1.3** | Has `/feed` RSS; **old archive directory deleted** | `<meta name="generator" content="WordPress 7.1.3">`, 52 occurrences of `wp-content`; `/backups/p2p_research-archives/` → **404** |
| **Wayback coverage of P2P Foundation Wiki** | — | — | — | Very late first appearance at domain level | `wiki.p2pfoundation.net` CDX **first seen 2010-10-22** (CDX queries for the 2006–2008 range return `[]`); CDX total pages marker `217`; however, **2006–2009 wiki content was archived under `p2pfoundation.net/Wiki*` paths** (verified: 2007-08-13 `WikiNode`, 2008-08-27 `Wiki`, 2008-08-29 `Wikileaks`, and 2008-11-19 `WikiIndex` all return 200) |
| **Slashdot** | From 1997 → present | Tech community | ✅ 200 (curl UA), ❌ browser UA 403 | **Old 1998 article pages still resolve today and comments are server-side rendered** (fetchable via curl); **on-site search returns 403** | `slashdot.org/article.pl?sid=98/04/14/213641` → 200 redirecting to `news.slashdot.org/story/98/04/14/213641/jared-diamond-wins-pulitzer-prize`; `sid=98/09/14/1949212` → 200 `"Slashdot Gets Hacked"`, HTML contains `class="comments commentcnt-1353401"`, `commentwrap`, `commentBox`; legacy `article.pl?sid=980724/0020236&mode=archive` → **404** (redirects to `firehose.pl?op=view&id=` with empty id); `slashdot.org/search.pl?query=hashcash&op=Search` → **403 nginx** |
| **Kuro5hin** | c. 2000–2012 | Tech/political writers | ❌ Dead | Wayback only | Live site returns 200, but body is a Gandi parking page: `"kuro5hin.org is unavailable"`; latest Wayback snapshot **2026-12-19** is also the same parking page |
| **Advogato** | From 1999 | Free software developer diaries | ⚠️ Domain exists, but **302-redirects visitors to Wayback** | Wayback available | `https://www.advogato.org/` → **`302 Location: https://web.archive.org/web/20170715120119/http://advogato.org/`**; furthermore, TLS certificate **has expired** (curl reports code 60); bypassing certificate verification returns 200/17,904 B, which is the Wayback replay page |
| **Everything2** | From 1999 → present | Writing community | ✅ 200 | On-site search (`/title/{term}` route, page declares `SearchAction`), `/node/ticker/New+Writeups+Atom+Feed` | `everything2.com` 200/8,428 B, JSON-LD contains `urlTemplate: https://everything2.com/title/{search_term_string}` |

---

### A3. Code Hosting Forges

| Name | Active Era | Who Used It | Current Status | Searchability / Bulk Access | Evidence from This Round |
|---|---|---|---|---|---|
| **SourceForge** | From 1999 → present | Numerous 2000s C++/C projects | ✅ 200 (**requires `curl/8.7.1` UA**; browser UA 403) | **REST API** `/rest/p/<proj>` (includes `creation_date`, `tools` list); **legacy `group_id=` URLs still resolve**; code browsing, mailman archive pages, and download CDN all work | `sourceforge.net/projects/mixmaster/` 200; **legacy URL tests**: `/project/showfiles.php?group_id=37891` → 200→`/projects/mixmaster/files/`; `/mail/?group_id=37891` → 200→`/p/mixmaster/mailman/`; `/tracker/?group_id=37891&atid=423727` → 200→`/p/mixmaster/bugs/`; REST `gnuplot` → `creation_date 2000-01-31`, `tools` includes **`cvs`, `git`, `mailman`, `files-sf`**; `downloads.sourceforge.net/project/sevenzip/7-Zip/9.20/7z920.exe` 200 (1,110,476 B) |
| **Mixmaster's SourceForge project site** | 2000s | Type II remailer community | ✅ 200 (**still retains 2000s layout**) | Page still links to `sourceforge.net/mail/?group_id=37891`, `viewcvs`, `svn.debian.org/wsvn/pkg-mixmaster` | `mixmaster.sourceforge.net` 200/9,087 B, body contains "Lists / Source (via http/svn) / Source (via viewcvs)" |
| **Gna!** | 1999?–2016? | GNU-affiliated projects | ❌ Domain **no longer resolves**; and the domain has been **repurposed** | No official archive entry point (none verified) | `gna.org` → `Could not resolve host`; latest Wayback snapshot **2024-11-02** shows the homepage of a **Forgejo / forgefriends instance** ("forgefriends instance … Forgejo is confirmed to run on libre operating systems"), **not the original Gna!** |
| **Savannah (gnu.org / nongnu.org)** | From 2000 → present | GNU and non-GNU projects | ⛔ **Not directly reachable from this environment**; Wayback proves it is running | Not tested (unreachable from this environment) | `savannah.gnu.org`, `savannah.nongnu.org` DNS resolves to 209.51.188.113, but TCP/TLS `SSL_ERROR_SYSCALL` (80/443, TLS1.2 + http1.1 all fail); `www.gnu.org` 403; `lists.gnu.org` 200; Wayback `savannah.nongnu.org` latest snapshot **20261220** (200); `savannah.gnu.org` 2025-02-02 snapshot 200, body is a normal Savannah page |
| **Alioth (Debian)** | –2018 | Debian packaging and upstream collaboration | ❌ Domain does not resolve; **however, an official archive exists** | **`alioth-archive.debian.org` remains open for directory-by-directory download** (including dumps categorized by VCS) | `alioth.debian.org` → `Could not resolve host`; latest Wayback snapshot **2018-05-07** (FusionForge, body mentions "CVS and Subversion"); archive site 200, directories `bzr/ cvs/ darcs/ git/ hg/ releases/ svn/`, Apache directory listing timestamps 2018-05/2018-07 |
| **BerliOS** | 2000–2012/2014 | European open-source projects | ❌ Forge shut down; domain repurposed | Only a memorial page remains; **no full-archive mirror verified** | `developer.berlios.de` latest Wayback snapshot **2026-03-11**, body: **"BerliOS Developer was a free service to Open Source developers offering easy access to … CVS/SVN/Mercurial/GIT, mailing lists, bug tracking…"** ("this page will be updated soon"); `berlios.de` root domain 200/19,389 B is now an unrelated German SEO blog (`dateModified 2026-12-17`) |
| **Tigris.org** | –2015/2020 | Subversion, etc. | ❌ TLS fails in this environment | Latest Wayback snapshot 2020-07-02; single-page fetches occasionally encountered `Empty reply` in this round | Wayback snapshot body is the standard Tigris homepage (CollabNet Enterprise Edition); CDX `from=2016` has snapshots, none after 2020-07 |
| **java.net / dev.java.net** | –2016/2017 | Java community | ❌ TLS fails in this environment | Wayback: `java.net` has 2016 snapshots, `dev.java.net` has 2016 snapshots; no CDX hits found from 2017 onward (CDX experienced transient failures in this round, so marked as not fully verified) | `java.net` latest availability snapshot **2015-10-29** (body contains 2012 maintenance notice); `from=2016` returns three lines 20160101/20160201/20160301; `from=2017`~`2024` queries encountered `Empty reply` in this round |
| **Google Code** | 2005–2016 | Numerous small projects | ✅ Archive site 200 (**requires JS**), **object storage layer can be curled directly** | **Direct fetch by project name**: `project.json`, `downloads-page-N.json`, `issues-page-N.json`, `downloads/v2` original files, `source-archive.zip` | `code.google.com/archive/` 200, body "The Google Code Archive requires JavaScript to be enabled"; `storage.googleapis.com/google-code-archive/v2/code.google.com/google-gson/project.json` 200 (2,700 B, keys `creationTime/repoType/subrepos/movedTo/license/…`); `.../downloads-page-1.json` 200 (20 entries, including `sha1Checksum`/`fileSize`/`releaseDate`); `.../issues-page-1.json` 200; `.../google-code-archive-downloads/v2/code.google.com/google-gson/google-gson-2.2.4-release.zip` 200, **572,371 B (exact match with fileSize)**; `.../google-code-archive-source/v2/.../source-archive.zip` 200, **39,624,294 B**; **bucket listing 401** (`Anonymous caller does not have storage.objects.list access`); `people-page-1.json`, `commit-page-1.json` 403 |
| **CodePlex** | 2006–2017 | .NET projects | ⚠️ Archive site **adds a layer of self-described basic authentication** | Searchable and project pages fetchable after adding `-u codeplex:microsoft` | `www.codeplexarchive.org/` → **401**, page self-reports: "the site now requires a basic authentication. Please use **codeplex** and **microsoft** as credentials"; authenticated homepage 200 (52,770 B, includes search box and tag tree), `/project/ajaxcontroltoolkit` 200 |
| **Launchpad** | From 2004 → present | Ubuntu / bzr projects | ⚠️ 403 in this environment (`403 Forbidden`, 199 B) | Could not be tested | ⛔ Unverified (blocked by 403, no further evidence collected) |
| **GitHub** | **From 2008-04** | — | ✅ 200 / API 200 | REST API can fetch `created_at`, etc. | `api.github.com/repos/rails/rails` 200: `created_at 2008-04-11T02:19:47Z`; `google/gson` `created_at 2015-03-19` (post-migration repository) |
| **Bitbucket** | From 2008 | — | ✅ 200 (1,141,489 B) | Not tested in detail | `bitbucket.org` 200 |
| **Freecode / Freshmeat** | 1997 (Freshmeat) → discontinued 2014-06-18 | Virtually all 2000s project announcements | ❌ Cloudflare 403 (both domains); discontinuation notice visible on Wayback | Readable on Wayback; no API tested | `freshmeat.net`, `freecode.com` both **403 "Just a moment..."**; latest Wayback snapshots for both domains (**2022-10-01 / 2022-09-26**) have identical bodies containing the banner **"Effective 2014-06-18 Freecode is no longer being updated (content may be stale)."** |
| **KDE cgit** | –2020 | KDE | ❌ `cgit.kde.org` **DNS does not resolve** | — | `Could not resolve host`; latest Wayback snapshot **2020-05-06** |
| **GNOME gitweb** | –c. 2021 | GNOME | ⚠️ `git.gnome.org` → **406** (empty body) | — | Verified 406 |
| **git.kernel.org (cgit)** | From 2005 | Kernel | ✅ 200 | cgit web pages | `git.kernel.org/` 200/7,404 B |

---

### A4. Version Control Practices (Verifiable Sources)

**Strongest set of verifiable data points: Debian Alioth official archive dump directories categorized by VCS (still open today, directory listing timestamp 2018)**

| VCS Directory | Entry Count (Measured in This Round) | Format |
|---|---|---|
| `svn/` | **545** | 545 `.tar.xz` files |
| `cvs/` | **471** | 471 `.tar.xz` files |
| `git/` | **496** | 496 directories |
| `bzr/` | **54** | 54 `.tar.xz` files |
| `hg/` | **25** | 25 `.tar.xz` files (plus 1 directory) |
| `darcs/` | **5** | 5 `.tar.xz` files |
| `releases/` | — | Standalone directory |

> Methodology note: These are **static archive counts from Debian Alioth in 2018**, not a 2008 snapshot, nor an industry-wide proportion; `git/` consists of directories while the others are mostly `.tar.xz` files—since the two entry types have different semantics, they can only serve for order-of-magnitude comparison. Evidence: `alioth-archive.debian.org/{svn,cvs,git,bzr,hg,darcs}/` all return HTTP 200 Apache directory listing pages.

**SourceForge side**: The REST API shows projects having both `cvs` and `git` tools attached (gnuplot, `creation_date 2000-01-31`) → indicating that the platform indeed primarily used CVS/SVN in the 2000s and added git later.

**"Public Web Appearance Time" of Various VCS Tools (using first Wayback Machine crawl as a proxy metric, ⛔ not strict release dates)**

| Tool | First Wayback Crawl | Measured |
|---|---|---|
| BitKeeper | 1999-04-27 | `bitkeeper.com` |
| Arch | 2003-09-02 | `gnuarch.org` |
| darcs | 2004-11-12 | `darcs.net` |
| **Mercurial** | **2005-04-28** | `selenic.com/mercurial` |
| **git** | **2005-08-11** | `git.or.cz` |
| Bazaar | 2006-02-25 | `bazaar-vcs.org` |
| Monotone | 2007-02-19 | `monotone.ca` |
| git-scm.com | 2008-08-21 | `git-scm.com` |

> Note: Using "first domain crawl time" as a proxy can corroborate the rise of distributed VCS around 2005 and the coexistence of CVS/SVN and git in 2008; it **cannot** be treated as a release date. Alioth itself was also a service that launched in 2005.

---

### A5. Releases / Announcements / Usenet / Conferences

| Channel | Current Status | Searchability | Evidence from This Round |
|---|---|---|---|
| **Freshmeat / Freecode Project Announcements** | Discontinued (2014-06-18) | Live site 403; readable via Wayback | See row in A3 |
| **SourceForge Project Mail/List Archive Pages** | ✅ 200 | `sourceforge.net/p/<proj>/mailman/` 200 (e.g., gnuplot 54,154 B, mixmaster 53,549 B); legacy `mail/?group_id=` returns 301→this path | Measured as above |
| **Usenet (Internet Archive, giganews collection)** | ✅ 200 | **Bulk downloadable `.mbox.gz` + `.mbox.csv.gz`**; collection `usenet` has **79,449 items**; `comp.*` prefix has **164 items**; `usenet-comp.arch` contains 22 mbox files | `advancedsearch q=collection:usenet` → `numFound 79449`; `usenet-comp.arch` metadata 200 (49 files / 22 mbox, e.g., `comp.arch.20140608.mbox.gz` 166 MB); **inconsistent single-file coverage**: `comp.arch.20141008.mbox.gz` = 200, 1,007,154 B, 579 messages, dates **2014-09-07→2014-10-07**; whereas `comp.dcom.cabling.20140307.mbox.gz` = 200, 14,659,611 B, **8,306 messages**, year distribution **1995:12, 1996:8, 2000:1, 2003:1227, 2004:1795, 2005:1400, 2006:1039, 2007:497, 2008:209, 2009:1303, 2010:658, 2011:79, 2012:22, 2013:33, 2014:9** |
| **Usenet (Google Groups side)** | ✅ Page 200 | ❌ Both body text and search require JS | See row in A1 |
| **Conferences/Papers: IACR Cryptology ePrint Archive** | ✅ 200 | **Server-side rendered search available**; browse by year | `eprint.iacr.org/1996/` 200 ("All papers in 1996"); `/search?q=bitcoin` 200 and returns 10+ items including `/2025/107`; **`/search?q=hashcash` → page displays "No results"** (recorded verbatim) |
| **IACR / FC Conference Site ifca.ai** | ✅ 200 | — | `ifca.ai/` 200/9,060 B |
| **USENIX** | ✅ 200 | — | `usenix.org` 200/27,441 B |
| **MARC `linux-kernel`** | ✅ 200 | Full-archive body search, earliest **1994-04** (373 months) | See row in A1 |

---

### A6. Special Channels for Cryptography & Anonymous Communication Communities + Venues for E-Cash Discussions

| Target | Active Era | Current Status | Searchability / Bulk Access | Evidence from This Round |
|---|---|---|---|---|
| **cypherpunks list (original 1990s list)** | **From 1991-02** (oldest month on MARC) | ✅ Reachable via MARC | **MARC full-archive body search** (earliest hits back to 1998/2001, etc.) | `marc.info/?l=cypherpunks` 356 monthly rows, oldest `1991-02` (3 messages), `1992-09` (19), `1992-10` (256), `1992-11` (411), `1993-01` (340); `s=b-money&q=b` returns hit list from 2023→2001; `?l=cypherpunks&r=1&b=199802&w=2` 200: 1998-02 = **468 messages** |
| **cypherpunks annual concatenated plain text (GitHub mirror)** | 1992–1998, 1 file each | ✅ GitHub API 200 | **Direct raw download, largest volume** | `api.github.com/repos/Famicoman/cypherpunks-mailing-list-archives`: `created_at 2016-10-18`, `pushed_at 2026-11-11`, `size 264373` (≈264 MB); directory `cryptome.org/` verified to contain `cyp-1992.txt` 2,254,089 B, `cyp-1993.txt` 21,564,267, `cyp-1994.txt` 34,176,952, `cyp-1995.txt` 29,133,386, `cyp-1996.txt` 61,664,183, `cyp-1997.txt` 59,523,642, `cyp-1998.txt` 31,488,001; also contains directory `cypherpunks.venona.com/` (including `date/`, `robots.txt`) |
| **cypherpunks.venona.com** | Archive self-described as "1992-2000" (page written in 2003-03) | ❌ Live site **522** (Cloudflare "Connection timed out") | Wayback has 200 snapshots (earliest 2000-03-03) | Live site 200/522 = 7,274 B `venona.com \| 522: Connection timed out`; Wayback `2016id_/http://cypherpunks.venona.com/` 200/1,544 B, body: **"Welcome to the Cypherpunks Archives hosted at VENONA Secure Solutions … the archive is currently out of date (it is 1992-2000); … (as of March 2003)"**; CDX `filter=statuscode:200` has numerous snapshots |
| **Modern cypherpunks (cpunks)** | From 2013-07 | ❌ `lists.cpunks.org` TLS failure in this environment | 3 alternative channels available: **MARC `l=cypherpunks` (continuing to 2026-12)**, **Gmane NNTP `gmane.comp.security.cypherpunks` (73,958 messages, 2013-07-28→2026-12-22)**, **The Mail Archive `cypherpunks@cpunks.org` (from 2013-07-28)** | NNTP `211 73958 1 75981`, first message `Sun, 28 Jul 2013 17:16:29 -0400` ("Stronghold, revisited"), last message `Tue, 22 Dec 2026` |
| **cryptography@metzdowd.com** | 1996-12 (MARC) → present | ✅ Available in all three places | MARC (full-archive body search) / mail-archive (searchable from 2003-06) / own pipermail (from 2001-03, monthly mbox.gz) | See rows in A1 |
| **b-money (Wei Dai)** | 1998 text | ✅ 200 | Direct plain text fetch | `www.weidai.com/bmoney.txt` 200, 8,312 B, `text/plain; charset=UTF-8` |
| **bit gold (Nick Szabo)** | Blog post | ✅ 200 | Single page | `unenumerated.blogspot.com/2005/12/bit-gold.html` 200/108,949 B; **the page displays the date `Saturday, December 27, 2008` (inconsistent with `2005/12` in the URL; recorded verbatim from the page here)** |
| **Hashcash** | 1997 paper / 2000s system | ✅ 200 | Site + Gmane list | `hashcash.org` 200/7,054 B (navigation includes `list/`, `papers/`, `mail/`); `hashcash.org/papers/hashcash.pdf` appears in navigation; list is on freelists (403), Gmane has 2004–2012 |
| **Mixminion (Type III remailer)** | 2002–2010s | ✅ 200, though **page self-reports as discontinued** | Single page / docs | `mixminion.net` 200/25,677 B, body: **"Note: Mixminion is not under active development, and probably will not work if you try to use it."** |
| **Mixmaster (Type II remailer)** | 1990s–2000s | ✅ Site 200 (hosted on SF) | See A3 | `mixmaster.sourceforge.net` 200; `sourceforge.net/projects/mixmaster/` 200 |
| **nym.alias.net** | 1990s–2000s | ❌ Unreachable in this environment (`EOF`) | No further evidence gathered on Wayback | ⛔ Unverified (only connection failure mode recorded) |

---

## B. Archives Still Searchable Today: Executable Search Entry Points

> Per entry: entry point URL / parameters / authentication required / rate limits / full-text or regex / date filtering / bulk export. Where rate limits were not triggered, always write "not triggered / not tested" without speculation.

### B1. MARC (marc.info) — The Only curl-Accessible Full-Archive Search Entry Point for 1990s `cypherpunks` / `cryptography` / `linux-kernel`

- **List homepage**: `https://marc.info/?l=<list>` (verified: `cypherpunks`, `cryptography`, and `linux-kernel` all return 200; `hashcash`, `bitcoin`, and `p2p-hackers` do not have lists here)
- **Browse by month**: `https://marc.info/?l=<list>&r=1&b=<YYYYMM>&w=2` (verified: `b=199802` → 1998-02 window, 468 messages)
- **Body search**: `https://marc.info/?l=<list>&w=2&r=1&s=<term>&q=b` (values for `q`: `l`=list, `t`=?, `a`=author, `b`=body; verified `name="q" value="l|t|a"` in the `/` homepage HTML form, and the list page also includes `b`)
  - **Full-text**: Yes (body substring matching). **Regex**: Not observed. **Date-range filtering**: **Not supported** (verified: passing `&b=1996&a=2000` has no effect and still returns hits across the entire archive)
  - **Pagination**: `&r=1`, `&r=2`, `&r=3`… (verified from links in the results page HTML)
- **Raw single message (mbox-like)**: `https://marc.info/?l=<list>&m=<message-id>&q=mbox` → verified 200, `text/plain`, 1,732 B, containing `X-MARC-Message:` header with a base64-encoded body block
- **Authentication**: None required. **Rate limits**: Not triggered in this round (dozens of requests all returned 200). **Full-archive tarball**: **Not found**.

### B2. Wayback Machine (The Only Channel for Dead Sites)

- **Availability probe**: `http://archive.org/wayback/available?url=<host>&timestamp=20261222` → returns `closest.timestamp`
- **List snapshots (CDX)**:
  ```bash
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>&output=json&limit=5&collapse=timestamp:6"
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>*&output=json&filter=statuscode:200&limit=5"
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>&output=json&from=2006&to=2008"
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>*&output=json&showNumPages=true"
  ```
  - Verified results: `p2pfoundation.ning.com` first appears at `20080301235016`; `wiki.p2pfoundation.net` first appears at `20101022133606` (`from=2006&to=2008` → `[]`); `p2pfoundation.net/backups/p2p_research-archives/` has `20130123130726` (200) and `2007-December.txt.gz` (`20140822022336`); `wiki.p2pfoundation.net*` → `showNumPages=true` returns `217` (this is the number of CDX result pages, not entry count); earliest 200 snapshot for `cypherpunks.venona.com` is `20000303033120`; `gna.org` first appears at `20241102000637`
- **Fetch raw content**: `http://web.archive.org/web/<ts>id_/<original_URL>` (`id_` means do not inject the Wayback toolbar; return raw bytes)
  - Verified: `.../2014id_/http://p2pfoundation.net/backups/p2p_research-archives/2008-February.txt.gz` → 200, `application/x-gzip`, **209,796 B**, which decompresses to genuine 2008-02 emails; `.../2008-February/thread.html` 200 / 29,707 B
- **Authentication**: None required. **Rate / stability**: **Multiple** occurrences of `Empty reply from server` and `http=522` in this round, requiring retries; no 429 observed.
- **Note**: Wayback may have archived only an error page. Verified that `web/2026id_/https://cypherpunks.venona.com/` returns the 16-byte `error code: 522` (the site was already returning 522 when archived); switching to a 2016 snapshot (`200` status snapshot) was necessary to retrieve the actual homepage.

### B3. Mailing Lists / Email Archives

| Entry Point | Executable Form | Full-Text | Date Filtering | Bulk | Verified |
|---|---|---|---|---|---|
| **lists.gnu.org index + mbox** | `GET https://lists.gnu.org/archive/mbox/<list>/` → lists `YYYY-MM`; then `GET .../mbox/<list>/<YYYY-MM>` | ❌ (namazu broken) | By directory name | ✅ Monthly mbox (**plain text, not gz**) | `.../mbox/guile-user/` 200, 316 months, `2000-09`→`2026-12`; `.../mbox/guile-user/2008-01` 200, 85,362 B, 22 messages |
| **lists.gnu.org on-site search** | `GET /archive/cgi-bin/namazu.cgi?query=<term>` | ❌ | — | — | Global: `can't open the index`; per-list: **403** |
| **metzdowd pipermail** | `GET https://www.metzdowd.com/pipermail/cryptography/` (index) → monthly `thread.html` / `YYYY-Month.txt.gz` | ❌ No on-site search | By month | ✅ Monthly gzip mbox | `2008-November.txt.gz` 200, 53,636 B gzip, **68 messages**; earliest available `2001-March` |
| **The Mail Archive search** | `GET https://www.mail-archive.com/search?l=<list>&q=<term>` | ✅ Server-side | ❌ Form has no date field | ❌ No full-archive export observed | `l=cryptography@metzdowd.com&q=bit+gold` 200, returns 2004-11 hits; earliest in list `msg00001.html` = 2003-06-06 |
| **The Mail Archive single message** | `GET https://www.mail-archive.com/<list>/msg<NNNNN>.html` | — | Increasing `msg` sequence number = chronological order | — | Verified `msg00001.html` 200 |
| **Gmane (NNTP only)** | `nc news.gmane.io 119` → `LIST` (38,220 groups), `GROUP gmane.mail.spam.hashcash` (`211 1013 1 1025`), `HEAD <n>` / `ARTICLE <n>` | ❌ (no web search) | ❌ No range search; must fetch item-by-item or by range via `high/low` | ✅ Scriptable via `XOVER`/`OVER` or item-by-item `ARTICLE` | See A1/A6; first and last message dates verified with `HEAD` |
| **P2P-Foundation (HyperKitty REST)** | `GET .../hyperkitty/api/list/p2p-foundation@lists.ourproject.org/threads/?limit=5` | ⚠️ No `query` parameter observed in API (no working search found in this round) | ❌ Verified `date_from`/`date_to`/`since` are all ignored (`count` is always 7450) | ✅ mbox.gz: `.../export/<list>.mbox.gz?start=<ISO>&end=<ISO>` and full archive `.../export/<list>.mbox.gz` | 200; `count 7450`; 2008 window export **0 bytes**; 2011-01 window 426 messages, 2,275,722 B |
| **Hashcash list** | Gmane NNTP only (`gmane.mail.spam.hashcash`); freelists.org **403** | — | — | — | See A1 |
| **cypherpunks annual text** | `raw.githubusercontent.com/Famicoman/cypherpunks-mailing-list-archives/master/cryptome.org/cyp-<YYYY>.txt` (existence and size confirmed via GitHub API); `git clone` also works | ✅ Local grep/regex is strongest | ❌ | ✅ ~197MB scale | GitHub API 200, see A6 file size list |
| **SourceForge list archive** | `GET https://sourceforge.net/p/<proj>/mailman/` | No working on-site search found in testing | — | Not tested | 200 (gnuplot 54,154 B, mixmaster 53,549 B) |

### B4. Google Code Archive (Shut Down in 2016, but Object Storage Still Accessible)

- **Metadata**: `https://storage.googleapis.com/google-code-archive/v2/code.google.com/<project>/project.json` → 200 (verified with `google-gson`, 2,700 B)
- **Downloads manifest**: `.../v2/code.google.com/<project>/downloads-page-<N>.json` → 200 (20 items on page 1, containing `filename/summary/fileSize/sha1Checksum/uploadDate/releaseDate/stars`; paginated via `pageNumber/totalPages`)
- **Issues manifest**: `.../v2/code.google.com/<project>/issues-page-1.json` → 200 (~16 KB scale)
- **Original file download**: `https://storage.googleapis.com/google-code-archive-downloads/v2/code.google.com/<project>/<filename>` → 200, **byte count matches `fileSize`** (verified: 572,371 B)
- **Source archive**: `https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/<project>/source-archive.zip` → 200, **39,624,294 B**
- **Unavailable**: Bucket listing `storage/v1/b/google-code-archive-downloads/o` → **401** (`storage.objects.list` denied) → **can only fetch directly by known project name, cannot enumerate**; `people-page-1.json`, `commit-page-1.json` → 403; web page `/archive/` requires JS
- **Authentication**: None required; rate limit not triggered.

### B5. Debian Alioth Archive (Dead Forge, Complete Downloadable Content)

- `GET https://alioth-archive.debian.org/<vcs>/` → 200 directory listing (`bzr cvs darcs git hg releases svn`)
- Per-file `GET https://alioth-archive.debian.org/<vcs>/<repo>.tar.xz` (or `git/<repo>/`)
- Full-text search: none; date filtering: none; bulk retrieval: possible via wget mirror-style crawling. See A4 for tested counts.

### B6. CodePlex Archive

- `GET http://www.codeplexarchive.org/` → **401** (page states basic auth is required)
- `GET -u codeplex:microsoft http://www.codeplexarchive.org/` → 200; project page `.../project/<name>` → 200
- Full-text search: built-in site search box (requires auth); no API tested.

### B7. Slashdot (Old Articles + Comments Curlable, Search Not Working)

- **Old articles**: Find the real old URL via Wayback CDX, then `GET` the live site directly. Tested: `https://news.slashdot.org/story/98/04/14/213641/jared-diamond-wins-pulitzer-prize` 200; `https://slashdot.org/story/98/09/14/1949212/slashdot-gets-hacked` 200 with comments rendered as server-side HTML
- **Legacy `article.pl?sid=YY/MM/DD/…` paths still partially 301-redirect to the new paths; `mode=archive` variants return 404**
- **Site search**: `slashdot.org/search.pl?...` → **403** (nginx) → must rely on external search engines or Wayback
- **UA note**: Must use a non-browser User-Agent (`curl/8.7.1` passed in this round).

### B8. Other Coexisting Search Entry Points (All Returned 200 in This Round)

- P2P Foundation Wiki: `https://wiki.p2pfoundation.net/api.php`
  - Full-text search: `?action=query&list=search&srsearch=<term>&srlimit=5&format=json` (tested `hashcash` → 3 hits)
  - Site info: `?action=query&meta=siteinfo&siprop=statistics&format=json`
  - Revisions: `?action=query&prop=revisions&titles=<Page>&rvlimit=1&rvdir=newer` (tested and retrieved first revision dated 2006-06-30)
  - No authentication required, no rate-limit issues, supports fetching revisions by timestamp.
- IACR ePrint: `https://eprint.iacr.org/search?q=<term>` (tested: `bitcoin` returned results, `hashcash` returned "No results"); by year: `https://eprint.iacr.org/<YYYY>/` (1996 page returned 200).
- Internet Archive: `https://archive.org/advancedsearch.php?q=collection%3Ausenet&output=json&rows=N` + `https://archive.org/metadata/<identifier>` + `https://archive.org/download/<identifier>/<file>.mbox.gz` (tested 200/206 retrievable).

---

## C. Inventory of Dead Archives That Are Unsearchable (or Only Partially Surviving) Today

| Target | How It Died (Tested Evidence) | Searchability / Gaps Today |
|---|---|---|
| **Kuro5hin (kuro5hin.org)** | Domain parked by Gandi: live site body shows `kuro5hin.org is unavailable`; latest Wayback snapshot (2026-12-19) is also a parked page | Wayback page-by-page replay only; **no official full archive, no API** |
| **Gna! (gna.org)** | DNS no longer resolves; Wayback 2024-11-02 shows the domain has been replaced by a Forgejo/forgefriends instance homepage | Original Gna! site content is **not under this domain**; **no** official archive/mirror was found in this round (gap) |
| **Alioth (alioth.debian.org)** | DNS no longer resolves; latest Wayback snapshot 2018-05-07 | **Partially searchable**: `alioth-archive.debian.org` still serves per-VCS dumps. Gap: no full-text search; repository name must be known |
| **BerliOS** | `developer.berlios.de` only has a single-line memorial notice (Wayback 2026-03-11); root domain `berlios.de` is occupied by an unrelated German SEO blog | **No official full-archive mirror verified** (gap); Wayback page-by-page only |
| **Tigris.org** | TCP/TLS failed in this environment; latest Wayback snapshot 2020-07-02 | Wayback only; fetching a single page in this round hit `Empty reply`, retrieval unstable. **No official full archive verified by testing** (gap) |
| **java.net / dev.java.net** | TCP/TLS failed in this environment; Wayback has 2016 snapshots, 2017+ CDX returned nothing (and CDX had transient errors in this round) | Wayback only; **gap: unverified whether old forge project pages/repositories are completely archived** |
| **Freecode / Freshmeat** | Both domains return Cloudflare 403; Wayback 2022-09/10 snapshots show the discontinuation notice (2014-06-18) | **Wayback only**; as a master index of "2000s project release announcements", it cannot be searched online today |
| **lists.p2pfoundation.net** | DNS does not resolve | Wayback only (captured from 2015 onward, Sympa) |
| **p2pfoundation.ning.com** | Site notice "Network Offline… taken offline by its owner" | Wayback only (from 2008-03-01 onward) |
| **Original archive path of the p2p_research list** | `p2pfoundation.net/backups/p2p_research-archives/` → 404 | **Wayback only**; fortunately both monthly `.txt.gz` and monthly HTML files were preserved (tested retrievable) |
| **cypherpunks.venona.com** | Live site returns 522 (Cloudflare origin timeout) | Wayback has 200 snapshots (from 2000-03-03 onward), **but some snapshots captured 522 error pages**; also available as GitHub annual merged text files |
| **lists.cpunks.org** | TLS handshake failed in this environment | The archive has three other active channels (MARC / Gmane NNTP / The Mail Archive, all from 2013-07 onward) |
| **ezmlm.org / majordomo.org / greatcircle.com** | Self-signed certificate (curl 60) / empty 114 B page / 502 | These are **software sites rather than archive repositories**; archives of this type are by definition decentralized plain-text mbox files with no unified search |
| **nym.alias.net** | `EOF` in this environment | ⛔ No further evidence collected |
| **Google Groups Usenet search layer** | Page returns 200 but is pure JS; legacy feeds are dead; search page serves only an empty HTML shell | **Programmatic search / bulk export infeasible** (content layer exists, but is browser-only) |
| **Gmane web search layer** | `gmane.org` resets/drops connection; `gmane.io` states "NNTP-only" | Data exists (38,220 groups), but **requires writing an NNTP client**; no HTTP search |

---

## D. Searchability Summary Table

| Service / Archive | Curl-Testable | API | Full-Text Search | Pre-2008 Coverage | Extent Tested in This Round |
|---|---|---|---|---|---|
| MARC (cypherpunks/cryptography/linux-kernel) | ✅ 200 | ❌ None (HTML parameter-based) | ✅ Full-archive body (substring, no regex) | ✅ cypherpunks 1991-02 / cryptography 1996-12 / linux-kernel 1994-04 | **Tested & passed** |
| The Mail Archive | ✅ 200 | ❌ | ✅ (`search?l=&q=`) | ✅ cryptography@metzdowd from 2003-06; ❌ cpunks 2013+ only | **Tested & passed** |
| metzdowd pipermail | ✅ 200 | ❌ | ❌ No site search | ⚠️ From 2001-03 only; 2000-11~2001-02 **broken links 404** | **Tested & passed (with broken-link evidence)** |
| lists.gnu.org pipermail | ✅ 200 | ❌ | ❌ namazu broken / per-list 403 | ✅ mbox from 2000-09 onward | **Tested & passed** |
| lists.gnu.org mbox bulk | ✅ 200 | ❌ | — | ✅ From 2000-09 onward (tested 2008-01 retrievable) | **Tested & passed** |
| Gmane | ⚠️ Domain 200, data NNTP-only | ❌ | ❌ | ⚠️ Depends on list: hashcash from 2004-03 ✅, cpunks from 2013 ❌, p2p-hackers from 2006 ✅, p2p-foundation from 2012 ❌ | **Tested & passed (NNTP)** |
| Google Groups / Usenet(Google) | ⚠️ Page 200, body not retrievable | ❌ | ⛔ Not working (empty page shell) | Pages exist but unscrapeable | **Testing limited** |
| Internet Archive `usenet` (giganews) | ✅ 200 | ✅ advancedsearch/metadata/download | ❌ (file-level only) | ✅ Some files cover 1995–2007 (cabling file 1995–2014); ⚠️ coverage varies by file (comp.arch file only 2014-09~10) | **Tested & passed (with coverage-variance evidence)** |
| P2P-Foundation HyperKitty (ourproject) | ✅ 200 | ✅ REST (JSON) | ⚠️ No usable query parameter observed | ❌ 2008 window **0 bytes**; starts only from 2011-01 | **Tested & passed (with empty-window evidence)** |
| p2p_research 2007–2011 (pipermail) | ❌ Live site 404 | ❌ | ❌ | ✅ 2007-11→2011-05 | **Tested & passed (Wayback-only)** |
| P2P Wiki (MediaWiki) | ✅ 200 | ✅ `api.php` (incl. search/revisions) | ✅ CirrusSearch | ✅ First revision 2006-06-30 | **Tested & passed** |
| p2pfoundation.net (WordPress) | ✅ 200 | ❌ | ⛔ Not tested | Site since 2006 | **Tested & passed** |
| p2pfoundation.ning.com | ❌ Taken offline by owner | — | — | Snapshots from 2008-03 onward | **Tested (offline page 200)** |
| lists.p2pfoundation.net | ❌ DNS does not resolve | — | — | Snapshots from 2015 onward | **Tested** |
| Slashdot | ✅ 200 (curl UA) | ❌ | ❌ `search.pl` 403 | ✅ 1998 article pages 200 + server-rendered comments | **Tested & passed** |
| Kuro5hin | ❌ Parked page | — | — | Wayback 2026-12 snapshot | **Tested** |
| Advogato | ⚠️ 302→Wayback; expired TLS | — | — | Wayback 2017 snapshot | **Tested** |
| Everything2 | ✅ 200 | ❌ | ✅ (`/title/<term>`) | Site since 1999 (old posts not individually verified in this round) | **Tested (site-level)** |
| SourceForge | ✅ 200 (curl UA) | ✅ `/rest/p/<proj>` | ❌ Site search 403 | ✅ Old `group_id=` URLs still 200; REST `creation_date` traceable back (e.g., 2000-01-31) | **Tested & passed** |
| Savannah | ⛔ Unreachable in this environment | Not tested | Not tested | Wayback proves it is running (2026-12-20 nongnu snapshot) | **Not verified / unreachable** |
| Alioth archive | ✅ 200 | ❌ | ❌ | ⚠️ 2018 static dump (contains CVS/SVN-era artifacts) | **Tested & passed** |
| Gna! | ❌ DNS does not resolve (domain repurposed) | — | — | Wayback 2024 snapshot only | **Tested (unreachable)** |
| BerliOS | ⚠️ Memorial page | — | — | Wayback 2026-03 snapshot | **Tested (unreachable)** |
| Tigris.org | ❌ TLS failed in this environment | — | — | Wayback 2020-07 | **Not verified / failed** |
| java.net / dev.java.net | ❌ TLS failed in this environment | — | — | Wayback 2016 snapshot | **Not verified / failed** |
| Google Code Archive | ✅ Object storage 200 | ✅ Project/download/issue JSON | ❌ Bucket not listable (401) | Depends on project (Google Code launched 2005) | **Tested & passed** |
| CodePlex Archive | ⚠️ Requires basic auth `codeplex:microsoft` | ⛔ Not tested | ⚠️ Site search requires auth | Depends on project (2006–2017) | **Tested (with auth)** |
| Launchpad | ❌ 403 | ⛔ Not tested | ⛔ Not tested | ⛔ Not tested | **Not verified / failed** |
| GitHub | ✅ 200 / API 200 | ✅ REST | ❌ Site search not tested | ❌ Existed only from 2008-04 (`rails` 2008-04-11) | **Tested & passed** |
| Bitbucket | ✅ 200 | ⛔ Not tested | ⛔ Not tested | Since 2008 | **Partially tested** |
| Freecode / Freshmeat | ❌ 403 Cloudflare | — | — | Discontinuation notice 2014-06-18 | **Tested (unreachable)** |
| cgit.kde.org | ❌ DNS does not resolve | — | — | Wayback 2020-05 | **Tested** |
| git.gnome.org | ⚠️ 406 | ⛔ | ⛔ | ⛔ | **Not verified / failed** |
| git.kernel.org | ✅ 200 | ❌ | ❌ | ✅ (kernel history since 2005 git) | **Tested (site-level)** |
| IACR ePrint | ✅ 200 | ❌ (HTML search) | ✅ Server-side search (tested `bitcoin` returned results, `hashcash` "No results") | ✅ 1996 index page 200 | **Tested & passed** |
| b-money (weidai.com) | ✅ 200 | — | — | 1998 text | **Tested & passed** |
| bit gold (unenumerated) | ✅ 200 | — | — | Page shows 2008-12-27 | **Tested & passed** |
| hashcash.org | ✅ 200 | — | ❌ | ✅ (papers/docs present) | **Tested & passed** |
| Hashcash mailing list | ❌ freelists 403 | — | — | ✅ Gmane 2004-03→2012-06 (NNTP) | **Partially tested** |
| cypherpunks GitHub merged text | ✅ API 200 | ✅ GitHub API | ✅ (local grep) | ✅ 1992–1998 | **Tested & passed** |
| cypherpunks.venona.com | ❌ 522 | — | — | ✅ Wayback from 2000-03 onward (some snapshots are error pages) | **Tested & passed** |
| Mixminion | ✅ 200 (self-reported discontinued) | — | — | Site since 2002 | **Tested & passed** |
| Mixmaster (SF) | ✅ 200 | — | — | 2000s layout still preserved | **Tested & passed** |
| nym.alias.net | ❌ Connection failed | — | — | ⛔ | **Unverified** |
| Wayback CDX / availability | ✅ 200 | ✅ CDX API | ❌ (lists snapshots only) | ✅ Can list snapshots for any year | **Tested & passed (transient 522/empty responses in this round)** |

**Summary of Unreachable / Unverified Targets**: Savannah (including the gnu.org family), Launchpad, git.gnome.org (406), java.net and dev.java.net (TLS unreachable), Tigris.org (TLS unreachable), lists.cpunks.org (TLS unreachable), Google Groups message bodies and search, nym.alias.net, whether `p2presearch` exists on lists.riseup.net, normal pages of ezmlm.org (self-signed certificate), freelists.org archives (403), Google Code bucket listing (401), whether CodePlex has an API, and post-2017 Wayback coverage of java.net (transient CDX failure during testing).
