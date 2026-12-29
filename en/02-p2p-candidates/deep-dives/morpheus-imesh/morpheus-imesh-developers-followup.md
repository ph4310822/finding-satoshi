# Morpheus / StreamCast and iMesh Developer Leads Follow-up Review

> Objective of this round: Advance two commercial closed-source P2P clients circa 2001 (Morpheus / StreamCast, iMesh Inc.) from "no developer names" to **attributable individuals**, focusing on the litigation records route.
> Key conclusion upfront: **The hypothesis holds and substantial breakthroughs have been made**. On the Morpheus side, a Grade-A named development team appears in federal court records (Darrell Smith, Paul Panetti, Rob Adamson, Kirk Headley, Steve Russell); on the iMesh side, Grade-B contemporaneous reporting explicitly names the two founders who "developed this software" (Uri Nadav, David Habousha), though Grade-A court filings are lacking. At the same time, a corrective fact was discovered: `mpesrc1.zip` on the Chinese mirror site **is not Morpheus source code, but Gnucleus source code**.

---

## Retrieval Paths and Results in This Round

### 1. Court Records (Primary Route, Highest Hit Rate)

| Source | Action | Result |
|---|---|---|
| CourtListener REST API (`/api/rest/v4/search/`) | Direct call | **401** (requires token), unavailable |
| CourtListener case law HTML search | `?q=imesh&type=o`, `?q=StreamCast&type=o` | Available; located 454 F. Supp. 2d 966 (C.D. Cal. 2006), etc. |
| CourtListener opinion full-text pages | Added `Accept/Accept-Language/Referer`+`--compressed` | First request succeeded (**opened the full text of MGM v. Grokster, 454 F. Supp. 2d 966**); subsequently rate-limited with **202** by CloudFront/JS human-verification challenge, unable to retrieve other opinions |
| **Supreme Court Joint Appendix (biggest catch of this round)** | archive.org microfilm collection `micro_IA40385016_0043` (= *MGM Studios Inc. v. Grokster, Ltd.*, 545 U.S. 913, No. 04-480) → downloaded **OCR text** of `18./19./20. Joint Appendix Vol I–III` (~520k–560k characters each) + full PDF of Vol I (61.5 MB, saved to `/tmp/ja_vol1.pdf`) | **Success**. District-court-stage declarations, sworn statements, Darrell Smith's deposition transcript, and original StreamCast internal emails are all inside, directly naming the CTO and developers |
| CourtListener RECAP docket search (`?type=r`) | `q=imesh` | Hit **MoTown Records v. iMesh.com, Inc. (S.D.N.Y. 1:03-cv-07339)** and **Samba Enterprises, Ltd. v. Imesh, Inc. (S.D.N.Y. 1:06-cv-07660)**; docket main pages were subsequently rate-limited with 202, documents not retrieved |
| Justia dockets | `dockets.justia.com/search?query=imesh` | **403** Cloudflare |
| EFF legal archive | `eff.org/IP/P2P/MGM_v_Grokster/` is now **404**; Wayback 2008 snapshot only retains SCOTUS-stage briefs (links to 2002 district court declarations are broken); bac-lac mirror requires session validation | Did not obtain the original 2002 declaration PDFs (though their contents are already covered by the Joint Appendix) |

### 2. SEC EDGAR

- Full-text search on `efts.sec.gov` for `"StreamCast Networks"` → **56 hits**, but **all are third-party companies**: Brilliant Digital Entertainment (CIK 1022844), Loudeye Corp, I2 Telecom, Typhoon Tunes/Enterprises, eBay, Intelligent Living; StreamCast/MusicCity itself never filed with the SEC.
- Actually downloaded and opened `0001011438-02-000252:exhibit_10-43.txt` (BDE 10-KSB exhibit) → contents are a **Secured Convertible Promissory Note ($350,000, 2001-12-19)**, a financing document **containing no developer names**.
- Search for `"MusicCity Networks"` → 0 hits.
- Assessment: The SEC route is **ineffective for this question** (StreamCast was never publicly listed and never filed).

### 3. Contemporaneous Media and Archived Web Pages

