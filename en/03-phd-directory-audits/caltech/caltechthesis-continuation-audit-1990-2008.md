# CaltechTHESIS Official Ph.D. Dissertation Directory Continuation Audit (1990–2008): Field Verification and Main-File Deduplication

## Audit Scope and Hard Thresholds

- Official source: Caltech Library CaltechTHESIS annual indexes, 1990–2008 (inclusive). This round directly cross-checked the previously locally missing [1993 Official Annual Index](https://thesis.caltech.edu/view/year/1993.html).
- Every record must simultaneously contain: full author name, full title, a year in 1990–2008, and an explicit `Dissertation (Ph.D.)` field in the official index.
- Topics are restricted to cryptography, security, privacy, P2P, distributed systems, network/communication protocols, software, or directly adjacent computer systems items; records are not mechanically included merely because `system`, `computer`, or `network` appears alone.
- Deduplication is performed against the full text of the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md`, checked by normalized author + full title, while also checking the Caltech eprint URL. Master's/Engineer's/Senior theses are not upgraded to Ph.D. dissertations.

## Conclusion: Strictly 0 New Entries (Blank)

This round found no new records simultaneously satisfying "official Ph.D. field + 1990–2008 + target topic + absent from the full text of the main file." Here, "blank" means **zero new entries after deduplication**, rather than asserting that no relevant Ph.D. dissertations existed at Caltech during this period.

## 1993 Supplemental Verification Results

A local copy of `caltech-1993.html` was previously missing; this round directly read the official annual page. The 1993 annual index contains the following Ph.D. records adjacent to computing/networking/distributed systems:

| Year | Author | Official Full Title | Official Field | Deduplication Result |
|---:|---|---|---|---|
| 1993 | Nanette Jackson Boden | *Runtime systems for fine-grain multicomputers* | `Dissertation (Ph.D.)` | Already in main file (Section 343) |
| 1993 | Petros N. Mouchtaris | *Analysis of an interactive video architecture* | `Dissertation (Ph.D.)` | Already in main file (Section 343) |
| 1993 | Tsz-Mei Ko | *On the VLSI decompositions for complete graphs, DeBruijn graphs, hypercubes, hyperplanes, meshes, and shuffle-exchange graphs* | `Dissertation (Ph.D.)` | Already in main file (Section 343) |

The official 1993 page also shows that records with related titles by Peter Carlin, Daniel Maskit, Cristian Țăpuș, and others are `Master's thesis` or other non-Ph.D. types, and are excluded per the hard thresholds.

## Main Checked Candidates and Deduplication

All Caltech candidates from previous continuation verification files already appear in the full text of the main file and cannot be written again, including:

- Direct P2P: Mortada Mehyar (2007), *Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*.
- Distributed/network systems: Lihao Xu, Chenggong Charles Fan, Massimo Franceschetti, Tang Ao/Kevin, Jiantao Wang, Vijay Gupta, Edwin Soedarmadji.
- Networking/software/data distribution adjacent: John Lindal, Kevin E. Foltz, Barry E. Ambrose, Paul J. Brewer.
- Computer systems, parallelism, communications, multi-agent systems, and networking adjacent: Rajiv Gupta, Masahiro Sayano, Remy D. Sanouillet, Kian-Tat Lim, Rajit Manohar, Neelesh B. Mehta, William B. G. Agassounon, Domitilla Del Vecchio, Mihailo Stojnic, as well as Boden, Mouchtaris, and Ko from 1993.

All of the above author + full title combinations can be found in the main file or existing Caltech summary sections; duplicates are not counted as new additions.

## Field and Topic Boundaries

- `Dissertation (Ph.D.)` only proves Ph.D. dissertation status; networking, communications, software, or parallelism titles do not automatically prove cryptography, privacy, anonymous communication, or P2P implementation.
- The most direct Caltech P2P record remains Mehyar (2007), which is already in the main file.
- This round did not upgrade Master's theses, ordinary papers, technical reports, or records matched solely by keywords into doctoral records.

## Final Return

**New additions: 0 entries. Blank.** The 1993 official annual index has been supplementally verified, and the previous "missing annual file" is no longer in an unverified state; however, this round still has no new records after deduplication against the main file.
