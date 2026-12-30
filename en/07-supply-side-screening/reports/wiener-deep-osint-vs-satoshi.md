# Group 1B Deep Forensic Dossier #1: Michael J. Wiener Multi-Vector OSINT vs. Satoshi Nakamoto Profile

> **Language / 语言**：[中文](../../../07-supply-side-screening/reports/wiener-deep-osint-vs-satoshi.md) | English  
> **Report Date**: 2026-12-30  
> **Linked Dossier**: [`#11 Michael J. Wiener Profile`](../profiles/11-michael-wiener-profile.md) · [`Grand Synthesis`](grand-synthesis-supply-side-screening.md)  
> **Primary Provenance Manifest**: [`provenance_manifest_wiener_deep.json`](../../../07-supply-side-screening/raw/profiles/michael_wiener_deep/provenance_manifest_wiener_deep.json) (RDAP for `michaeljamesonmoney.com`, **745 blog posts / 242,578 words** from 2007–2011, **187 real-time author comment replies**, 3 verbatim Bitcoin/cryptography essays, 30-page *Journal of Cryptology* Windows PDF, and OEIS wiki page)  
> **Scripts**: [`wiener_deep_forensics_fetch.py`](../../../07-supply-side-screening/scripts/wiener_deep_forensics_fetch.py) · [`wiener_deep_extra_fetch.py`](../../../07-supply-side-screening/scripts/wiener_deep_extra_fetch.py) · [`wiener_deep_analyze.py`](../../../07-supply-side-screening/scripts/wiener_deep_analyze.py)  
> **Methodological & Epistemic Discipline**: Strictly public open-web records only; zero private PII; **explicitly applies the principle that absence of public evidence of a capability does not prove lack of capability**; **makes zero Satoshi Nakamoto identity attribution claims**.

---

## 1. Executive Summary

Following the same deep multi-vector methodology applied to Dr. Michael Szydlo, this audit examined **Michael J. Wiener** (blogging as `Michael James`) across domain RDAP, **745 primary 2007–2011 blog posts (242,578 words)**, **187 real-time reader reply comments**, raw PDF metadata, and his verbatim Bitcoin essays (2018, 2021, 2026). The findings form a striking **mirror contrast** to Profile #01 (Szydlo):

1. **Real-Time Circadian Sleep Trough (`187` author comment replies) Closely Matches Satoshi's Window**:
   - Whereas blog posts used Blogger's `00:01` local scheduled queue, isolating **187 real-time manual comment replies** by `Michael James` (Dec 2010 – May 2011) reveals **`05:00–10:59 UTC = 2 / 187 (1.1%)`** (`05h=0, 06h=0, 07h=1, 08h=0, 09h=0, 10h=1`), peaking sharply at `14:00 UTC` (9:00 AM Ottawa, 31 replies) — matching Satoshi's classic `05:00–10:59 UTC` sleep trough almost hour-for-hour.
2. **Quarter-Million-Word Corpus Reveals Near-Zero Copy-Editing Slips + 91% Double-Spacing + 100% `cannot` + Natural Canadian Hybrid Spelling**:
   - In direct contrast to Szydlo (12/12 solo/lead papers exhibiting doubled words and chronic typos), Wiener's **745 posts / 242,578 words** contain **`0` unintentional doubled function words** (the only 2 regex hits were grammatically valid `"thinking that that would end"` and `"not that that is any guarantee"`);
   - **`cannot` = 19 vs. `can not` = 0 (100% single-word)**;
   - **Sentence-end double spacing**: **`91.0%` (`2,979 / 3,273`)** in core 2008–2011 posts (**`80.4%`** across all 745 posts) and **still present in his `2026-11-02` post**;
   - **Natural Canadian British+American hybrid spelling**: `defence`(15), `cheque(s)`(10), `centre`(5), `behaviour`(4), `favour`(3), `honour`, `humour`, `neighbour`, `cancelled` (plus `rigourous` and `behaviour` in his 1996 JoC paper) naturally coexisting with `program(s)`(14), `realize`(11), `maximize`(6), `recognize`(4), `minimize`(3), `analyze`(2).
