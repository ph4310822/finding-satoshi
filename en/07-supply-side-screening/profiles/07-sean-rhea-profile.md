# Candidate Comprehensive Profile #07: Dr. Sean Christopher Rhea (1976–2025)

> **Language / 语言**: [中文](../../../07-supply-side-screening/profiles/07-sean-rhea-profile.md) | English  
> **Profile Date**: 2026-12-29  
> **Screening Tier**: Supply-Side Phase 2 Blind-Spot Expansion (UC Berkeley EECS Channel) + Tier S Deep Audit — **Group 3 (Strongly Down-Weighted via Primary 2009–2010 GoldenCheetah GitHub C++/Qt Commits & Code-Style Forensics)**  
> **Primary Provenance & Fetch Scripts**: [`provenance_manifest_profile_rhea.json`](../../../07-supply-side-screening/raw/provenance_manifest_profile_rhea.json) · [`provenance_manifest_tier_s.json`](../../../07-supply-side-screening/raw/provenance_manifest_tier_s.json) · [`profile_rhea_fetch.py`](../../../07-supply-side-screening/scripts/profile_rhea_fetch.py)  
> **Evidentiary Disclaimer**: Built strictly from **publicly accessible, verifiable open-web records**, his memorial homepage `srhea.net`, public GitHub commit history (`GoldenCheetah`), and published academic literature (zero non-public PII, home addresses, or phone numbers). Strictly separates verified primary facts, open gaps, and soft constraints; **never makes or implies any Satoshi Nakamoto identity attribution**. Presented with full respect for the late Dr. Sean Rhea (1976–2025).

---

## 1. Core Identity Card (Identity & Anchors)

| Field | Verified Record | Evidence Source & Status |
|---|---|---|
| **Full Name** | **Sean Christopher Rhea** (published as `Sean Rhea` / `Sean C. Rhea`; universal handle **`srhea`**) | `srhea.net`, GitHub `srhea`, Keybase `srhea`, SIGCOMM/SOSP/SIGMOD [Verified] |
| **Exact Life Dates** | **August 23, 1976 – September 13, 2025** (age **32** in 2008; diagnosed with glioblastoma in April 2024, passed away peacefully in September 2025) | `srhea.net` memorial notice & public CaringBridge obituary [Verified] |
| **Upbringing & Primary Time Zones (1998–2025)** | Raised in **Houston, Texas (UTC-6)** → **Berkeley / San Francisco Bay Area (UTC-8)** (UC Berkeley & Intel Research Berkeley → brief MIT postdoc UTC-5 → San Francisco Bay Area at Meraki / Cisco Meraki from 2007–2025) | `srhea.net`, Keybase, UC Berkeley EECS archives [Verified] |
| **Verified Emails / Handles** | `srhea@srhea.net`, `sean.c.rhea@gmail.com`, `srhea` (GitHub / Keybase) | `srhea_home.html`, `PowerHist.cpp` copyright header [Verified] |
| **Doctorate & Postdoc** | **UC Berkeley (EECS)** — **Ph.D. in Computer Science (2005)**, advised by **John Kubiatowicz**; core builder of **OceanStore / Pond**, **Bamboo DHT**, and **OpenDHT**; followed by a postdoc at **MIT** | UC Berkeley EECS TRs, SIGCOMM/USENIX proceedings [Verified] |
| **Key Homonyms Disambiguated** | Occasional UT Austin geology/engineering newsletter namesake entries separated strictly from the `srhea` / UC Berkeley / OpenDHT / Meraki / GoldenCheetah records | Cross-verified [Cleaned] |

---

## 2. Social Media & Open-Web Digital Footprint Sweep

Dr. Sean Rhea's public digital footprint reflects a **pure open-source systems builder, backend scalability leader, and competitive cyclist**, maintaining clean developer profiles while avoiding mass-media social chatter:

