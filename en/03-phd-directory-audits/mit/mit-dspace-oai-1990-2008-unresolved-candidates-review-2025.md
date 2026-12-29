# MIT DSpace Unresolved Candidates Re-verification: Official Entity Page/OAI Four-Field Closure and Full-Text Deduplication

## Criteria

Re-verify the MIT DSpace unresolved candidates in existing workspace reports. Only records where the official MIT DSpace entity page or official OAI-PMH `GetRecord` simultaneously provides full author, full title, thesis year within 1990–2008 (inclusive), and an explicit `Thesis (Ph.D.)`/`Thesis (Ph. D.)` field are accepted; they are then deduplicated against the full text of the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` (as well as existing reports) by normalized author + title. Regular papers, M.Eng./S.M. theses, and out-of-window records are not promoted.

Official OAI endpoint format: `https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=...`

## New Additions After Deduplication

### Michael Kaminsky — 2004 — *User authentication and remote execution across administrative domains*

- **Author**: MIT OAI `dc:creator`: `Kaminsky, Michael, 1976-`.
- **Full Title**: OAI `dc:title`: `User authentication and remote execution across administrative domains`.
- **Year**: The OAI doctoral description explicitly states `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2004.`, with `dc:date` `2004`.
- **Doctoral Field**: The same official OAI record also provides `dc:description`: `Ph.D.`.
- **Topic**: The abstract explicitly covers user authentication across administrative domains, a new authentication service, remote login/execution, and authorization and security in network file systems, falling in the network security/authentication/distributed systems adjacency.
- **Official Evidence**: [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/fc75a492-7c93-4074-a521-6783620a08e6); [MIT OAI GetRecord (handle 1721.1/28722)](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F28722); [MIT handle](https://dspace.mit.edu/handle/1721.1/28722?show=full).
- **Deduplication Conclusion**: No record matching Michael Kaminsky + this full title was found in the full text of the main file or existing MIT reports in the workspace; therefore, this is **1 strictly new addition** in this round. Only doctoral facts and technical topics are reported; no identity relationship is inferred.

## Closed but Duplicate / Excluded Items

| Candidate | Official OAI Direct Fields | Disposition |
|---|---|---|
| *Mostly-static decentralized information flow control* | [OAI (1721.1/16717)](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F16717): Andrew C. Myers; `Thesis (Ph.D.)...1999`; `Ph.D.` | All four fields are closed, but the main file already contains Andrew C. Myers, 1999, and this title (around line 1528 of the main file); **duplicate, not added**. |
| *Low power ad-hoc network for ground to air communication* | [OAI (1721.1/86501)](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F86501): Joshua J. Stults; `Thesis (S.B. and M.Eng.)...2000`; `M.Eng.` | Year and author are closed, but it is explicitly **M.Eng., not Ph.D.**; excluded. Entity page: [MIT](https://dspace.mit.edu/entities/publication/0639d197-7c39-480a-84c7-89c720991239). |
| *Distributed control of coded networks* | [OAI (1721.1/57776)](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F57776): Fang Zhao; `Thesis (Ph. D.)...2010` | Explicit Ph.D., but **2010 falls outside the 1990–2008 window**; excluded. Entity page: [MIT](https://dspace.mit.edu/entities/publication/1aee2211-c2fc-4d38-95c4-6b15d32c86c1). |
| *Decentralized information flow control for databases* | [OAI (1721.1/78363)](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F78363): David Andrew Schultz; `Thesis (Ph. D.)...2012` | Explicit Ph.D., but **2012 is outside the window**; excluded. Entity page: [MIT](https://dspace.mit.edu/entities/publication/8f2be7dc-e0ee-4452-8a2b-25dae289e5f0). |
| *Secure Computation in Decentralized Systems* | [MIT Entity Page](https://dspace.mit.edu/entities/publication/4de5ec4b-7c79-47f4-9a88-a4b00b21e725); visible doctoral field and date on OAI is 2024 | **2024 is outside the window**; excluded. It cannot be counted in the historical window merely because the title mentions decentralized/secure. |

## Explicit Gaps That Still Do Not Form New Additions

- In this round, entity page titles themselves were not treated as doctoral evidence; candidates for which an in-window OAI four-field combination cannot be obtained are not promoted.
- The "0 strictly new MIT additions" conclusion in existing reports needs updating: at least Michael Kaminsky should be changed from "pending verification" to **1 deduplicated new addition**; Andrew C. Myers changed to "closed but duplicate"; Joshua J. Stults changed to excluded as M.Eng.; Fang Zhao, David Andrew Schultz, and Guy Zyskind are all excluded as outside the window.
- This report does not modify the main file; the new entry is written only to this standalone report for the parent agent to decide whether to incorporate it into the main file.
