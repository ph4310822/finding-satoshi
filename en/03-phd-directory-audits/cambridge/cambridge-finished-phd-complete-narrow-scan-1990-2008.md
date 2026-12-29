# Cambridge finished-PhD Official Index (1990–2008) Complete Narrow-Topic Scan: Deduplicated by Master File Author + Full Title

## Scope and Review Date

- Official source: [University of Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/). In this round, the official HTML was re-downloaded and the `author`, `title`, and `submitted/approved` fields of each record were read line by line.
- Time window: `submitted` year **1990–2008 (inclusive)**; a total of **374** in-window records were parsed from the official page.
- Narrow topics: security, cryptography/cryptographic protocols, privacy/anonymity, trust/access control, untrusted code, distributed systems, P2P/overlay, network protocols/routing/networked systems, and directly related verification/concurrency infrastructure. Generic systems/communications items whose titles alone do not clearly fall within the above scope are not promoted.
- Deduplication: authors and **full official titles** underwent HTML/Unicode decoding, case folding, and normalization of consecutive whitespace and punctuation, and were compared against the full text of the `bitcoin-prehistory-findings/current-findings-and-conclusions.md` master file and the full text of existing audit reports in the workspace. Records whose author + full title already appear in the master file are not returned again.

## Conclusion

**Strict additions: 0 records.** After a complete scan of the 374 in-window records in the official index in this round, all narrow-topic matches already appear in the master file or existing Cambridge reports; no omissions eligible for addition under "master file author + full title" were found.

This is not a mathematical assertion that "all Cambridge 1990–2008 Ph.D. titles have been proven to have zero omissions," but rather that the increment relative to the full text of the current master file and workspace reports is empty. The Cambridge index directly proves the author, title, and date fields (directory evidence B); it does not automatically prove dissertation full text, abstracts, Bitcoin/P2P implementation experience, or identity attribution.

## Key Boundary Review

The following remain boundary items that are prone to accidental inclusion during scanning, but should not be added under the narrow-topic criteria (and are already recorded in the workspace):

- **Timothy L Harris** — *Extensible virtual machines* (2001): virtual machine systems software; the title is insufficient to infer a security, distributed systems, or P2P focus.
- **Xiaobao Chen** — *An end-to-end communication support architecture for multi-service applications* (1997): communications architecture adjacency, but the title is insufficient to infer the target narrow topics.
- **Atif Alvi** — *Controlling pervasive domains with ontologies and rules* (2008) and **Sofiane Naci** — *Controlling prevasive domains with ontologies and rules* (2008): ontology/rule-based control titles; cannot be promoted to security, trust, or distributed systems topics based solely on directory fields.

## Review Notes

The official page directly fetched in this round still contains 374 records with `submitted` years in 1990–2008. Initial screening on title keywords such as security/cryptography/privacy/trust/access control/distributed/P2P/network/protocol/routing/communication/storage/verification, followed by cross-deduplication of normalized author + full title against the full text of the master file and existing reports, produced no new strict narrow-topic combinations. Therefore, no modifications to the master file are needed.