| Platform / Channel | Audit Result | Detailed Findings |
|---|---|---|
| **Personal Website** | ✅ Present (preserved as memorial archive) | [`https://www.srhea.net/`](https://www.srhea.net/), clean hand-written HTML listing Cisco Meraki, bike racing, GoldenCheetah, Prison University Project (Mount Tamalpais College) volunteer algebra teaching, papers, `passwords` safe, and `obituary.html` |
| **GitHub** | ✅ Highly active (`srhea` & `GoldenCheetah`) | [`https://github.com/srhea`](https://github.com/srhea) (`scalaqlite`, `passwords`, `pgreplay`) and his founded project [`GoldenCheetah/GoldenCheetah`](https://github.com/GoldenCheetah/GoldenCheetah) (founded 2006; **300 real-name C++/Qt commits between `2009-09` and `2010-07` alone**! Note: unauthenticated `api.github.com` hit its hourly 403 rate limit during this run, so we reused the 300 cached commit JSONs in `raw/tier_s/` plus raw source fetched directly from `raw.githubusercontent.com`) |
| **Keybase** | ✅ Present | [`https://keybase.io/srhea`](https://keybase.io/srhea), verifying identity, Cisco Meraki backend scalability leadership, and open-source projects |
| **YouTube / Technical Talks** | ✅ Present | Public **Tech Field Day** engineering presentations on Cisco Meraki's cloud dashboard and backend architecture |
| **X / Twitter / Facebook / Reddit** | ⚠️ Minimal / non-core | No prominent public commentary accounts |
| **Early Crypto Mailing Lists (Cypherpunks / Hashcash / `metzdowd`)** | ❌ 0 hits | Full-text grep across repo `01`–`06` corpora returned **0 hits** |
| **IACR ePrint Archive** | ❌ 0 papers | Full search returned `No results` (all publications appeared in distributed systems venues: SOSP, SIGCOMM, USENIX ATC, FAST, SIGMOD) |
| **Public Bitcoin / Crypto Commentary** | ❌ Zero public statements | No Bitcoin or cryptocurrency repositories or public commentary found |

---

## 3. Complete Career Trajectory & 2007–2011 Exact Timeline (Primary GitHub & Archives)

| Period | Institution & Location (TZ) | Role & Verified Technical Work |
|---|---|---|
| **~2000 – 2005** | **UC Berkeley & Intel Research Berkeley** (Berkeley, CA, **UTC-8**) | **Ph.D. Researcher (advisor John Kubiatowicz; collaborators Scott Shenker, Sylvia Ratnasamy, Timothy Roscoe, Eric Brewer)**:<br>(1) **OceanStore / Pond (2000–2003)**: global-scale **Byzantine-fault-tolerant (BFT)** self-verifying persistent storage;<br>(2) **Bamboo DHT (USENIX ATC 2004)**: resilient P2P routing under high churn;<br>(3) **OpenDHT / OpenHash (SIGCOMM 2005)**: public permissionless DHT service |
| **2005 – 2007** | **MIT** (Cambridge, MA, **UTC-5**) | **Postdoctoral Fellow**; founded the open-source C++/Qt cycling power-analysis application **`GoldenCheetah`** in **2006** (Copyright 2006 `srhea@srhea.net`) |
| **2007 – 2025** | **Meraki → Cisco Meraki** (San Francisco, CA, **UTC-8**) | **Early Backend Architect / Dashboard Team Lead / Backend Scalability Lead**: **left academia in 2007 to join early-stage startup Meraki** (later acquired by Cisco); starting in **2008**, architected and scaled Meraki's cloud backend and custom time-series database **`LittleTable`** (published at ACM SIGMOD 2017); volunteered teaching algebra with the **Prison University Project** |
| **2008 – 2010 (Primary GitHub Overlap Audit)** | **Full-Time Meraki (SF, UTC-8) + High-Volume GoldenCheetah OSS** | (1) **2008 onward**: Full-time startup engineering building `LittleTable` at Meraki;<br>(2) **`2009-09-01` to `2010-07-29` (300 primary verified Git commits)**: intensive spare-time development on **GoldenCheetah**—**47 commits in Sep 2009, 31 in Oct 2009, 61 in Nov 2009, 92 in Dec 2009, 34 in Jan 2010, 13 in Feb 2010, 17 in Mar 2010**—showing his spare-time C++ bandwidth was heavily invested in GoldenCheetah under his own real name! |

---

## 4. Verified Bibliography, Collaborators & Patents

### 4.1 Core Verified Publications (Distributed Systems / P2P Venues)

| Year | Title | Venue | Co-authors | Relevant Capability Tags |
|---:|---|---|---|---|
| 2000 | *OceanStore: An Architecture for Global-Scale Persistent Storage* | ASPLOS 2000 | John Kubiatowicz, et al. | **Global BFT persistent storage** |
| 2003 | *Pond: The OceanStore Prototype* | USENIX FAST 2003 | Patrick Eaton, Dennis Geels, Hakim Weatherspoon, Ben Zhao, John Kubiatowicz | Distributed fault-tolerant prototype |
| 2003 | *Value-Based Web Caching* | WWW 2003 | Kevin Liang, Eric Brewer | Content-addressed hashing |
| 2003 | *Structured Peer-to-Peer Overlays Need Application-Driven Benchmarks* | IPTPS 2003 | Timothy Roscoe, John Kubiatowicz | **P2P overlay engineering** |
| 2004 | ***Handling Churn in a DHT*** (**Bamboo DHT**) | **USENIX ATC 2004** | Dennis Geels, Timothy Roscoe, John Kubiatowicz | **High-churn P2P resilience** |
| 2005 | ***OpenDHT: A Public DHT Service and Its Uses*** / *OpenHash* | **ACM SIGCOMM 2005** / IPTPS 2005 | Brighten Godfrey, Brad Karp, John Kubiatowicz, Sylvia Ratnasamy, **Scott Shenker**, Ion Stoica | **Permissionless P2P infrastructure** |
| 2005 | *A Need for Componentized Transport Protocols* | ACM SOSP 2005 | Tyson Condie, Joseph Hellerstein, Petros Maniatis, Timothy Roscoe | Transport networking |
| 2017 | ***LittleTable: A Time-Series Database and Its Uses*** | **ACM SIGMOD 2017** | Eric Wang, Edmund Wong, Ethan Atkins, Nat Storer | Production storage engine (built at Meraki starting 2008) |

### 4.2 Patents
- Co-inventor on multiple **Meraki / Cisco** and UC Berkeley distributed storage and cloud telemetry US patents.

---

## 5. Primary-Source Code & Commit-Timestamp Forensics (300 Commits + `PowerHist.cpp`)

Dr. Sean Rhea is the **only candidate in our 9-person Tier S cohort with hundreds of real-name 2009–2010 C++ commits**, allowing direct 1-to-1 UTC circadian and coding-style forensics:

### 5.1 UTC Hourly Activity Profile of 300 GoldenCheetah Commits (`2009-09-01` – `2010-07-29`)
- **Sample Size**: `300` verified real-name Git commits (`raw/tier_s/sean_rhea_gc_by_author_p1..p3.json`);
- **`06:00 – 09:59 UTC`**: **`0 / 300` (0.0%)** — clean US Pacific sleep trough;
- **`05:00 – 10:59 UTC`**: only **`6 / 300` (2.0%)** (4 at 05h, 2 at 10h);
- **`14:00 – 23:59 UTC` (US Pacific daytime/evening)**: dominant peak (29–31 commits/hr at 15–17 UTC);
- **Monthly Surge**: **153 commits in Nov–Dec 2009 alone (92 in Dec 2009)**, demonstrating intense spare-time coding focus on GoldenCheetah during Q4 2009.

### 5.2 Direct 2009 C++ Coding-Style Audit (`gc_2009_powerhist.cpp` vs. Bitcoin 0.1)
Directly audited his `2009-09-04` commit version of [`gc_2009_powerhist.cpp`](../../../07-supply-side-screening/raw/provenance_manifest_profile_rhea.json) (651 lines, Copyright 2006 Sean C. Rhea):

| Coding Fingerprint | Sean Rhea 2009 C++ (`PowerHist.cpp`) | Satoshi 2009 C++ (Bitcoin 0.1) | Audit Comparison |
|---|---|---|---|
| **Cross-Platform GUI Toolkit** | **Qt 4 + Qwt** (`QPainter`, `QString`, `QList<int>`, `#if QT_VERSION`) | **wxWidgets 2.8 + Win32** (`wxFrame`, `wxString`, `CCriticalSection`) | **Sharp divergence** (no reason for a Qt 4 expert to pick wxWidgets 2.8) |
| **Naming Conventions (Hungarian)** | **Zero Hungarian notation**: camelCase (`rideItem`, `zoneRange()`) & snake_case (`num_zones`, `zone_lows`, `shading_color`) | **Pervasive Win32 Hungarian prefixes**: `nHeight`, `fGenerate`, `strAddress`, `vtx`, `pindex`, `mapBlockIndex` | **Completely distinct** |
| **Brace & Indentation Style** | **K&R / 1TBS same-line braces** (`if (num_zones > 0) {`) + GNU separate return-type lines (`static inline int\nmax(...)`) | **Whitesmiths / indented standalone braces** (`if (...)\n    {\n    ...\n    }`) | **Completely distinct** |
| **Open-Source License** | **GNU GPLv2** (`PowerHist.cpp` header) | **MIT License** | Distinct |

---

## 6. Balanced Assessment vs. Satoshi Profile (Zero Identity Attribution)

### 6.1 Strong Counter-Evidence Driving Group 3 Down-Weighting
1. **Dual Full-Time + Spare-Time Workload Compression (2008–2010)**: Building `LittleTable` full-time at early-stage Meraki from 2008 onward while simultaneously pushing **300+ real-name C++/Qt commits to GoldenCheetah in 2009–2010 (92 in Dec 2009 alone)** leaves minimal plausible spare capacity for solo-building and maintaining Bitcoin 0.1–0.3;
2. **Four-Way Divergence in Contemporaneous 2009 C++ Code**: Toolkit (Qt 4 vs. wxWidgets), naming (zero Hungarian vs. heavy Hungarian), braces (K&R/GNU vs. Whitesmiths), and license (GPLv2 vs. MIT);
3. **Thin Cryptography & Monetary Economics Pedigree**: Zero IACR ePrint papers; deep specialty in distributed systems, DHTs, and databases rather than elliptic-curve cryptography, e-cash protocols, or monetary economics.

### 6.2 Original Convergences (Why He Entered Phase 2 Tier S)
- Exact birth date **1976-08-23** (age 32 in 2008), US West **UTC-8**, elite UC Berkeley **P2P + BFT distributed storage (OceanStore / Bamboo / OpenDHT)** Ph.D., 2007 academic exit into industry, and proven solo C++ systems craftsmanship.

### 6.3 Open Gaps
- Low priority for further investigation: primary 2009–2010 commit logs, contemporaneous C++/Qt source code, and Meraki `LittleTable` history already support a clear **Group 3 down-weighted** classification.

> **Overall Standing**: Dr. Sean Christopher Rhea was a deeply respected distributed-systems pioneer and open-source builder (OceanStore / OpenDHT / Meraki LittleTable / GoldenCheetah / Prison University Project), and serves as our **textbook empirical demonstration of down-weighting a candidate using contemporaneous 2009–2010 primary C++ code and commit-timestamp forensics**. Retained in **Group 3 (Down-Weighted Archive)** with **zero identity attribution**.
