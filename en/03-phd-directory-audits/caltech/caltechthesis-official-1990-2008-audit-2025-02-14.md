# CaltechTHESIS Official Doctoral Record Continuation Audit (1990–2008): Strict Deduplication Results

> This file is a new, independent CaltechTHESIS audit record; the master file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` is not modified.

## Audit Scope and Hard Thresholds

- Checked the official annual indexes of the Caltech Library CaltechTHESIS for **1990–2008 (inclusive)**. The workspace already contains official annual HTML files: `caltech-1990.html`–`caltech-1992.html`, `caltech-1994.html`–`caltech-2008.html`; 1993 was verified directly against the official page: <https://thesis.caltech.edu/view/year/1993.html>.
- Accepted only records for which the official annual page explicitly provides all of the following together: **full author, full title, year, `Dissertation (Ph.D.)`**.
- Topics are restricted to security, privacy, cryptography, distributed systems, networks/protocols, technical P2P, and direct adjacencies in software/computer systems. Matches occurring solely because a title contains `system`, `computer`, `network`, `parallel`, `communication`, or `fault` are not automatically promoted to target topics.
- Compared candidates against the full text of the master file by "normalized author + full title" (case-folding, collapsing consecutive whitespace; also checking official eprint URLs), and cross-checked against the full text of existing Caltech reports:
  - `bitcoin-prehistory-findings/current-findings-and-conclusions.md`
  - `caltechthesis-continuation.md`
  - `caltechthesis-new-round.md`
  - `caltechthesis-continuation-audit-1990-2008.md`
  - `caltechthesis-strict-continuation-2.md`
  - `caltechthesis-final-gap-audit.md`
  - `oxford-caltech-1990-2008-gap-records.md`
- Master's, Engineer's, and Senior theses, records missing a doctoral field, and records of a merely general paper/technical report nature are all excluded.

## Result: Strictly 0 New Entries (Explicit Null)

No record was found in this round that simultaneously satisfies all of the following conditions:

1. Explicitly labeled `Dissertation (Ph.D.)` on the official Caltech page;
2. Year within 1990–2008;
3. Author, full title, year, and official URL can be extracted in full;
4. Title is related to security, privacy, distributed systems, networks/protocols, technical P2P, or direct computer systems adjacencies;
5. Does not duplicate any entry in the full text of the master file or existing Caltech audit reports by normalized author + full title.

**Final increment: 0 entries. The master file was not modified.**

"Null" here indicates only that the net additions after strict deduplication in this round are empty; it does not claim that the full set of relevant doctoral dissertations in CaltechTHESIS 1990–2008 has been mathematically exhausted.

## Official Records Re-verified but Not Re-returned as Duplicates

All of the following records can be verified from official annual pages or official eprint entry points, but their author + full title already appear in the master file or existing audits:

- **Mortada Mehyar (2007)** — *Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*, `Dissertation (Ph.D.)`, <https://thesis.caltech.edu/104/>; currently the most direct technical P2P record.
- **Lihao Xu (1999)** — *Highly available distributed storage systems*, <https://thesis.caltech.edu/1834/>.
- **Chenggong Charles Fan (2001)** — *Fault-tolerant cluster of networking elements*, <https://thesis.caltech.edu/3121/>.
- **Eve Meryl Schooler (2001)** — *Why multicast protocols (Don't) Scale: An Analysis of Multipoint Algorithms for Scalable Group Communication*, <https://thesis.caltech.edu/3236/>.
- **Tang Ao (Kevin) (2006)** — *Heterogeneous Congestion Control Protocols*, <https://thesis.caltech.edu/2011/>; **Jiantao Wang (2006)** — *Internet Congestion Control*, <https://thesis.caltech.edu/4530/>.
- **Vijay Gupta (2007)** — *Distributed Estimation and Control in Networked Systems*, <https://thesis.caltech.edu/3157/>; **Edwin Soedarmadji (2008)** — *Generalized Network Routing Metrics and Algorithms*, <https://thesis.caltech.edu/2313/>.
- Existing audits also already cover author + full title combinations for John Lindal, Kevin E. Foltz, Barry E. Ambrose, Paul J. Brewer, Wen-King Su, Craig Stanley Steele, David Lawrence Schweizer, Michael Steven Epstein, Anxiao (Andrew) Jiang, Sidharth Jaggi, Tao Cui, and others; therefore, they are not counted again in this round.

## Explicit Exclusion Notes

- **Degree type exclusions**: Peter Carlin's *Distributed linear algebra on networks of workstations*, Daniel Maskit's related multicomputer programming record, Cristian Țăpuș's *Kernel Level Distributed Inter-Process Communication System (KDIPC)*, and David Alexander Noblet's group communication protocol record are Master's theses or other non-Ph.D. types in the official index and cannot be included in the doctoral table.
- **Weak-topic exclusions**: Records on general wireless propagation/communication coding, wireless channels, control systems, multi-agent control, parallel numerical computing, storage materials, or biological networks—even if their titles contain `network`, `system`, `distributed`, or `algorithm`—cannot be recorded as security, privacy, cryptography, or P2P doctoral records solely on the basis of keywords.
- **Duplicate exclusions**: Caltech author + full title combinations already recorded in the master file's relevant sections such as 308, 312, 319, 321, 327, 336, 338, 343, 368, 377, and 391 are all excluded in this round by normalized author + full title; historical "new addition" counts from existing reports must not be added again.
- **Year file boundary**: The workspace does not have a local copy of `caltech-1993.html`, but the official 1993 annual page was verified directly; the relevant Ph.D. records therein—Nanette Jackson Boden, Petros N. Mouchtaris, and Tsz-Mei Ko—already appear in the master file / existing reports. The absence of a local copy does not mean that no theses existed in that year.

## Official Entry Points

- CaltechTHESIS browse by year: <https://thesis.caltech.edu/view/year/index.html>
- 1990 official index: <https://thesis.caltech.edu/view/year/1990.html>
- 1993 official index: <https://thesis.caltech.edu/view/year/1993.html>
- 2008 official index: <https://thesis.caltech.edu/view/year/2008.html>
- Ph.D. browse-by-year entry point: <https://thesis.caltech.edu/view/degree/phd/1990.html>
