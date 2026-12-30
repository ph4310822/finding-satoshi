# Deep Multi-Vector Forensic Report: Dr. Michael Gregory Szydlo vs. Satoshi Nakamoto Profile

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md)  
> **Audit Date**: 2026-12-30  
> **Companion Base Profile**: [`01-michael-szydlo-profile.md`](../profiles/01-michael-szydlo-profile.md)  
> **Scripts & SHA-256 Provenance**: [`szydlo_deep_forensics_fetch.py`](../../../07-supply-side-screening/scripts/szydlo_deep_forensics_fetch.py), [`szydlo_wayback_extra_fetch.py`](../../../07-supply-side-screening/scripts/szydlo_wayback_extra_fetch.py), [`szydlo_deep_analyze.py`](../../../07-supply-side-screening/scripts/szydlo_deep_analyze.py), [`provenance_manifest_szydlo_deep.json`](../../../07-supply-side-screening/raw/provenance_manifest_szydlo_deep.json), [`provenance_manifest_szydlo_wayback.json`](../../../07-supply-side-screening/raw/provenance_manifest_szydlo_wayback.json) (57 public snapshots total)  
> **Privacy & Evidence Discipline**: Compiled strictly from public DNS/RDAP, Internet Archive Wayback snapshots, public files on `szydlo.com`, public USPTO patents, and academic papers. Any legacy street address or personal phone number found on historical CVs is strictly redacted (city/state anchors only). Zero login-wall or anti-bot bypasses, and **zero claim or implication of Satoshi Nakamoto identity attribution**.

---

## 1. Domain & Infrastructure Forensics (`szydlo.com` & Legacy `szydlo.net`)

Full-stack inspection via Verisign RDAP, Google DoH DNS, ARIN IP RDAP, HTTP headers, and 500 Wayback Machine CDX captures:

| Infrastructure Vector | Primary Empirical Record | Forensic Meaning |
|---|---|---|
| **Exact Registration Timestamp** | **`2002-02-20T15:52:11Z`** (Wednesday, **`10:52:11 AM EST`**) | Standard US East weekday morning; held uninterruptedly for **24+ years** (renewed through `2027-02-20`) |
| **Registrar** | **`GoDaddy.com, LLC` (IANA ID `146`)** | Mainstream commercial registrar; nameservers `NS25/NS26.DOMAINCONTROL.COM` |
| **Web Host & Server** | IP `107.180.58.40` (ARIN: **`GO-DADDY-COM-LLC`** shared Apache hosting, IPv4-only, plain HTTP) | Minimalist traditional static personal site |
| **Email Routing (`mike@szydlo.com`)** | Legacy GoDaddy Workspace (`mail.szydlo.com -> pop.secureserver.net`, `v=spf1 include:secureserver.net -all`) migrated to **Microsoft 365 / Exchange Online** (`szydlo-com.mail.protection.outlook.com`, `NETORGFT8245230.onmicrosoft.com`) | Vanilla commercial/enterprise email stack |
| **Earlier Hidden Domain (`szydlo.net`)** | May 31, 2002 Wayback snapshot lists **`Home: mike@szydlo.net`** prior to migrating to `mike@szydlo.com` in 2002–2004 (`szydlo.net` later lapsed and was re-registered in Poland in Nov 2026) | Reveals pre-2002 personal web presence |
| **Server `Last-Modified` Clusters** | (1) `2016-05-30 00:09–00:26 GMT` (Memorial Day weekend Sun `20:09–20:26 EDT`): 23 files uploaded in 17 min; (2) `2016-05-30 12:48 GMT` (Mon `08:48 EDT`): 3 remaining PDFs; (3) `2025-07-15 19:56 GMT` (`15:56 EDT`): `Resume2025b.pdf`; (4) `2025-07-29 02:57 GMT` (`22:57 EDT`): `szydlo_home.html` | Pins hosting migration to May 30, 2016; 100% of uploads occur between **08:48 and 22:57 US East** |
| **Wayback 2002–2026 Freeze Window** | Dense captures in 2002–2006 (`2002: 16`, `2003: 50`, `2004: 59`, `2005: 21`, `2006: 47`), followed by a near-total **2007–2011 freeze**: the `2006-11-21` Microsoft Word 11 HTML (`29 KB`) persisted virtually unchanged through `2010-12-19` and `2011-01-28`, with only a brief header edit changing `RSA Security` → `Akamai` (`mszydlo@akamai.com`) | Matches his 2007 exit from RSA Labs into closed-source engineering |

---

