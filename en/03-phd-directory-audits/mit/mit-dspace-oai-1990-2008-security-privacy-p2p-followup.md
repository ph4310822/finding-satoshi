# MIT DSpace/OAI 1990–2008 Follow-up Audit: Security, Privacy, Cryptography, and Distributed/P2P

## Search and Deduplication Criteria

- Time window: 1990–2008 (inclusive).
- Retain only records where the author, full title, year, and `Thesis (Ph.D.)`/doctoral attribute can be read directly from the official MIT DSpace entity page.
- Topics are restricted to security, privacy, cryptography/protected messaging, distributed systems, or P2P; general AI, networking, or master's-level records are not promoted to target records.
- After normalizing author + title, compare against the **full text** of `bitcoin-prehistory-findings/current-findings-and-conclusions.md` in the workspace; deduplicate against the entire main file, not merely existing tables.

## Strictly New Additions

| Author | Year | Official Full Title | Topic Determination | Official MIT Record |
|---|---:|---|---|---|
| **Whay Sing Lee** | **1999** | *Mechanisms for efficient, protected messaging* | **Direct: protected messaging / secure communication mechanisms**. The title explicitly points to protected messaging, falling under secure communication; it is not overstated as a dedicated treatise on cryptography. | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/ee9f7850-5247-4d47-8e2e-e421b1330978); official page fields show `citation_author=Lee, Whay Sing, 1967-`, `citation_publication_date=1999`, and the degree note is `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 1999.` |
| **Roberto De Prisco** | **2000** | *On building blocks for distributed systems* | **Direct: building blocks for distributed systems**. Belongs to foundational distributed systems research; the title itself does not establish P2P, privacy, or cryptography. | [MIT DSpace Entity Page](https://dspace.mit.edu/entities/publication/c8325c1e-beea-4589-8c32-e800e533e21c); [Official MIT Detail Page](https://dspace.mit.edu/handle/1721.1/149909?show=full); official page fields show `citation_author=De Prisco, Roberto`, `dateCreated=2000`, and the degree note is `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, February 2000.` |

### Deduplication Verification

- The author + title combination **Whay Sing Lee + *Mechanisms for efficient, protected messaging*** was not found in the full text of the main file; therefore, it is a new addition.
- The author + title combination **Roberto De Prisco + *On building blocks for distributed systems*** was not found in the full text of the main file; therefore, it is a new addition.
- Neither entry relies on search snippets or DBLP alone as doctoral evidence; determination is grounded in the author, year, and `Thesis (Ph.D.)` fields on the official MIT DSpace entity page.

## Hits That Are Not New Additions

| Entry | Result |
|---|---|
| Leonard Newton Foner, 1999, *Political artifacts and personal privacy: the Yenta multi-agent distributed matchmaking system* | **Duplicate**. An MIT DSpace record already exists at line 1359 of the main file; the official entity page is [Foner/Yenta](https://dspace.mit.edu/entities/publication/cb46a4cf-3ba0-447b-bf12-c0ddb3a22a9f). |
| Andrew C. Myers, 1999, *Mostly-static decentralized information flow control* | **Duplicate**. A record already exists at line 1528 of the main file; the official entity page is [Myers](https://dspace.mit.edu/entities/publication/16693d4e-72bd-4651-87a9-887917863a01). |
| Emil Sit, 2008, *Storing and Managing Data in a Distributed Hash Table* | **Duplicate**. Already recorded in a previous MIT follow-up audit; official entry: [MIT DSpace](https://dspace.mit.edu/handle/1721.1/44711?show=full). |
| Thomas A. Lasko, *Spectral anonymization of data* | **Duplicate**. A privacy record already exists in the main file; official entry: [MIT DSpace](https://dspace.mit.edu/handle/1721.1/42055?show=full). |

## Gaps and Boundaries in This Round

1. The doctoral collection entry point in MIT DSpace can serve as the official master entry point for continued scanning: [Theses by Department](https://dspace.mit.edu/handle/1721.1/131022).
2. Title matches cannot substitute for degree fields: S.M./M.Eng. theses, technical reports, conference papers, and records with only an MIT research affiliation continue to be excluded.
3. No clear P2P/anonymous-network Ph.D. entries that could be safely added under the official four-field and full-text deduplication criteria were found in this round; additions are concentrated in **protected messaging** and **distributed systems foundations**.
4. "Full-text main-file deduplication" results: **2** strictly new additions in this round; **4** confirmed duplicates; candidates missing required fields were not counted as new additions.

## Conclusion

This MIT DSpace/OAI 1990–2008 round adds **2** new entries: Whay Sing Lee (1999, protected messaging) and Roberto De Prisco (2000, distributed systems). These two fill the previous gaps where "Lee's year/degree was not fully confirmed, and De Prisco only had a DBLP Ph.D. record"; Foner, Myers, Sit, and Lasko are already present in the main file or prior follow-up audits and are excluded as duplicates.
