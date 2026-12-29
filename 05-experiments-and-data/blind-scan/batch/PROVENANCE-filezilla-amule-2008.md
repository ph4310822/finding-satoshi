# Directed source acquisition — pre-2008 FileZilla (wxWidgets/C++) and aMule (wxWidgets/C++/P2P)

Scope: **project source provenance only**. No author-name or keyword searching was performed against any
source file. Everything below was read from package/archive metadata (`debian/copyright`, `AUTHORS`,
`COPYING`, `NEWS`, `docs/Changelog`, `configure.in`) plus the archive indexes used to locate the files.

- Working dir: `/Users/daniel/workspace/satoshi`
- Artifacts: `blind-scan/batch/filezilla/`, `blind-scan/batch/amule/`, `blind-scan/batch/amule-upstream/`
- Machine-readable record: `blind-scan/batch/manifest-filezilla-amule-2008.json` (alias `manifest.json`)
- Checksums: `blind-scan/batch/SHA256SUMS-filezilla-amule-2008`
- Helper scripts: `blind-scan/fetch_provenance_2008.py`, `blind-scan/extract_provenance_metadata.py`,
  `blind-scan/build_manifest_2008.py`

## 1. What was obtained (all pre-2008, all HTTP 200)

Primary source: **Debian snapshot service** (`https://snapshot.debian.org`), located via
`/mr/package/<pkg>/<version>/srcfiles?fileinfo=1`, bytes via `/file/<sha1>`.
Every downloaded file's SHA-1 was re-computed locally and matched the snapshot index SHA-1 (`sha1_matches_snapshot: true` in the manifest for all 15 files).

### FileZilla (wxWidgets / C++)

| Debian source version | File | HTTP | Size | SHA256 | URL |
|---|---|---|---|---|---|
| `2.9.4+cvs20060919-1` | `filezilla_2.9.4+cvs20060919.orig.tar.gz` | 200 | 1,680,693 | `0652bcd4f84b4f6796b6bf6c6b5aa0af950e0d8ec7796ef589f0422ae265ae1e` | https://snapshot.debian.org/file/ec293eeb600111a67b4b046d24a615dedfdd65e0 |
| `2.9.4+cvs20060919-1` | `filezilla_2.9.4+cvs20060919-1.diff.gz` | 200 | 31,540 | `25b2b47bb0c52a9318f1c03c637971c880827606e94e374f92f2077af9d59208` | https://snapshot.debian.org/file/8dd24c96c8a0f38a8157fcb5edbac47cc0c181bb |
| `2.9.4+cvs20060919-1` | `filezilla_2.9.4+cvs20060919-1.dsc` | 200 | 762 | `f1d7522c64fdf6cfe7a61e6bba79100e87151f0a4ba162b11fd1c4a675110fc4` | https://snapshot.debian.org/file/603d92b960707cc979780162b1207b45b1ec3fe8 |
| `3.0.0~beta2-4` | `filezilla_3.0.0~beta2.orig.tar.gz` | 200 | 1,729,611 | `9c8e988825c7f5d265231ad5d679604c561a6ddbb36aa7b9cb5a024f08439ba9` | https://snapshot.debian.org/file/8fb2a26f38c3bf0ff63b95b2ac08759ede09e1e3 |
| `3.0.0~beta2-4` | `filezilla_3.0.0~beta2-4.diff.gz` | 200 | 33,754 | `c472abc3fff014e19a3662b6611a16335f7bd48491737fc93047923a6e2b118a` | https://snapshot.debian.org/file/b4e528051f5808c33173ab00605b72aa55f7e8d1 |
| `3.0.0~beta2-4` | `filezilla_3.0.0~beta2-4.dsc` | 200 | 744 | `cdeae5ac59db29c0cee23e0f71aa3665e7a495f1ddb41c9a8fef0947c002cb6f` | https://snapshot.debian.org/file/40ba22b421b0d0273fb1d8b61c38fa4217425f48 |

### aMule (wxWidgets / C++ / eD2k-Kademlia P2P)

