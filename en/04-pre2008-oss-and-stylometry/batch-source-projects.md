# Batch Source Code Project Inventory — blind-scan Batch 2 (Pre-2008 C++/wxWidgets, Networking / P2P / Cryptography)

> Purpose: To supplement the **code profiling blind scan** in `blind-scan/` with **authentic source code** samples matching "pre-2008 + C++/wxWidgets + networking/P2P/cryptography" (downloadable, verifiable, with reproducible metrics).
> This round performs **project-level and code-level factual recording only** (project name, release date, download URL, license, author provenance, code profiling metrics). **No identity attribution is performed, no author is nominated as a candidate, and no similarity conclusions are drawn.**
> Retrieval method: All files were fetched directly via `curl` from archive indices and official/mirror tarballs, **without using any person's name or topic keywords for search** (only project names + archive package names were used).
> Relationship to Batch 1 in this directory: Batch 1 already completed **aMule / FileZilla / Difro** (see `blind-scan/batch/PROVENANCE-filezilla-amule-2008.md`, `blind-scan/batch/manifest.json`, `blind-scan/difro/`). **This document adds 3 new projects not included in Batch 1: xMule 1.9.5, Amaya 9.4, and BOINC 5.4.11**, and compares all 6 projects in a single profiling table in §4.

---

## 0. One-Page Summary

| # | Project | Type | Version / Release Date (Verifiable) | License | Pre-2008 Source Code | Batch Status |
|---|---|---|---|---|---|---|
| 1 | **xMule** | C++ / wxWidgets / eD2k P2P / includes Crypto++ client identification | `1.9.5`, ChangeLog-UNSTABLE records **2005-01-06**; Debian snapshot pool **2005-03-12** | GPL v2 (COPYING original text; source headers state "version 2 … or any later version") | ✅ Source release package available | **Added in this batch, downloaded and verified** |
| 2 | **Amaya** | C++ / wxWidgets / Web browser & editor / HTTP(S) network client | `9.4`, Debian snapshot pool **2006-03-03**; COPYRIGHT records INRIA+W3C **1995-2006** | W3C IPR Software Notice (`Amaya/amaya/COPYRIGHT`; © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio)) | ✅ Source release package available | **Added in this batch, downloaded and verified** |
| 3 | **BOINC** | C++ / wxWidgets (manager GUI) / distributed computing network / RSA·MD5 signatures | `5.4.11` (`version.h`); Debian snapshot pool **2006-08-29**; last `checkin_notes` entry **2006-01-04** | LGPL v2.1+ (original text in source headers; © University of California) | ✅ Source release package available | **Added in this batch, downloaded and verified** |
| 4 | aMule | C++ / wxWidgets / eD2k+Kad P2P | `2.1.3`; Debian snapshot pool **2006-07-22** | GPL v2 | ✅ | Completed in Batch 1, cross-referenced only in this document |
| 5 | FileZilla | C++ / wxWidgets / FTP·SFTP network client | `3.0.0~beta2`; Debian snapshot pool **2006-10-20** (also `2.9.4+cvs20060919`) | GPL v2 | ✅ | Completed in Batch 1, cross-referenced only in this document |
| 6 | Difro | C++ / wxWidgets / "64-bit encryption" desktop utility | `1.0` (wxDifro-src-1.0.zip, **2002-11-10**) | GPL v2 | ✅ | Extracted and profiled in Batch 1 (`blind-scan/difro/metrics.json`) |

**In one sentence**: This round actually acquired and verified **pre-2008 source packages for 3 new projects** (xMule 1.9.5 / Amaya 9.4 / BOINC 5.4.11, totaling approx. 32.4 MB in compressed archives). All three satisfy "C++ + wxWidgets + networking/P2P/cryptography + pre-2008 + explicit license and verifiable author provenance," and all reside in `blind-scan/batch/`. Together with aMule / FileZilla / Difro from Batch 1, this directory now contains **6** pre-2008 projects available for code profiling blind scan.

---

## 1. Methodology, Reachability, and Forensics Scripts

### 1.1 Origin Reachability Tested in This Round (curl, 2026-12-23, local egress IP)