3. **Confirmed Windows PDF Toolchain & "Leading Zero Bits" Technical Framing**:
   - Raw PDF metadata of [`paper_van_oorschot_wiener_pcs.pdf`](../../../07-supply-side-screening/raw/profiles/michael_wiener_deep/paper_van_oorschot_wiener_pcs.pdf) (*Parallel Collision Search with Cryptanalytic Applications*) records **`Producer: Acrobat Distiller 2.1 for Windows`** (`CreationDate: 1997-04-03`), confirming a Windows desktop environment;
   - Page 4 defines distinguished points in parallel collision search via **`"having a fixed number of leading zero bits"`**.
4. **Career-Long Refusal of Management + Financial Independence (Verbatim Self-Disclosure)**:
   - In his `2021-05-12` essay *What Might Have Been*, Wiener explicitly states that he profited substantially from his late-1990s tech IPO stock options (Entrust), **deliberately refused management roles throughout his entire career** to preserve technical focus and reasonable working hours (*"My whole career I avoided management... I chose reasonable working hours and work I liked better"*), and notes *"the way I tend to get obsessed with technical projects"*.
5. **Three Clear Counter-Tensions**:
   - **Uninterrupted high-frequency blog output (18–27 posts/month every month across 2008–2011)** — including posts on `2008-10-31`, a live non-scheduled `01:26 AM EST` post on `2009-01-02`, and posts on `2009-01-08/09` and `2010-12-13` (with one notable dip from `23` posts in March 2011 to `12` in April 2011, rebounding to `21` in May 2011);
   - **Consistent 2018–2026 outsider/skeptic framing of Bitcoin** across three dedicated essays (`2018-04-17`, `2021-05-12`, `2026-11-02`), praising Bitcoin as a *"safety valve if a government stops serving the people"* while calling investing in it *"nuts"*, recounting declining an early invitation to join a mining group, and writing in 2026 that Bitcoin *"might just fade away"*;
   - **No public P2P/BFT/e-cash papers** (explicitly treated as *missing public evidence*, NOT proof of lacking capability, for a 20-year closed-source Nortel/Entrust/Irdeto C/C++ architect).

---

## 2. Domain RDAP & 2008–2011 Posting Cadence

- **Domain RDAP**: `michaeljamesonmoney.com` registered **`2012-12-20T15:00:06Z`** via `GoDaddy.com, LLC` (migrated from original `michaeljamesonmoney.blogspot.com` launched in 2007).
- **2008–2011 Monthly Cadence (745 posts)**: 18–23 posts/month throughout all of 2008 (`Oct 2008: 23`, `Nov 2008: 20`, `Dec 2008: 19`, `Jan 2009: 22`), 18–27 posts/month in 2009–2010 (`Dec 2010: 23`), dipping only once to `12` posts in `Apr 2011` before returning to `21` in `May 2011`.
- **187 Real-Time Author Comment Replies (UTC Distribution)**:
  - `05:00–10:59 UTC` (Ottawa midnight–7 AM): **`2 / 187 (1.1%)`**
  - `11:00–16:59 UTC` (morning): `97 / 187 (51.9%)`, peak at `14:00 UTC` (31 replies)
  - `17:00–22:59 UTC` (afternoon): `63 / 187 (33.7%)`
  - `23:00–04:59 UTC` (evening): `25 / 187 (13.4%)`

---

## 3. Verbatim Bitcoin Commentary & Balanced Assessment

- **2018-04-17 (*Bitcoin*)**: Clearly frames double-spending prevention and gold-mining analogy; highlights Bitcoin's role as *"a safety valve if a government stops serving the people"*; rejects cryptocurrency as an asset class (*"This is nuts"*).
- **2021-05-12 (*What Might Have Been*)**: States he followed Bitcoin's workings from its earliest days, was later invited by an enthusiast group to mine bitcoins, and declined because he had other priorities.
- **2026-11-02 (*Will Quantum Computers Crack Bitcoin?*)**: Accurately distinguishes signature vulnerability from mining hash security; remains skeptical of long-term utility.

**Updated Classification**: Retained firmly in **Group 1B** as the exact forensic complement to Dr. Michael Szydlo — matching or exceeding every other candidate on **real-time circadian sleep curve (`1.1%` in `05:00–10:59 UTC`), editorial precision (`0` unintentional doubled words across 242,578 words), `91%` double spacing, `100% cannot`, natural Canadian UK/US hybrid spelling, Windows toolchain, monetary/inflation focus (`93` mentions of `inflation`, `16` of `bailout`), and career-long refusal of management**, offset by uninterrupted 2008–2011 high-volume blogging + Irdeto full-time workload, slightly older birth cohort (~1963–1964), and consistent conservative index-investor skepticism.
