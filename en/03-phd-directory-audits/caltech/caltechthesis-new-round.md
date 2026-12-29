# CaltechTHESIS 1990–2008: New Round of Unlisted High-Relevance Doctoral Records

Retrieval date: 2025-02-14 (using the official CaltechTHESIS annual HTML files saved in the workspace as the entry point).

## Criteria and Deduplication Methodology

- Inspection scope: Workspace files `caltech-1990.html`, `caltech-1991.html`, `caltech-1992.html`, `caltech-1994.html`–`caltech-2008.html` (existing local copies of the official annual indices; the 1993 file is not in the workspace). Each candidate must display `Dissertation (Ph.D.)` in the annual index.
- Relevance scope: P2P, distributed systems, networking/protocols/data distribution, cryptography, security, software, and computer systems. Broad terms such as "computer/system/data" alone are insufficient for inclusion; titles involving networking, distributed systems, software agents, or data distribution may be included as high-relevance adjacent entries, but must not be overstated as cryptography or P2P monographs.
- Strict full-text deduplication: Compare each candidate's author, title, year, and Caltech eprint URL against the full text (not just tables) of `oxford-caltech-1990-2008-gap-records.md` and the workspace main report `bitcoin-prehistory-findings/current-findings-and-conclusions.md`. Neither of the following two entries appears as an author+title combination in either file, nor do they belong to the eight existing Caltech records in the gap document.
- Detail-page links use the Caltech eprint actually provided by the annual index; year and degree follow the annual index. Title capitalization from the official page is preserved as shown in the index.

## New Discoveries (Strict Doctoral Records)