| Origin | Measured Result | Notes |
|---|---|---|
| `snapshot.debian.org` | ✅ **Primary** (HTTP 200, but **high packet loss**: approx. 50% of requests returned `curl (35) LibreSSL SSL_ERROR_SYSCALL` / `000`) | Must use retries; consistently returns 200 after 3–10 retries |
| `sourceforge.net` / `downloads.sourceforge.net` | ❌ HTTP **403** (Cloudflare block, affecting both project pages and direct files) | Batch 1 successfully retrieved the upstream aMule SourceForge package; in this round the same route returned 403 |
| `web.archive.org` (CDX / pages / files) | ❌ 403 / 000 | Completely unavailable in this round |
| `archive.softwareheritage.org` | ⚠️ Intermittent (one 200, followed by 000; `/api/1/origin/search/` once returned an Anubis anti-bot challenge page) | Not used as a primary source in this round |
| `filezilla-project.org` | ⚠️ Page 200, but historical tarball links redirect to 403 mirrors | Already resolved in Batch 1 using Debian snapshots |
| `boinc.berkeley.edu` | ⚠️ `download_all.php` 200, but retains only recent binary installers with no 2006 source packages | Switched to Debian snapshots |
| `www.w3.org` / `deb.debian.org` / `www.cryptopp.com` | ❌ 000 | Not used |

### 1.2 Three Usable Entry Points for Debian Snapshot (Pitfalls Encountered in This Round, for Reproducibility)

1. Version list: `https://snapshot.debian.org/mr/package/<srcpkg>/` → JSON (requires `Accept: application/json`).
2. Source file hashes: `https://snapshot.debian.org/mr/package/<srcpkg>/<debian-version>/srcfiles`
   ⚠️ **Must NOT have a trailing `/`**, as a trailing slash returns 404; the version number must be the **full version including the Debian revision** (e.g., `2.1.3-1`, not `2.1.3`).
3. Archive path (for fetching bytes): the `/archive/debian/<YYYYMMDD>T000000Z/pool/main/<first-letter>/<srcpkg>/<file>` links inside the `https://snapshot.debian.org/package/<srcpkg>/<debian-version>/` HTML page.

Scripts (newly created in this round, all in `meta/` of this directory):
- `blind-scan/batch/meta/sget.sh`: single-file fetcher with 8 retries (counted as success only when HTTP 200 and >200 bytes).
- `blind-scan/batch/meta/snapmeta.sh`: fetches the `mr` version table + `srcfiles` + version HTML page.
- `blind-scan/batch/meta/get3.sh`: the actual download script for the 3 tarballs in this round (including URLs, retries, and saving to disk).
- Raw responses archived in `blind-scan/batch/meta/` (`mr-*.json`, `srcfiles-*.json`, `page-*.html`).

### 1.3 Verification Method

After downloading each tarball, **SHA-1** was recomputed locally and compared one by one against the hashes returned by snapshot `srcfiles` (all 3 matched), and **SHA-256** was then recorded:

| File | Bytes | SHA-1 (= snapshot index) | SHA-256 | Verification |
|---|---:|---|---|---|
| `xmule_1.9.5.orig.tar.gz` | 1,624,913 | `9827867f6da31b28218ecad1bb808ff8fb56745a` | `8434f56ec32a3c105331dbdc87f873ff0bf1ee58ba6572bb35c307262b4ec400` | ✅ Matched `xmule 1.9.5-1 srcfiles` |
| `amaya_9.4.orig.tar.gz` | 24,672,990 | `df5c7021f0ba610a920294e10f5e4430d3c3e10c` | `bacf1927df9bb4797447e978823b259257920d85a7f98033cd45e2f03a10646e` | ✅ Matched `amaya 9.4-1 srcfiles` |
| `boinc_5.4.11.orig.tar.gz` | 5,561,690 | `e52c67c494175a78b28a25a81b58072fccfb997c` | `13021d6ac1d11301679032837421bbe53b5c734755345e9609e32327aaefe505` | ✅ Matched `boinc 5.4.11-1 srcfiles` |

(Checksums also saved to: `blind-scan/batch/SHA256SUMS-xmule-amaya-boinc-2006`.)

