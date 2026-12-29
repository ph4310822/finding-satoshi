# Cambridge Finished-PhD Official Index: Gap-Filling for Security, Trust, Distributed Systems, Protocols, and Networking Records (1990–2008)

## Conclusion: 11 New Additions Found, Plus Borderline Gaps

This round re-downloaded and parsed the official [List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/) from the Cambridge Department of Computer Science and Technology, filtering by the year of the `submitted` field for **1990–2008 (inclusive)**. Author + full title pairs then underwent HTML entity decoding, case folding, and punctuation/whitespace normalization, and were deduplicated across the full text of all Markdown reports in the workspace (including `bitcoin-prehistory-findings/current-findings-and-conclusions.md` and existing Cambridge reports). Because the check was not limited to the main file alone, entries already appearing in any existing audit report were also excluded.

After strict topic screening, the following 11 entries had no matching author + title combination anywhere in the full-text corpus and are therefore new additions for this round:

| submitted | official author | official title | Topic Assessment | Official Record |
|---|---|---|---|---|
| 2008-07-04 | **Shishir Nagaraja** | *Robust covert network topologies* | Anonymity/covert network topologies; core security-networking match | [Cambridge index#sn275](https://www.cl.cam.ac.uk/lists/phd/#sn275) |
| 2008-03-03 | **Gerhard Hancke** | *Security of proximity identification systems* | Proximity identification system security; security/authentication focus | [Cambridge index#gh275](https://www.cl.cam.ac.uk/lists/phd/#gh275) |
| 2006-08-07 | **Christian Kreibich** | *Structural traffic analysis for network security monitoring* | Network security monitoring, traffic structure analysis | [Cambridge index#cpk25](https://www.cl.cam.ac.uk/lists/phd/#cpk25) |
| 2006-05-30 | **Boris Dragovic** | *CASPEr: containment-aware security for pervasive computing environments* | Pervasive computing environment security, isolation/containment | [Cambridge index#bd240](https://www.cl.cam.ac.uk/lists/phd/#bd240) |
| 2003-09-30 | **Pablo Arrighi** | *Representations of quantum operations with applications to quantum cryptography* | Quantum operations and quantum cryptography | [Cambridge index#pja35](https://www.cl.cam.ac.uk/lists/phd/#pja35) |
| 2002-01-25 | **Susan Pancho** | *Contributions of formal security proofs* | Formal security proofs | [Cambridge index#sp261](https://www.cl.cam.ac.uk/lists/phd/#sp261) |
| 2001-01-02 | **Francesco Stajano** | *Security for ubiquitous computing* | Ubiquitous computing security | [Cambridge index#fms27](https://www.cl.cam.ac.uk/lists/phd/#fms27) |
| 2000-12-07 | **Paul B Menage** | *Resource control of untrusted code in an open programmable network* | Untrusted code, open programmable networks, resource control | [Cambridge index#pbm1001](https://www.cl.cam.ac.uk/lists/phd/#pbm1001) |
| 2000-01-01 | **Jong-Hyeon Lee** | *Designing a reliable publishing framework* | Reliable publishing framework; distributed/networked service infrastructure | [Cambridge index#jhl21](https://www.cl.cam.ac.uk/lists/phd/#jhl21) |
| 1996-04-01 | **Scarlet Schwiderski** | *Monitoring the behaviour of distributed systems* | Distributed systems behavior monitoring | [Cambridge index#sces1](https://www.cl.cam.ac.uk/lists/phd/#sces1) |
| 1994-10-01 | **David M Evers** | *Distributed Computing With Objects* | Distributed object computing | [Cambridge index#dme10](https://www.cl.cam.ac.uk/lists/phd/#dme10) |

## Deduplication and Exclusions

- The review covered all records parsed from the official page (381 `submitted` rows within the window; the page also includes subsequent approval dates for some of the same authors/titles). The same record is not double-counted due to an `approved` date.
- Names that had appeared in earlier reports, such as **Paul B Menage** and **David M Evers**, were re-checked by full author + title; the combinations in the table above did not appear anywhere in the workspace full text and were therefore retained. A name merely appearing in an exclusion note of an older report does not mean the author + title record has already been covered.
- Records matching by title keywords whose topics are overly broad, or that already appeared in existing reports, were not counted as new additions—for example, *A new approach to Internet banking*, *Networks and disputes*, *Effective network complexity*, *Security for online games*, *Low power radio networking*, *Protocol aspects of mobile radio networks*, etc.
- These 11 entries represent Cambridge directory-level increments: the official page directly supports the author, title, and `submitted` date (Evidence Tier B); this does not constitute full-text thesis title-page evidence, nor does it prove any Bitcoin connection, authorship, or specific implementation experience.

## Uncovered Gaps in Security/Trust/Distributed Systems/Protocols/Networking

After strict full-text deduplication by "author + full title," **no further strong-topic entries were found that can be safely added** in this round; the remaining matches are primarily borderline titles or items requiring a thesis page/abstract to assess, which cannot be mechanically included:

- *A new approach to Internet banking* (Matthew Johnson, 2008): online financial application; the title alone is insufficient to establish a computer security focus;
- *Security for online games* (Jianxin Yan, 2004): explicit security keyword, but currently only a directory title exists; a thesis abstract is needed to confirm the technical scope;
- *Monitoring the behaviour of distributed systems* (Scarlet Schwiderski, 1996) and *Distributed Computing With Objects* (David M Evers, 1994), although added as new directory records in this round, still only have the three directory fields and require full text/thesis pages to supply technical details;
- *Extensions to coloured Petri Nets and their application to protocols* (Jonathan Billington, 1990) is formal-protocol-adjacent, but the title does not specify network/security protocols, so it is retained as borderline rather than counted among the 11 core additions.

Accordingly, this round returns: **11 new additions; 0 strict strong-topic gaps (several borderline items pending verification)**.