| Year | Author | Official Full Title | Relevance | Official Record and Verification Basis |
|---:|---|---|---|---|
| 2001 | John Lindal | *An investigation of several document classification algorithms leading to the design of an autonomous software agent for locating specific, relevant information on the World Wide Web* | **High Relevance (Software / Web Information Retrieval)**: The title explicitly includes autonomous software agents, algorithms, and locating relevant information on the World Wide Web; it is directly adjacent to networked software systems and information retrieval, though it cannot on this basis be called a P2P, cryptography, or security thesis. | [CaltechTHESIS /6210/](https://thesis.caltech.edu/6210/); the entry in the official annual index [2001](https://thesis.caltech.edu/view/year/2001.html) reads `Lindal, John — ...` and is labeled `Dissertation (Ph.D.)`. Line 123 of the local copy `caltech-2001.html` likewise preserves the full author, title, eprint `/6210/`, and doctoral designation. |
| 2002 | Kevin E. Foltz | *Periodic Broadcast Scheduling for Data Distribution* | **High Relevance (Networking / Data Distribution / System Scheduling)**: Periodic broadcast scheduling directly involves network data distribution and system resource scheduling; it is an adjacent record in distributed/network infrastructure and should not be elevated to a P2P or cryptography monograph. | [CaltechTHESIS /1777/](https://thesis.caltech.edu/1777/); the entry in the official annual index [2002](https://thesis.caltech.edu/view/year/2002.html) reads `Foltz, Kevin E. — ...` and is labeled `Dissertation (Ph.D.)`. Line 82 of the local copy `caltech-2002.html` provides the full author, title, eprint `/1777/`, and doctoral designation. |

## Deduplication Verification and Excluded Records

### Full-Text Deduplication Results Against Main Files

- The Caltech table in `oxford-caltech-1990-2008-gap-records.md` contains only Xu (1999), Fan (2001), Franceschetti (2003), Tang (2006), Jiantao Wang (2006), Mehyar (2007), Vijay Gupta (2007), and Soedarmadji (2008); its full text contains no mention of `Lindal`, `Foltz`, `6210`, `1777`, or the full titles above.
- A full-text search of the workspace main report `bitcoin-prehistory-findings/current-findings-and-conclusions.md` found neither John Lindal's full title or eprint `/6210/`, nor Kevin E. Foltz's full title or eprint `/1777/`. Therefore, neither entry is a duplicate from existing sections.
- Other seemingly matching Caltech records that already appear in the full text of the main report (such as Anthony Skjellum, Jakov N. Seizovic, Paolo A. G. Sivilotti, Berna Linda Massingill, Eve Meryl Schooler, Roman Ginis, Ravi Palanki, Yuval Cassuto, etc.) are not duplicated into this round's file.

### Explicit Exclusions

- Peter Carlin, *Distributed linear algebra on networks of workstations* (1994, `/6873/`): Labeled `Master's thesis` in the official annual index, not a Ph.D.
- Daniel Maskit, *A Message-Driven Programming System for Fine-Grain Multicomputers* (1994, `/6903/`): Already noted as a Master's thesis in the main report; excluded.
- Cristian Țăpuș, *Kernel Level Distributed Inter-Process Communication System (KDIPC)* (2004, `/3290/`): Officially labeled as a Master's thesis; excluded—cannot be included in the doctoral table solely on the basis of "distributed inter-process communication" in the title.
- Theses whose titles merely contain `system`, `computer`, or `network` without being sufficiently directly relevant to the target topics were not listed; this round also did not automatically interpret network coding, wireless propagation, or general control theses as cryptography/P2P.

## Conclusion

Under the strict criteria of Ph.D. only, 1990–2008, official CaltechTHESIS records, and full-text deduplication against the main files, this round adds **2 entries**: John Lindal (2001, web information retrieval / autonomous software agents) and Kevin E. Foltz (2002, periodic broadcast data distribution). Both are high-relevance adjacent evidence in networking/software/distributed infrastructure, not direct proof of cryptography or P2P.

## Incremental Re-Verification Against Versions After Sections 332/330 of the Main File

Re-verification scope: Full text of the current workspace file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` (through Section 334), as well as all local `caltech-1990.html`–`caltech-2008.html` annual indices. Full-text deduplication was performed by reading word-for-word on normalized author+title; authors already appearing in the main file—such as Lindal, Foltz, Skjellum, Schweizer, Seizovic, Dunbar, Florens, Palanki, Jing, Spanos, Farajidana, Gowaikar, Jin, Feng, Zhao, Fleming, Chou, Sharif, Naeimi, etc.—are not reported again.

Only the following candidates not previously found in the full text of the main file were identified in this pass:

| Year | Author | Official Full Title | Relevance | Official Record and Deduplication Basis |
|---:|---|---|---|---|
| 1996 | Barry E. Ambrose | *Dynamic routing of telephone traffic using network management tools* | **High Relevance (Networking / Routing / Network Management)**: The title directly addresses dynamic routing, telephone network traffic, and network management tools; it is adjacent to network systems and routing algorithms, and is not interpreted as P2P or cryptography. | [CaltechTHESIS /3641/](https://thesis.caltech.edu/3641/); [1996 Official Annual Index](https://thesis.caltech.edu/view/year/1996.html) labeled `Dissertation (Ph.D.)`; local `caltech-1996.html` line 44. Full-text search of the main file found no matching author+title combination. |
| 1995 | Paul J. Brewer | *Allocation and computation in rail networks : a binary conflicts ascending price mechanism (BICAP) for the decentralized allocation of the right to use railroad tracks* | **Medium-High Relevance (Decentralized Allocation / Network Computation)**: The title explicitly includes decentralized allocation, allocation and computation, and network; its core application is rail networks rather than the Internet/P2P, but it is directly adjacent to distributed resource allocation and network scheduling. | [CaltechTHESIS /3585/](https://thesis.caltech.edu/3585/); [1995 Official Annual Index](https://thesis.caltech.edu/view/year/1995.html) labeled `Dissertation (Ph.D.)`; local `caltech-1995.html` line 55. Full-text search of the main file found no matching author+title combination. |

### Exclusions in This Pass

- `Craig Stanley Steele — Affinity: a Concurrent Programming System for Multicomputers` is already at line 1539 of the main file; excluded.
- `Sanjeev K. Deora — Channel assignment algorithms in cellular radio networks` is already at line 1827 of the main file; excluded.
- `Anthony Skjellum`, `David Lawrence Schweizer`, `Timothy X. Brown`, `Jakov N. Seizovic`, `William Bruce Dunbar`, `Ravi Palanki`, etc. already appear in newer sections of the main file; excluded.
- Peter Carlin, Daniel Maskit, Cristian Țăpuș, and others explicitly listed as Master's thesis in the annual indices remain excluded.

This incremental pass adds **2 entries**; after strict full-text deduplication by author+title, no previously listed entries were duplicated.

## Continued Audit: Security / Distributed / Networking Ph.D.s (Strict Field Deduplication)

Search scope: All local official annual indices `caltech-1990.html`–`caltech-2008.html`; retaining only records that simultaneously possess a full author, full title, year, `Dissertation (Ph.D.)`, and security/distributed/networking target alignment. Normalized author+title, year, and eprint URL were compared against the full text of `bitcoin-prehistory-findings/current-findings-and-conclusions.md`, `oxford-caltech-1990-2008-gap-records.md`, and this file; previously appearing fields are not returned again.

### Result: Strictly **0 New Entries (Null)**

- Networking, distributed, fault-tolerance, communications, or data-related Ph.D. entries visible in the annual indices either already appear in the main file / this file (e.g., Schweizer, Steele, Su, Xu, Schooler, Jiang, Mehyar, Foltz, Lindal, etc.), or belong to already-recorded adjacent items in network coding, wireless communications, routing, control, or storage.
- No new record was found that simultaneously satisfies "unintegrated + explicit security/distributed networking Ph.D. + all four fields complete"; in particular, no new Caltech Ph.D. was found that could be described as a cryptography, security, privacy, or P2P monograph.
- Records whose titles merely contain `network`, `fault`, `coding`, `parallel`, or `computer` are not promoted for inclusion; Master's/Engineer's theses continue to be excluded. This null result represents the strict incremental outcome of this round and does not claim exhaustion of the entire 1990–2008 corpus.
