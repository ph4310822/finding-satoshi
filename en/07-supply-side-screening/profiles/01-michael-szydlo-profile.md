# Candidate Comprehensive Profile #01: Dr. Michael Gregory Szydlo

> **Language / 语言**: English | [中文](../../../07-supply-side-screening/profiles/01-michael-szydlo-profile.md)  
> **Date**: 2026-12-29 (**2026-12-30 Deep Forensic Update**: added GoDaddy RDAP/DNS forensics, recovered 2006 historical CV, 28-file metadata, 10-point circadian profile & 23-yr stylometry — see full report [`szydlo-deep-osint-vs-satoshi.md`](../reports/szydlo-deep-osint-vs-satoshi.md))  
> **Tier**: Supply-Side Stage 1–4 + Tier S Deep Audit **Group 1A, Rank #1 (Sole Core Retained Sample)**  
> **Provenance & Scripts**: [`provenance_manifest_profile_szydlo.json`](../../../07-supply-side-screening/raw/provenance_manifest_profile_szydlo.json) · [`provenance_manifest_tier_s.json`](../../../07-supply-side-screening/raw/provenance_manifest_tier_s.json) · [`provenance_manifest_szydlo_deep.json`](../../../07-supply-side-screening/raw/provenance_manifest_szydlo_deep.json) · [`provenance_manifest_szydlo_wayback.json`](../../../07-supply-side-screening/raw/provenance_manifest_szydlo_wayback.json)  
> **Evidence Discipline**: Built strictly from publicly accessible open-web, academic, patent, and primary PDF/HTML metadata (excluding private PII such as home addresses or phone numbers). Strictly separates verified facts, open gaps, and soft constraints. **Makes no claim or implication of Satoshi Nakamoto identity attribution.**

---

## 1. Identity & Academic Anchors

