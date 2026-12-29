# Candidate Comprehensive Profile #09: Dr. Jonathan Herzog

> **Language / 语言**: [中文](../../../07-supply-side-screening/profiles/09-jonathan-herzog-profile.md) | English  
> **Profile Date**: 2026-12-29  
> **Screening Tier**: Supply-Side Stage 1–4 + Tier S Deep Audit — **Group 3 (Strongly Down-Weighted: Explicitly Omits C++ from 9 Languages, Active 2009–2011 MIT Lincoln Lab Defense R&D + 61 Blog Posts, Direct `metzdowd` & Blog Stylometry 0%–25% Double-Space Casual US Prose)**  
> **Primary Provenance & Fetch Scripts**: [`provenance_manifest_profile_herzog.json`](../../../07-supply-side-screening/raw/provenance_manifest_profile_herzog.json) · [`provenance_manifest_tier_s.json`](../../../07-supply-side-screening/raw/provenance_manifest_tier_s.json) · [`profile_herzog_fetch.py`](../../../07-supply-side-screening/scripts/profile_herzog_fetch.py)  
> **Evidentiary Disclaimer**: Built strictly from **publicly accessible, verifiable open-web records**, his public site `jonathanherzog.com` CV and blog archives, IETF RFC 6278, and our repository's existing `cryptography@metzdowd.com` baseline dataset (street address redacted; zero non-public PII). Strictly separates verified primary facts, open gaps, and soft constraints; **never makes or implies any Satoshi Nakamoto identity attribution**.

---

## 1. Core Identity Card (Identity & Anchors)