| Debian source version | File | HTTP | Size | SHA256 | URL |
|---|---|---|---|---|---|
| `1.2.6+rc8-4` | `amule_1.2.6+rc8.orig.tar.gz` | 200 | 2,547,131 | `a6e4d5f8685368b57526c1e504296d8b13bf2ce38451a4054c8229c66e1635f2` | https://snapshot.debian.org/file/de52e8cc46153ad7cccfbdd79a3b75de6b1d0a1c |
| `1.2.6+rc8-4` | `amule_1.2.6+rc8-4.diff.gz` | 200 | 20,864 | `65e584a02b1d4993f6e4f892fe3668fb34ad6811dd04693ab70c640c7d7de10f` | https://snapshot.debian.org/file/2aea431b88ccfb5676ea9e94ec2badcdf86e2dc2 |
| `1.2.6+rc8-4` | `amule_1.2.6+rc8-4.dsc` | 200 | 707 | `74cc32aa6316389b8b5a2687dc3203d261151d88d6c03cf06ac35f8825b36228` | https://snapshot.debian.org/file/aa19cd2a641c009b9cda905d681ab13d439e5084 |
| `2.0.0-1` | `amule_2.0.0.orig.tar.gz` | 200 | 3,020,037 | `9baef09995debdb408bc9a6b289726df8439d79d8ff25b5c4f716b9405b5e79d` | https://snapshot.debian.org/file/977c44a0bba91dccd936c45701e50a819a2e499c |
| `2.0.0-1` | `amule_2.0.0-1.diff.gz` | 200 | 17,356 | `9113785bb3604b2dd19d6e4e2d7efbbbf1ee4b6dc51317e3acbbca819ea7b8af` | https://snapshot.debian.org/file/eeb283aaa35f4890e3ecd11ec668c26dff3261bb |
| `2.0.0-1` | `amule_2.0.0-1.dsc` | 200 | 682 | `5ec18d0636d8040b7fc3dca8e2d5d02f5e64c37a575aa567a1d5de8c4041616d` | https://snapshot.debian.org/file/c53608b276c42f59901e374f049df0f5776baa6d |
| `2.1.3-1` | `amule_2.1.3.orig.tar.gz` | 200 | 4,087,524 | `088a1b3dbd4f51f09e2995d5d4f48c22ea25e555b483b40403e604b45e6074d0` | https://snapshot.debian.org/file/6fd565eb9ec8d81b821d5fd32de49a1f2cb21e6e |
| `2.1.3-1` | `amule_2.1.3-1.diff.gz` | 200 | 18,086 | `e792cc76fd7e868b14053204e83c2967b0f0b58629eb157a2c37b6561fdd01ae` | https://snapshot.debian.org/file/ecdc5c88b9de63f5a76023224508ee436064745e |
| `2.1.3-1` | `amule_2.1.3-1.dsc` | 200 | 910 | `17ca588644d02651d671007a79f9e02fec1e9c79f472feada52e4da8b2fb6aa4` | https://snapshot.debian.org/file/ad7410a1e720f868ebe7cb49068880d12b9fdb6d |

### SourceForge upstream (independent second source for aMule)

| File | HTTP | Size | SHA256 | URL | SWH content id |
|---|---|---|---|---|---|
| `amule-upstream/aMule-2.1.3.tar.bz2` | 200 | 3,248,530 | `6e97e947bb7ac231b75e3b21a509a2ec0239bcd7e9dbfc6062c520a6d13b0244` | https://downloads.sourceforge.net/project/amule/aMule/2.1.3/aMule-2.1.3.tar.bz2 | `swh:1:cnt:207d767c3fc379ac2a17de596b56641e19e22d72` |
| `_out-of-window-2008/aMule-2.2.1.tar.bz2` (2008 — kept apart) | 200 | 4,569,813 | `c9f7a58dfcfc1b8104d9a0cebd0454a0c827dad41e54576f0b9a9eba8cf79a7d` | https://downloads.sourceforge.net/project/amule/aMule/2.2.1/aMule-2.2.1.tar.bz2 | `swh:1:cnt:5800f1ce1f723dae0ce8c875eec5c19ac12e5594` |

Cross-check: the extracted file tree of the Debian `amule_2.1.3.orig.tar.gz` is **identical** to the upstream
SourceForge `aMule-2.1.3.tar.bz2` (per-file SHA256 tree digest `c5e22215a2204c70eef6777b6f4f84a9`, 874 files).
Two independent sources therefore agree on the aMule 2.1.3 source content.

Debian also archives these packages itself inside SWH: origin
`http://snapshot.debian.org/package/amule/` (visit type `deb`); `amule_2.1.3-1.dsc` resolves to
`swh:1:cnt:1ea2844883927730889f30c0211f3c43a82606e5`.

## 2. Version dates

