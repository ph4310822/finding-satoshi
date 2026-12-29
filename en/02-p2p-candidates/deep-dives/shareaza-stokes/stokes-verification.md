# Stokes Verification Operation: Empirical Results Across Three Tracks

Execution date: Current research round. Methodology: ① Locate GDF forum archives → ② Pull pure-Stokes code via SourceForge SVN to recalculate code fingerprints → ③ Trace post-2005 personal records. **Plus an additional check that was previously impossible: comparing his technical prose (the G2 specifications) against Satoshi's emails for linguistic fingerprinting.**

---

## Summary of Results

| Track | Result |
|---|---|
| ① GDF forum archives | **Unavailable** (Yahoo Groups has shut down; Wayback only preserved 0.5% of posts, and none are his). **However, 25,000 words of his specification documents were unexpectedly found** |
| ② Pure-Stokes code recalculation | **Succeeded** (Shareaza 2.0.0.0, 666 source files, all imported in a single commit at SVN r3). **11/12 could not be reproduced; I counted around 7/12** |
| ③ Identity and post-2005 records | **Found 4 new primary-source records** (official Mercora bio, SEC Form D, ABR, WIPO decision); **still no Bitcoin-related statements whatsoever** |

---

## I. ① GDF: Lost, Yet 25,000 Words Were Salvaged

**Original GDF posts are indeed unobtainable**:
- In the Wayback snapshots of `groups.yahoo.com/group/the_gdf`, out of 23,580 messages only about 120 (0.5%) have HTTP 200 bodies; searching through them one by one revealed **not a single post by Stokes** (the only "Mike" there is Mike Green from 2001).
- The Archive Team 2019–2020 full Yahoo Groups scrapes (`archiveteam_yahoogroups_*`) are **all access-restricted**, requiring an archive.org login and unreadable in this attempt—this is the only place where the full GDF archive might still exist.
- mail-archive / marc.info / Google Groups / Nabble / SourceForge mailing lists: none carry GDF.

**Substitutes (newly discovered, even more useful than GDF)**: technical documents authored under his own name, totaling roughly 25,000 words:
1. ***Gnutella2 Specification Document — First Draft* 2003-03-26**, approx. 19,250 words.
   `https://web.archive.org/web/20030401182127/http://www.gnutella2.com/gnutella2_draft.htm`
   Word document metadata corroborates authorship: `<o:Author>Michael Stokes</o:Author>`, `<o:LastAuthor>Michael Stokes</o:LastAuthor>`, created on 2003-03-25.
2. ***Gnutella2 Specifications Part Two — Packet Structure* 2002-11-20**, approx. 2,983 words, bylined "Michael Stokes mike@shareaza.com".
   `https://web.archive.org/web/20030208124408/http://www.gnutella2.com/gnutella2_structure.htm`
   (Incidentally, this yielded his email address for the first time: **mike@shareaza.com**)
3. 2002 Slyck interview, 3,075 words (already located in the previous round).
4. gnutella2.com homepage copy, and a technical post from the Shareaza forum quoted on the wiki.

---

## II. ② Code Fingerprint Recalculation: 11/12 → ~7/12

**Sampling** (same algorithm on both sides, run with my own scripts):
- **Bitcoin v0.1.0**: `https://cdn.nakamotoinstitute.org/code/bitcoin-0.1.0.tgz`, 26 source files, 16,220 lines of code.
- **Shareaza 2.0.0.0** (the final version developed by him personally, 2004-06 GPL): SourceForge SVN tag `tags/shareaza-2-0-0-0`, **tag created on 2004-07-11 (rev 36), with all 666 source files originating from the initial import at rev 3** → this is his code prior to handing off the project, containing not a single line written by the volunteer team after 2004.
  Retrieval method: SVN over HTTP + directory-by-directory PROPFIND enumeration (the web UI returned Cloudflare 403, while the SVN protocol worked). 662 source files, **158,591 lines of code**.

**Empirical Comparison Table**:

