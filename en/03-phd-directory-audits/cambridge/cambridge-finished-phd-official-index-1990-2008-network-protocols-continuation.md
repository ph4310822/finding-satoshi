# Cambridge finished-PhD Official Index Continuation Verification (1990–2008): Full-Text Deduplication for Network Protocols / Distributed Systems / Security / Privacy

## Scope

- Official source: [Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/). In this round, the official HTML was re-fetched, extracting `author`, `title`, `submitted`, and the row anchor from the same row.
- Time window: final `submitted` date year 1990–2008 (inclusive). Topic screening: network protocols, network/communication systems, distributed systems, P2P/overlay, cryptography/security/privacy/trust/access control, and direct systems adjacencies.
- Deduplication: HTML/Unicode decoding, case folding, whitespace collapsing, and punctuation normalization were applied to authors and full titles; full-text comparison was performed first against the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md`, and then against all Markdown files across the workspace to avoid re-returning records already present in existing Cambridge reports.

## Results: 1 New Entry

In this round, 873 rows were parsed from the official page, and records whose final `submitted` date fell within 1990–2008 were screened row by row. Neither the full text of the main file nor existing working reports contained the following author + full title combination:

| submitted | Author | Official Full Title | Topic Assessment | Official Evidence |
|---|---|---|---|---|
| 1993-05-27 | **J Matthew S Doar** | *Multicast In The Asynchronous Transfer Mode Environment* | Multicast and ATM network environment; direct hit for network communications / network protocols. Based on title alone, not extrapolated to security or P2P. | [Cambridge finished-PhD index#jmsd1](https://www.cl.cam.ac.uk/lists/phd/#jmsd1) |

The author, title, and `submitted` date for this entry all come from the same row of the official Cambridge index (Evidence Level B). This report does not modify the main file; if integration is needed, this row should be added to the Cambridge section of the main file while preserving the official anchor.

## Excluded Near-Hits

- Arasnath Kimis — *Generic event services middleware* (2004): already appeared in the existing Cambridge strict continuation audit report; furthermore, the title's topic is relatively broad.
- Reuben R Thomas — *Mite: a basis for ubiquitous virtual machines* (2001): already appeared in the existing Cambridge strict continuation audit report; belongs to virtual machine adjacency and cannot be promoted to target-topic core based on title alone.
- Gavin John Stark — *Stream handling in multimedia communication systems* (1997): already covered in existing Cambridge reports / the main file; not returned as a duplicate.
- Xiaofeng Jiang — *Multipoint digital video communications* (1992): already appeared in the existing new-round Cambridge report and summary; not returned as a duplicate.
- All other hits in security, privacy, trust, access control, distributed systems, P2P, network protocols, etc., already appeared in the full text of the main file or existing Cambridge reports, and were not returned repeatedly.

## Conclusion

**1 new; 0 blank.** Here "new" denotes the increment relative to the full text of the current main file and existing workspace reports; the Cambridge official index proves only the directory author, title, and submission date, and does not prove the full text of the dissertation, implementation experience, Bitcoin connection, or author identity linkage.