## 2. Recovered 2006 Historical CV (`cvszydlo.pdf`): 6 Major Pre-RSA Chapters Omitted from 2025 Resume

Recovering his December 5, 2006 CV (`mikeszydloresume5dec06.doc`, archived `2013-12-09` in Wayback, 801 KB; all personal street address/phone details strictly redacted) resolved major open questions and revealed **six striking pre-RSA chapters**:

1. **Exact Birth Cohort & Hometown Locked (`~1970–1971`)**:
   - May 2002 homepage states he grew up in **Burlington, Connecticut** and moved to Boston in 1989;
   - 2006 CV confirms exact degree dates: **Boston University B.A. Mathematics (`1989–1993`)**, *Summa cum laude*, **GPA 4.0**, Trustee Scholar, Valedictorian → **Harvard University Ph.D. Mathematics (`1993–1999`)**, NSF Fellow → pins birth year squarely to **~1970–1971** (age **~37–38** in 2008).
2. **`1987–1993` · MICHAEL SZYDLO PHILATELICS (Teenage Rare US Stamp Dealer)**:
   - Operated a rare collectible US postage stamp dealership for 6 years starting at age ~16–17, building his own **PC-based inventory, customer tracking, and automated billing software** while managing valuation, purchasing, and sales.
3. **`1989–1997` · Ætna Life & Casualty (Full 1990s Windows/C++/GUI Stack + Mortgage Default Derivatives + Quasi-Monte Carlo)**:
   - Explicitly lists his full 1990s stack: **`VB, C, C++, Java, Powerbuilder, SQL, GUI tools, Excel, DOS, Windows, Unix, Linux`**;
   - **Closes the previous GUI gap**: designed and deployed an external-facing Windows desktop GUI app (*Structured Settlement Ædge© Quote System*);
   - Modeled a **\$16B asset portfolio**, **Collateralized Mortgage Obligations (CMOs)**, a **\$4B Mortgage Loan Default Model**, and **Quasi-Random Sampling / Monte Carlo Simulation (extended Van der Corput sequences)**.