Extraction locations: `blind-scan/batch/xmule/xmule-1.9.5/` (8.3 MB), `blind-scan/batch/amaya/amaya-9.4/` (137 MB), `blind-scan/batch/boinc/boinc-5.4.11.orig/` (21 MB).

---

## 2. Per-Project Records

### 2.1 xMule 1.9.5 — C++ / wxWidgets / eD2k P2P / Crypto++ Identification

| Item | Content |
|---|---|
| Project | **xMule** (self-described as "The Multiplatform Fork of the eMule Client") |
| Upstream Version | `1.9.5` (`configure.ac`: `AC_INIT([xMule],[1.9.5],[http://www.xmule.ws/])`) |
| Version Date | Top of `ChangeLog-UNSTABLE`: **"Version 1.9.5 / 2005/01/06"** (verbatim inside tarball, hard evidence); Debian archive pool timestamp **2005-03-12** (`20050312T000000Z`) |
| Download URL (tested 200) | `https://snapshot.debian.org/archive/debian/20050312T000000Z/pool/main/x/xmule/xmule_1.9.5.orig.tar.gz` |
| Archive Page (verifiable) | `https://snapshot.debian.org/package/xmule/1.9.5-1/` (archived as `meta/page-xmule_1.9.5-1.html`) |
| License | **GPL v2**: `COPYING` contains the verbatim text of GNU GPL Version 2, June 1991; `src/*.h|cpp` headers state "GNU General Public License … version 2 of the License, or (at your option) any later version" |
| Author Provenance | `AUTHORS`: maintainers **Ted R. Smith (HopeSeekr, Un-Thesis)**, **Avi Vahl (Avi)**; also states "some code may have been taken from eMule / aMule / lMule"; acknowledgments list includes Timo Kujala, Kry, Alo Sarv (Madcat), MikaelB, uberpenguin, Marcelo Falero, pure_ascii, Fuentes Xavierx, Malware, plaenky, Carlo wood (Run, Aleric), fsch2010; end of `AUTHORS` reads "last updated on: August 5, 2004". Verbatim source header: `Copyright (c) 2004 Theodore R. Smith (hopeseekr@xmule.ws / http://www.xmule.ws/)`, with an additional line in the same header: **`DSA-1024 Fingerprint: 10A0 6372 9092 85A2 BB7F 907B CB8B 654B E33B F1ED`**; also contains `Copyright (C)2002 Merkur ( merkur-@users.sourceforge.net / http://www.emule-project.net )` |
| wxWidgets Evidence | First paragraph of `README`: "a multiplatform fort [sic] of eMule client using **wxWindows** class library"; concrete wx headers inside `src/`: `<wx/sizer.h>`(15), `<wx/string.h>`(14), `<wx/textctrl.h>`(13), `<wx/settings.h>`(11)…; `xLibs/{DynPrefs,xrc,zlib}` bundled |
| Network / P2P | eD2k client: `src/` contains `BaseClient`, `ClientCredits`, `ClientList`, `SharedFileList` (`AC_CONFIG_SRCDIR([src/SharedFileList.h])` in `configure.ac`), `ChatWnd`, `PPgNotify`, etc.; `README` documents ports 4662/TCP, 4672/UDP and server.met |
| Cryptography / Security | `src/ClientCredits.cpp`: `#include <cryptopp/config.h> <cryptopp/osrng.h> <cryptopp/base64.h> <cryptopp/files.h> <cryptopp/sha.h>`; `src/CryptoXMpp.{cpp,h}`; `ChangeLog` entry 1.8.2c: "No further need to install libcryptopp for xmule (all needed functionality is integrated now)", "Additional Secuident-Security (new cryptkey generation on every xmule-start if wanted)" |
| Local | `blind-scan/batch/xmule/xmule-1.9.5/`; metrics `xmule.metrics.src.json` (`src/` only), `xmule.metrics.json` (full tree) |

### 2.2 Amaya 9.4 — C++ / wxWidgets / Web Editor and HTTP Client (W3C·INRIA)

