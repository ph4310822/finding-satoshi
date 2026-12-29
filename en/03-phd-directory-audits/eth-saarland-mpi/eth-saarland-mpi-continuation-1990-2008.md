# ETH Research Collection / TIK, Saarland Universaar, and MPI-INF Official Directory Continuation Audit (1990–2008)

## Criteria

This round continues inspecting the three official sources, strictly requiring each entry to simultaneously include: full author name, full title, year within 1990–2008 (inclusive), and explicit doctoral status (PhD/Ph.D./doctoral thesis/Dr.-Ing./Dr. sc. ETH Zurich, etc.), with a topic falling within cryptography, security, privacy, distributed systems, P2P, networking, or software/computer systems. Entries are then deduplicated against the full text of the master file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` using normalized author + full title. Search result snippets, regular papers, technical reports, project/event pages, research institution affiliations, and master's theses cannot substitute for the doctoral degree field.

## Strict New Additions

**New additions in this round: 0.**

| Source | New Additions | Conclusion |
|---|---:|---|
| ETH Research Collection / TIK | 0 | Search hits remain existing records or borderline candidates with insufficient fields; previously included ETH doctoral records are not returned again. Official [ETH Research Collection Doctoral Thesis Search](https://www.research-collection.ethz.ch/handle/20.500.11850/16/discover?filtertype_3=equals&filter_3=Doctoral%20Thesis) and [TIK Distributed Computing Annual Directory](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_list_selected_publications&wizard=&title=&author=&grp=Distributed+Computing&leader=&year=&type=&pub_key=&keyword=&rep_nbr=&format=Traditional&order=Year&submitIt=search). |
| Saarland Universaar / SULB | 0 | Hits such as `Approximate information filtering in structured peer-to-peer networks` correspond to existing entries for Christian Zimmer / Matthias Bender, etc., and cannot be duplicated; the remaining hits do not form new records with all four required fields complete. Official [Approximate information filtering](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en). |
| MPI-INF / IMPRS-CS | 0 | The official doctoral index yielded no new entries that satisfy all required fields after deduplication against the master file. MPI research/project affiliations cannot substitute for the degree-granting institution; Saarland degree records remain attributed to Saarland. Official [IMPRS-CS PhD Thesis Publications](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/). |

## Deduplication and Boundaries

- ETH's *Dynamics and Cooperation: Algorithmic Challenges in Peer-to-Peer Computing*, *Interference-Aware Routing in Wireless Multihop Networks*, and other TIK doctoral records previously listed in the workspace are already in Sections 337 and 342 of the master file or in existing ETH tables, and are not returned as new additions.
- Saarland's *Approximate Information Filtering in Structured Peer-to-Peer Networks*, *Advanced Methods for Query Routing in P2P Information Retrieval*, and *Decentralized Link Analysis in Peer-to-Peer Web Search Networks* correspond to existing records, fall outside the window, or have fields that could not be reliably read, and cannot be written again.
- Bender, Michel, Zimmer, and others in the MPI-INF index have already been deduplicated; when their `SCHOOL` is Universität des Saarlandes, MPI-INF must not be recorded as the degree-granting institution. Regular P2P/anonymous overlay papers are also not automatically promoted to doctoral dissertations.

## Gaps / Pending Verification (Not Counted as New Additions)

1. **ETH:** `Interference-Aware Routing in Wireless Multihop Networks` remains a borderline item worth further verification; only when the official Research Collection record or the dissertation title page reliably displays the full author, year, and doctoral status simultaneously can it be determined whether it is already covered by the master file or constitutes a new addition.
2. **Saarland:** The three P2P landing pages should continue to be checked one by one for complete metadata or dissertation title pages; this round does not fill in author, year, or degree fields from search snippets.
3. **MPI-INF:** The structural gap remains that an MPI research affiliation is not equivalent to degree conferral. The degree/`SCHOOL` field in official records shall govern; there are no new doctoral records eligible for promotion in this round.

**Final return: 0 new additions; strict gaps (ETH 0 / Saarland 0 / MPI-INF 0).** This is only an incremental audit relative to the current master file and does not claim that the three official directories have been mathematically exhausted for 1990–2008.

## Follow-Up Verification: Closure of Pending Items (2025-02)

### ETH: Pending Item Closed, Not a New Addition

`Interference-Aware Routing in Wireless Multihop Networks` has been upgraded from "pending verification" to a verifiable official doctoral record: author **Georgios Parissidis**, year **2008**, full title, official ETH TIK type `PhD Thesis`, and the dissertation record/title page states **Doctor of Sciences (Dr. sc. ETH Zurich)**. However, the author + full title already exists in Section 342.1 of the master file, so after strict field deduplication against the master file, it is **not a new addition**. Sources: [ETH TIK PhD Record](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3181), [ETH Research Collection](https://www.research-collection.ethz.ch/handle/20.500.11850/13013?show=full), [Official Full Text](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/13013/eth-30750-02.pdf?sequence=2&isAllowed=y).

### Saarland: P2P Pending Items Yield No New Additions

The official object page and dissertation PDF for `Approximate information filtering in structured peer-to-peer networks` reliably display **Christian Zimmer**, the full title, **2008**, and dissertation/doctoral status; this author + title is already covered in the master file (Section 342.2 and earlier records), so it is **not a new addition**. Sources: [SULB Object Page](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en), [Official Dissertation PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf). The previously noted `Advanced Methods for Query Routing...` and `Decentralized Link Analysis...` are either already recorded or failed to close both the year and degree fields simultaneously; fields are not supplemented from search snippets.

### MPI-INF: Remains a Gap; Research Affiliations Not Upgraded to Degree Records

Relevant hits in the official MPI-INF/IMPRS-CS doctoral index within the target window still cannot form a new record satisfying "not included in the master file + full author + full title + year + explicit doctoral status + degree granted by MPI-INF". The `SCHOOL`/degree-granting institution for Bender, Michel, Zimmer, etc., is Universität des Saarlandes, and they have already been deduplicated under Saarland records; MPI project pages, event pages, or research affiliations cannot substitute for the doctoral degree field. `Steffen Knapp`'s 2008 distributed real-time systems title is also only a broad borderline item and does not meet this round's topical threshold for security/privacy/cryptography/P2P. Source: [Official MPI PhD Thesis Index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/).

### Return Summary for This Verification

- **New additions: 0** (ETH 0 / Saarland 0 / MPI-INF 0).
- **Pending items closed:** ETH Parissidis has been closed as "duplicate in master file"; Saarland Zimmer has been closed as "duplicate in master file".
- **Remaining structural gaps:** MPI-INF lacks new records where research institution affiliation can be directly recognized as the doctoral degree-granting institution; for the remaining Saarland P2P titles to proceed, official title pages/degree fields must be obtained item by item, and cannot be filled in from snippets.
- The above is a strict incremental audit relative to `bitcoin-prehistory-findings/current-findings-and-conclusions.md`; the master file was not modified.