| Feature | Bitcoin v0.1.0 | Shareaza 2.0.0.0 (Pure Stokes) | Verdict |
|---|---|---|---|
| Indentation | 4 spaces **100%**, tabs 0 | tabs **95.4%**, 4 spaces 4.6% | ✗ Mismatch |
| Spaces inside `if` parentheses | `if (x)` **100%** | `if ( x )` **99.7%** | ✗ Mismatch (and far more than "a single minor detail") |
| Total instances of spaces inside parentheses | 11 | **15,209** | ✗ |
| Boolean variable prefix | `fSomething` **139**, `BOOL b` 0 | `BOOL bSomething` **1,504**, `f` 6 | ✗ Mismatch |
| Pointer prefix casing | `pnode`/`pindex` lowercase **2,777**, `pFoo` 3 | `pFoo` camelCase **33,303**, `pfoo` 13,263 | ✗ Mismatch |
| Member variable `m_` density | 95.5 / KLOC | 247.2 / KLOC (2.6x) | ~ |
| `n`/`str`/`psz` prefix density | 118 / 29 / 9.7 | 111.5 / 38.6 / 22.6 | ✓ Close |
| C-prefixed class names | 76 | 390 | ✓ Match |
| Braces (share of line-leading `{`) | 55.4% | 53.8% | ✓ Match |
| Comments `//` vs `/*` | 4145 / 25 | 105,310 / 3,130 | ✓ Both predominantly `//` |
| `return(x)` | 175 (15%) | 208 (3%) | ~ Both predominantly `return x` |
| Pointer asterisk attached to type | 91.0% | 84.4% | ~ Close |
| `NULL` / `nullptr` | 446 / 0 | 5,918 / 0 | ✓ Match |
| Platform | Win32 + wxWidgets | Win32 + MFC/ATL | ✓ Match |
| `using namespace` | 2 | 0 | ~ |
| Serialization spelling serialise/serialize | 0 / 209 (US) | 1 / 275 (US) | ✓ Consistent |
| **British spelling colour** | 41 — **all are wxWidgets API names** (`SetBackgroundColour`, `wxColour`, `wxSYS_COLOUR_*`) | colour 221 / **color 859** (he himself more commonly uses US spelling) | ✗ This item was spurious to begin with |

**Three Key Findings**:
1. **The "Hungarian notation match" was glossed over by ignoring the specific prefixes.** whowrotebitcoin's own comparison table explicitly lists Satoshi = `f/n/map/v`, Stokes = `m_b/n/p full`—the prefixes on the two sides were different to begin with, yet it was scored as a match. Empirical measurement: boolean prefix `f` (Satoshi) vs `b` (Stokes), pointer casing `pnode` (Satoshi) vs `pFoo` (Stokes), totaling over 30,000 mismatches.
2. **The "similar British spelling" is a false artifact caused by wxWidgets.** All 41 occurrences of `colour` in Bitcoin v0.1 are wx control API names; in Shareaza, his own writing has color:colour = 859:221, leaning toward US spelling.
3. **Conclusion**: On the codebase that genuinely belongs to him alone, out of the 12 items I counted **7 matches, 4 clear mismatches, and 2 in-between**. 11/12 cannot be reproduced. Independent research by BTCTKVR on Shareaza 2.3.1 (the team version) points in the same direction, further noting "It's a team … house style, not a person's handwriting".

---

## III. ③ Post-2005 Identity Records (Four New Primary-Source Records)

1. **Mercora's official team page provides his full bio (first-party)** — 2004-11-17 snapshot
   `https://web.archive.org/web/20041117021042/http://www.mercora.com/team.asp`
   > "Michael is **22 years old** … the **inventor of Gnutella 2** … the creator of Shareaza … Michael is an extreme programmer and has been programming **since age 12**. Michael has completed **three of his five year dual degree program** in Computer Science and Business Administration from **University of Western Australia**."
   → **22 years old in November 2004, meaning born circa 1981–82**.
2. **SEC EDGAR Form D** (Mercora, Inc., CIK 0001306871, filed 2004-10-22, scanned document processed via offline OCR) lists **"Stokes, Michael — 3970 Freedom Circle, Santa Clara, CA 95054"**, with the company incorporated in Delaware in 2004 and issuing Series B preferred stock.
3. **Australian ABR**: SHAREAZA PTY LTD, ABN 84 102 912 667, **main business location WA 6014 (Perth)**, **ABN cancelled since 2006-02-02**.
4. **WIPO domain name decision D2009-0503** records that `<shareaza.com>` was **registered by Michael Stokes in June 2002** and transferred to Jon Nilson on 2004-07-27; the claim was denied (2009-07-29).
5. **Narrowing the timeline**: On the 2005-09-12 team page, his title had already been downgraded from CTO to "Client Architect"; by 2005-11-25, he was gone from the page — **the window of his public disappearance is precisely those two to three months from mid-September to late November 2005.**