| Item | Content |
|---|---|
| Project | **Amaya** (W3C/INRIA Web browser + editor; this project also includes the Thot library) |
| Upstream Version | `9.4` (tarball name and archive index `amaya_9.4.orig.tar.gz`; `%define version 9.3` in `Amaya/amaya_wx.spec` inside the package is a **stale remnant** and must not be used as version evidence, noted here explicitly) |
| Version Date | Debian archive pool timestamp **2006-03-03** (`20060303T000000Z`); `Amaya/amaya/COPYRIGHT` states **Copyright © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio)**; `Amaya/thotlib/internals/h/constpiv.h` states `(c) COPYRIGHT INRIA, 1996-2005` |
| Download URL (tested 200) | `https://snapshot.debian.org/archive/debian/20060303T000000Z/pool/main/a/amaya/amaya_9.4.orig.tar.gz` |
| Archive Page | `https://snapshot.debian.org/package/amaya/9.4-1/` (archived as `meta/page-amaya_9.4-1.html`) |
| License | **W3C IPR Software Notice**: `Amaya/amaya/COPYRIGHT` begins with "W3C IPR SOFTWARE NOTICE / Copyright © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio), All Rights Reserved / http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231"; `Amaya/README.wx` explicitly states "Amaya is covered by the W3C and INRIA Copyright Statements. Please read the COPYRIGHT files in sub-directories." (the same tree also contains `Amaya/batch/COPYRIGHT`, `Amaya/pluginlib/COPYRIGHT`; bundled third-party packages include `libwww/LICENSE.html`, `redland/COPYING` (LGPL), `Mesa`, `freetype`) |
| Author Provenance | Top of `Amaya/configure.in` verbatim: "Autoconf script for Amaya and Thot. / **Daniel Veillard and Irene Vatton, 1997**"; official feedback channels given in `Amaya/README.amaya` and `Amaya/README.wx` are `www-amaya@w3.org` and `http://lists.w3.org/Archives/Public/www-amaya/`; `README.wx` notes "The first version of this testbed was released in **April 1996**" |
| wxWidgets Evidence | **Bundles full wxWidgets 2.6.2 in the package** (`wxWidgets/include/wx/version.h`: `wxMAJOR_VERSION 2` / `wxMINOR_VERSION 6` / `wxRELEASE_NUMBER 2`; this directory is **57 MB**); `Amaya/README.wx` ("Amaya wxWidgets" build instructions), `Amaya/WindowsWX/`, `Amaya/amaya_wx.spec`, `Amaya/amaya/wxdialogapi.c`, `Amaya/amaya/wxdialog/`, `Amaya/doc/WX/` |
| Network | Web browser/editor: includes `Amaya/libwww/` (libwww HTTP stack), `Amaya/davlib/` (WebDAV), `Amaya/annotlib/` (annotation service); `configure.in` references redland (RDF), etc. |
| Cryptography | No OpenSSL usage (`openssl` flag 0); networking is primarily HTTP/WebDAV |
| Local | `blind-scan/batch/amaya/amaya-9.4/` (137 MB; `Amaya/` subtree has 1,092 C/C++/header files, 596,495 lines); metrics `amaya.metrics.json` |

### 2.3 BOINC 5.4.11 — C++ / wxWidgets(GUI) / Distributed Computing Network / RSA Cryptography

