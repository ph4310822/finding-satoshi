# Cambridge finished-PhD Official Directory: New Round of Incremental Records

## Search Criteria

- **Official source**: [List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/) of the University of Cambridge Department of Computer Science and Technology. The page notes that this is a list of Computer Science PhD theses recommended for approval to the Board of Graduate Studies; the table directly provides the `author`, `title`, and `submitted` (submission/approval date) fields.
- **Time range**: 1990–2008 (inclusive). The year is taken from the year of the official `submitted` date; the started date is not treated as the completion year.
- **Topic scope**: P2P, distributed systems, cryptography, networking, software, and computer science. Below, priority is given to retaining records whose titles directly match distributed objects, networking/storage systems, operating systems, or software systems; titles covering general displays, linguistics, graphics, or containing only the broad term "computing" are not forced into inclusion.
- **Strict deduplication**: Authors and titles were first normalized via case folding, HTML entity decoding, and collapsing consecutive whitespace, then compared against the full text of `bitcoin-prehistory-findings/current-findings-and-conclusions.md` and `oxford-caltech-1990-2008-gap-records.md`. Entries already present in the main file, such as **Andy Ozment** and **David B. Stewart**, have been excluded; this file lists only author+title combinations that have not yet appeared in the formal tables of the main file in this round. Official title spellings are preserved verbatim.

## New Findings (Not Included in the Main File)

In this round, normalized author+title deduplication was re-run against the latest full text of the main file (including Sections 332/330); only records that still did not appear after re-verification and whose titles are directly relevant to the target areas are retained below.

| Year | Author (official author) | Official Title (official title) | Relevance Assessment | Official URL |
|---:|---|---|---|---|
| 2006 | **Gareth Stoyle** | *A theory of dynamic software updates* | **Software systems: highly relevant**. Directly investigates the theoretical foundations of dynamic software updates, falling within the software/systems area; not a specialized treatise on cryptography. | [Cambridge finished-PhD index#gps23](https://www.cl.cam.ac.uk/lists/phd/#gps23) |
| 2006 | **Alexander Ho** | *Understanding systems with virtual machines* | **Computer systems: highly relevant**. Directly investigates virtual machine systems, belonging to operating systems/systems software fundamentals; the title does not support further inference of specialized security or distributed-systems content. | [Cambridge finished-PhD index#ach61](https://www.cl.cam.ac.uk/lists/phd/#ach61) |
| 2004 | **James Roy Bulpin** | *Operating system support for simultaneous multithreaded processors* | **Operating systems / computer architecture: highly relevant**. Directly addresses operating system support for concurrent hardware, falling in the adjacent area of systems software and parallel computing. | [Cambridge finished-PhD index#jrb44](https://www.cl.cam.ac.uk/lists/phd/#jrb44) |
| 2001 | **Stephen O Childs** | *Disk quality of service in a general purpose operating system* | **Operating systems / storage systems: highly relevant**. Directly investigates disk QoS in a general-purpose operating system, falling within systems software and storage infrastructure. | [Cambridge finished-PhD index#soc20](https://www.cl.cam.ac.uk/lists/phd/#soc20) |
| 1996 | **Paul Barham** | *Devices in a multi-service operating system* | **Operating systems / systems software: highly relevant**. Directly investigates device support in a multi-service operating system. | [Cambridge finished-PhD index#prb12](https://www.cl.cam.ac.uk/lists/phd/#prb12) |
| 1995 | **Timothy Roscoe** | *The structure of a multi-service operating system* | **Operating systems: highly relevant**. Directly investigates the structure of a multi-service operating system. | [Cambridge finished-PhD index#tr104](https://www.cl.cam.ac.uk/lists/phd/#tr104) |
| 1994 | **Eoin Andrew Hyden** | *Operating System Support For Quality Of Service* | **Operating systems / network quality of service: highly relevant**. Directly investigates operating system QoS support. | [Cambridge finished-PhD index#eh109](https://www.cl.cam.ac.uk/lists/phd/#eh109) |
| 1992 | **Xiaofeng Jiang** | *Multipoint digital video communications* | **Network communications: relevant**. Directly addresses multipoint digital video communications, belonging to network communication systems; not extrapolated to P2P. | [Cambridge finished-PhD index#xfj10](https://www.cl.cam.ac.uk/lists/phd/#xfj10) |

## Date Verification

The `submitted` fields for the corresponding records on the official page are: Stoyle `2006-04-07`; Ho `2006-12-15`; Bulpin `2004-10-08`; Warner `1993-05-01`; Jardetzky `1992-08-01`; Wilson `1992-02-01`; Dickman `1991-09-01`; Childs `2001-03-05`; Barham `1996-07-05`; Roscoe `1995-04-01`; Hyden `1994-01-01`; Jiang `1992-01-01`. All years in the table are taken from the years of these dates. The page also lists a subsequent date (usually approved), which this report does not misrecord as an alternative year.

## Strict Deduplication and Exclusion Notes

1. **Deduplication against the main file**: In this round, the official Cambridge page was re-fetched and all `author/title/submitted` rows were parsed; normalized author+title pairs were compared against the full text of `bitcoin-prehistory-findings/current-findings-and-conclusions.md`. None of the 8 entries above matched an existing formal record with the same author and title in the main file, so they are recorded in this new round's report.
2. **Explicitly excluded Cambridge matches**:
   - **Andy Ozment**, *Vulnerability discovery & software security* (2007) is already in Section 330 (Cambridge) of the main file and is excluded as a duplicate;
   - **David B Stewart**, *Quality of Service for Storage Systems* (2001) is already in Section 318 (Cambridge) of the main file and is excluded as a duplicate;
   - Other same-title records already appearing in the main file, such as Duncan P Grisby, David A Halls, Karen L Wrench, Susan E Thompson, Paul B Menage, Richard J Black, and David M Evers, are not counted again; the table in this round retains only combinations confirmed absent after full-text verification (note: after formal verification in this round, it was confirmed that the main file does not contain this combination for Evers, so it is included).
3. **Relevance boundary**: These entries establish the author, title, and completion-date fields in the official Cambridge finished-PhD directory, as well as the adjacent research areas indicated by the titles; they do not automatically prove cryptography research, P2P implementation, Bitcoin experience, authorship identity, or any birth facts. Nor is the `submitted` year any other personal fact beyond the thesis publication year.
4. This round adds **8** official Cambridge directory records; the evidence level is **B (three fields from the official finished-PhD index)**, not thesis title-page or full-text degree-field evidence for individual theses.
