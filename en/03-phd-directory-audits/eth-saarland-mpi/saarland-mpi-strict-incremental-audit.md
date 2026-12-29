# Saarland University / Universaar / SULB and MPI-INF / IMPRS-CS: Strict Incremental Audit (1990–2008)

## Audit Scope and Thresholds

This round continues to verify official records from Saarland University (Universaar/SULB) and the Max Planck Institute for Informatics (MPI-INF) / International Max Planck Research School for Computer Science (IMPRS-CS), covering the timeframe **1990–2008 (inclusive)** and restricted to topics in security, privacy, distributed systems, networking, or technical P2P.

Entries are counted only when the following fields can be directly closed from an official object page or an official PDF title page:

1. Full author;
2. Full title;
3. Year;
4. Explicit Dissertation / Ph.D. / Dr.-Ing. / PhD thesis field.

Entries are then deduplicated by normalized "author + full title" against the **full text** of the master file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` as well as existing audit reports. This file does not modify the master file.

## Results

**Strict additions: 0.**

No Saarland/Universaar/SULB or MPI-INF/IMPRS-CS records were found in this round that simultaneously satisfy the timeframe, topic, and four doctoral fields requirements while not appearing in the full text of the master file. Therefore, this round returns only a blank result and actionable exclusion/pending notes, without duplicating existing entries.

## Saarland / Universaar / SULB

### Already Deduplicated, Not to Be Returned Again

The following official records already appear in the master file or existing reports and therefore do not constitute additions:

- Christian Zimmer, 2008, *Approximate Information Filtering in Structured Peer-to-Peer Networks*: [SULB object page](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en); official PDF: [Dissertation_9395_Zimm_Chri_2008.pdf](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf).
- Matthias Bender, 2007, *Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval*: [SULB object page](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25956?locale=en); official record already deduplicated against the master file.
- Sebastian Michel, 2007, *Top-k Aggregation Queries in Large-Scale Distributed Systems*: [SULB object page](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25948/?locale=en); official record already deduplicated against the master file.
- Michael Backes, 2004, *Cryptographically Sound Analysis of Security Protocols*; Michael Steiner, 2004, *Secure Group Key Agreement*; as well as existing Saarland doctoral records including Matthias Schunter, Peeter Laud, Ahmad-Reza Sadeghi, Heiko Mantel, etc., all already appear in the master file or existing audits and are not returned again.

### Pending Candidates and Exclusions

- *Semantic search and composition in unstructured peer-to-peer networks*: [SULB object page](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478?locale=en); official DataCite/DOI metadata: [DOI 10.22028/D291-25422](https://doi.org/10.22028/D291-25422). The author of this record is Xiaoqi Cao, the year is **2015**, and the resource type is `doctoralThesis`, falling outside the 1990–2008 window; moreover, the readable metadata lacks a specific Dissertation/Ph.D./Dr.-Ing. degree designation, and the degree field cannot be backfilled. Therefore it is excluded and is not an addition.
- *Decentralized link analysis in peer-to-peer web search networks*: [SULB object page](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/26011/?locale=en). A title entry was visible in this round's search, but a new four-field record relative to the master file could not be re-closed on a stably readable official object page / PDF title page; author, year, or degree cannot be backfilled from search snippets, so it is not promoted for now.
- Any SULB result showing only a title, a DBLP bibliographic lead, a regular research paper, or lacking an explicit doctoral attribute is not counted as a strict doctoral record.

## MPI-INF / IMPRS-CS

- The official entry point is the [MPI-INF/IMPRS-CS PhD Thesis Publications index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/). Re-checking in this round by year, topic, and entry fields yielded no new entries that still satisfy all thresholds after full-text deduplication against the master file.
- Records such as Bender, Michel, and Zimmer appearing in the MPI/IMPRS-CS index have their official `SCHOOL` field pointing to **Universität des Saarlandes**; they are doctorates conferred by Saarland University and cannot be rewritten as doctorates conferred by MPI-INF. Research, training, or project affiliations at MPI-INF cannot substitute for the doctoral degree-granting institution field.
- Steffen Knapp (2008) *The Correctness of a Distributed Real-Time System* may serve as a borderline record in distributed real-time systems, but this round's narrow topic requirement is security, privacy, distributed/networking, or technical P2P; this title lacks sufficient closing evidence for security, privacy, or technical P2P, and is not a new topic hit after deduplication against the master file, so it is not returned.
- Anonymous overlay/P2P or other research titles in general MPI publications that are not official doctoral dissertation records and lack full author, year, and doctoral fields are all excluded.

## Relationship to Existing Reports

Read and cross-checked against:

- `bitcoin-prehistory-findings/current-findings-and-conclusions.md`;
- `mit-eth-saarland-mpi-strict-round.md`;
- `ora-ore-uw-eth-saarland-strict-round.md`.

Existing reports have already recorded Saarland's Zimmer/Bender/Michel and security doctoral nodes, and have also clarified that an MPI research affiliation does not equal an MPI-conferred doctorate. This file does not repeat those author + full title pairs and does not modify the master file.

## Conclusion

| Source | Strict Additions | Actionable Blank / Exclusions |
|---|---:|---|
| Saarland University / Universaar / SULB | 0 | 2015 Xiaoqi Cao record is out of window; another title entry has unclosable fields |
| MPI-INF / IMPRS-CS | 0 | Relevant entries already deduplicated; SCHOOL points to Saarland, MPI affiliation cannot substitute for granting institution |
| **Total** | **0** | Does not claim the 1990–2008 official corpus is mathematically exhausted |

This audit is an incremental result: after strict field verification and full-text deduplication against the master file, this round returns a blank result; the master file remains unchanged.
