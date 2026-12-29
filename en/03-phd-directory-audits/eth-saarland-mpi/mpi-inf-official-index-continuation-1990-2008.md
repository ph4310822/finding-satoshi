# MPI-INF / IMPRS-CS Official Index Continuation Audit (1990–2008): Strict Deduplication Results

## Criteria

This round directly reads the official MPI-INF/IMPRS-CS [PhD Thesis Publications Index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/), taking the official BibTeX/Endnote fields as authoritative. Only the following are accepted:

- Years 1990–2008 (inclusive);
- Full author name and full title;
- `@phdthesis` / Endnote `%V phd` or an equivalent doctoral field;
- Title or official abstract explicitly belonging to security, cryptography, privacy, P2P, distributed systems, networking, or software/computer systems;
- Strictly deduplicated against all workspace Markdown reports and the master file by normalized "author + full title".

MPI-INF/IMPRS-CS is a research/training institution and is not automatically equivalent to a doctoral degree-granting institution; when the official `SCHOOL` field specifies the degree-granting institution, the entry is classified according to that field.

## Strict Additions

**0 new entries added.** In this round, no records were found that simultaneously satisfy the four fields, target research areas, and time window while not already appearing in the workspace.

### Directly Verified Boundary Records

| Year | Author | Full Title | Official Fields | Deduplication / Conclusion |
|---:|---|---|---|---|
| 2008 | Steffen Knapp | *The Correctness of a Distributed Real-Time System* | Official index BibTeX: `@phdthesis`; `YEAR/DATE=2008`; `%V phd`; `SCHOOL=Universität des Saarlandes`; abstract explicitly covers asynchronous distributed real-time systems, operating systems, buses, and system software | Existing workspace reports already list Knapp 2008 as a boundary item; furthermore, the degree-granting institution is Saarland, not MPI-INF. Not added after strict deduplication. |
| 2007 | Sebastian Michel | *Top-k Aggregation Queries in Large-Scale Distributed Systems* | Official index `@phdthesis`; `YEAR/DATE=2007`; `%V phd`; `SCHOOL=Universität des Saarlandes` | Already covered by the existing master file / continuation audit records; not duplicated. |
| 2008 | Christian Zimmer | *Approximate Information Filtering in Structured Peer-to-Peer Networks* | Official index / linked SULB record indicates doctoral thesis; degree-granting institution attributed to Universität des Saarlandes | Already covered by the existing master file and `eth-saarland-mpi-continuation-1990-2008.md`; not duplicated. |

The verifiable record for Knapp in the official index simultaneously provides the title, author, 2008, doctoral degree type, and degree-granting institution: [MPI-INF PhD index (Knapp record)](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/). The corresponding Saarland handle is `hdl:11858/00-001M-0000-0027-B580-A`, and the DOI is `10.22028/D291-25982`, accessible from the BibTeX/Endnote link in that official index record.

## Structural Gaps (Retained, Not Promoted to Additions)

1. **The structural gap between research institution and degree-granting institution remains.** The official MPI-INF index displays IMPRS-CS training/research affiliation alongside dissertation records, yet the `SCHOOL` field for relevant entries within the target window is `Universität des Saarlandes`. Therefore, records cannot be returned as "PhDs awarded by MPI-INF"; they must be returned as Saarland University PhD records and deduplicated against the Saarland track.
2. **The index is not a directory of PhDs conferred by MPI-INF.** Doctoral entries on the `PhD Thesis Publications` page establish a dissertation's doctoral status, title, year, and `SCHOOL`, but program/advisor/institutional affiliations cannot be rewritten as the degree-granting institution. In particular, Knapp's `+ International Max Planck Research School, MPI for Informatics` is merely an affiliation field and cannot replace `SCHOOL=Universität des Saarlandes`.
3. **Broad-scope boundaries cannot be expanded into security/P2P.** Knapp 2008 concerns distributed real-time systems / system software; under broad criteria it qualifies as an adjacent computer systems record, but it is not a cryptography, privacy, or technical P2P dissertation. Existing records already cover it, and it cannot serve as a new security PhD lead.

## Final Return

- **Additions: 0 entries.**
- **Structural gap: MPI-INF research affiliation ≠ doctoral degree-granting institution; relevant records in the target window belong to Saarland University and have already been deduplicated.**
- This conclusion is an incremental result relative to the current workspace and master file, and does not claim that the complete set of MPI-INF 1990–2008 PhDs has been exhaustively enumerated in a mathematical sense; rather, under strict thresholds, no records can be safely added in this round.

## Continuation Verification (This Round): Official Index Search Anchors and Strict Deduplication

This round again takes the official MPI-INF [PhD Thesis Publications Index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/) as the sole primary source, and re-examines the 2001 anchor ([#94](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#94)), the 2008 anchor ([#80](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#80)), and the anchor associated with the SULB handle ([#73](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#73)) returned by official search queries. The search hits are primarily index fields or single-entry anchors rather than new, independently countable doctoral records.

### Strict Results

**0 new entries added.** After scanning the master file and workspace reports by normalized "author + full title", hits such as Bender, Michel, Zimmer, and Knapp are all already covered; no new records were found in this round that simultaneously satisfy 1990–2008, full author/title, explicit doctoral status, target research areas, and non-duplication.

### Structural Gaps Retained in This Round

1. **Index search anchors are not newly added bibliographic records.** Official search results return fields such as `YEAR`, `DATE`, `TITLE`, `Abstract`, and handles separately as hit anchors; these anchors cannot be counted as multiple records, nor can they substitute for per-entry BibTeX/EndNote field verification.
2. **Institutional attribution remains the core gap.** `+ International Max Planck Research School, MPI for Informatics` or MPI-INF research affiliation cannot replace `SCHOOL=Universität des Saarlandes`. Consequently, any confirmed relevant PhDs in this round still belong to Saarland University and cannot be returned as "PhDs awarded by MPI-INF".
3. **Topic boundaries are still not promoted.** Knapp 2008's distributed real-time systems / system software can serve as a broad-systems adjacent record, but is not a new security, privacy, cryptography, or technical P2P entry; likewise, titles involving anonymous overlays or P2P in MPI events / general publications cannot be promoted to doctoral dissertations on the basis of title alone.

**Final return for this round: 0 new entries added; 3 categories of structural gaps (splitting of index search anchors, mismatch between research affiliation and degree-granting institution, and lack of doctoral/topic closure for broad-topic candidates).**

## 2026-12-22 Continuation Verification: No New Additions from MPI-INF

Re-examined security, privacy, distributed systems, and P2P-related hits for 1990–2008 against the official [MPI-INF / IMPRS-CS PhD Thesis Publications Index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/), and deduplicated across the master file and full workspace reports by normalized author + full title. Bender, Michel, Zimmer, Knapp, and others remain existing records; among them, verifiable `SCHOOL` fields still point to Universität des Saarlandes, and MPI-INF research/training affiliations cannot be rewritten as the doctoral degree-granting institution. No new records with complete doctoral fields were found.

**Return for this check: 0 new entries added from MPI-INF.** The structural gap remains unchanged: research institution affiliation is not equivalent to a doctoral degree-granting institution; if relevant candidates belong to Saarland, they must be merged and deduplicated with the Saarland track.