| Package | Upstream version date | Evidence inside the artifact | Archive first-seen (snapshot) |
|---|---|---|---|
| FileZilla `2.9.4+cvs20060919` | **2006-09-19** (CVS checkout date encoded in the Debian version) | `configure.in`: `AC_INIT(FileZilla, 2.9.4, tim.kosse@gmx.de)`; tarball max mtime 2006-09-19 02:07:23 UTC; debian/changelog 2006-09-19 | 2006-10-17 |
| FileZilla `3.0.0~beta2` | **2006-10-05 / 2006-10-15** | `NEWS`: "Beta 1 (2006-10-05)" then Beta 2 entries; `configure.in`: `AC_INIT(FileZilla, 3.0.0-beta2, ...)`; max mtime 2006-10-15 | 2006-10-20 (orig), 2007-02-26 (`-4`) |
| aMule `1.2.6+rc8` | **2004-12-21/22** | `docs/Changelog` newest entry 2004-12-21; max mtime 2004-12-22 | 2005-03-12 (orig), 2005-04-28 (`-4`) |
| aMule `2.0.0` | **2005-05-01/03** | `docs/Changelog` 2005-05-01; max mtime 2005-05-03 | 2005-05-13 |
| aMule `2.1.3` | **2006-06-11** | `docs/Changelog` "Version 2.1.3 - ... 2006-06-11"; max mtime 2006-06-11 | 2006-07-22 |
| aMule `2.2.1` (excluded) | 2008-06-11/12 | `docs/Changelog` 2008-06-11 | 2008-07-01 |

## 3. Copyright / authors / licence (as stated in the artifacts)

**FileZilla** (both versions)
- `debian/copyright`: "Upstream Author: Tim Kosse <tim.kosse@gmx.de> (Project Leader)"; "Copyright: (C) 2004-2006 FileZilla Development Team"; licence GNU GPL v2 or later; Debian packaging by Adam Cécile (Le_Vert) <gandalf@le-vert.net> (2006-09-19).
- `AUTHORS`: Project leader Tim Kosse; Mac port Andreas Jacobs; ~20 named translators.
- Third-party: `src/tinyxml/*` is "(C) 2000-2002 Lee Thomason" (Zlib licence); `src/putty/*` is derived from Simon Tatham's PuTTY (fzsftp/psftp); `src/interface/resources` icons from the project theme.
- Toolkit: C++ + **wxWidgets** — `wxwin.m4`, `AM_PATH_WXCONFIG`, 27 `wx-config` references; 35–59 `#include <wx/...>` occurrences across 17–18 files; 77 `.cpp`/`.cc` files.

**aMule** (1.2.6+rc8, 2.0.0, 2.1.3)
- `docs/AUTHORS`: maintainers Angel Vidal Veiga (Kry), K. B. (deltaHF), Mikkel Schubert (Xaignar); 13 developers; former developers; "aMule Creator: Stephane Colin (Creteil/BigBob) <bigbob@meloo.com>"; "lmule Creator: Timo Kujala (Tiku)"; plus the original xMule author block (Alo Sarv, Michael Mueller, …). Lineage: lMule → xMule → aMule.
- `debian/copyright` (1.2.6+rc8 / 2.0.0): "Upstream Author: Stephane COLIN <bigbob@meloo.com>", GPL v2; Debianized by Julien Delange <julien@gunnm.org> on 2003-09-27. For 2.1.3 the copyright file reproduces the full `docs/AUTHORS` roster and lists co-maintainer Adeodato Simó <dato@net.com.org.es> (2006-06-04).
- Licence: GNU GPL v2 (`docs/COPYING`, `docs/license.txt`); bundled AMP code (`src/utils/amps/COPYING`) under LGPL.
- Toolkit/P2P: C++ + **wxWidgets** — 688/751/747 `#include <wx/...>` occurrences across 182/197/215 files, plus `wx-config` in the build system; eD2k/Kademlia P2P client (aMule also ships `amuled`, `amuleweb`, `amulecmd`, `cas`, `wxcas`).

## 4. Sources tried, and their status

| Source | Status | Detail |
|---|---|---|
| **snapshot.debian.org** | ✅ working (flaky TLS: repeated `LibreSSL SSL_connect: SSL_ERROR_SYSCALL`, resolved by `--retry --retry-all-errors`) | Metadata API + `/file/<sha1>`. Used for all 15 Debian files. |
| **downloads.sourceforge.net** | ✅ working for aMule | `aMule/2.1.3/aMule-2.1.3.tar.bz2` and `2.2.1` retrieved (200). FileZilla project files are gone: `sourceforge.net/projects/filezilla/files/FileZilla_Client/2.2.32/FileZilla_2_2_32*.{zip,exe}` → **HTTP 404**; the project's files area now exposes only `README.md`. |
| **archive.softwareheritage.org** | ⚠️ partial + flaky | Content lookups by SHA-256: 3 hits (listed above), the rest `NotFoundExc`. Origins found: `http://svn.osdn.net/svnroot/filezilla` (svn, 66 visits, latest full snapshot `3d296ff41f36201ab1776f8a6f6aecb207c0a5c6`, 2025), `https://github.com/amule-org/amule` (2 full visits), `http://snapshot.debian.org/package/amule/` (deb). FileZilla3 SVN origins (`svn.filezilla-project.org/...`) have only **failed** visits on SWH, so no pre-2008 SWH directory SWHID could be extracted for FileZilla. No FileZilla 2.x classic tarball exists in SWH. |
| **web.archive.org** | ❌ unavailable | `archive.org/wayback/available` returned "Internet Archive: Temporarily Offline" / timed out. Not used. |

