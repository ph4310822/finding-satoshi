# MIT DSpace, Stanford SearchWorks, and UW ResearchWorks: 1990–2008 Strict Continuation Audit (Official Fields and Full-Text Deduplication)

## Criteria

This round continues to accept only records where four items are directly closed from the three universities' official repository/catalog pages: full author, full title, year within 1990–2008 (inclusive), and explicit `Ph.D.`/`Thesis (Ph.D.)`/doctoral dissertation status; topics are restricted to security, privacy, cryptography, distributed systems, networked systems, technical P2P, or related anonymous/confidential communications. Records are then deduplicated against `bitcoin-prehistory-findings/current-findings-and-conclusions.md` and existing workspace reports by normalized "author + full title". Search snippets, DBLP, ordinary technical reports, master's theses, and external catalogs cannot substitute for official doctoral fields.

## MIT DSpace

This round's searches again returned MIT official records, including:

- [Huge networks, tiny faulty nodes](https://dspace.mit.edu/handle/1721.1/40506?show=full): Enoch Peserico, 2007, `Thesis (Ph. D.)`; already recorded as a strict new addition in workspace file `mit-dspace-oai-1990-2008-security-privacy-p2p-continuation-7.md`.
- [Scheduling algorithms for throughput maximization in data networks](https://dspace.mit.edu/handle/1721.1/40493?show=full): Andrew Brzezinski, 2007, `Thesis (Ph. D.)`; already recorded in the aforementioned existing continuation review report, duplicate.
- [Agent organization in the knowledge plane](https://dspace.mit.edu/handle/1721.1/44414?show=full): Ji Li, 2008, all four official fields are closed, but the main file already has a record with the same author and title, duplicate.
- [Storing and managing data in a distributed hash table](https://dspace.mit.edu/handle/1721.1/44711?show=full): Emil Sit, 2008, all four official fields are closed, but the main file already has a record with the same title, duplicate.
- [Integrity and access control in untrusted content distribution networks](https://dspace.mit.edu/handle/1721.1/34464?show=full): Kevin Edward Fu, 2005, the official record was already added in an existing MIT continuation review in the workspace, duplicate.
- [Interoperable internet-scale security framework for RFID networks](https://dspace.mit.edu/handle/1721.1/47741?show=full): search results show it as a 2009 record, outside the 1990–2008 window, not included.

**MIT strict new additions: 0.** This round found no new records that satisfy all four official fields, topic, and time window while not already appearing in the workspace.

## Stanford SearchWorks

This round continued verifying SearchWorks hits in the areas of security, privacy, and distributed/networked systems. For the known *Application-driven design of distributed smart camera networks* ([SearchWorks 7950625](https://searchworks.stanford.edu/view/7950625)), it is still not possible to simultaneously obtain the full author, a 1990–2008 year, and Ph.D. status from Stanford's official readable fields; it remains pending verification and is not promoted. Other title hits were all existing records, master's theses, datasets, or out-of-window records; for example, the previously verified PeerMix (Data/Dataset), Kiwi (M.S.), and 2017 *Topics in systems reliability* do not meet the threshold.

**Stanford strict new additions: 0.** The valid gap remains the missing official author/year/doctoral fields for `Application-driven design of distributed smart camera networks`; external catalogs cannot substitute.

## UW ResearchWorks

This round yielded no new target-topic doctoral records within the window whose four fields can be directly closed by UW ResearchWorks item/full pages or same-domain REST metadata. The status of existing entries remains unchanged: *Efficient and secure media delivery* (Justin Goshi, 2004) is complete but duplicates the main file; *Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality* (Chouchang Yang) has been closed via the official API as 2015, out of window; *Essays on Regulations in Peer-To-Peer Markets* (Agraj Gupta) has been closed as 2019, out of window. For the official entry point, see [UW 2008 Dissertations filter page](https://digital.lib.washington.edu/researchworks/handle/1773/4888/discover?rpp=10&filtertype_0=dateIssued&filtertype_1=dateIssued&filtertype_2=dateIssued&filter_relational_operator_1=equals&filter_relational_operator_0=equals&filter_2=%5B2000+TO+2021%5D&filter_1=%5B2000+TO+2009%5D&filter_relational_operator_2=equals&filter_0=2008).

**UW strict new additions: 0.**

## Final Result

| Repository | New Additions | Gaps/Pending Verification | Notes |
|---|---:|---|---|
| MIT DSpace | 0 | 0 (all hits in this round were duplicates or out of window) | Main file unchanged |
| Stanford SearchWorks | 0 | 1 | *Application-driven design of distributed smart camera networks* lacks the four-field official combination |
| UW ResearchWorks | 0 | 0 (prior candidates are duplicates or out of window) | Main file unchanged |

**Total: 0 new additions; empty return.** "Empty" refers only to the strict incremental yield of this round being empty, and does not claim that the full set of 1990–2008 doctoral dissertations across the three universities has been mathematically exhausted.