| Item | Content |
|---|---|
| Project | **BOINC** (Berkeley Open Infrastructure for Network Computing) |
| Upstream Version | `5.4.11` (`version.h`: `BOINC_MAJOR_VERSION 5` / `MINOR 4` / `RELEASE 11` / `BOINC_VERSION_STRING "5.4.11"`) |
| Version Date | Debian archive pool timestamp **2006-08-29** (`20060829T000000Z`); last entry in `checkin_notes` is **"Rom 4 Jan 2006"**, `checkin_notes*` file mtimes go up to 2006-08-03 (consistent with August packaging). The official upstream release date is **not directly recorded** in the tarball; see §5 Boundaries |
| Download URL (tested 200) | `https://snapshot.debian.org/archive/debian/20060829T000000Z/pool/main/b/boinc/boinc_5.4.11.orig.tar.gz` |
| Archive Page | `https://snapshot.debian.org/package/boinc/5.4.11-1/` (archived as `meta/page-boinc_5.4.11-1.html`) |
| License | **LGPL v2.1 or later**: nearly all source headers verbatim read "Copyright (C) 2005 University of California … GNU Lesser General Public License … either version 2.1 of the License, or (at your option) any later version" (spot-checked `sched/main.h`, `clientgui/MainFrame.cpp`, `lib/crypt.C`, `sched/validate_util.h`, all consistent); bundled third-party `zip/zip/LICENSE` and `zip/unzip/LICENSE` state separate terms |
| Author Provenance | Source header: `// Berkeley Open Infrastructure for Network Computing / http://boinc.berkeley.edu / Copyright (C) 2005 University of California`; `checkin_notes*` are per-entry commit logs with author names and dates (e.g., final entry `Rom 4 Jan 2006`, some file headers include `// Author: Christian Soettrup`). **This document makes no identity inferences from these.** |
| wxWidgets Evidence | `clientgui/` is the manager built with wxWidgets 2.6: starting at line 463 of `configure.ac`, `dnl ---------- wxWidgets ----------` + `AM_PATH_WXCONFIG([2.6.0], …)`; source files `clientgui/stdwx.cpp`, `MainFrame.cpp`, `wizardex.cpp`, `hyperlink.cpp`, `msw/taskbarex.cpp`, `_wx_intellisense.h`; static link list includes `wx*` |
| Network / Distributed | Client-scheduler server architecture: `client/`, `clientgui/`, `sched/`, `api/`, `lib/`; `checkin_notes` documents RPC and scheduling logic; clients communicate with the scheduler over HTTP |
| Cryptography | `lib/crypt.C`, `lib/crypt.h`, `lib/crypt_prog.C` (signing/verification tool), `lib/base64.C`, bundled `RSAEuro/` (RSA implementation) |
| Local | `blind-scan/batch/boinc/boinc-5.4.11.orig/` (21 MB; 538 C/C++/header files, 174,308 lines); metrics `boinc.metrics.json` |

---

## 3. Verbatim Author Provenance Excerpts for the Three New Projects (for Verification)

- **xMule**: `AUTHORS`
  > `xMule's Maintainers: Ted R. Smith (HopeSeekr, Un-Thesis) / Avi Vahl (Avi)`
  > `Some parts of the code may have been taken from other projects including: eMule - http://www.emule-project.net / aMule - http://www.amule.org / lMule - http://lmule.sf.net`
  Source header: `Copyright (c) 2004 Theodore R. Smith (hopeseekr@xmule.ws / http://www.xmule.ws/)` + `DSA-1024 Fingerprint: 10A0 6372 9092 85A2 BB7F 907B CB8B 654B E33B F1ED` + `Copyright (C)2002 Merkur ( merkur-@users.sourceforge.net / http://www.emule-project.net )`
- **Amaya**: `Amaya/configure.in`: `Autoconf script for Amaya and Thot. / Daniel Veillard and Irene Vatton, 1997`; `Amaya/amaya/COPYRIGHT`: `Copyright © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio)`
- **BOINC**: `// Berkeley Open Infrastructure for Network Computing / http://boinc.berkeley.edu / Copyright (C) 2005 University of California`

> These are **self-reported author/maintainer facts within the projects**, used solely for "verifiable source provenance" and not as any identity clue.

---

## 4. Code Profile Comparison (Recomputable via `blind-scan/code_fingerprint.py`)

Metrics script: `blind-scan/code_fingerprint.py <root> --out <json>`; the table below shows the actual script output (`if_inner_space` = `if (` with space, `if_inner_nospace` = `if(`).

