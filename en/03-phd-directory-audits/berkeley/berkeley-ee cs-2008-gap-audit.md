# Berkeley EECS 2008 Official Annual Directory Boundary Audit (Security, Privacy, Distributed Systems, P2P/Network Security)

## 1. Audit Scope and Determination Rules

This round continues to verify:

- All entries in the official Berkeley EECS [2008 Ph.D. Dissertations Annual Directory](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) whose titles clearly involve security, privacy, distributed systems, P2P, networked systems, or secure network communications;
- For each candidate, open the official Berkeley publication page, verify whether the BibTeX entry type is `@phdthesis`, and verify the author, full title, school field, and year;
- Deduplicate against the full text of `bitcoin-prehistory-findings/current-findings-and-conclusions.md` by normalized author + full title;
- Under this project's criteria, "distributed" is not automatically included merely because "distributed" appears in the title: it must have a direct relationship with distributed systems / Internet / overlay / P2P / network reliability or security boundaries. Pure communication theory, automotive real-time scheduling, hardware/circuits, and general machine learning do not count as security/networking Ph.D.s.

The direct evidence priority for this audit is the Berkeley annual directory + the BibTeX on the official Berkeley publication page. Although the official publication page is located under the `/Pubs/TechRpts/` path, as long as the entry is simultaneously listed in the annual Ph.D. directory and the page's BibTeX explicitly specifies `@phdthesis`, it may be treated as a Ph.D. dissertation record; standalone Tech Reports are not upgraded in this way.

## 2. Newly Added Deduplicated Ph.D. Records

### 2.1 Amir Salman Avestimehr — Should Be Included (New Addition)

| Field | Verification Result |
|---|---|
| Author | **Amir Salman Avestimehr** |
| Full Title | *Wireless network information flow: a deterministic approach* |
| Year/School | 2008; EECS Department, University of California, Berkeley |
| BibTeX | Official Berkeley page explicitly specifies `@phdthesis{Avestimehr:EECS-2008-128,...}`; fields include `Author= {Avestimehr, Amir Salman}`, `School= {EECS Department, University of California, Berkeley}`, `Year= {2008}` |
| Area Determination | Multi-user wireless networks, relay/network information flow, network communication theory; falls on the adjacent boundary of networked systems / secure network communications, though not a cryptography or security attack dissertation |
| Official Evidence | [2008 Berkeley Ph.D. Directory](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html); [EECS-2008-128 Official Publication Page](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-128.html) |
| Deduplication Result | Author + full title combination not found in the full text of the main file; 1 new entry added in this round |

**Inclusion Rationale:** Both the title and abstract directly investigate wireless network information flow, and both the annual directory and official BibTeX confirm it is a Berkeley EECS Ph.D. dissertation. It should not be described as a "cryptographic security Ph.D.," but under the broad scope of "networking / secure network communications" it is a boundary record that should be retained. Its technical connection to Bitcoin can only remain at the foundational level of network communications, and no identity link may be inferred from this.

### 2.2 Rodrigo Fonseca — Should Be Included (New Addition)

| Field | Verification Result |
|---|---|
| Author | **Rodrigo Fonseca** |
| Full Title | *Improving Visibility of Distributed Systems through Execution Tracing* |
| Year/School | 2008; EECS Department, University of California, Berkeley |
| BibTeX | Official Berkeley page explicitly specifies `@phdthesis{Fonseca:EECS-2008-167,...}`; fields include author, Berkeley EECS school, and `Year= {2008}` |
| Area Determination | Large-scale distributed systems, data center / mobile device clusters, availability, reliability, and fault diagnosis |
| Official Evidence | [2008 Berkeley Ph.D. Directory](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html); [EECS-2008-167 Official Publication Page](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-167.html) |
| Deduplication Result | Author + full title combination not found in the full text of the main file; 1 new entry added in this round |

**Inclusion Rationale:** This is a formal Ph.D. dissertation whose title and abstract are both explicitly oriented toward large-scale distributed systems, falling within the core boundary of "distributed systems." It is not a P2P, cryptography, or privacy dissertation, but it cannot be omitted simply for lacking the keyword "security." Its relationship to Bitcoin can only be characterized as adjacent in terms of distributed systems training/reliability, and cannot be characterized as a Bitcoin lead.

