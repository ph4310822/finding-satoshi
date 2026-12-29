# Cornell eCommons Pending Candidate Review (Herbivore / Privacy)

Review date: 2026-02-05  
Scope: Cornell eCommons official `entities/publication/.../full` pages and their official Handles; strictly requiring full author(s), full title, year in 1990–2008, and an explicit doctoral field (`Ph.D.` / `PhD` / `doctoral dissertation`). Results were first deduplicated against the full text of the workspace master file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` by normalized author + full title. **The master file was not modified.**

## Conclusion

- **Strict new additions: 0.**
- **Explicitly excluded: 1** (Herbivore, whose official type is explicitly `technical report`).
- **Retained as gap / pending verification: 1** (Machanavajjhala, whose official page explicitly states `dissertation or thesis` and says “This dissertation” in the abstract, but the public metadata lacks a standalone `Ph.D.` / `degree` field).
- Both author + full title pairs already appear in existing Cornell continuation reviews / pending materials in the workspace master file; no new addition with "all four official fields closed and not yet included in the master file" was established.

## 1. Herbivore

**Herbivore: A Scalable and Efficient Protocol for Anonymous Communication**

- Official entity/full: <https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full>
- Official Handle (page `citation_abstract_html_url`): <https://hdl.handle.net/1813/5606>
- Official full authors: **Sharad Goel; Mark Robson; Milo Polte; Emin Sirer** (four HTML `citation_author` entries; displayed on the page as `Goel, Sharad`, `Robson, Mark`, `Polte, Milo`, `Sirer, Emin`).
- Official date: **2003-01-28** (`citation_publication_date`).
- Topic evidence: The official abstract explicitly describes it as a peer-to-peer, anonymity/privacy communication system.
- Degree/type evidence: Official `dc.type = technical report`; `citation_keywords` also includes `technical report`; structured data type is `Report`. Neither `Ph.D.`, `PhD`, nor `doctoral` appears on the official page.
- **Determination: Explicitly excluded; not a Ph.D. candidate.** The relevance of anonymous communication/P2P in the title cannot override the fact that the official type is technical report. After checking against the master file and existing continuation reviews by author + full title, no new addition is produced.

## 2. Defining and Enforcing Privacy in Data Sharing

**Defining and Enforcing Privacy in Data Sharing**

- Official entity/full: <https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full>
- Official Handle: <https://hdl.handle.net/1813/11192>
- Official full author: **Ashwin Kumar VenkataNaga Machanavajjhala** (HTML `citation_author`: `Machanavajjhala, Ashwin Kumar VenkataNaga`; the page's `cris.virtual.author` likewise gives this name).
- Official full title: The above `citation_title`.
- Official date: **2008-07-31** (`citation_publication_date = 2008-07-31T21:19:44Z`).
- Topic evidence: Official keywords are `Privacy; Databases; K-Anonymity; L-Diversity; Access Control; Anonymous Data Publishing`; the abstract explicitly states “This dissertation presents...” and discusses anonymous data publishing, privacy definitions, and access control.
- Thesis/dissertation nature evidence: Official `dc.type = dissertation or thesis`, and categorized under `Cornell Theses and Dissertations`.
- Degree field gap: No standalone `Ph.D.`, `PhD`, `degree`, or `doctoral` field was found in this public entity/full HTML; `dissertation or thesis` is a broad thesis type and cannot automatically be equated with Ph.D. under this project's strict criteria. Currently, there is also no directly citable official dissertation title-page Ph.D. text.
- **Determination: High-value gap pending verification; no new addition.** Author, title, year, research area, and thesis/dissertation nature are closed, but an explicit doctoral field remains unclosed; moreover, the author + full title already appears in the master file / workspace continuation review materials and cannot be written again as a duplicate. The next step should only be to search for an explicit `Ph.D.`/conferral field in the official Cornell PDF title page or official Cornell academic degree records.

## Deduplication Notes

The full text of the master file and workspace Cornell continuation review reports have been searched. `Defining and Enforcing Privacy in Data Sharing` already appears in the master file's pending / continuation review materials; `Herbivore` also already appears in the official repository audit and Cornell follow-up verification materials. Therefore, this report only returns verification results and field boundaries, without appending duplicate entries to the master file.

## Final Return

| Candidate | Status of Four Official Fields | Post-Deduplication Result |
|---|---|---|
| Herbivore | Author, title, and date complete; official type is `technical report`, no Ph.D. field | Explicitly excluded, 0 new additions |
| Defining and Enforcing Privacy in Data Sharing | Author, title, 2008, and `dissertation or thesis` complete; no standalone Ph.D./degree field | Gap pending verification, 0 new additions |

**Strict new additions in this round: 0; the master file was not modified.**