| Field | Verified Finding | Source & Status |
|---|---|---|
| **Full Name** | **Michael Gregory Szydlo** (commonly Mike Szydlo) | Wikidata [`Q102193761`](https://www.wikidata.org/wiki/Q102193761), Harvard PhD catalog, Mathematics Genealogy Project [Verified] |
| **Birth Cohort & Hometown** | **~1970–1971** (grew up in Burlington, CT; BU Math B.A. `1989–1993`, Harvard Ph.D. `1993–1999`) | `wb_20020531_home.html` + `wb_20131209_cvszydlo.pdf` [Verified degree dates] |
| **Domain & Infrastructure** | **`szydlo.com` registered `2002-02-20T15:52:11Z`** (GoDaddy IANA 146, shared host `107.180.58.40`, email via Microsoft 365); earlier 2002 email `mike@szydlo.net` | Verisign RDAP + Google DoH + Wayback [Verified] |
| **Key Recovered 2006 CV Chapters** | `1987–1993` rare US stamp dealership (PC inventory/billing software); `1989–1997` Aetna (`VB/C/C++/Java/SQL/GUI/DOS/Windows/Unix/Linux`, \$4B mortgage-default & CMO models, quasi-Monte Carlo); `1998` **ABN-AMRO Amsterdam** European bond quant; **`1999–2000` SmartMove, Leuven, Belgium** broadcast protocol (exact city & year of whitepaper Ref. [5]!); `2006` Weiss Asset Management + personal ZKP patent **`US 8,156,029`** | Wayback `mikeszydloresume5dec06.doc` (legacy street address/phone redacted) [Verified] |
| **Region & Timezone (1989–2024)** | **US Northeast / US East UTC-5** (Hartford CT; Boston / Bedford / Cambridge, MA) | `szydlo.com` & primary `Resume2025b.pdf` [Verified] |
| **Email / Handles** | `mike@szydlo.com` (personal), `mszydlo@rsasecurity.com` (RSA era), `mszydlo` (LinkedIn slug & 2005 Windows XP username) | `szydlo.com`, `logspacetime03.pdf`, `sha1fix.pdf` raw PDF metadata [Verified] |
| **Undergraduate** | **Boston University** — B.A. Mathematics, **Valedictorian** | `Resume2025b.pdf` p. 3 [Verified; exact graduation year open] |
| **Doctorate** | **Harvard University** — Ph.D. Mathematics (**1999**), NSF Fellow; advisor **Barry Mazur**; thesis ***Flat Regular Models of Elliptic Schemes*** (Generalized Tate's Algorithm over non-perfect residue fields) | Harvard records, Math Genealogy Project, *Journal of Number Theory* 2004 [Verified] |
| **Homonyms Disambiguated** | ① `Marek Szydło` (Polish EU law prof, 2008–2021 *Common Market Law Review*); ② `Richard M. Szydlo` (Imperial College medical statistician, *The Lancet*); ③ GitHub handle `mszydlo` (Polish developer `Maksymilian Szydło`) | Crossref 40-item audit & GitHub inspection [Cleaned] |

---

## 2. Social Media & Open-Web Digital Footprint Sweep

A full cross-platform sweep reveals an **exceptionally sparse, near-zero social-media footprint**:

| Platform / Channel | Result | Findings |
|---|---|---|
| **Personal Website** | ✅ Present (minimal static HTML) | `http://www.szydlo.com/` — hand-coded static HTML hosting bio, Akamai summary, `Resume2025b.pdf`, and 18+ pre-2007 papers/slides *(Wayback CDX returned HTTP 503 on fetch day)* |
| **LinkedIn** | ✅ Present (sole social profile) | `https://www.linkedin.com/in/mszydlo/` (linked from `szydlo.com`); standard corporate profile with no high-frequency public posting |
| **X / Twitter** | ❌ None found | No verified account under `"Michael Szydlo"`, `"Mike Szydlo"`, or `mszydlo` |
| **GitHub / GitLab** | ❌ No personal repos found | GitHub `mszydlo` is Polish developer `Maksymilian Szydło` (disambiguated); other GitHub mentions are third-party citations of Szydlo's Merkle tree algorithm |
| **Facebook / Instagram / Quora** | ❌ None found | Zero matching public profiles or Q&A entries |
| **YouTube / Podcasts / Media Interviews / Blogs** | ❌ None found | No Medium/Substack blog, no public podcasts, no YouTube talks, no Akamai public blog posts |
| **Reddit / Hacker News / Slashdot** | ❌ No self-authored posts | Only third-party references to his Merkle tree & RFID cryptanalysis papers |
| **Early Crypto Mailing Lists (Cypherpunks / Hashcash / `metzdowd` / `sci.crypt`)** | ❌ Zero self-authored posts | `grep -rni "szydlo"` across all `01`–`06` repo archives returned **0 hits** |
| **Public Commentary on Bitcoin / Crypto (2008–2026)** | ❌ Zero public commentary | Despite widespread blockchain citations of his Merkle tree papers, zero public quotes on Bitcoin or cryptocurrency over 18 years |

---

## 3. Complete Career Timeline (Primary `Resume2025b.pdf` & Conference Records)

- **1989–1999 — Aetna Life and Casualty (Hartford, CT / UTC-5, concurrent with BU & Harvard)**: Software Developer & Quantitative Consultant; **wrote 10,000 lines of C code** analyzing asset/liability cash flows on a **\$15B securities & commercial real estate portfolio**.
- **1999–2000 — Post-PhD Transition**: Self-described learning web technologies before pivoting into cryptography.
- **2000–2007 — RSA Laboratories (Bedford, MA / UTC-5)**: **Senior Research Scientist**; 18+ peer-reviewed papers, 20 conference talks/PCs; Merkle tree traversal, MD5/SHA-1 collision resistance, lattice/NTRU cryptanalysis, ring signatures, sealed-bid auctions, zero-knowledge hedge-fund risk assurance, RFID cryptanalysis (SpeedPass).
- **2007–2009 — Akamai Technologies (Cambridge, MA / UTC-5)**: **Senior Software Developer (Mapping dept.)** — **exited academic cryptography research**; architected global CDN rate-limiting & custom feedback systems (`C/C++ 10K+ lines/component`, control systems, distributed databases).
- **2008–2010 — Academic Tail**: **FC 2008 Program Committee** (Cozumel, Jan 2008); **ACNS 2009 PC** (Paris); 2009 *Post-Quantum Cryptography* chapter *Hash-based Digital Signature Schemes*; **August 2, 2010** sole-authored chapter ***Portfolio Trading*** in Chapman & Hall/CRC ***Handbook of Financial Cryptography and Security*** (pp. 279–297, DOI `10.1201/9781420059823-c11`). **0 IACR ePrint submissions across 2008–2011.**
- **2009–2011 — Akamai Technologies (Cambridge, MA / UTC-5)**: **Manager** — assumed technical ownership of Akamai's centralized global controller, directly managing 6 senior engineers and leading a 25-contributor multi-ISP cluster project.
- **2011–2024 — Akamai Technologies**: **Senior Manager (2011–2016)** → **Director, Global Load Balancing (2016–2024)** managing ~30 engineers across US, Poland, and India steering 15–30% of global internet traffic every 30 seconds.

---

## 4. Bibliography, Collaborators & Patents

- **19 Verified Publications (1999–2010)** spanning elliptic curves (Barry Mazur), NTRU cryptanalysis (Craig Gentry, Jacques Stern), Ring Signatures (CRYPTO '02), Sealed-Bid Auctions (FC '02, Ari Juels), **Fractal Merkle Tree Traversal (CT-RSA '03, Markus Jakobsson, Tom Leighton, Silvio Micali)**, **Optimal $O(\log N)$ Merkle Tree Traversal (EUROCRYPT '04, sole author)**, **Risk Assurance for Hedge Funds Using Zero Knowledge Proofs (FC '05, sole author, acknowledging MIT's Dr. Andrew Lo)**, *A Chat at the Old Phishin' Hole* (FC '05 with **Richard Clayton** & **Stuart G. Stubblebine**), RFID SpeedPass attack (USENIX '05 with Avi Rubin & Matt Green), MD5/SHA-1 collision-resistant preprocessing (CT-RSA '06 / NIST Hash Workshop with Yiqun Lisa Yin), Fourth-Factor Auth (CCS '06 with **Ronald L. Rivest** & Moti Yung), *Hash-based Digital Signature Schemes* (2009), and ***Portfolio Trading*** (Aug 2010).
- **Notable 2001–2004 Invited Talks**: **Catholic University of Louvain (UCL, Oct 18, 2001)** — institutional home of Massias, Avila & Quisquater (1999) cited in the Bitcoin whitepaper — plus USPTO (2001, 2004), ENS Paris (2001), Dagstuhl (2002), and CIRM (2004).
- **Verified US Patents (RSA Security / EMC; none found assigned to Akamai)**: `US 6,970,070` (RFID blocker tag, w/ Juels & Rivest), `US 7,219,368` (visual passwords), `US 8,346,742` (remote cloud file verification, w/ Brainard, Juels & Rivest), `US 8,605,590` (transport protocol performance, w/ Burt Kaliski).

---

## 5. Primary-Source Technical, OS & Stylometry Forensics

1. **Confirmed Windows XP Desktop Environment (2005)**: Raw PDF metadata of `sha1fix.pdf` preserves his exact local Windows path:
   `C:\Documents and Settings\mszydlo\My Documents\My PCTeX Files\sha1pad\shapp-yinszydlojuly29.DVI` (`PCTeX 5.0 Distiller`, `7/29/2005 4:39:35 PM`), alongside Linux `ESP Ghostscript 7.07` on his other 2003–2005 PDFs.
2. **Confirmed C / C++ Crypto & Finance Prototypes**: 10,000 LOC C financial risk engine (Aetna); **C + Victor Shoup's C++ `NTL` library** prototype in `szydlo05risk.pdf` §6 (explicitly noting elliptic curves for efficiency); Akamai `C/C++ (10K+ lines/component)` distributed global controller.
3. **Monetary & Macro-Risk Passages (`szydlo05risk.pdf`, 2005, using personal `mike@szydlo.com`)**:
   - Footnote 1 (p. 3): *"Economists like to point out that there is no robust intrinsic definition of value outside a market."*
   - Explicitly cites **"monetary policy"** and **"re-financing rates for securitized mortgages"** as core risk factors three years before the 2008 subprime crisis.
4. **Objective Stylometry vs. Satoshi (Soft Signals Only — Never Hard Vetoes)**:
   - Strictly **American spelling** (`organization`, `amortization`, `modeling`, `prioritization`);
   - **0/15 (0.0%) double-spaces** after periods in `szydlo.com` HTML prose;
   - Uses two-word **`can not`** repeatedly in `szydlo05risk.pdf` (4+ occurrences) and restrictive **`which`** clauses;
   - Noticeably more casual typos in self-edited preprints (`quantative`, `between and investor`, `a better was is`, `is is novel technique`, `June 30-31`) than Satoshi's tightly copy-edited prose.

---

## 6. Balanced Assessment vs. Satoshi Profile

- **Zero Hard Physical/Timeline Conflicts**: Verified US East (UTC-5), academic vanishing node post-2007 (0 ePrint papers 2008–2011), zero social media.
- **Unmatched 4-Pillar Capability Closure**: Only candidate across all 4,960 screened persons with primary-source proof of **C quantitative finance + Harvard elliptic-curves Math PhD + RSA Merkle/hash/FC cryptography + Akamai C/C++ global distributed systems + Windows XP desktop usage**.
- **Objective Soft Tensions**: 2009–2011 Akamai Manager workload (6 direct reports / 25-person project), no public P2P or `wxWidgets`/Win32 GUI record, American spelling & casual preprint typos (soft signals under anti-camouflage discipline).
- **Open Gaps**: Exact birth year & BU graduation year; Wayback Machine 2000–2012 snapshots of `szydlo.com` (HTTP 503 on fetch day); exact 2008–2009 FC/ACNS PC dates.