4. **`1998` · ABN-AMRO, Amsterdam, Netherlands (Real-Time European Bond Quant)**:
   - Worked in **Amsterdam in 1998** (DigiCash's final year in Amsterdam) on the *Europa* real-time European bond pricing system, naturally using **British/European fixed-income desk jargon (`cheap-dear`)** and **UK-style `$16bn` / `$4bn` notation**, with basic **French, Spanish, and Dutch**.
5. **`1999–2000` · SmartMove, Leuven, Belgium (Exact City & Year of Bitcoin Whitepaper Ref. [5]!)**:
   - **Remarkable geographic convergence**: lived and worked in **Leuven, Belgium (`1999–2000`)** — the exact city and year of the Bitcoin whitepaper's ultra-obscure Ref. [5] (*Massias, Avila & Quisquater 1999*, UCL Louvain) — designing a **"statistically reliable data transmission protocol over a unidirectional broadcast medium"** in English, Dutch, and French.
6. **`2006` · Szydlo Consulting (Weiss Asset Management) & Personal ZKP Patent `US 8,156,029`**:
   - Consulted for Boston quant fund **Weiss Asset Management** on electronic trading algorithms and personally filed and prosecuted **`US 8,156,029`** (*Process for verifiably communicating risk characteristics of an investment portfolio*, filed `2005-02-24`, granted `2012-04`).

---

## 3. Binary Document Metadata, Toolchain & 10-Point Circadian Profile (2002–2025)

### 1. Toolchain Audit (28 Primary Files: 24 PDFs, 2 `.ppt`, 2 `.ps`)
- **2001–2006**: 20 Linux `ESP Ghostscript 7.05 / 7.07` PDFs + 2 `dvips(k)` `.ps` files + 2 Windows `Microsoft PowerPoint` `.ppt` files (`RSA Laboratories`, `Microsoft Equation 3.0`) + **2 Windows XP `PCTeX 5.0` PDFs** leaking local path `C:\Documents and Settings\mszydlo\My Documents\My PCTeX Files\...` (`sha1fix.pdf` `2005-07-29 16:39 EDT` & **`cddhnote.pdf` Christmas Eve `2005-12-24 11:50 EST`**) + **`Word 11.5703` / `MSHTML 6.00.2900.3059`** (`2006-11-21`, Windows XP SP2, `<o:Company>RSA Security</o:Company>`).
- **2025**: `Resume2025b.pdf` exported from macOS Chrome 138 / Google Docs, retaining internal title **`Resume2025-no contact - Google Docs`** (confirming strict ongoing privacy hygiene).
- **Contrast vs. Satoshi**: Satoshi authored `bitcoin.pdf` in **OpenOffice.org 2.4 on Windows**; Szydlo consistently used **Microsoft Word/PowerPoint + PCTeX 5.0 + Linux Ghostscript**, with zero OpenOffice.org trace.

### 2. Ten-Point Verified Circadian Profile (`2002–2025`)
All 10 independent verified timestamps (RDAP `2002-02-20 15:52Z`, PCTeX `2005-07-29 20:39Z`, PCTeX `2005-12-24 16:50Z`, TX_PDF `2006-01-04 22:47Z`, Word `2006-11-21 16:28Z`, GoDaddy `2016-05-30 00:09–00:26Z` & `12:48Z`, RDAP `2025-02-28 14:03Z`, Google Docs/Upload `2025-07-15 19:43–19:56Z`, HTML `2025-07-29 02:57Z`) fall within **`12:48–02:57 UTC` (`08:48–22:57` US East)**, with **`0 / 10` (`0.0%`) during `03:00–12:47 UTC`** — 100% compatible with Satoshi's `05:00–10:59 UTC` sleep trough (small $n=10$, consistent with standard US East schedules).

---

## 4. LinkedIn Footprint & 23-Year Full-Corpus Stylometry (The Sharpest Counter-Evidence)

- **LinkedIn**: Individual posts/comments sit behind LinkedIn's authentication wall (strictly not bypassed); public career prose reflects classic enterprise director language (`SAFe-inspired planning cycles`, `stakeholder management`, `CAPEX/COGS reduction`).
- **23-Year Solo Prose Stylometry (`logspacetime03.pdf`, `szydlo05risk.pdf`, `cddhnote.pdf`, 2006 & 2025 CVs, 2002–2025 homepages)**:
  1. **`can not` (two words) = 100% (`4/4`) in `szydlo05risk.pdf`** vs. Satoshi's **100% `cannot`** (one word);
  2. **Chronic, unmistakable typos across every single era (even on his 2-page 2006 job-hunting CV!)**: `patent panding`, `mortgage pass-thoughts`, `commercial mortages`, `mortage derivataves`, `serveral line`, `quantatative`/`quantative`, `discreet` (for `discrete`), `less that`/`greater that` (4× in 2 pages of `cddhnote.pdf`), `output it's best guess`, `is is novel technique`, `includes involves`, `completed by Ph.D.` (2002), and `one of this most stable teams` (live 2025 homepage) — contrasting sharply with Satoshi's tightly edited 50,000+-word corpus;
  3. **100% American spelling** (`behavior`, `favor`, `organization`, `prioritization`, `analyzed`; with only `$16bn` and `cheap-dear` echoing his 1998 Amsterdam bond desk);
  4. **Low sentence-end double-spacing**: **`0/20` (`0.0%`) on live 2025 HTML** and only sporadic `11%–27%` on 2002–2010 HTML vs. Satoshi's consistent `90%–100%`;
  5. **Exclamation marks in formal math proofs** (`"so let's prove it!"`, `"ready on time!"`, `"advantage of approximately 1!"`) and space-after-apostrophe (`Eurocrypt' 02`, `Financial Cryptography’ 05`) vs. Satoshi's `0` exclamation marks in the Bitcoin whitepaper.

---

## 5. Balanced Verdict

This deep dive sharpened **both sides** of the ledger simultaneously:
- **Structural & biographical convergence rose sharply**: exact `~1970–1971` birth cohort, **Leuven 1999–2000** (exact city & year of whitepaper Ref. [5]), **Amsterdam 1998 ABN-AMRO**, Aetna **Windows GUI + C/C++ + CMO/mortgage-default modeling + quasi-Monte Carlo**, teenage rare-stamp business, personal ZKP patent `US 8,156,029`, frozen `2006–2011` website, `Resume2025-no contact` privacy hygiene, and zero social footprint — keeping him as the **sole Group 1A supply-side benchmark** out of 5,669 persons.
- **Stylometric & operational counter-evidence also became unmistakably clear**: his persistent 23-year typo/copy-editing idiolect (even on a 2-page job resume), 100% two-word `can not`, 100% US spelling, 0%–27% double-spacing, exclamation marks in formal proofs, Word/PCTeX toolchain (no OpenOffice), and 2009–2011 Akamai engineering-management load argue strongly against jumping to any identity conclusion. He remains strictly a **high-fit supply-side retained benchmark**, with zero attribution claim.