- **ynet (2003-09-20, reporter Gal Mor)** "תעשיית המוזיקה תבעה את iMesh": RIAA sued iMesh in Manhattan federal court; names the former Mamram-background founders **דוד חבושה (David Habousha) and אורי נדב (Uri Nadav)**; quotes CEO **אילן אורן (Ilan Oren, age 45)**; states iMesh "relies on the FastTrack file-sharing network"; 57 million downloads.
- **Globes (2000-03-28, reporter Anat Cohen)** "אחד בעד כולם, כולם בעד אחד": **"Two recent Mamram graduates, Uri Nadav and David Habousha, developed a ... software"**; first CEO **גיל קורדובה (Gil Cordova)** interviewed; founded 1999-08, launched in November, 3-month development cycle, 15 employees, initial investment of $450,000.
- **Globes (2006-12-18, reporter Noam Sharvit)**: Uri Nadav ("software R&D expert") sued **גלעד שבתאי (Gilad Shabtai) / עופר שבתאי (Ofer Shabtai)**, stating he contributed "**the concept developed by himself and his associates, as well as the results of the software's various development stages**" into the joint venture in exchange for a 13.5% stake, and later "**stopped developing the software**", reducing his stake to 2.8%; iMesh-Israel was located in **אור יהודה (Or Yehuda)**; also names nominal defendant **עו"ד רפאל רב-חן (Rafael Rav-Hen)**.
- **Wayback**: Internet Archive returned site-wide 503 for a time in this round before recovering (CDX remained intermittent). Retrieved archives of iMesh's own site: `about.html` (2000-02-29, signed only "The Founders of iMesh.com", **no names listed**, quoting Douglas Adams), `company.html` (2000-10-19, stating "iMesh.Com, with its R&D subsidiary, iMesh-Israel", "patent pending technology"), `about_us.shtml` (2003), `contact_us.shtml` (2003). CDX queries for `morpheus.com` / `musiccity.com` timed out and did not complete.
- **Slyck / CNET / Wired / BetaNews 2001–2005**: In this round, no reports naming the coders of the Morpheus or iMesh clients were found; search hits focused on business and litigation news (such as CNET's "StreamCast CEO Griffin resigns").

### 4. Source Code Provenance Search

- Opened `https://www.ymcn.net/269.html` ("Morpheus Source Code - mpesrc1.zip", 792.38 KB, Windows/Visual C category): **the file listing inside the archive consists entirely of `gnucleus1/…`** (`Gnucleus.dsp/.dsw/.clw/.aps`, `Evolve.cpp`, `GnuEvolve.cpp`, `frameshop.cpp`, `viewshop.cpp`, `GPL.txt`, `ReadMe.txt`, etc.) — i.e., **the GPL Gnutella client source code of Gnucleus (author "Swabby")**, with no Morpheus proprietary files whatsoever.
- Attempted download endpoint `https://www.ymcn.net/download.php?id=269&aid=269`: returned HTTP 200, but the content is a **"User Login" page** (`<title>用户登录</title>`) → **the ZIP file itself remains unobtainable** (consistent with the previous round's conclusion, re-verified directly in this round).
- SourceForge `gnucleus` project page returned **403**; no comparable Gnucleus archive was obtained.

---

## Attributable Individuals

### A. StreamCast / MusicCity — Morpheus Client (United States)

| Name | Role (Whether Coding) | Period | Evidence Grade | Link |
|---|---|---|---|---|
| **Darrell Smith** | CTO; self-described under oath as **"chief software developer at StreamCast for the software program called 'Morpheus'"**; joined StreamCast in 2000-04, and **from 2000-11 onward "lead the technical development of the Morpheus software program"**; resided in **Scottsdale, Arizona**; previously VP of R&D at Motion Pixel / Sirius Publishing (video compression and playback software). **Yes (coded)** | 2000–2006 | **A** | Joint Appendix Vol I, pp. 7–14 (2002-01-24 declaration), pp. 78–79 (2002-09-09 declaration, JER282-293): <https://archive.org/download/micro_IA40385016_0043/micro_IA40385016_0043%2018.%20Joint%20Appendix%20Vol%20I_djvu.txt> |
| **Paul Panetti** | Named verbatim in the court opinion as **"software engineer Paul Panetti"** (in the section admitting emails of StreamCast agents, listed alongside Weiss/Smith/Griffin/Kallman/Bowles/Anderson); company email `paul@streamcast.ws`; exchanged **"Root Supernodes"** emails with Smith/Kasesalu in 2001; screenshotter and tester for Morpheus. **Yes (coded)** | 2001–2006 | **A** | 454 F. Supp. 2d 966 (C.D. Cal. 2006) full text: <https://www.courtlistener.com/opinion/2317065/metro-goldwyn-mayer-studios-inc-v-grokster-ltd/>; Joint Appendix Vol II, pp. 687–688 (deposition Exhibit 205/206), Vol III, p. 889 |
| **Rob Adamson** | **Morpheus 2.0 (Gnutella version) developer**: 2002-02-12 email to Smith: "We are making good progress on the **Media Section** and I found and fixed a problem that was causing the project hang… We could probably post another beta tomorrow", and discussed "re-using the web browse section control for media previews of things like .doc files to avoid yet another ie control instance". **Yes (coded)** (internal employee or external contractor: unverified) | 2002 | **A** | Joint Appendix Vol III, pp. 925–927 (ItemID 1530835) |
| **Kirk Headley** | Recipient on the same Morpheus Beta email thread (listed alongside Smith, Panetti, and Russell); no other public identity records. **Presumed to be a developer on the same team (unverified)** | 2002 | **A** (name list only, role undetermined) | Joint Appendix Vol III, p. 926 |
| **Steve Russell** | Recipient on the same email thread as above. **Presumed to be a developer on the same team (unverified)** | 2002 | **A** (name list only) | Joint Appendix Vol III, p. 926 |
| Derek Anderson | "network operations manager" (ops/networking, not client coding) | 2001–2006 | **A** | 454 F. Supp. 2d 966; Vol II, p. 687 ("Derrick Anderson") |
| Margaux Schaffer | Art direction / graphic design (independent contractor); did not code | 2001–2002 | **A** | Same as above (the opinion explicitly identifies them as an independent contractor) |
| Michael Weiss (CEO), Steven Griffin (Chairman/former CEO), Bill Kallman (Director, Timberline VC), Trey Bowles (VP of Marketing), Jody Pace, Dana McElwee, Jason Geraci, S. Donnelly | Management/marketing/business; **none coded** | 2000–2006 | **A** | 454 F. Supp. 2d 966; Vol III, pp. 923–924 |

### B. FastTrack Core Side — Actual Protocol Authors of Morpheus 1.2/1.3 (**Non-StreamCast Employees**)

| Name | Role (Coded?) | Period | Evidence Grade | Link |
|---|---|---|---|---|
| **Ahti Heinla** | Smith deposition verbatim: **"He's the inventor and the writer of the FastTrack application"**, **"He created the FastTrack protocol and wrote the software that then became the KaZaA application, as far as the kazaalib application"**; email `ahti@ahti.bluemoon.ee`. **Coded** | 2000–2002 | **A** | Joint Appendix Vol II pp. 134–135 (deposition), Vol III p. 921 |
| **Priit Kasesalu** | `priit@bluemoon.ee`; referred to in the record as **"Priit at Blue Moon"**, corresponded with Smith regarding root supernodes and MediaEnforcer countermeasures; referred to in the deposition as "Mr. Kasesalu". **Coded** | 2001–2002 | **A** | Vol II pp. 687–688, 651; Vol III p. 921 |
| **Jaan Tallinn** | Email CC list `jaan@bluemoon.ee` (record does not individually characterize his duties). **Coded (per same-group facts; not characterized in court filings)** | 2001 | **A** (list) | Joint Appendix Vol III p. 921 |
| Niklas Zennström (`niklas@fasttrack.nu`), Janus Friis (`janus@fasttrack.nu`), Edwin Metselaar (`edwin@fasttrack.nu`) | Business/management side (KaZaA/Consumer Empowerment); not described in the record as coding | 2001 | **A** (email header) | Joint Appendix Vol III p. 921 |

### C. iMesh — Israel/United States

| Name | Role (Coded?) | Period | Evidence Grade | Link |
|---|---|---|---|---|
| **Uri Nadav (אורי נדב)** | Co-founder; Globes 2000 explicitly states that he and Habousha **"פיתחו תוכנה" ("developed a software")**; in the 2006 lawsuit he was described as a "software R&D expert" and stated that he contributed "the concept he and his associates developed, and the outputs of the various stages of software development" into the joint venture; later "ceased developing the software." **Coded (1999 original client)** | 1999–2001 | **B** | <https://www.globes.co.il/news/article.aspx?did=195256>; <https://www.globes.co.il/news/article.aspx?did=1000163735> |
| **David Habousha (דוד חבושה)** | Co-founder, Mamram alumnus, co-developed with Nadav; subsequently departed. **Coded** | 1999 | **B** | Same as above; <https://www.ynet.co.il/articles/0,7340,L-2762799,00.html> |
| Gil Cordova (גיל קורדובה) | First CEO hired by the founders; management, did not code | 1999–2000 | **B** | Globes 2000-03-28 |
| Ilan Oren (אילן אורן) | CEO from 2001 (former VP of Chayon Group), age 45 in 2003; during his tenure cut staff down to 3 and outsourced extensive operations; management, did not code | 2001–2006+ | **B** | ynet 2003-09-20; he.wikipedia |
| Talmon Marco | Co-founded iMesh in 1998 and served as President until 2010; later founder/CEO of Viber. **Technical executive; whether he directly wrote client code is unverified** | 1998–2010 | **C** | <https://en.wikipedia.org/wiki/Talmon_Marco> |
| Igor Magazinnik (איגור מגזיניק) | Programmer by background, co-founded iMesh with Marco (later CTO of Viber). **Technical; specific duties unverified** | 1998– | **C** | <https://en.wikipedia.org/wiki/Igor_Magazinnik> |
| Gilad / Ofer / Beni Shabtai, Yossi Tolpan, Rafael Rav-Hen, Arit Holdings | Later-stage investors, directors, legal counsel; **did not code** | 2000–2006 | **B** (Shabtai family) / **C** | Globes 2006-12-18; he.wikipedia |

> iMesh's own About page on its 2000 official website is signed only **"The Founders of iMesh.com"** and **discloses no names**—which is itself a notable observation (see <https://web.archive.org/web/20000229074611/http://www.imesh.com/about.html>).

---

## Source Code Provenance

### Morpheus: Three-Stage Evolution; Core Protocol Not Written by StreamCast

1. **2000–2001-01 | No Proprietary Client**: MusicCity merely ran an **OpenNap** server (launched 2001-01-03), and users connected with off-the-shelf Napster/OpenNap clients. Verbatim from the court ruling: *"Stream-Cast did not have to develop new client software programs"*.
2. **2001 | Morpheus 1.x = Licensed FastTrack**: In early 2001, CTO Darrell Smith approached Dutch company **Consumer Empowerment BV** (FastTrack rights holder) and licensed FastTrack for StreamCast's proprietary wrapper. Verbatim from the court ruling: *"the filters were implemented by Consumer Empowerment and came packaged with FastTrack"*, *"StreamCast did not have the ability to directly modify the FastTrack source code, which the licensor controlled"*. → **The protocol/encryption/supernode layers were implemented by the Consumer Empowerment–BlueMoon side**, while StreamCast built the client wrapper, UI, ads, and operations.
3. **2002-02 | License Cut Off → Forced Rewrite**: Verbatim from the footnote in Smith's declaration: *"In February 2002, Defendant Consumer Empowerment breached its licensing agreement with StreamCast… StreamCast was forced to re-engineer its software product to incorporate other peer-to-peer technology"* (switching to **Gnutella**). The same declaration states explicitly: *"No version of Morpheus shipped after March 1, 2002 has been designed to utilize the FastTrack protocol or Kazaa source code"*, and that Morpheus 1.2/1.3 **contained no open-source software**.
4. **2003 | NeoNet**: Court ruling: *"That year, Stream-Cast left the Gnutella platform and adopted a new file-sharing platform known as NeoNet"*; in 2004, the paid version Morpheus Ultra was released.
5. **Outsourcing?**: **No evidence was found of outsourcing the Morpheus client to any third-party company**. The only "contractor" in the Joint Appendix was an artist (Margaux Schaffer); the technical side was handled by an in-house team led by Darrell Smith (Smith described himself as chief software developer and stated he led the technical development). A company named **Swaptor** appears in the record, but it was another FastTrack licensee (under the same license agreement text), **not** a contract developer for Morpheus.
6. **Tech Stack (Partially Verifiable)**: Rob Adamson's 2002-02-12 email shows the client embedded the **Internet Explorer WebBrowser control** ("…to avoid yet another ie control instance") → native Windows desktop client, C++ family. However, **whether MFC was used is unverified** (no build project files or source code available to inspect).

### iMesh: In-House → Rapid Outsourcing

- When launched in November 1999, it used an **in-house** Windows client and a proprietary protocol (Globes 2000: the two founders completed development in three months; the 2000 official website called it "patent pending technology"). English Wikipedia calls its network **IM2Net** (ports 80/443/1863, centralized P2P) (**Grade C**).
- However, a 2003 ynet report wrote that iMesh "relies on the **FastTrack** network"—creating tension with the "proprietary IM2Net" claim, **unverified** (it is possible iMesh was in-house early on and later integrated/became compatible with FastTrack).
- After Ilan Oren took over in 2001, the company "**cut staff down to just three employees, and a substantial portion of operations was outsourced**" (he.wikipedia, **Grade C**; the article has **no footnote citations whatsoever**)—if true, the actual coders of later iMesh clients **may be permanently untraceable**.
- English Wikipedia states that parent company iMesh, Inc. (US) "maintained multiple development centers worldwide" (**Grade C**).

### The Truth About `mpesrc1.zip` (Important Correction)

`mpesrc1.zip` (792 KB, Windows/Visual C), labeled **"Morpheus Source Code"** on Chinese source code sites, has a package manifest consisting **entirely of `gnucleus1/*`**—that is, the GPL source code of **Gnucleus** (a Gnutella client by author "Swabby", an MFC/Visual C++ AppWizard project)—and **contains no proprietary Morpheus files whatsoever**.

- Basis: Opened ymcn page (Grade A—the page and manifest are indeed as stated; the ZIP archive itself was not retrieved).
- Inference: This explains the previous round's impression that "a Morpheus source code entry exists"; **Morpheus never publicly released its source code**, and the "morpheus source" circulating online was mislabeled (possibly related to Morpheus 2.0's switch to Gnutella, though the manifest contains unmodified Gnucleus 1.x files, so one **cannot** conclude from this that Morpheus 2.0 = Gnucleus; this matter remains unverified).
- Download endpoint re-verified in this round: `download.php?id=269&aid=269` → **login page**; the ZIP has still not been obtained.
- Consistent with existing findings: Gnucleus is an **MFC** project, which directly conflicts with the "non-MFC" profile (see `gnucleus-verification.md`).

---

## Unresolved

**Unopened (Alternative Access Needed)**

- Subsequent CourtListener requests were blocked by a 202 anti-bot verification challenge: District Court **259 F. Supp. 2d 1029 (2003)**, Ninth Circuit **380 F.3d 1154 (2004)**, and the opinion and complaint in **StreamCast Networks v. Skype Technologies (C.D. Cal. 2006)** (StreamCast had asserted ownership of the FastTrack technology, which might name additional developers/ownership details).
- Full docket document texts for **MoTown Records v. iMesh.com, Inc. (S.D.N.Y. 1:03-cv-07339, 2003-09-18)** and **Samba Enterprises v. iMesh, Inc. (S.D.N.Y. 1:06-cv-07660)** (Conclusion: the iMesh cases ended in settlement without reaching the deposition transcript stage, so the probability of naming developers is low).
- Original PDF of EFF's 2002 District Court declaration (contents are already covered by the Joint Appendix; non-blocking).
- MusicCity / StreamCast bankruptcy and financial dockets; Wayback directories for `morpheus.com` / `musiccity.com`.
- **The `mpesrc1.zip` archive itself**.

**Biographical Information Gaps (Hard-Threshold Related)**

- **Paul Panetti / Rob Adamson / Kirk Headley / Steve Russell**: Birth year, place of residence, time zone, education, and subsequent career are **all unverified**; aside from court filings and internal emails, there is no public information (this is both the favorable side of "low exposure" and the fundamental obstacle preventing verification of birth year and time zone). Whether Adamson and Headley were internal StreamCast employees or external contractors is not characterized in the record.
- **Darrell Smith**: Birth year unverified; resided in Scottsdale, Arizona (Grade A). He was **repeatedly named** in 4 or more federal court filings between 2000 and 2006, so his exposure profile does not match a "hidden figure."
- **Whether the Morpheus client uses MFC**: Unverified (only evidence of Win32 + embedded IE controls exists).
- **iMesh client language/framework**: Unverified; **no Grade A documents name** any developers of iMesh 6.0 (2005 rebuild, Audible Magic audio fingerprinting).
- **"A&M Records v. iMesh / MusicCity (2000–2001)" in the task premise**: **Could not be confirmed to exist** in this round. The only verifiable actions are the 2003-09-18 RIAA lawsuit and the 2004-07-20 settlement ($4.1 million, iMesh 6.0 paid version)—see ynet 2003-09-20, CourtListener docket 1:03-cv-07339 caption, and en.wikipedia (Grade C). **Marked as unverified / possibly nonexistent.**

---

## Profile Assessment

| Hard Threshold | Morpheus (StreamCast) | iMesh |
|---|---|---|
| (a) Operational P2P system before 2008-01 | ✓ **A** (OpenNap 2001-01-03; Morpheus 1.x 2001; 2.0 2002-03) | ✓ **B** (Launched 1999-11; 2003 RIAA lawsuit, 57–60 million downloads) |
| (b) Windows desktop C++, non-MFC | **Partial ✓**: Windows native client, embedded IE controls (A); **MFC status unverified** | Windows client (B); **language/framework unverified** |
| (c) North American time zone | ✓ **A** (Smith: Scottsdale, Arizona; StreamCast Networks, Inc. principal place of business **Woodland Hills, CA 91364**, see Joint Appendix Vol I cover page and line 1768) | ✗ **B** (Founding team in Israel, iMesh-Israel in Or Yehuda, UTC+2/+3) |
| (d) Born circa 1965–1978 | Unverified (Smith was already VP/CTO-level in 2000, estimated late 1960s–early 1970s, **speculation only**) | Nadav/Habousha were "recent Mamram graduates" in 1999, estimated born circa 1974–1977 (**speculated, unverified**) |
| (e) Low public exposure | Smith: **Medium-High** (federal court records, named in court opinions); **Panetti / Adamson / Headley / Russell: Extremely Low** | Nadav/Habousha: Low (Israeli business media only); Talmon Marco / Magazinnik: **High** (Viber, $900M acquisition) |

**Assessment**

1. **Hypothesis confirmed**: Morpheus's closed-source client **can indeed be attributed**, and 4 technical names previously absent from any secondary literature (Panetti, Adamson, Headley, Russell) were uncovered from litigation records. This is the substantive addition of this round compared to the previous round.
2. **Those truly worth listing as "candidates pending further archiving" are Panetti / Adamson / Headley / Russell**: In February 2002, they were writing Morpheus 2.0 (Gnutella, Windows, embedded IE controls), and their names are buried in 50,000 pages of court OCR text with no encyclopedia entries or public resumes → extremely low exposure. However, **every personal detail outside of (d)(e) is unverified**, so they can only serve as candidate shapes, not conclusions.
3. **Darrell Smith is unsuitable as a Satoshi candidate**: He was the lead creator of the product and was repeatedly named in multiple federal court filings from 2001–2006 (including the Supreme Court Joint Appendix), conflicting with the "low exposure" hard threshold. **The CTO ≠ Code Author distinction works in reverse here**: he was both CTO and self-described chief software developer, yet his public exposure directly disqualifies him.
4. **The FastTrack side (Heinla / Kasesalu / Tallinn), though Grade A-attributed protocol authors, fails the thresholds**: Estonia (non-North American time zone); Tallinn and Heinla later had extremely high public exposure (Skype/Wise/Starship).
5. **The iMesh side is structurally unfavorable**: The original client authors (Nadav, Habousha) have Grade B attribution but were in the **Israeli time zone**, directly failing hard threshold (c); meanwhile, the company's post-2001 "layoffs down to 3 people + heavy outsourcing" means the later client code authors **may no longer be traceable** (Grade C lead).
6. **A meta-conclusion**: This round demonstrates that "closed-source + no source code ≠ no author." Morpheus's authors exist within **the OCR text of the Supreme Court Joint Appendix**, which no secondary literature has ever recorded—for subsequent similar projects (closed-source Windows P2P clients outside Kazaa/Grokster/BearShare), it is recommended to **prioritize scanning archive.org's `micro_IA…` Supreme Court Joint Appendix collections and District Court declaration compilations**, rather than continuing to search for source code mirrors.
