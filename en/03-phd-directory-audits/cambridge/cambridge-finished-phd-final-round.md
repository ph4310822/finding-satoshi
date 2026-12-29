# Cambridge finished-PhD index: Final Deduplication Round for Strict Target Topics

## Criteria

- Official source: [Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/). Uses the `author`, `title`, and `submitted` fields provided directly on the page; the year is taken from the `submitted` year.
- Window: 1990–2008 (inclusive). Targets: security, cryptography, access control, privacy, distributed systems, or P2P.
- Deduplication: After case-folding, HTML-entity decoding, and normalizing consecutive whitespace for authors and titles, compared against the full text of the main file [`bitcoin-prehistory-findings/current-findings-and-conclusions.md`](../../01-profile-and-synthesis/bitcoin-prehistory-findings/current-findings-and-conclusions.md); also cross-checked existing Cambridge round reports to avoid misclassifying "already listed in a report but not yet integrated into the main file" as a new finding.

## Conclusion: No Safe Additions for Strict Target Topics

In the Cambridge 1990–2008 directory, the directly relevant records filtered out in the previous round (security, cryptographic hardware, security protocols, access control, distributed trust, worm defense, etc.) already appear in the main file's formal table. After checking each of the 73 candidates in `cambridge-finished-phd-continuation.md` one by one by author + title, only the following 2 entries were still not found in the main file; however, they are merely systems/communications-adjacent items, and their titles cannot directly support a security, cryptography, access control, privacy, or P2P determination, so they are not promoted to target-topic additions.

| submitted | author | official title | Determination | Official Source |
|---|---|---|---|---|
| 2001-04-01 | Timothy L Harris | *Extensible virtual machines* | **Boundary / Excluded**: Virtual machine systems software; the title has no specific orientation toward security, access control, privacy, distributed systems, or P2P. | [Cambridge index#12](https://www.cl.cam.ac.uk/lists/phd/#12) |
| 1997-08-01 | Xiaobao Chen | *An end-to-end communication support architecture for multi-service applications* | **Boundary / Excluded**: End-to-end communication architecture; may belong to networking/systems adjacency, but the title is insufficient to infer a distributed, P2P, or security topic. | [Cambridge index#11](https://www.cl.cam.ac.uk/lists/phd/#11) |

## Deduplication and Gaps

- Neither of the 2 entries above was found as a normalized same-author + same-title combination in the main file, making them "unintegrated directory records"; however, per the user-specified narrow topics, they should remain boundary candidates rather than being forced into the security/P2P main table.
- This round found no Cambridge records that can be safely added and that could directly prove Bitcoin, P2P implementation attribution, or specific author identity links solely from official finished-PhD directory fields.
- The evidence level is B (official directory fields), proving only author, title, and submission date; it does not prove full-text thesis content, cryptographic depth, implementation experience, or identity relationships.

## Continued Gap-Check Review (Full-Text Deduplication)

Re-fetched the live Cambridge official index and reviewed it under the three fields `author/title/submitted`, the 1990–2008 window, and the security/cryptography/trust/distributed/network-protocol criteria; after normalized deduplication against the full text of the main file and existing reports, **0 additions, gap**. Newly retrieved unintegrated boundary items that are not included in the narrow-topic main table are: Atif Alvi (2008, *Controlling pervasive domains with ontologies and rules*, official anchor `#aa396`) and Sofiane Naci (2008, *Controlling prevasive domains with ontologies and rules*, official anchor `#sn307`). Both are ontology/rule control titles, and a specialized topic in security, cryptography, trust, distributed systems, or network protocols cannot be inferred solely from directory fields.