## 5. Documented gaps (pre-2008 coverage is not complete)

1. **FileZilla 2.2.x classic (Win32, wxWidgets 2.x-era) source was not obtained.** Debian never packaged it;
   SourceForge returns 404 for `FileZilla_Client/2.2.32`; Software Heritage has no such origin or tarball;
   Wayback was offline. The pre-2008 FileZilla material in this batch is the **FileZilla 3 (wxWidgets/C++)
   line**: `2.9.4+cvs20060919` (CVS trunk snapshot taken 2006-09-19, still versioned 2.9.4 in `configure.in`,
   containing `src/putty`, `src/engine`, `src/interface`) and `3.0.0~beta2` (2006-10).
2. **FileZilla 3.0.x stable releases from 2007 are not in Debian snapshot.** The next Debian upload after
   `3.0.0~beta2-4` is `filezilla 3.0.7.1-1` (archive first-seen **2008-02-22**), which is outside the window.
3. **aMule 2.2.x is 2008.** First 2.2.x versions are 2008 (`2.2.0~20080309`, upstream 2.2.1 dated 2008-06-11);
   pre-2008 aMule coverage therefore stops at `2.1.3` (2006-06-11). The 2.2.1 tarball is retained under
   `_out-of-window-2008/` only as a boundary check and is flagged `in_window_pre2008: false`.

## 6. Closure / 收尾状态 (consolidated with main-line batch 1: aMule · FileZilla · Difro)

- This worker's part of batch 1 (**aMule + FileZilla pre-2008 source provenance**) is **complete and frozen**.
  No background jobs are running; no further downloads are planned.
- Integrity re-checked at close: `cd blind-scan/batch && shasum -a 256 -c SHA256SUMS-filezilla-amule-2008`
  → **17 OK / 0 FAILED** (the checksum paths are relative to `blind-scan/batch/`, so run it from there).
- Artifacts of this worker (all under `blind-scan/batch/`):
  - `filezilla/` — 2 Debian source packages, 6 files (orig + diff + dsc)
  - `amule/` — 3 Debian source packages, 9 files (orig + diff + dsc)
  - `amule-upstream/` — 1 upstream tarball (aMule 2.1.3, SourceForge)
  - `_out-of-window-2008/` — 1 boundary-check tarball (aMule 2.2.1, 2008, excluded from the pre-2008 set)
  - `PROVENANCE-filezilla-amule-2008.md` (this report), `manifest-filezilla-amule-2008.json` (+ `manifest.json`),
    `SHA256SUMS-filezilla-amule-2008`, `download-records-raw.json`, `extracted-provenance.json`,
    `swh-content-lookups.json`
  - scripts (outside the batch dir): `blind-scan/fetch_provenance_2008.py`,
    `blind-scan/extract_provenance_metadata.py`, `blind-scan/build_manifest_2008.py`
- **Difro** belongs to a different worker: `blind-scan/difro/` (`wxDifro-src-1.0.zip`, `src/`, `metrics.json`,
  10:04–10:05) plus `blind-scan/code_fingerprint.py`; this report makes no claims about it.
- Reproduce from scratch: `python3 blind-scan/fetch_provenance_2008.py` →
  `python3 blind-scan/extract_provenance_metadata.py` → `python3 blind-scan/build_manifest_2008.py`.
  Note: `snapshot.debian.org` needs retry flags (`--retry --retry-all-errors`) because of intermittent
  LibreSSL `SSL_ERROR_SYSCALL`; the scripts already do that.

## 7. Notes on the workspace

`blind-scan/batch/` is being written by more than one worker: alongside the artifacts described here it
contains `amule.metrics.json`, `filezilla.metrics.json`, `meta/`, top-level copies of
`amule_2.1.3.orig.tar.gz` / `filezilla_3.0.0~beta2.orig.tar.gz` (identical SHA256 to the ones under
`amule/` and `filezilla/`), and extracted trees `aMule-2.1.3/`, `filezilla-3.0.0~beta2/` produced by a
different process. This worker's outputs were scoped to avoid collisions:
`manifest-filezilla-amule-2008.json` (+ `manifest.json` alias) and `SHA256SUMS-filezilla-amule-2008`
(covering only `filezilla/`, `amule/`, `amule-upstream/`, `_out-of-window-2008/`).
