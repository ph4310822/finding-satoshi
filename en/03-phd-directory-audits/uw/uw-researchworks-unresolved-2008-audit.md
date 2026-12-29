# UW ResearchWorks Unresolved Candidates and 2008 Filter Page Audit Report

Date: 2026-12-22

## Scope and Criteria

This report serves solely as an independent audit and does not modify the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md`. The strict inclusion criteria are: official UW ResearchWorks item/full or official DSpace REST item metadata directly resolves the full author name, full title, year within 1990–2008 (inclusive), and an explicit `Ph.D.`/doctoral dissertation field, and the title/abstract falls within security, privacy, cryptography, distributed systems, network protocols, or technical P2P. Subsequent deduplication is performed against the entire main file by author + full title. Currently, legacy `/researchworks/items/.../full` pages return HTTP 403 in this environment; therefore, readable evidence uses the DSpace REST `server/api/core/items/{uuid}` endpoint on the same official domain, while retaining the official item/full URLs.

## Summary of Conclusions

- **Strict additions: 0.**
- **Resolved but duplicate: 1** (Justin Goshi, 2004).
- **Confirmed gaps/exclusions:** The previously unresolved candidates Chouchang Yang and Agraj Gupta were both resolved via the official API as 2015 and 2019, outside the target window; targeted API checks of the 2008 filter page found no new 2008 Ph.D. records matching the target topics.
- The official discovery API with `query=2008` returns a large volume of materials from that year, but visible hits are primarily music programs, geographic materials, out-of-scope disciplines, or records from other years; when filtering by the official Ph.D. description, the only explicit 2008 hit is Daniel B. Lewis's geology education dissertation, which is outside the target topics and therefore excluded.

## Item-by-Item Evidence

### 1. Chouchang Yang — Confirmed Exclusion (Out of Window, Not Missing Fields)

- Title: *Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality*
- Official item/full: [ResearchWorks item/full](https://digital.lib.washington.edu/researchworks/items/7fe29471-9412-4ba8-9423-6583eec90800/full)
- Official API: [REST item](https://digital.lib.washington.edu/server/api/core/items/7fe29471-9412-4ba8-9423-6583eec90800)
- API evidence: `dc.contributor.author = Yang, Chouchang`; `dc.date.submitted = 2015`; `dc.description = Thesis (Ph.D.)--University of Washington, 2015`; the abstract explicitly mentions anonymity/confidentiality, anonymous networks, and file sharing.
- Determination: Author, title, and Ph.D. are resolved, but the year is **2015**, outside 1990–2008; not added, and no longer classified as an unresolved item "missing year/degree."

### 2. Agraj Gupta — Confirmed Exclusion (Out of Window, Not Missing Fields)

- Title: *Essays on Regulations in Peer-To-Peer Markets*
- Official item/full: [ResearchWorks item/full](https://digital.lib.washington.edu/researchworks/items/09657bab-f7a1-4add-b106-f7c483406a05/full)
- Official API: [REST item](https://digital.lib.washington.edu/server/api/core/items/09657bab-f7a1-4add-b106-f7c483406a05)
- API evidence: `dc.contributor.author = Gupta, Agraj`; `dc.date.submitted = 2019`; `dc.description = Thesis (Ph.D.)--University of Washington, 2019`; the abstract discusses Peer-to-Peer markets.
- Determination: Author, title, and Ph.D. are resolved, but the year is **2019**, outside the target window; not added. Its prior status of "missing four fields/missing doctoral attribute" can be updated to "official fields resolved, excluded as out of window."

### 3. Justin Goshi — Fully Resolved but Full-Text Duplicate

- Title: *Efficient and secure media delivery*
- Official item/full: [ResearchWorks item/full](https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full)
- Official API: [REST item](https://digital.lib.washington.edu/server/api/core/items/f98cece9-9fa1-43f5-938f-737ed66ba00a)
- API evidence: `dc.contributor.author = Goshi, Justin`; `dc.date.issued = 2004`; `dc.description = Thesis (Ph. D.)--University of Washington, 2004`; the abstract covers media delivery, network load, and group key encryption.
- Determination: Satisfies author, full title, 2004, explicit Ph.D., and topic requirements, but the main file already includes Justin Goshi + the same title (around line 835 and subsequent audit entries in the main file), so it is a **duplicate, not added**.

### 4. 2008 Filter Page Items — No Qualifying Additions

- Official filter entry: [ResearchWorks Dissertations and Theses 2008 filter](https://digital.lib.washington.edu/researchworks/handle/1773/4888/discover?rpp=10&filtertype_0=dateIssued&filtertype_1=dateIssued&filtertype_2=dateIssued&filter_relational_operator_1=equals&filter_relational_operator_0=equals&filter_2=%5B2000+TO+2021%5D&filter_1=%5B2000+TO+2009%5D&filter_relational_operator_2=equals&filter_0=2008)
- Official discovery API: [ResearchWorks REST discovery](https://digital.lib.washington.edu/server/api/discover/search/objects?query=2008&dsoType=item)
- Audit result: Visible entries returned by `query=2008` are primarily 2008 concert programs, geographic/environmental materials, and items from out-of-scope disciplines; no new records satisfying both the target topics and a 2008 Ph.D. were observed. When querying the official API for explicit `Thesis (Ph. D.)` descriptions and checking 2008 hits, the only visible item is **Daniel B. Lewis — *Can virtual field trips be substituted for real-world field trips in an eighth grade geology curriculum?***, with the official REST item at [c5ea6969...](https://digital.lib.washington.edu/researchworks/items/c5ea6969-7ca4-4f70-8fc6-45119814319c/full) and metadata `Thesis (Ph. D.)--University of Washington, 2008`, but the title concerns geology education rather than security/privacy/cryptography/distributed systems/P2P, so it is excluded.

## Status Update on Existing Unresolved Leads in the Main File

Unresolved UW leads in the main file include E. Can, N. Kapadia, Giuseppe Giuli, Daniel McDaniel, Katrina Frikken, and others (around lines 462–465 and 503–507). Exact-title queries against the official discovery API in this round found no official legacy entries corresponding to these DBLP leads; search snippets or DBLP cannot substitute for direct fields from item/full, so these remain **unresolved gaps**, with no evidence supporting additions. In particular, the 2008 filter page cannot be interpreted as an exhaustive enumeration of UW 1990–2008 holdings: the conclusion of this round is "no safely addable items found," not "non-existent in the repository."

## Final Return

| Category | Count | Disposition |
|---|---:|---|
| Additions | 0 | Main file unchanged |
| Complete but duplicate | 1 | Justin Goshi, 2004 |
| Confirmed out-of-window exclusions | 2 | Chouchang Yang, 2015; Agraj Gupta, 2019 |
| Qualifying target-topic additions from 2008 filter page | 0 | Daniel B. Lewis is out-of-scope topic |
| Legacy leads still unresolved | Multiple | Retained as gaps only; not promoted via DBLP |