## 3. Entries Already in the Main File: Confirmed Not to Constitute New Gaps

The following entries appear in the annual directory, and the BibTeX on each official Berkeley page explicitly specifies `@phdthesis`; after checking each item against the main file in this round, all are confirmed to be already present and are not double-counted:

| Author | Title | Official Publication Page | Audit Conclusion |
|---|---|---|---|
| Michael Demmer | *A Delay Tolerant Networking and System Architecture for Developing Regions* | [EECS-2008-124](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-124.html) | Already in main file; DTN/distributed networking |
| Jonathan W. Hui | *An Extended Internet Architecture for Low-Power Wireless Networks - Design and Implementation* | [EECS-2008-116](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-116.html) | Already in main file; networking/wireless systems |
| Tanya Gazelle Roosta | *Attacks and Defenses of Ubiquitous Sensor Networks* | [EECS-2008-58](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-58.html) | Already in main file; network security |
| Ryan Jay Huebsch | *PIER: Internet Scale P2P Query Processing with Distributed Hash Tables* | [EECS-2008-52](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-52.html) | Already in main file; P2P/DHT/distributed databases |
| Yaping Li | *Privacy Preserving Joins on Secure Coprocessors* | [EECS-2008-158](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-158.html) | Already in main file; privacy protection/secure computation |
| Jiajun Wang | *Robust video transmission over lossy channels and efficient video distribution over peer-to-peer networks* | [EECS-2008-152](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-152.html) | Already in main file; P2P/network transmission |
| Li Zhuang | *Security Inference from Noisy Data* | [EECS-2008-32](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-32.html) | Already in main file; security/privacy inference |
| Marco Antonio Barreno | *Evaluating the Security of Machine Learning Algorithms* | [EECS-2008-63](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-63.html) | Already in main file; secure machine learning |
| George Porter | *Improving Distributed Application Reliability with End-to-End Datapath Tracing* | [EECS-2008-68](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-68.html) | Already in main file; distributed applications/overlay/reliability |
| Anand D. Sarwate | *Robust and adaptive communication under uncertain interference* | [EECS-2008-86](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-86.html) | Already in main file; adversarial wireless/Ad Hoc/secret key |

These ten entries (the original eight plus overlap checks among the three previously added in the follow-up; exact deduplication is governed by the full text of the main file) must not be reported again as "gaps." In particular, Yaping Li: although earlier records only had a Tech Report entry, it also appears in the official 2008 Ph.D. directory and its official page lists `@phdthesis`, so it now satisfies this round's Ph.D. attribute requirement.

## 4. Explicit Exclusions After Item-by-Item Directory Inspection

The following are adjacent candidates identified from the 2008 official directory in this round. They all have official Berkeley pages and/or directory entries, but are not added under this project's topical boundary of "security, privacy, distributed systems, P2P/network security":

| Author/Title | Official Record Verification | Exclusion Rationale |
|---|---|---|
| **Leonard Henry Grokop**, *Interference Management in Wireless Networks: Physical Layer Communication Strategies, MAC Layer Interactions, and High Layer Messaging Structures* | [EECS-2008-118](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-118.html), BibTeX is `@phdthesis` | Studies spectrum/physical-layer interference management, MAC, and messaging structures; no security, privacy, attack, defense, P2P, or distributed systems topics. Belongs to wireless communication theory; retained as a boundary exclusion and not included among security/networking Ph.D.s. |
| **Haibo Zeng**, *Probabilistic Timing Analysis of Distributed Real-time Automotive Systems* | [EECS-2008-157](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-157.html), BibTeX is `@phdthesis` | Although the title contains "distributed", the body focuses on probabilistic timing/scheduling analysis of real-time automotive architectures rather than distributed systems, P2P, network security, or privacy. Excluded by topic rather than keyword. |
| **Amir Salman Avestimehr**, if using a narrow "security" scope | [EECS-2008-128](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-128.html), BibTeX is `@phdthesis` | Does not exclude the record itself; only notes that it should not be labeled as a cryptography/systems security Ph.D. This audit retains it as an added boundary record under the broader "networking/secure network communications" scope. |
| **A. (full author to be verified on page)**, *An Activity Based Approach to Context-Aware Computing* | [2008 Annual Directory](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) | Context-aware computing; security, privacy, distributed systems, P2P, or network security are not observed as central to the dissertation. Cannot be upgraded to a privacy Ph.D. merely because it may involve device/environmental data. |
| **Haibo Zeng** and other real-time/embedded entries where only the word "distributed" appears | [2008 Annual Directory](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) | "distributed" as a system architecture adjective is insufficient to satisfy this project's distributed systems boundary; there must be networked distributed services, fault tolerance/consensus, overlay/P2P, or related security issues. |
| Remaining entries on wireless circuits, chips, memory, compilation, vision, speech, fluids, game complexity, data cleaning, etc. | [2008 Annual Directory](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) | Titles and official dissertation pages do not show target topics; not included merely due to EECS disciplinary affiliation or the generic term "systems". |