**Negative Findings (rigorously verified)**:
- Patents: 0 under Mercora; neither of the two "Michael Stokes" inventor clusters (a color-management researcher at Microsoft, a surgical-instrument engineer at Ethicon) is him.
- Papers: 103 Gnutella2-related papers in OpenAlex, **none bearing the name Stokes** (in 2004 he was still an undergraduate).
- Post-2005: No social media accounts, no GitHub activity, no interviews, no photos, and no talks could be found. All 13 identically named accounts on GitHub were checked one by one; the only one listing "Australia" as its location, `MikeWS`, is an empty account, establishing no connection whatsoever.
- **Bitcoin-related statements: Still zero.** No one (including the 2026-04 NYT investigation and the whowrotebitcoin site owner) has reported attempting to contact him.
- One lead **strictly at the "possible namesake" level**: in the ABR, there is a sole trader **STOKES, MICHAEL JAMES** in WA 6014 (ABN 39 658 510 398, **cancelled 2025-04-14**). Same city, same name, still active into 2025, but with no positive link. Verification hinges on one item only: a paid ASIC director extract for ACN 102 912 667 (which would provide full name, date of birth, and address).

---

## IV. The Previously Impossible Test: His Prose vs. Satoshi's Prose

Stokes side = the two G2 specifications + the 2002 interview (25,311 words); Satoshi side = 18 Cryptography Mailing List emails from 2008–2009 (5,199 words after stripping quotes and separator lines).

| Feature | Stokes | Satoshi |
|---|---|---|
| Double spaces after periods | Specs 52.9% (Word→HTML converts some double spaces into `&nbsp;`, so the true figure is higher); the 2003 draft also contains 193 instances of `&nbsp;` | **94.8%** |
| Contraction frequency (informal register) | Interview **19.5** / 1,000 words | **19.0** / 1,000 words |
| Contractions used in specifications | 0 | (No comparable formal text) |
| Hyphenation: "peer-to-peer" | 1 | **6, 0 unhyphenated** |
| "peer to peer" (unhyphenated) | **22** | 0 |
| "e-mail" / "email" | 0 / 0 | **4** / 0 |
| Mixing `-ise` and `-ize` | authorise / summarise / maximise coexist with recognized / realized / serialized | optimisation / synchronisation coexist with optimize / decentralized |
| "amongst" | 1 | 0 |
| Dashes | Specs use `--` (137); interview uses ` - ` (13) | Uses `--` |
| British spellings | behaviour, neighbour | neighbour |

**What can be said**: Both habitually use **double spaces after periods**, both **mix British and American spellings** (mixing -ise/-ize in both), and both use `--` for dashes; **in an informal register, their contraction densities are nearly identical** (19.5 vs 19.0 / 1,000 words).
**What cannot be claimed**: Satoshi consistently writes `peer-to-peer` and `e-mail`, whereas Stokes consistently writes `peer to peer` and never uses e-mail; the double-space rate is 94.8% vs ~53% (though this metric is contaminated by Word→HTML encoding and should not be treated as a hard difference).
**Overall**: These are **extremely common old-school English email conventions**, not an identifiable personal fingerprint; neither side constitutes evidence pointing to the other. One can still only say "not inconsistent," not "matching."

---

## V. Conclusions

1. **Everything that can be verified has essentially been verified.** Recalculated using his solo code alone, the code fingerprint score drops from 11/12 to roughly 7/12, while the "Hungarian notation" and "British spelling" items were untenable from the start.
2. **There are now 25,000 words of his public writing available, but the conclusion is "not inconsistent" rather than "matching."**
3. **He himself has never uttered a single word about Bitcoin**, with zero public traces after September–November 2005; four new primary-source records nail down his identity (born 1981–82, Perth, UWA student, Mercora CTO at age 22), while also pinning him to the **Perth time zone**—which conflicts with Satoshi's posting schedule.
4. **Two gaps remain**: the full GDF archive (requires an archive.org login to inspect `archiveteam_yahoogroups_*`); and the paid ASIC director extract (which can settle the "Michael James Stokes" namesake lead).

---

## Appendix: New Data Sources Used in This Round

- Bitcoin v0.1.0 source tarball: `https://cdn.nakamotoinstitute.org/code/bitcoin-0.1.0.tgz`
- Shareaza 2.0.0.0 (SVN tag, rev 3/36): `https://svn.code.sf.net/p/shareaza/code/tags/shareaza-2-0-0-0/`
- G2 draft specification: `https://web.archive.org/web/20030401182127/http://www.gnutella2.com/gnutella2_draft.htm`
- G2 packet structure specification: `https://web.archive.org/web/20030208124408/http://www.gnutella2.com/gnutella2_structure.htm`
- Satoshi emails (18 messages): `http://www.metzdowd.com/pipermail/cryptography/`
- Mercora team page: `https://web.archive.org/web/20041117021042/http://www.mercora.com/team.asp`
- ABR: `https://abr.business.gov.au/ABN/View?abn=84102912667`
- WIPO: `https://www.wipo.int/amc/en/domains/decisions/html/2009/d2009-0503.html`
