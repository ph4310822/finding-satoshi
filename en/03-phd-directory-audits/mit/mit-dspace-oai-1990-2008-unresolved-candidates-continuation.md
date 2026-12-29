# MIT DSpace Official Entity Pages/OAI: 1990–2008 Security, Cryptography, Privacy, and Distributed/P2P Unresolved Candidates Follow-Up Verification (Full-Text Deduplication)

## Strict Criteria

Continue examining MIT DSpace official entity pages and the new OAI-PMH endpoint (`https://dspace.mit.edu/server/oai/request`). The time window is **1990–2008 (inclusive)**; include only entries where official records directly close all four fields: full author, full title, year, and explicit doctoral status (`Thesis (Ph.D.)` / `Thesis (Ph. D.)` / equivalent Ph.D. field). The topic must directly belong to cryptography, security, privacy, distributed systems, or technical P2P/networking systems. Candidates are then deduplicated against the **full text** of the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` by normalized author + full title; search results, regular papers, M.Eng./S.M. theses, or records missing a doctoral field are not promoted.

## Verification Results for This Round: 0 Strictly New Additions

| Unresolved / Newly Retrieved Candidate | Official Endpoint | Strict Disposition |
|---|---|---|
| *Mostly-static decentralized information flow control* | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/16693d4e-72bd-4651-87a9-887917863a01) | The title is topically relevant, but publicly readable results in this round did not simultaneously close a full author not already in the main file, a 1990–2008 year, and a Ph.D. field; not promoted. |
| *User authentication and remote execution across administrative domains* | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/fc75a492-7c93-4074-a521-6783620a08e6) | Relevant to security/authentication, but kept pending verification until a stable official four-field combination is obtained; doctoral status is not inferred from the title or search snippets. |
| *Low power ad-hoc network for ground to air communication* | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/0639d197-7c39-480a-84c7-89c720991239) | Relevant to networking; full author, year, Ph.D. field, and main-file deduplication key were not closed in this round; not added. |
| *Distributed control of coded networks* | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/1aee2211-c2fc-4d38-95c4-6b15d32c86c1) | Hit in distributed/networking area, but current evidence is insufficient to confirm all four hard fields simultaneously; not promoted. |
| *Secure Computation in Decentralized Systems* | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/4de5ec4b-7c79-47f4-9a88-a4b00b21e725) | Relevant to security/decentralized systems; an official direct doctoral field and complete in-window field combination were not obtained; kept pending verification. |
| *Decentralized information flow control for databases* | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/8f2be7dc-e0ee-4452-8a2b-25dae289e5f0) | Relevant to information-flow security/databases, but cannot be promoted to a new Ph.D. record solely from the entity page title. |

## Deduplication Conclusions Against the Main File and Prior Rounds

- The main file already covers previously closed MIT Ph.D. records, including Foner, Kevin Edward Fu, George J. Lee, Emil Sit, Thomas A. Lasko, Maxwell N. Krohn, Stanisław Jarecki, Tingting Mao, etc.; not returned again in this round.
- P2P titles already explicitly excluded in prior rounds (Goyal, Schmidt, Youll) remain M.Eng./M.Eng./S.M. respectively and are not promoted upon re-retrieval.
- None of the newly matched/unresolved entity pages in this round simultaneously closed "author + full title + 1990–2008 year + explicit Ph.D." in currently stably readable official evidence; therefore, none are written to the main file, and title relevance is not treated as a degree fact.

## Conclusion

**MIT DSpace/OAI strictly new additions in this round: 0; gap returned.**

The remaining structural pending-verification gap is: to proceed with the entity pages above, each item must individually obtain `dc.creator`, `dc.title`, year, and `dc.description`/degree doctoral fields from MIT OAI `GetRecord` or full entity-page metadata; until all four fields and full-text deduplication are simultaneously closed, none enter the additions table.