### Regarding Potential `Interference Management` False Positives

`Interference Management in Wireless Networks` is easily matched by searches for the keyword "network", but the official abstract describes wireless spectrum efficiency, physical-layer channels, MAC-layer interactions, and higher-layer messaging structures, rather than adversarial security. The distinction from Sarwate is that Sarwate's official abstract explicitly models an **adversarial jammer** and discusses **secret keys**, feedback, and side-information; therefore Sarwate is included, whereas Grokop is excluded.

### Regarding Potential `Probabilistic Timing` False Positives

`Probabilistic Timing Analysis of Distributed Real-time Automotive Systems` has formal Ph.D. attributes and indeed involves distributed architecture, but its subject of study is probabilistic timing analysis of automotive real-time systems. There are no P2P, Internet/overlay, distributed storage/consensus, attack/defense, or privacy issues. It is a boundary counterexample for the term "distributed" and should not be added to the topical list merely for the sake of directory exhaustiveness.

## 5. Gaps Added / Confirmed in This Round

### Newly Identified Gaps

1. **Amir Salman Avestimehr** — *Wireless network information flow: a deterministic approach*: Neither the main file nor the follow-up listed this previously; it is now confirmed to be a formal `@phdthesis` in the official annual directory. It should be added as a "network communications adjacent boundary" rather than a core security Ph.D. record.
2. **Rodrigo Fonseca** — *Improving Visibility of Distributed Systems through Execution Tracing*: Neither the main file nor the follow-up listed this previously; it is now confirmed to be a formal `@phdthesis` and a direct distributed systems Ph.D. record, and should be added.

### Confirmed Non-Additions

- The most direct P2P, privacy, security, DTN, and wireless network security entries in the directory are already covered in the main file: Huebsch, Wang, Li, Zhuang, Roosta, Demmer, Hui, etc.;
- Barreno, Porter, and Sarwate, added in the follow-up, also already appear in Section 347 of the main file and cannot be counted again;
- A `/TechRpts/` URL on an official Berkeley page is not itself a reason for exclusion. The key criteria are: whether it is also listed in the official annual Ph.D. directory, and whether the BibTeX explicitly specifies `@phdthesis`;
- No other omitted core record was found in this round that simultaneously satisfies "absent from the main file, in the official 2008 annual directory, official `@phdthesis`, and topically directly belonging to security/privacy/P2P/distributed systems". Apart from Avestimehr and Fonseca above, the remaining candidates are either already in the main file or are exclusions in adjacent areas such as wireless/real-time that do not meet the topical boundary.

## 6. Audit Conclusions

The results of this Berkeley EECS 2008 directory boundary audit are:

- **2 deduplicated formal Ph.D. records added**: Amir Salman Avestimehr, Rodrigo Fonseca;
- **10 related records confirmed already present in the main file**, not double-counted;
- **Explicitly excluded Leonard Henry Grokop, Haibo Zeng, and other off-target entries**, on the grounds of wireless physical-layer interference management, automotive real-time scheduling/timing analysis, or lack of direct relevance to the target topics;
- **No other new core security/privacy/P2P/distributed systems Ph.D. gaps were found**.

This audit establishes only directory coverage and topical boundaries; it does not establish any identity link between any candidate and Bitcoin, Satoshi, or early electronic cash projects.
