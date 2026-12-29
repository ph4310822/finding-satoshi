# Oxford ORA / Cambridge finished-PhD / CaltechTHESIS: Summary of Newly Identified Omissions in This Round (1990–2008)

Search scope: Include only 1990–2008 (inclusive) where official records explicitly provide the full author, full title, year, and doctoral status (PhD/Dissertation (Ph.D.)/DPhil/doctoral thesis); then deduplicate against the full text of the master file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` by normalized author + title + year. Title relevance is classified as direct/adjacent, without overstating networking or distributed systems titles as evidence of cryptography, P2P, or identity.

## Safe Additions in This Round

### Oxford ORA (1 entry)

The following ORA object page directly displays the author, year, full title, and `PhD thesis`/`DPhil`/`Doctoral` fields, and has been deduplicated against the full text of the master file:

| Year | Author | Full Title | Relevance | Official Record |
|---:|---|---|---|---|
| 2003 | Adetoye, A (Adedayo Adetoye) | *Design and Implementation of a Network Intrusion Detection and Active−Response System* | Network intrusion detection, active response; highly relevant security/networked systems record | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:dbceb505-ced2-49ea-94a1-128c25c14e7b) |

Faitelson (2008) already appears in Section 320 of the master file and is not counted again in this round. For detailed verification and exclusions, see [`oxford-ora-new-round.md`](../oxford/oxford-ora-new-round.md).

### Cambridge finished-PhD (8 entries)

The following records are taken from the `author/title/submitted` fields of Cambridge's official finished-PhD index, at evidence level B (directory fields, not equivalent to individual dissertation title pages), and have been deduplicated against the full text of the master file:

| Year | Author | Official Title | Relevance | Official Record |
|---:|---|---|---|---|
| 2006 | Gareth Stoyle | *A theory of dynamic software updates* | Software systems theory | [Cambridge index#gps23](https://www.cl.cam.ac.uk/lists/phd/#gps23) |
| 2006 | Alexander Ho | *Understanding systems with virtual machines* | Virtual machines / systems software | [Cambridge index#ach61](https://www.cl.cam.ac.uk/lists/phd/#ach61) |
| 2004 | James Roy Bulpin | *Operating system support for simultaneous multithreaded processors* | Operating systems / concurrent architecture | [Cambridge index#jrb44](https://www.cl.cam.ac.uk/lists/phd/#jrb44) |
| 1993 | Michael R Warner | *Charging and resource control for open dist systems* | Distributed systems resource control | [Cambridge index#mrw12](https://www.cl.cam.ac.uk/lists/phd/#mrw12) |
| 1992 | Paul W Jardetzky | *Network file server design for continuous media* | Network file / storage systems | [Cambridge index#PJARDETZKY](https://www.cl.cam.ac.uk/lists/phd/#PJARDETZKY) |
| 1992 | Timothy D Wilson | *Increasing the performance of storage services for local area networks* | Local area network storage services | [Cambridge index#TWILSON](https://www.cl.cam.ac.uk/lists/phd/#TWILSON) |
| 1991 | Peter W Dickman | *Distributed Object Management In A Non-Small Graph Of Autonomous Networks With Few Failures* | Distributed object management / network fault tolerance | [Cambridge index#pwd3](https://www.cl.cam.ac.uk/lists/phd/#pwd3) |
| 2001 | Stephen O Childs | *Disk quality of service in a general purpose operating system* | Operating systems / storage systems | [Cambridge index#soc20](https://www.cl.cam.ac.uk/lists/phd/#soc20) |
| 1996 | Paul Barham | *Devices in a multi-service operating system* | Operating systems / systems software | [Cambridge index#prb12](https://www.cl.cam.ac.uk/lists/phd/#prb12) |
| 1995 | Timothy Roscoe | *The structure of a multi-service operating system* | Operating systems | [Cambridge index#tr104](https://www.cl.cam.ac.uk/lists/phd/#tr104) |
| 1994 | Eoin Andrew Hyden | *Operating System Support For Quality Of Service* | Operating systems / network quality of service | [Cambridge index#eh109](https://www.cl.cam.ac.uk/lists/phd/#eh109) |
| 1992 | Xiaofeng Jiang | *Multipoint digital video communications* | Network communications | [Cambridge index#xfj10](https://www.cl.cam.ac.uk/lists/phd/#xfj10) |

For detailed verification, see [`cambridge-finished-phd-new-round.md`](../cambridge/cambridge-finished-phd-new-round.md). The report has already removed Warner, Jardetzky, Wilson, and Dickman via full-text deduplication against the master file; the current table should be reviewed again regarding whether these older entries are still retained, so the final 8 entries in the report (Stoyle, Ho, Bulpin, Childs, Barham, Roscoe, Hyden, and Jiang) are authoritative.

### CaltechTHESIS (4 entries)

The following entries were verified from locally saved official CaltechTHESIS annual index pages and item pages; all are explicitly designated `Dissertation (Ph.D.)`, and have been deduplicated against the full text of the master file:

| Year | Author | Full Title | Relevance | Official Record |
|---:|---|---|---|---|
| 2001 | John Lindal | *An investigation of several document classification algorithms leading to the design of an autonomous software agent for locating specific, relevant information on the World Wide Web* | Network information retrieval, autonomous software agents, Web software systems; highly relevant adjacent work, though not a P2P/cryptography monograph | [CaltechTHESIS /6210/](https://thesis.caltech.edu/6210/); [2001 Official Index](https://thesis.caltech.edu/view/year/2001.html) |
| 2002 | Kevin E. Foltz | *Periodic Broadcast Scheduling for Data Distribution* | Network data distribution, broadcast scheduling, system resource scheduling; highly relevant adjacent work, though not a P2P/cryptography monograph | [CaltechTHESIS /1777/](https://thesis.caltech.edu/1777/); [2002 Official Index](https://thesis.caltech.edu/view/year/2002.html) |
| 1996 | Barry E. Ambrose | *Dynamic routing of telephone traffic using network management tools* | Dynamic routing, telephone network traffic, network management; networked systems adjacent, not a P2P/cryptography monograph | [CaltechTHESIS /3641/](https://thesis.caltech.edu/3641/); [1996 Official Index](https://thesis.caltech.edu/view/year/1996.html) |
| 1995 | Paul J. Brewer | *Allocation and computation in rail networks : a binary conflicts ascending price mechanism (BICAP) for the decentralized allocation of the right to use railroad tracks* | Decentralized resource allocation, network computation and scheduling; rail network application, not an Internet/P2P monograph | [CaltechTHESIS /3585/](https://thesis.caltech.edu/3585/); [1995 Official Index](https://thesis.caltech.edu/view/year/1995.html) |

For detailed verification and exclusions, see [`caltechthesis-new-round.md`](../caltech/caltechthesis-new-round.md).

## Strict Exclusions

- Peter Carlin (1994, *Distributed linear algebra on networks of workstations*, `/6873/`), Daniel Maskit (1994, `/6903/`), and Cristian Țăpuș's KDIPC (2004, `/3290/`) are all Master's theses and are not included in the main doctoral table.
- Regular papers, TechReports, title/PURL-only entries, or records missing author or year/degree fields from Cambridge are not upgraded to doctoral records.
- 2023/2024 Oxford security/P2P dissertations fall outside the target window and must not be added as 1990–2008 additions.

## Conclusion

Strict additions in this round: **13 entries**: 1 from Oxford, 8 from Cambridge, and 4 from Caltech. Oxford's Adetoye is a direct network security record; most of the rest constitute adjacent evidence in software, systems, networking, storage, routing, or distributed infrastructure, and do not establish cryptography, anonymous communications, P2P implementation, or any identity linkage. Faitelson, Stokes-Rees, Namiluko, and P. Ng already appear in the master file and have been excluded from this round's additions. The directory evidence for 7 of the Cambridge entries is at level B; the 4 Caltech entries are based on the `Dissertation (Ph.D.)` field in the official annual index.