| Project (Version) | Files | Lines | Tab Lines | 4-Space Lines | `if (` / `if(` | `) {` / `)\n{` | `//` / `/*` | `C*`-Prefixed Classes | `bool f*` | NULL | wx | openssl | STL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **xMule 1.9.5** (`src/`) | 219 | 107,675 | 10,954 | 31,442 | **23 / 5,045** | 7,940 / 6,984 | 15,614 / 1,361 | 300 | 0 | 1,191 | 9,666 | 1 | 916 |
| **Amaya 9.4** (`Amaya/` subtree) | 1,092 | 596,495 | 70,906 | 42,556 | **341 / 37,714** | 30,133 / 27,656 | 4,888 / 65,247 | 5* | 0 | 17,488 | 6,581 | 0 | 4,086 |
| **BOINC 5.4.11** (full tree) | 538 | 174,308 | 8,186 | 39,702 | **397 / 10,388** | 11,311 / 1,893 | 21,796 / 11,609 | 110 | 0 | 2,710 | 7,703 | 14 | 1,861 |
| aMule 2.1.3 (Batch 1) | 371 | 173,650 | 88,169 | 8,843 | 2,373 / 5,343 | 13,026 / 4,867 | 33,151 / 3,953 | 676 | 0 | 1,523 | 20,029 | 8 | 2,032 |
| FileZilla 3.0.0~beta2 (Batch 1) | 227 | 88,762 | 46,768 | 12,084 | 334 / 6,110 | 6,568 / 4,434 | 1,755 / 3,179 | 201 | 0 | 1,056 | 4,860 | 38 | 925 |
| Difro 1.0 (Batch 1) | 10 | 1,056 | 333 | 77 | 0 / 28 | 31 / 30 | 39 / 15 | 0 | 0 | 2 | 260 | 0 | 3 |
| **Reference Profile (Target Sample v0.1)** | 26 | 19,846 | **0** | Dominant | **Space-dominant** | Rare / Common | Overwhelming majority | **76** | **139** | Used | 3,671 | 133 | 355 |

\* Amaya's `C*`-prefixed class count comes from macro text (`c_prefix_names` = `["CLASS","CLASS1"]`), which is noise and should not be treated as that class-naming style. Additionally, the Amaya metrics cover the `Amaya/` subtree, which contains bundled third-party/legacy library code such as `libjpeg`, `libpng`, `thotlib`, and `libwww`, resulting in the **highest degree of mixing** and the weakest explanatory power; two separate outputs (`src/` / full-tree) are saved for xMule and BOINC (see §6) to allow recomputation under alternative scopes.

**Blind-Scan Observations (Metrics Stated Only; No Identity Conclusions Drawn)**
- All three new projects **conflict simultaneously with the reference profile** along the three most discriminative axes: `if(` without a space is in the overwhelming majority (xMule 5,045:23, BOINC 10,388:397, Amaya 37,714:341)—the exact opposite of the reference profile; `bool f*` is **0** across all three; and tab-indented lines are abundant (whereas the reference profile has tab lines = 0).
- The only partial similarity is **`C`-prefixed classes**: xMule 300, BOINC 110, aMule 676, and FileZilla 201 (vs. 76 in the reference), showing that this was a very common naming convention in the 2000s C++/wxWidgets community and **not a rare feature**, insufficient to support any exclusive inference.
- High wxWidgets reference counts (xMule 9,666 / aMule 20,029 / BOINC 7,703 / Amaya 6,581) only demonstrate a consistent technology stack, not authorship relation.
- Cryptographic dependencies come from different sources: xMule uses bundled **Crypto++** (only 1 openssl marker), BOINC has `lib/crypt.C` + RSAEuro (14 openssl), and only aMule/FileZilla have OpenSSL references (8 / 38); all three are on a different order of magnitude from the 133 OpenSSL occurrences in the reference profile.

---

## 5. Boundaries and Unverified Items (Do Not Treat as Confirmed Facts)

