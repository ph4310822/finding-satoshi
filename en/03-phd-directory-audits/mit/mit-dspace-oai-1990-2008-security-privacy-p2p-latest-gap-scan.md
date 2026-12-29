# MIT DSpace 1990–2008 Security/Privacy/Distributed/P2P Latest Gap Scan

## Strict Criteria

- Target repositories: MIT DSpace official entity pages, handle `?show=full` pages, and OAI-PMH `GetRecord`.
- Year: thesis year 1990–2008 (inclusive); upload/archiving dates are not substituted.
- Must close within the same official record: full author, full title, thesis year, and an explicit `Thesis (Ph.D.)` / `Thesis (Ph. D.)` field.
- Topics: security, privacy, cryptography, distributed systems, technical P2P, networked systems, or sensor networks; not mechanically included solely due to generic `network/system` keywords.
- Deduplicate by normalized "author + full title" first against `bitcoin-prehistory-findings/current-findings-and-conclusions.md`, and then against the full text of all existing MIT scan reports in the workspace.

## Round Result: Empty

After conducting a supplementary scan of MIT DSpace/OAI search hits and re-verifying existing "unresolved entities" in this round, **not a single new record was found that simultaneously satisfies the four required fields, topic threshold, and remains absent from the workspace after full-text deduplication**. Therefore, this round returns: **0 new additions; empty**.

## Closed Records Verified (None New in This Round)

| Author | Year | Title | Disposition |
|---|---:|---|---|
| David Paul Woodruff | 2007 | *Efficient and private distance approximation in the communication and streaming models* | Already included in `mit-dspace-oai-1990-2008-security-privacy-p2p-continuation-6.md`; not a new entry. [Official MIT Record](https://dspace.mit.edu/handle/1721.1/42243?show=full) |
| Enoch Peserico (Peserico Stecchini Negri de Salvi) | 2007 | *Huge networks, tiny faulty nodes* | Already included in `mit-dspace-oai-1990-2008-security-privacy-p2p-continuation-7.md`. [Official MIT Record](https://dspace.mit.edu/handle/1721.1/40506?show=full) |
| Seth Gilbert | 2007 | *Virtual infrastructure for wireless ad hoc networks* | Already included in continuation-7; a different title by the same author does not constitute a same-title duplicate, but this record itself already exists. [Official MIT Record](https://dspace.mit.edu/handle/1721.1/42228?show=full) |
| Andrew Brzezinski | 2007 | *Scheduling algorithms for throughput maximization in data networks* | Already included in continuation-7. [Official MIT Record](https://dspace.mit.edu/handle/1721.1/40493?show=full) |
| Michael Kaminsky | 2004 | *User authentication and remote execution across administrative domains* | Already included in `mit-dspace-oai-1990-2008-unresolved-candidates-review-2025.md`; topic is authentication/security/distributed systems. [MIT Entity Page](https://dspace.mit.edu/entities/publication/fc75a492-7c93-4074-a521-6783620a08e6); [OAI GetRecord](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F28722) |
| Ajay A. Deshpande | 2008 | *Coverage problems in mobile sensing* | Already included in continuation-4; distributed sensor networks. [Official MIT Record](https://dspace.mit.edu/handle/1721.1/46485?show=full) |
| Kevin Edward Fu | 2005 | *...* | Already included in continuation-2; not returned again. |
| Whay Sing Lee | 1999 | *...* | Already included in followup; not returned again. |
| Roberto De Prisco | 2000 | *...* | Already included in followup; not returned again. |

## Explicitly Excluded Unresolved Entities

- **Joshua J. Stults — *Low power ad-hoc network for ground to air communication***: official field is `Thesis (S.B. and M.Eng.)`, not Ph.D.
- **Siddhartha Goyal — *A service discovery framework for a peer-to-peer network***: M.Eng., excluded.
- **Justin Michael Schmidt — *A framework for peer-to-peer applications***: M.Eng., excluded.
- **James E. Youll — *Peer to peer transactions in agent-mediated electronic commerce***: S.M., excluded.
- **Fang Zhao — *Distributed control of coded networks***: 2010, outside window.
- **David Andrew Schultz — *Decentralized information flow control for databases***: 2012, outside window.
- **Guy Zyskind — *Secure Computation in Decentralized Systems***: 2024, outside window.
- **You Zhou — *Computing network coordinates in the presence of Byzantine faults***: M.Eng., excluded.

## Boundary Notes

- Among the search results, [Evolutionary approaches toward practical network coding](https://dspace.mit.edu/handle/1721.1/45876?show=full), [Spectral anonymization of data](https://dspace.mit.edu/handle/1721.1/42055?show=full), and [Agent organization in the knowledge plane](https://dspace.mit.edu/handle/1721.1/44414?show=full) already appear in the main file or existing MIT reports and cannot be treated as new additions.
- The "empty" result in this report refers to an incremental gap relative to the current workspace main file and existing reports; it does not claim that the full set of MIT DSpace 1990–2008 Ph.D. theses has been mathematically exhausted.
