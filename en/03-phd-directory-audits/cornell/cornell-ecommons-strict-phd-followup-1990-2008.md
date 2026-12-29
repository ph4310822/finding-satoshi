# Cornell eCommons Official Record Follow-up Audit: Security, Privacy, Distributed Systems/P2P (1990–2008)

## Strict Criteria

Only records for which official Cornell eCommons entries or the dissertation title page can directly close all four fields are accepted: full author, full title, year within 1990–2008 (inclusive), and an explicit `Ph.D.` / `PhD` / doctoral dissertation degree field. The topic must directly belong to security, privacy, cryptography, distributed systems, or technical P2P. Deduplicate against all Markdown files in the workspace (especially `bitcoin-prehistory-findings/current-findings-and-conclusions.md`) by normalized author + full title; the broad dc.type `dissertation or thesis` is not equivalent to an explicit Ph.D.

## Official Cornell Entries Directly Retrieved in This Round

### 1. A Security Architecture for Fault-Tolerant Systems

- Author: **Michael K. Reiter**
- Year: **1993-07**
- Topic: Security architecture, fault-tolerant systems, security and availability in distributed systems; topic matches.
- Official entry: [Cornell eCommons](https://ecommons.cornell.edu/items/1f23becc-9e3a-4724-a9b5-01fd984c09e6/full)
- Key fields: The page directly displays `citation_author = Reiter, Michael K.` and `citation_publication_date = 1993-07`, but `dc.type = technical report`. No `Ph.D.`/`PhD`/doctoral dissertation degree field was obtained from this official entry in this round.
- **Determination: Exclude.** Neither `thesis`/security topic in the title nor researcher status can be automatically upgraded to a doctoral dissertation.

### 2. Defining and Enforcing Privacy in Data Sharing

- Author: **Ashwin Kumar VenkataNaga Machanavajjhala**
- Year: **2008-07-31**
- Topic: Privacy, anonymized data publishing, data sharing access control; topic matches.
- Official entry: [Cornell eCommons](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)
- Key fields: The official page directly displays the author, date, and `dc.type = dissertation or thesis`, and the abstract explicitly refers to it as a dissertation; however, the public entry still lacks an independent, explicit `Ph.D.`/`PhD`/degree field, and downloading the dissertation PDF triggers AWS WAF in this environment, making title-page verification impossible.
- **Determination: Pending verification; do not add.** This author + title already appears in existing Cornell follow-up audit records and the unresolved section of the main file; even if the doctoral title page is supplemented later, full-text deduplication against the main file must be performed first.

### 3. Substrate Support for Peer-to-Peer Applications

- Author: **Vivek Vishnumurthy**
- Year: **2008-08-13**
- Topic: P2P applications, load balancing and proximity discovery in unstructured P2P networks; topic matches.
- Official entry: [Cornell eCommons](https://ecommons.cornell.edu/entities/publication/637c3486-13fa-498c-8e10-af000202fcf1/full)
- Key fields: The official page directly displays the author, date, and `dc.type = dissertation or thesis`; there is no independent, explicit `Ph.D.`/`PhD`/degree field.
- **Determination: Pending verification; do not add.** Existing main file / follow-up audit records already contain this author + title and it cannot be returned again.

### 4. Techniques for increasing reliability and scalability of live streaming systems

- Author: **Maya Haridasan**
- Year: **2008-06-23**
- Topic: Reliability, scalability, live streaming systems; belongs to an adjacent distributed/networked systems area.
- Official entry: [Cornell eCommons](https://ecommons.cornell.edu/entities/publication/99abd82b-64bb-406c-b09a-7c95417ec247/full)
- Key fields: The official page directly displays the author, date, and `dc.type = dissertation or thesis`; public metadata in this round does not directly display a `Ph.D.`/`PhD`/degree field, and the title itself does not directly prove security, privacy, or technical P2P.
- **Determination: Do not upgrade; do not add.** It both lacks an explicit Ph.D. degree field and is only adjacent to distributed/networked systems, so it cannot be forced into the narrow topic scope.

### 5. Herbivore: A Scalable and Efficient Protocol for Anonymous Communication

- Author: **Sharad Goel, Mark Robson, Milo Polte, Emin Sirer**
- Year: **2003-01-28**
- Topic: Anonymous communication / P2P protocol; topic matches.
- Official entry: [Cornell eCommons](https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full)
- Key fields: The page directly lists the four authors and date, but `dc.type = technical report`.
- **Determination: Exclude.** This is a technical report, not a doctoral dissertation; Ph.D. status cannot be inferred backward from an anonymous communication title.

## Deduplication Results and Return

- After full-text verification by author + full title against the main file and existing follow-up audit reports in the workspace, no entry was found that simultaneously satisfies: official Cornell record, 1990–2008, target narrow topic, explicit Ph.D./degree field, and not yet included in the main file.
- **Strict additions: 0.**
- **Main file unmodified; this round returns empty.**
- Remaining actionable verification gaps: the dissertation title page / formal degree record for Machanavajjhala, and the dissertation title page / formal degree record for Vishnumurthy. `dissertation or thesis` in Cornell metadata cannot substitute for an explicit Ph.D. field.
