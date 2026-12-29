# Entropy Verification (Authorship)

**Conclusion Summary (Read This First)**

- The "Entropy" on the shortlist is an **authentic early anonymous P2P program with a verifiable specific author**, not a misrecorded entry or a confusion with another system of the same name.
- Author: **Juergen Buchmueller (also written Jürgen Buchmüller), CVS handle `pullmoll`**, German. This is based on three independent, mutually corroborating sources (all Grade A): the README bundled in its software package ("1. People: Juergen Buchmueller (pullmoll) - Creator"), copyright notices in the source file headers, and "Upstream Author: Juergen Buchmueller" in the Debian report.
- Both leads (`stop1984.com` and Debian bug #220301) **point to the same program**: the upstream URL given in the bug report is `http://entropy.stop1984.com/en/home.html`.
- However, the shortlist's **description contains several factual errors** (see the "Consistency Assessment with the Shortlist Entropy Entry" section): it is not primarily a "file-sharing client" (rather, it is a Freenet-compatible anonymous publishing/retrieval network node whose interface is a built-in HTTP gateway + web pages), its starting year is not 2001 but 2002, it **never actually entered Debian**, and the Windows version is **ANSI C + Cygwin + Inno Setup installer + browser interface**, not a C++/Win32/wxWidgets desktop application.
- Profile assessment: **Does not match**. Hard gates (b) and (c) clearly fail, (e) partially fails, and (d) is unverified.

---

## Search Paths and Results in This Round

### 1. Debian BTS bug #220301 (Shortlist Lead 2)

| Attempt | Result |
|---|---|
| `https://bugs.debian.org/220301` (curl -L, multiple UAs) | **Unreachable**. 302 redirect to `/.internal/challenge.html`, where the page is a JavaScript proof-of-work human verification challenge (Anubis-style) displaying "This site checks that its visitors are people". Variants such as `;mbox=yes` and `?pow_referer=` were similarly blocked. **Direct BTS page unverified.** |
| `https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=220301` | Same as above; blocked by the challenge page. |
| `https://tracker.debian.org/pkg/entropy` | **404 Not Found** → No package named entropy exists in Debian (Grade A negative result). |
| `https://www.debian.org/devel/wnpp/` | Page reachable, but the WNPP page only lists **current** ITP/RFPs and does not include historical entries from 2003, so this bug cannot be traced back there. |
| **Alternative path**: Searchable mirror of the `debian-wnpp` mailing list on mail-archive.com | **Succeeded**. Retrieved two original emails for this bug, of which `msg40999` ("marked as done" on 2005-09-15) **embeds the complete original 2003-11-12 ITP/RFP report body and email headers**. All conclusions about the bug's contents in this round come from this verbatim mirrored text (Grade A). |

**Exact Contents of bug #220301 (Verified Verbatim from [debian-wnpp msg40999](https://www.mail-archive.com/debian-wnpp@lists.debian.org/msg40999.html))**

- Title: `RFP: entropy -- Emerging Network To Reduce Orwellian Potency Yield` (the original submission subject was `ITP:`, and it was ultimately recorded as an RFP).
- Submitter: **Michael Beattie**, dated `Wed, 12 Nov 2003 11:59:05 +1300`; the email was sent via `mailhub1.otago.ac.nz` / `galadriel.otago.ac.nz` / `bofh.otago.ac.nz`, local account name `mjb` (the local part of the email address is masked as `[EMAIL PROTECTED]` in the mirror). → **The submitter is a Debian Developer at the University of Otago, New Zealand, not the author of the program.**
- Key fields (original text):
  - `* Package name : entropy`
  - `  Version : 0.6.1-362`
  - `  Upstream Author : Juergen Buchmueller`
  - `* URL : http://entropy.stop1984.com/en/home.html`
  - `* License : GPL`
  - `  Description : Emerging Network To Reduce Orwellian Potency Yield`
- Description body: Explicitly states that this is software "against internet censorship and surveillance", that the network runs in parallel with WWW/FTP/mail/ICQ, that each node is simultaneously a server, router, caching proxy, and client, and that files are stored distributedly so the publisher cannot be traced.
- Closure: Closed in bulk on 2005-09-15 by **David Moreno Garza** (Debian's automated WNPP cleanup after 600 days without follow-up), with the reason "older than 600 days / no recent activity", **unrelated to authorship**.

**Definitive answer on whether this is a same-name misattribution**: This bug **indeed refers to this exact P2P program**, not an unrelated piece of software sharing the same name. Evidence: the bug description body shares sentence-for-sentence provenance with Entropy's bundled documentation (see below), and the upstream URL provided is Entropy's official website.

### 2. Wayback Machine for `stop1984.com` / `entropy.stop1984.com` (Shortlist Lead 1)

CDX API (`matchType=domain`) enumeration + page-by-page retrieval of `id_` raw snapshots:

- `stop1984.com` main site (2001–2006 period): **Initially a German-language anti-surveillance portal**—homepage title `STOP! ohne uns!`, containing `Strategiepapier_Filtering`, `bilder/ueberwachung1.png`, `Banner_Zensur.jpg`, `No-TCPA.png`, and multilingual homepages (de/en/es/fi/fr/nl/pl/it). That is, the "anti-surveillance stance" mentioned on the shortlist is accurate, but that was the stance of the **portal**.
- `stop1984.com/cgi-bin/cvsweb.cgi/`: **A complete CVSWeb server**, whose repository contains `entropy/`, `entropy_bin/`, `d7810/`, `archive/`, `bn/`, `fesc/` (Mac AppleScript launcher), `contrib/`, etc. This is one of the most important findings of this round: **all of Entropy's source code and build artifacts are here, complete with committers and timestamps**.
- `entropy.stop1984.com` was actually Entropy's **product site** (archived starting 2002-08-05): `/en/home.html`, `/en/entropy.html` (long-form introduction + history), `/en/downloads.html`, `/en/compilewin32.html`, `/en/cvs.html`, `/en/clients.html` (Freenet client introduction), `/en/p2p.html`, `/en/mceliece.html`, `/en/shop_funding.html`, and the German mirror `/de/`.
- Directly downloaded and **actually opened** official release artifacts from Wayback: `entropy-0.8.2-416-win32.exe` (1,460,215 bytes, 2004-06-21) and **`entropy_rsa-0.9.1-439.tgz` source tarball** (880,745 bytes, archived 2006-03-14; file timestamps inside the archive are 2005-10).

### 3. Inside the Source Package (Hardest Primary Evidence)

After unpacking `entropy_rsa-0.9.1-439.tgz`, verified file by file: `README`, `ENTROPY.html`, `CODINGRULES`, `TODO`, `LICENSE`, `configure.ac`, `include/*.h`, `src/*.c`, `node/gateway.{en,de}.html`, and `chat/`.

- `README` Section 1 "People" and Section 2 "Copyright" directly identify the author and collaborators (see the fact table).
- Source file headers uniformly read `Copyright (C) 2002/2003 Juergen Buchmueller <pullmoll@stop1984.com>`, `$Id: ... pullmoll Exp $`; `include/bignum.h` reads `Copyright (C) 2005 Juergen Buchmueller <pullmoll@t-online.de>`.
- `ENTROPY.html` contains a lengthy first-person narrative **"A little history by PullMoll"** (~2,000 words), which is the most important autobiographical primary source of this round: it explains that the idea began in **spring 2001** (while abstaining from alcohol before Easter), when he "decided to completely drop Windows, and even Linux, in favor of FreeBSD", having previously used GPG and Freenet; he wanted to test an entire suite of cryptographic ideas, and unwilling to depend on Freenet's algorithms, **decided to reimplement Freenet's frontend interface FCP himself** so existing clients could work out of the box; key technical points include FEC erasure coding (8 out of 12 blocks suffice to reconstruct and backfill redundancy), the three key types `CHK@/SSK@/KSK@`, and inlining small files into XML to save bandwidth; and he explains one of the design motivations as ensuring "there are no complete 'illegal data bits' on the hard drive".
- Language and toolchain: **67 `.c` + 67 `.h` files, zero `.cpp` files**, autoconf/gcc/Zlib/Expat; Windows builds are compiled with Cygwin (`/en/compilewin32.html` lists the required Cygwin packages item by item). Across the entire tree, `windows.h` appears only in `osd.h` and zlib headers; **there is no trace whatsoever of wxWidgets, MFC/AfxWin, or `WinMain`**.
- User interface: `node/gateway.en.html` is a **built-in HTTP gateway page** ("This is the HTTP gateway to the %program% network"), featuring file get/put, node status, node load graphs, and built-in message boards and chat—i.e., "using the browser as the UI", not a native Win32 GUI.
- Branding and division of labor (`ENTROPY.html` Credits): `Entropy by Juergen Buchmueller (pullmoll)`; `Stop1984 content by Bettina Jodda (Twister)`; `Document by Joey Stanford (Rescue)`.

### 4. Windows Binary (PE Analysis)

`entropy-0.8.2-416-win32.exe`: `PE32 executable (GUI) Intel 80386`, **InnoSetup self-extracting archive** (corresponding to `entropy.iss.template` in CVS, earlier `entropy.wse.template`/Wise). Strings contain only system DLLs such as `kernel32/user32/comctl32/advapi32/oleaut32`, with **no wxWidgets and no MFC symbols** → consistent with "console/node program built with cygwin + Inno installer + browser interface".

### 5. CVS Committers (Corroborating Evidence for `pullmoll`'s Identity)

`d7810/` in the same repository (NEC uPD7810 disassembler/CPU emulator, first committed by `pullmoll` on 2002-10-07) corresponds to extant MAME source code:

- MAME `src/devices/cpu/upd7810/upd7810.cpp`, line 2: `// copyright-holders:Juergen Buchmueller`.
- MAMEDEV Wiki "MAME 0.37b13" (**released 2001-03-10**) contributor list includes Juergen Buchmueller, specifically credited for "added NEC UPD7810 CPU emulation".

→ `pullmoll` = Juergen Buchmueller = MAME uPD7810 core author, the same person as the Entropy author (mutually corroborated by three sources with consistent spelling).

### 6. Contemporaneous Press / Directories

| Source | Result |
|---|---|
| **seclists Interesting-People (Farber list) 2003-11-12** | **Hit**. [msg](https://seclists.org/interesting-people/2003/Nov/68) reposts David McNab's post from NZLUG in New Zealand (2003-11-11): describes Entropy as a "complete software suite", "100% freenet-compatible (FCP)", with a "built-in HTTP gateway", and emphasizes **"written in ANSI C (as opposed to Freenet being in Java)"** as a faster alternative to Freenet; the poster also mentions writing an Entropy-based mail server, FreeMail. → Tier B, and **the poster is not the author**. |
| **Slashdot 2004-07-10** | **Hit** (original page opened via Wayback): [Entropy Project Closes Up Shop](https://web.archive.org/web/20121008183807/http://yro.slashdot.org/story/04/07/10/1458202/entropy-project-closes-up-shop), 146 comments. Submitter `k0fcc`, stating "the creator issued an announcement shutting down the project... it might continue if a new maintainer takes over". → Tier B. |
| Wikipedia "Anonymous P2P" | Lists `Entropy (2003–2005) – Freenet compatible`. → Tier C (and the year range does not match primary-source evidence, see below). |
| Wikipedia "Comparison of file-sharing applications" | **0 occurrences** of Entropy in the body text. |
| English Wikipedia `Entropy (network)` / `Entropy (anonymous data store)` | Neither has an article (**no such article**; API returned missing). |
| Ukrainian Wikipedia "Ентропія (мережа)" | Has an article whose content shares sentence-by-sentence provenance with the Entropy official website/RFP description; the sentence "announced shutdown in July 2004" cites Slashdot (Tier C). |
| Slyck / p2pnet.net / BetaNews / Wired | **No entries found** regarding this Entropy (Slyck on-site search returned 404; CDX queries filtered by `entropy` under `p2pnet.net` and `slyck.com` returned no results) → **Unverified**. |
| heise.de (German) | Search returned a forum post "Vorbildlich: entropy" attached to the news article *P2P-Software Freenet 0.5.2 belegt weniger Ressourcen*; however, the heise site is currently blocked by bot-guard, **unable to open the original text → Unverified** (only a search snippet is available, insufficient for citation). |
| infoanarchy wiki (archived) | CDX prefix query returned unrelated search results pages, unable to retrieve the wiki article → **Unverified**. |

### 7. Homonym / Disambiguation Check

- "Entropy (anonymous data store)" (Wikipedia text cached on liquisearch / techno-science / IPFS) **is an alias for this project**, not a separate system.
- No other well-documented "anonymity system" named "Entropy" from the 2000s (such as an anonymous remailer or similar) was found to cause substantive confusion with this project; Ukrainian Wikipedia's disambiguation only addresses the common noun "ентропія".
- Modern homonymous projects (such as various randomness libraries, crypto/Web3 brands named entropy, etc.) have **no relation whatsoever** to this project; modern homonymous projects were **not exhaustively enumerated** in this round → that portion is **Unverified**, though it does not affect the conclusions on this project.

---

## Verifiable Facts

| Fact | Evidence Tier | Link |
|---|---|---|
| Full program name ENTROPY = **E**merging **N**etwork **T**o **R**educe **O**rwellian **P**otency **Y**ield | A | [Source tarball README](https://web.archive.org/web/20060314203324/http://entropy.stop1984.com:80/files/entropy_rsa-0.9.1-439.tgz) |
| Author/Creator: **Juergen Buchmueller (`pullmoll`) = Creator**; `(c) Copyright Juergen Buchmueller` | A | Same README "1. People / 2. Copyright"; [ENTROPY.html Credits](https://web.archive.org/web/20020909023416/http://entropy.stop1984.com/en/entropy.html) |
| Source file header copyright lines: `Copyright (C) 2002/2003 Juergen Buchmueller <pullmoll@stop1984.com>` (82 occurrences), `<pullmoll@t-online.de>` (2005, bignum.h) | A | Source tarball `include/*.h`, `src/*.c` |
| License: GNU GPL v2 | A | Source tarball `LICENSE`, RFP report |
| Debian bug **#220301 = RFP (originally ITP)**, package name entropy, version 0.6.1-362, `Upstream Author: Juergen Buchmueller`, URL `http://entropy.stop1984.com/en/home.html` | A (bugs.debian.org itself is blocked by a JS check; this round read a verbatim mirror of the BTS email) | [mail-archive msg40999](https://www.mail-archive.com/debian-wnpp@lists.debian.org/msg40999.html) |
| Report submitter **Michael Beattie**, `Wed, 12 Nov 2003 11:59:05 +1300`, via `*.otago.ac.nz` (New Zealand); **not the author** | A | Same as above |
| The bug was closed on 2005-09-15 by **David Moreno Garza**'s 600-day wnpp automatic cleanup, unrelated to the author | A | Same as above |
| Entropy **never became a Debian package** (not listed in tracker) | A (negative result) | <https://tracker.debian.org/pkg/entropy> |
| Official website `entropy.stop1984.com`; first archived snapshot already live on 2002-08-05 | A | [2002-08-05 Homepage](https://web.archive.org/web/20020805173850/http://entropy.stop1984.com/) |
| Actual releases: `entropy-0.1.7-117-win32.exe` (2002-08-05), `0.1.8-152/160`, `0.3.0-185`, `0.3.1-209`, `0.5.3-319`, `0.7.1-385`, `0.8.2-415/416` (2004-06, win32+tgz), `0.8.3-421`, `entropy_rsa-0.9.1-439` (2005-12) | A | [Download directory CDX archive](https://web.archive.org/web/2006/http://entropy.stop1984.com/files/) |
| CVS tag history traces back to `last_0_1_7` / `build-115`; committers include `pullmoll`, `vagabund`, `rescue`, `tv`, `night`, `joey` | A | [cvsweb directory](https://web.archive.org/web/20040718125910/http://stop1984.com/cgi-bin/cvsweb.cgi/entropy/) |
| Platforms: *nix / Windows / Mac OS X / Darwin / Yellow Dog Linux / Interix; includes a Mac AppleScript launcher (`fesc/`) | A | Source tarball README "System requirements", [compilewin32](https://web.archive.org/web/20021119164154/http://entropy.stop1984.com/en/compilewin32.html) |
| Language: **ANSI C** (67 `.c` + 67 `.h`, no C++), autoconf/gcc; Win32 compiled with **Cygwin** | A | Full source tarball tree; [Contemporaneous third-party description](https://seclists.org/interesting-people/2003/Nov/68) |
| **No MFC, no wxWidgets, no native Win32 GUI**; the interface is a built-in HTTP gateway + web pages (file retrieval/upload, message board, chat, node status) | A | Source tarball `node/gateway.en.html`; PE strings |
| Windows executable is an **Inno Setup self-extracting installer** (PE32, GUI subsystem), containing a cygwin build | A | `entropy-0.8.2-416-win32.exe` (PE analysis); `entropy.iss.template` |
| Freenet compatibility: implements **FCP** protocol (default port 8482, vs. Freenet's 8481), supports `CHK@/SSK@/KSK@`; has FEC erasure coding (8 of 12); also has McEliece-related pages | A/B | [clients.html](https://web.archive.org/web/20030423050659/http://entropy.stop1984.com/en/clients.html), source tarball |
| Division of labor: `Mr. IKG` (crypto support), `Joey Stanford (Rescue)` (documentation), `NightBlade` (MySQL), `TV` (autoconf), as well as "various others who wish to remain anonymous"; stop1984 content is managed by **Bettina Jodda (Twister)** | A | Source tarball README "People" / ENTROPY.html Credits |
| Author's own account: idea originated in **Spring 2001**; subsequently abandoned Windows and Linux for FreeBSD; had already used GPG and Freenet; deliberately reimplemented FCP so Freenet clients could be used | A | Source tarball `ENTROPY.html` "A little history by PullMoll" |
| CVS server: `baffled.dyndns.org` (anonymous pserver), with CVSWeb also provided at `stop1984.com/cgi-bin/cvsweb.cgi` | A | [compilewin32.html](https://web.archive.org/web/20021119164154/http://entropy.stop1984.com/en/compilewin32.html), cvsweb footer |
| The `stop1984.com` main site is a German anti-surveillance portal (`STOP! ohne uns!`), **not** an Entropy-dedicated site | A | [2002-01-18 Homepage](https://web.archive.org/web/20020118195223/http://stop1984.com/) |
| Contemporaneous third-party introduction (New Zealand NZLUG / Farber IP list), 2003-11-12 | B | <https://seclists.org/interesting-people/2003/Nov/68> |
| Slashdot "Entropy Project Closes Up Shop" 2004-07-10 (author issued shutdown announcement, hinting it might continue under new ownership) | B | [Wayback archive](https://web.archive.org/web/20121008183807/http://yro.slashdot.org/story/04/07/10/1458202/entropy-project-closes-up-shop) |
| Wikipedia "Anonymous P2P" lists `Entropy (2003–2005) – Freenet compatible` (years do not match primary-source evidence) | C | <https://en.wikipedia.org/wiki/Anonymous_P2P> |
| Author's MAME identity: `upd7810.cpp` copyright holder Juergen Buchmueller; contributed NEC uPD7810 emulation in MAME 0.37b13 (2001-03-10) | B (MAME repo + MAMEDEV wiki; mutually corroborated with CVS `d7810/`) | <https://raw.githubusercontent.com/mamedev/mame/master/src/devices/cpu/upd7810/upd7810.cpp>, <https://wiki.mamedev.org/index.php/MAME_0.37b13> |
| Author's birth year | **Unverified** | No age/birth information in primary materials; only known to be in the MAME contributor list by 2001-03 |
| Author's PGP public key | **Unverified** | No PGP key found in archived pages or source tarballs |
| Exact city of residence, self-reported timezone | **Unverified** | No direct statement; only indirect nationality/language evidence (see next section) |
| Slyck / p2pnet / BetaNews / Wired, heise full text, infoanarchy entry | **Unverified** | Site blocked or not found (see "Search Paths" Section 6 for details) |

---

## Author Identity

**Juergen Buchmueller (German spelling: Jürgen Buchmüller), handle `pullmoll`, Germany.** The identity chain is completely closed, with all evidence Grade A or cross-verifiable:

1. Source package `README`, "1. People" line 1: `Juergen Buchmueller (pullmoll) - Creator`; "2. Copyright": `(c) Copyright Juergen Buchmueller`.
2. Bundled documentation `ENTROPY.html`, Credits: `Entropy by Juergen Buchmueller (pullmoll)`.
3. 82 source file headers: `Copyright (C) 2002/2003 Juergen Buchmueller <pullmoll@stop1984.com>`, and the committer in CVS `$Id$` is precisely `pullmoll`.
4. Debian RFP: `Upstream Author : Juergen Buchmueller`.
5. `d7810/` in the same CVS repository was committed by `pullmoll`; the copyright holder of MAME's `upd7810.cpp` is `Juergen Buchmueller`, and MAME 0.37b13 (2001-03-10) records his contribution of NEC uPD7810 emulation.

**Country/Timezone Evidence (Indirect but Consistent)**: `stop1984.com` is his own German-language domain; both the main site and the product site homepage have native German versions, and the German homepage is signed "Viel Spass, Jürgen"; the 2005 source code uses `pullmoll@t-online.de` (a personal email domain of Germany's Deutsche Telekom). **No North American clues found.**

**Other Named Individuals (Do Not Confuse)**

- **Michael Beattie** (University of Otago, New Zealand): **Submitter** of the Debian RFP, not the author.
- **David McNab** (New Zealand, NZLUG/freenet.org.nz): Third-party **promoter** and author of FreeMail, not the author of Entropy.
- **Joey Stanford (`rescue`)**: Documentation/QA collaborator; has a real name, though the README explicitly specifies his role as Documentation Support.
- **Bettina Jodda (`Twister`)**: Author of content on the stop1984 portal, not the author of the Entropy program.
- Individuals appearing only under handles with unknown real identities: `Mr. IKG` (encryption support), `NightBlade` (MySQL support), `TV` (autoconf support), `vagabund` (Windows packaging/installer), `night`, `joey`. The README also lists "various others who wish to remain anonymous".

**Quantifying "Low Public Profile"**: The author appeared under his real name in the MAME contributors list (from 2001 onward), the official Debian RFP (2003), a Slashdot front-page story (2004), and a Wikipedia entry (contemporary). His public profile is not high, but it **definitely exists and is tied to his real name**.

---

## Consistency Assessment with the Shortlist Entropy Entry

**Conclusion: The program referenced by this shortlist entry genuinely exists and its author is identifiable, so it does not need to be removed; however, the entry's description requires substantial revision.**

**Same Program (Not a Conflation)**: Both lines of evidence converge on the same entity—`stop1984.com` is its hosting domain, `entropy.stop1984.com` is its official website, the upstream URL listed in Debian bug report #220301 is that exact official website, and the report's description text shares a sentence-for-sentence common origin with the program's bundled README. The name "Entropy" is indeed an Orwell-themed acronym (Emerging Network To Reduce Orwellian Potency Yield), consistent with the shortlist's conjectured "anti-surveillance stance", but it is **not** a cryptocurrency-domain project in the sense of a "crypto project".

**5 Points Requiring Correction**

1. **Nature**: It is not primarily a "file-sharing client". It is a **Freenet-compatible anonymous distributed publishing/retrieval network node** (self-described as "a net inside the net", implementing the FCP protocol, `CHK@/SSK@/KSK@` keys, and FEC erasure coding), whose user interface is an HTTP gateway built into the node + browser pages (including message boards and chat). "Fetching/putting files" is only one of its features. Adding the keyword `Freenet/FCP` to the shortlist would be more accurate.
2. **Timeframe**: It is not 2001–2004. The idea reportedly originated in **spring 2001**, but public releases began in **2002-08**, and builds continued through **2005–2006** (`entropy_rsa-0.9.1-439`). Wikipedia's "2003–2005" is also inaccurate. The 2004-07 "shutdown" reported by Slashdot **did not halt development** (0.8.3, 0.9.x, and CVS commits followed afterward).
3. **"Whether Included in Debian"**: **No**. #220301 was an RFP (which went unclaimed for a long time) and was automatically closed in 2005 after 600 days of inactivity; `tracker.debian.org/pkg/entropy` returns 404. If the shortlist treats that bug as evidence of "having been included in Debian", that is a misreading.
4. **Platform/Language**: A Windows version with an installer does exist, but the tech stack is **ANSI C + autoconf + Cygwin + Inno Setup + browser interface**, along with Linux/Mac OS X/Interix builds. **It is not C++, not a native Win32 GUI, not wxWidgets, and has no MFC**. The shortlist's hypothesis of "Windows desktop C++ (Win32/wxWidgets, NOT MFC)" does not hold for it.
5. **Attribution of `stop1984.com`**: That domain is a German-language anti-surveillance portal (`STOP! ohne uns!`, content lead Bettina Jodda), and Entropy is only one of the projects it hosts/mirrors (the same site also hosts Frost, Samizdat, FreeMail, etc.). Entropy's standalone official site is its subdomain `entropy.stop1984.com`. Treating "stop1984.com" directly as Entropy's "original home" in the shortlist is right in principle but **misleading**—the domain itself carries German-speaking regional information, which is a key clue for determining the author's country rather than a neutral clue.

**Suggested Entry Rewrite**

> **Entropy** — Emerging Network To Reduce Orwellian Potency Yield. Author: **Juergen Buchmueller (`pullmoll`, Germany)**. GPL v2. First public build 2002-08 (0.1.7-117), with 0.9.x builds continuing into 2005–2006. **ANSI C**, autoconf/gcc; the Windows version is compiled via **Cygwin** and packaged with **Inno Setup**, with the interface served via a built-in node HTTP gateway (accessed through a browser), plus Linux/macOS/Interix support. Functionally a **Freenet-compatible anonymous publishing/retrieval network** (implementing FCP, default port 8482; `CHK@/SSK@/KSK@`; FEC erasure coding), not a Gnutella-style file-sharing client. Collaborators: Mr. IKG (encryption), Joey Stanford/`rescue` (documentation), NightBlade (MySQL), `TV` (autoconf). Official website `entropy.stop1984.com`, source CVSWeb at `stop1984.com/cgi-bin/cvsweb.cgi/entropy/`, CVS server `baffled.dyndns.org`. Debian RFP #220301 (2003-11-12, filed by Michael Beattie) **was never packaged**. On 2004-07-10, Slashdot reported that the author announced a shutdown.

---

## Profile Assessment

Evaluated against the five hard gates for "Bitcoin / Satoshi-like" (subject = author Juergen Buchmueller):

| Hard Gate | Verdict | Basis |
|---|---|---|
| (a) Runnable P2P system before 2008-01 | **Pass** | Win32 and i386 binaries released from 2002-08 onward (0.1.7-117 → 0.8.2-416), compilable source code, public CVS; by 2003-11, third-party reports noted it was already faster and more stable than Freenet (Grade B) |
| (b) Windows desktop C++ (Win32/wxWidgets, non-MFC) | **Fail** | ANSI C (not C++); Win32 compiled via Cygwin; no wxWidgets/MFC/native Win32 GUI; interface is a browser-accessed built-in HTTP gateway; the Windows deliverable is an Inno Setup installer |
| (c) North American timezone | **Fail** | Germany: native German-language site and German signature, `.de` domain, `pullmoll@t-online.de` (Deutsche Telekom). **Zero North American clues** in the materials |
| (d) Born ~1965–1978 | **Unverified** | No birth/age information in primary materials. Only indirect fact providing a lower bound: already listed among MAME contributors in 2001-03 |
| (e) Low public profile | **Partial Fail** | Real name tied to the MAME contributors list, Debian RFP (as Upstream Author), Slashdot front-page story, and Wikipedia entry. Absolute visibility is not high, but **not an anonymous/low-footprint author** |

**Overall Assessment: As a Satoshi candidate, should be ruled non-matching; recommended to downrank or remove from the candidate list.** Reasons: Both structural hard gates (b) and (c) clearly fail; (e) is also unfavorable. Only (a) passes.

**At the same time, an "ambiently consistent but non-evidentiary" observation must be noted** (Grade C, do not treat as evidence): The author's self-reported reading and technical history overlap with cipherpunk circles—a Freenet user, GPG user, abandoning Windows/Linux in favor of FreeBSD, preference for one-time pads and stream ciphers, self-professed discomfort with "large numbers/primes/elliptic curves", a page on code-based cryptography (McEliece), anti-surveillance political stance, and a belief in "leaving no complete illegal data bits on disk". These only indicate that the candidate belongs to the same cultural milieu as the target profile and **cannot** compensate for failing both hard gates (b) and (c).

**Most Important Methodological Byproduct of This Round** (for use in subsequent rounds): The **CVSWeb archive at `stop1984.com` is a high-value primary source unexploited in previous rounds**—it simultaneously preserves Entropy's source tree, build artifacts, and every file's committer/timestamp, and unexpectedly exposed the author's other identity (author of MAME `d7810`/uPD7810) within the same repository. The same archive also suggests that `baffled.dyndns.org` may be an entry point for further tracing the author's other projects (not pursued in this round, **unverified**).