| # | Item | Status | Extent Verified So Far |
|---|---|---|---|
| U1 | Official **upstream release dates** of xMule / Amaya / BOINC | ⚠️ Partially verified | Only verifiable dates inside the tarballs are available: xMule `ChangeLog-UNSTABLE` records **2005-01-06** (relatively solid); Amaya only has the year range 1995-2006 in `COPYRIGHT` / INRIA 1996-2005; BOINC only has the last entry 2006-01-04 in `checkin_notes` and file mtime 2006-08-03. The Debian archive pool timestamps (2005-03-12 / 2006-03-03 / 2006-08-29) are **packaging times**, not upstream release dates |
| U2 | Source of the exact version number for Amaya 9.4 | ⚠️ Partially verified | Based on the archive index filename `amaya_9.4.orig.tar.gz` and `mr`/`srcfiles` metadata; inside the package, `amaya_wx.spec` states `%define version 9.3` (outdated) and **cannot** serve as in-package evidence for 9.4 |
| U3 | Whether the license of BOINC 5.4.11 is uniform across the entire package | ⚠️ Partially verified | The 4 spot-checked files from different subtrees (`sched/`, `clientgui/`, `lib/`) all carry LGPL 2.1+ headers; an exhaustive file-by-file check was not performed; bundled third-party components such as `zip/` and `RSAEuro/` have their own licenses |
| U4 | Profile mixing in the Amaya `Amaya/` subtree | ⚠️ Known bias | Contains bundled libjpeg/libpng/thotlib/libwww, etc.; metrics do not represent pure Amaya application code |
| U5 | **Hard pre-2008 boundary** set for this round | ✅ Complied | All selected packages are 2005–2006 archive packages; aMule 2.2.1 (2008) from Batch 1 was placed separately in `_out-of-window-2008/` by Batch 1 and is **not** used in this document |
| U6 | Independent secondary-source cross-verification from SourceForge / Wayback / SWH | ❌ Incomplete | In this round, SourceForge returned 403, Wayback returned 403/000, and SWH was intermittent; the three packages currently have **only one source, the Debian snapshot** (whereas aMule/FileZilla in Batch 1 had dual sources). Remediation: once network access recovers later that day, compare file-tree digests file by file using `https://sourceforge.net/projects/xmule/files/` (upstream `xmule.ws` is no longer available) or SWH's `swh:1:cnt:` |

**Candidates that did not make it into this batch (for the next round)**: TortoiseCVS, WinPT (wxWindows + GnuPG frontend), wxDownloadFast, HydraNode, TrueCrypt 4.x, Crypto++ 5.x, BOINC 5.10.x/6.2.x, subsequent FileZilla 3.0.x releases — Reason: this host received site-wide 403 from `sourceforge.net`, 403/000 from `web.archive.org`, and 404 from `snapshot.debian.org` for `winpt`/`cryptopp`/`truecrypt`/`hydranode`/`wxdownloadfast` (not in the Debian main archive); switching egress networks or using SWH is required.

---

## 6. Recomputable Files

Newly added (this batch):
- `batch-source-projects.md` (this file)
- `blind-scan/batch/xmule_1.9.5.orig.tar.gz` + `blind-scan/batch/xmule/xmule-1.9.5/`
- `blind-scan/batch/amaya_9.4.orig.tar.gz` + `blind-scan/batch/amaya/amaya-9.4/`
- `blind-scan/batch/boinc_5.4.11.orig.tar.gz` + `blind-scan/batch/boinc/boinc-5.4.11.orig/`
- `blind-scan/batch/SHA256SUMS-xmule-amaya-boinc-2006`
- `blind-scan/batch/xmule.metrics.json`, `xmule.metrics.src.json`, `amaya.metrics.json`, `boinc.metrics.json`
- `blind-scan/batch/meta/`: `sget.sh`, `snapmeta.sh`, `get3.sh`, `mr-*.json`, `srcfiles-*.json`, `page-*.html` (raw archive responses, including date and path evidence)

Batch 1 (already existing, referenced only in this file):
- `blind-scan/batch/PROVENANCE-filezilla-amule-2008.md`, `manifest.json`, `SHA256SUMS-filezilla-amule-2008`
- `blind-scan/batch/aMule-2.1.3/`, `filezilla-3.0.0~beta2/`, `amule/`, `filezilla/`, `amule-upstream/`, `_out-of-window-2008/`
- `blind-scan/difro/` (`wxDifro-src-1.0.zip` + `metrics.json`)
- Profile script: `blind-scan/code_fingerprint.py`

---

*This document records only project-level and source-level facts (reachability, version dates, URLs, licenses, author provenance, and recomputable metrics). It makes no identity attribution and does not list any project author as a candidate; all "unverified / partially verified" items are explicitly marked in §5.*