| Field | Verified Record | Evidence Source & Status |
|---|---|---|
| **Full Name** | **Jonathan Herzog** | Personal site [`https://jonathanherzog.com/`](https://jonathanherzog.com/), primary `HerzogCV.pdf`, IETF RFC 6278 [Verified] |
| **Inferred Birth Cohort** | **c. 1975** (age **~33** in 2008; exact DOB unpublished) | **Harvey Mudd College B.S. Mathematics (1993–1997)** (typical matriculation age 18 → born ~1975) [High-confidence estimate; dead center of 1965–1978 peak] |
| **Primary Locations & Time Zones (1993–2026)** | **US West UTC-8 ↔ US East UTC-5**: Harvey Mudd CA (1993–1997) → MITRE / MIT MA (1997–2006, UTC-5) → Naval Postgraduate School Monterey CA (2006–2008, UTC-8) → MIT Lincoln Lab & Akamai MA (2009–2021, UTC-5) → Hartford, CT area / AWS (2022–present, UTC-5) | Primary `HerzogCV.pdf`, `jonathanherzog.com` [Verified] |
| **Verified Email** | `jherzog@jonathanherzog.com` (public email; also posted directly to `cryptography@metzdowd.com`) | Website, `HerzogCV.pdf`, repo `metzdowd_satoshi_baseline.json` [Verified] |
| **Undergraduate** | **Harvey Mudd College** — **B.S. in Mathematics (1993–1997)**, High Honors & Departmental Honors; **Putnam score: 13** | Primary `HerzogCV.pdf`, `jonathan_herzog_resume.html` [Verified] |
| **Graduate Education** | **Massachusetts Institute of Technology (CS)**:<br>(1) **M.S. (2000–2002)**: *Computational Soundness for Formal Adversaries*;<br>(2) **Ph.D. (2002–2004)**: *Computational Soundness for Standard Assumptions of Formal Cryptography* (MIT cryptography school; co-authored CRYPTO 2003 with **Profile #04 Moses Liskov** & **Silvio Micali**, plus works with **Ran Canetti**, **Ross Anderson**, and **Ronald L. Rivest**) | Primary `HerzogCV.pdf` pp. 1–4 [Verified] |
| **Key Homonyms Disambiguated** | Explicitly notes on `jonathanherzog.com` that he is distinct from namesake political candidates (e.g. 2020 NY congressional candidate) and attorneys | Self-disambiguated on personal site [Cleaned] |

---

## 2. Social Media & Open-Web Digital Footprint Sweep

Dr. Jonathan Herzog transparently documents his exact social-media policy and complete blog archive on his personal site:

| Platform / Channel | Audit Result | Detailed Findings |
|---|---|---|
| **Personal Website & Blog Archive** | ✅ Complete & open (Pelican static site) | [`https://jonathanherzog.com/`](https://jonathanherzog.com/): *"I am a cryptographer, programmer, and ivory-tower escapee. I am not on Facebook, Twitter, Google+, or any social media site other than LinkedIn. I used to blog, but do so no longer."* Preserves **61 blog posts spanning 2009–2011** (grad school, CS gender gap, stock pricing, consulting, RFC 6278, video games) |
| **LinkedIn** | ✅ Present (his sole declared social network) | Linked directly from `jonathanherzog.com` |
| **Facebook / X / Twitter / Google+** | ❌ Explicitly absent | Stated explicitly on homepage |
| **GitHub / GitLab** | ❌ No public personal flagship repos | Explains on `programming.html`: *"Unfortunately, most of my software has been written for employers and so is not available for public download"* |
| **Crypto Mailing Lists (`cryptography@metzdowd.com`)** | ✅ **Direct post verified inside our repo baseline!** | Repo file [`05-experiments-and-data/cypherpunks-hashcash-stylometry/derived/metzdowd_satoshi_baseline.json`](../../../05-experiments-and-data/cypherpunks-hashcash-stylometry/derived/metzdowd_satoshi_baseline.json) (L10368) captures **`jherzog at jonathanherzog.com (jonathan herzog)`** posting a 443-word message directly on **`cryptography@metzdowd.com`** (the exact mailing list where Satoshi announced Bitcoin); 0 hits in 1992–1998 Cypherpunks or Hashcash archives |
| **IACR ePrint Archive** | ⚠️ 1 paper | `2004/334` (with Ran Canetti, *Universally Composable Symbolic Analysis of Cryptographic Protocols*) |
| **Public Bitcoin / Crypto Commentary** | ❌ None found | Zero occurrences of `bitcoin`, `ecash`, `hashcash`, or `p2p` in his `metzdowd` stats and 2009–2011 blog titles |

---

## 3. Complete Career Trajectory & 2007–2011 Exact Timeline (Primary CV & Blog Archives)

| Period | Institution & Location (TZ) | Role & Verified Technical Work |
|---|---|---|
| **1997 – 2006** | **The MITRE Corporation** (Bedford, MA, **UTC-5**; concurrent with MIT M.S./Ph.D. 2000–2004) | **Cryptographer**: co-created the **Strand Spaces** formal protocol verification framework with Joshua D. Guttman & F. Javier Thayer; analyzed SSHv2, TLS 1.0, DNSSEC; co-built **CPPL** (OCaml compiler + OpenSSL) and **CPSA**; advised **NSA and US Air Force** |
| **2006 – 2008** | **Naval Postgraduate School** (Monterey, CA, **UTC-8**)<br>*(Parallel `Jonathan Herzog Consulting` 2006–2009; brief 2008 stint at **Basho Technologies**)* | **Associate Professor of CS**: taught algorithms, programming languages (Java, Python, OCaml, Perl, Erlang, Ada, Prolog), and cryptographic protocols; co-authored *Robbing the Bank with a Theorem Prover* (2005/2007) with Ross Anderson & Ronald L. Rivest |
| **2009 – 2014 (Transparent Key Window)** | **MIT Lincoln Laboratory** (Lexington, MA, **UTC-5**) | **Technical Staff (Defense / Tactical Security R&D)**:<br>(1) **Jan 2009**: NPS TR `NPS-MA-09-001` (*Implementing AES on the CellBE*); 2009 MITRE TR ***Using Attestation to Lift Crash Resilience to Byzantine Resilience*** (BFT) & *Journal of Computer Security*;<br>(2) **Sep 2009 – Jul 2011**: Published **61 public blog posts** on `jonathanherzog.com` (including `2010-12-28` *"On pricing stocks"*, 16 days after Satoshi's final Bitcointalk post);<br>(3) **2011**: *Journal of Cryptology* (with Ran Canetti), **IETF RFC 6278** (`Jun 2011`, static-static ECDH in CMS), and **3 IEEE MILCOM 2011** tactical/UAS military key-management papers |
| **2012 – 2021** | **Amy Herzog Designs (`CustomFit`)** (2-person startup, **UTC-5**) | **Co-founder & Sole Engineer**: built and operated the profitable **Python/Django** knitting webapp `CustomFit` (31K users, Heroku/AWS) and **Swift iOS** app (*Knitter's Toolbox*) through acquisition |
| **2014 – 2021** | **Akamai Technologies** (MA/CT, **UTC-5**; same employer & era as **Profile #01 Michael Szydlo**) | **Security Architect → Senior → Principal Security Architect**: system hazard analysis, security architecture, and company-wide safety training |
| **2022 – Present** | **Amazon Web Services (AWS)** (Hartford, CT area, **UTC-5**) | **Principal Security Architect**: overseeing design and implementation of AWS cryptographic computing products |

---

## 4. Verified Bibliography, Standards & Collaborators

### 4.1 Core Verified Publications & Standards (Selected 12 from Primary 5-Page `HerzogCV.pdf`)

| Year | Title | Venue / Standard | Co-authors | Relevant Capability Tags |
|---:|---|---|---|---|
| 1998 | *Generalized $k$-matches* | *Statistics and Probability Letters* | Christopher McLaren, Anant Godbole | **Probability & statistics** |
| 1998/99 | *Strand Spaces: Why is a Security Protocol Correct?* / *Proving Security Protocols Correct* | **IEEE S&P 1998** / *J. Computer Security* | F. Javier Thayer, Joshua D. Guttman | Formal protocol verification |
| 2003 | *Plaintext Awareness via Key Registration* | **CRYPTO 2003** | **Moses Liskov (Profile #04)**, **Silvio Micali** | Public-key theory (co-author w/ #04) |
| 2005 | *A Computational Interpretation of Dolev-Yao Adversaries* | *Theoretical Computer Science* | **Solo author** | Formal-to-computational soundness |
| 2005/07 | ***Robbing the Bank with a Theorem Prover*** | Cambridge TR / Security Protocols Workshop | Paul Youn, Ben Adida, Mike Bond, Jolyon Clulow, **Ronald L. Rivest**, **Ross Anderson** | Banking HSM protocol verification |
| 2006/11 | *Universally Composable Symbolic Security Analysis* | TCC 2006 / ***Journal of Cryptology*** (2011) | **Ran Canetti** | Universal Composability (UC) |
| 2009 | *Implementing AES on the CellBE* | NPS TR `NPS-MA-09-001` | David Canright, Simson Garfinkel, et al. | Low-level AES implementation |
| 2009 | *Using Attestation to Lift Crash Resilience to Byzantine Resilience* | MITRE Technical Report | Jonathan Millen, John Ramsdell, et al. | **Byzantine Fault Tolerance (BFT)** |
| 2009 | *Soundness and Completeness of Formal Encryption* | *J. Computer Security* | Pedro Adão, Gergei Bana, Andrej Scedrov | Formal encryption soundness |
| **2011-06** | **IETF RFC 6278**: *Use of Static-Static Elliptic Curve Diffie-Hellman Key Agreement in CMS* | **IETF** | Roger Khazan (MIT Lincoln Lab) | **Elliptic-curve (ECDH) standard** |
| **2011-11** | 3 Tactical / Unmanned Aircraft Key Management Papers | **IEEE MILCOM 2011** | Roger Khazan, Gabriel Wachman, et al. | Military tactical cryptography |
| 2015 | *Automated Assessment of Secure Search Systems* | *ACM SIGOPS OSR* | Mayank Varia, et al. | Privacy-preserving DB evaluation |

---

## 5. Primary-Source Code Stack & Stylometry Forensics

### 5.1 Self-Reported Programming Languages (Explicitly Omits C++)
Both `jonathan_herzog_programming.html` and `HerzogCV.pdf` (p. 4) list his complete 9-language stack:
> **`Ada, C, Erlang, Java, MATLAB, OCaml, Prolog, Python, Swift`**

- **C++ is completely absent**, alongside zero Win32 / MSVC / wxWidgets desktop software;
- Verified software engineering focuses on **OCaml (CPPL compiler)**, **Python/Django (SPARTA & CustomFit)**, **Swift (iOS)**, and formal theorem provers (**SPIN, FDR, Isabelle, Coq, CryptoVerif, EasyCrypt**);
- `HerzogCV.pdf` metadata: `/Creator: TeX`, `/Producer: pdfTeX-1.40.20`, `/CreationDate: D:20220130120828-05'00'` (US Eastern EST).

### 5.2 Primary Stylometry & Spelling Measurements (Three Independent Divergences)

| Primary Sample | Double-Space After Period | Spelling & Prose Tone | Comparison vs. Satoshi Baseline |
|---|---|---|---|
| **`cryptography@metzdowd.com` email** (repo `metzdowd_satoshi_baseline.json`, 443 words) | **`6 / 24` (25.0%)** | Zero hits for `bitcoin`/`ecash`/`p2p`/`hashcash` | Far below Satoshi's **93%+** double-space baseline |
| **`blog_2010_12_pricing_stocks.html`** (`2010-12-28`, stock valuation) | **`0 / 63` (0.0%)** | Breezy colloquial American prose (*"because... well, what the hey."*, *"guesstimate"*) | Completely distinct spacing & voice |
| **`blog_2011_07_consulting.html`** (`2011-07-26`, consulting Q&A) | **`2 / 38` (5.3%)** | Pure American English (**`standardize`, `organization`**); warm essay style (*"Dear reader:"*) | Far below Satoshi baseline; pure US spelling |

---

## 6. Balanced Assessment vs. Satoshi Profile (Zero Identity Attribution)

### 6.1 Decisive Counter-Evidence Driving Group 3 Down-Weighting
1. **Explicit Toolchain Mismatch (C++ Absent Across 9 Listed Languages)**: His verified systems stack centers on **OCaml formal compilers, Python/Django web apps, Swift, and Coq/Isabelle/Strand Spaces**, with zero C++ / Win32 / wxWidgets footprint;
2. **Active 2009–2011 MIT Lincoln Laboratory Defense Work + 61 Personal Blog Posts**: Full-time tactical defense R&D (3 MILCOM 2011 papers + RFC 6278) alongside a steady stream of 61 personal blog essays;
3. **Three-Way Primary Stylometry Divergence**: Direct `cryptography@metzdowd.com` email (25.0% double-space) and 2010–2011 blog posts (0.0%–5.3% double-space, pure American colloquial voice) sharply diverge from Satoshi's formal 93%+ double-space UK-leaning style;
4. **No E-Cash / Monetary Protocol Track Record**: Finance intersection is limited to formal banking-HSM flaw analysis (*Robbing the Bank with a Theorem Prover*).

### 6.2 Original Convergences (Why He Entered Stage 4 Tier S)
- Birth cohort ~1975 (Putnam 13 + probability paper *Generalized $k$-matches*), MIT cryptography Ph.D., 2006–2009 consulting & brief Basho (Erlang) transition, ECDH (RFC 6278) & BFT (2009 MITRE report), and confirmed presence on `cryptography@metzdowd.com`.

> **Overall Standing**: Dr. Jonathan Herzog offers exemplary public transparency across MIT formal cryptography, probability, MITRE/Lincoln Lab, Akamai, and AWS; however, his **explicit omission of C++ across 9 listed languages**, **active 2009–2011 MIT Lincoln Lab defense work + 61 blog posts**, and **0%–25% double-space colloquial American prose across both `metzdowd` and his blog** clearly support **Group 3 (Down-Weighted Archive)** classification with **zero identity attribution**.
