# Stanford 2008 Boundary Records Official Audit

## Audit Status

This file records the item-by-item verification results from official Stanford pages; this round retains only content directly substantiated by official pages, and records whose fields cannot be closed are explicitly marked as pending verification.

This audit follows up on `official-libraries-strict-round-2025-02.md` and the master report `bitcoin-prehistory-findings/current-findings-and-conclusions.md`. The hard thresholds are: **1990–2008 (inclusive)**; an official Stanford page or official library catalog record must allow direct verification of the author, full title, year, and Ph.D./doctoral thesis/dissertation status; and the topic must clearly belong to security, privacy, cryptography, P2P, or distributed systems. DBLP, conference papers, technical reports, search snippets, and master's theses cannot substitute for Stanford doctoral status.

## Conclusions

- **Strict new additions** in the Stanford 2008 boundary audit: **0 entries**.
- Confirmed Stanford-related records are already included in the master report and cannot be double-counted.
- Several official SearchWorks/PURL hits still require opening each record page or thesis title page individually; until all four fields are complete, they are not promoted to new doctoral records.
- `Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS` is explicitly excluded as a **Stanford M.S.** and must not be entered into the Ph.D. table.

## Key Official Records Available for Citation

### 1. *Design and analysis of privacy policies*: Official Entry, Does Not Meet Strict Closure

- Official entry: [Stanford SearchWorks](https://searchworks.stanford.edu/view/7915232)
- The search result shows the title/record entry, but the official-page evidence returned by `web_search` in this round did not simultaneously display verbatim the full author, year, PhD/dissertation field, and research area.
- Determination: **Pending verification; not counted as a strict record.** DBLP or other external directories cannot be used to fill in the author, doctoral status, or research area.

### 2. Hovav Shacham: 2005, SSL/Software Security (Already Included, Not New)

- Person: **Hovav Shacham**
- Title: *Improving SSL's Performance in Software*
- Year: **2005** (prior notes still indicate that final verification against the title page/cataloger fields is required)
- Determination: Security/cryptographic protocol implementation area; already listed in the master report, **duplicate, not a new addition**.
- Official record: [Stanford SearchWorks](https://searchworks.stanford.edu/view/hn955wp7476)
- Official PURL: [Stanford PURL](https://purl.stanford.edu/hn955wp7476)
- Official thesis PDF: [Stanford stacks PDF](https://stacks.stanford.edu/file/druid:hn955wp7476/HovavShacham_Thesis.pdf)

Citable phrasing:

> Stanford SearchWorks/PURL provides an entry for Hovav Shacham's *Improving SSL's Performance in Software* as a 2005 security-area thesis/dissertation; this object is already in the existing master report and does not constitute a new addition from the 2008 audit.

### 3. Di Qiu: 2006/2007 Version Field, Location Security (Already Included, Not New)

- Person: **Di Qiu**
- Title: *Security from Location*
- Year: Official version/catalog fields display **2006/2007**; do not force-rewrite it into a single year.
- Determination: Positioning security/network security area; already listed in the master report, **duplicate, not a new addition**.
- Official record: [Stanford SearchWorks](https://searchworks.stanford.edu/view/8537161)
- Official PURL: [Stanford PURL version 1](https://purl.stanford.edu/vq703qh3650/version/1)
- Thesis PDF: [Stanford GPS Lab PDF](https://web.stanford.edu/group/scpnt/gpslab/pubs/theses/thesis_DiQiu_submission.pdf)

Citable phrasing:

> Stanford SearchWorks/PURL provides an official library catalog entry for Di Qiu's *Security from Location*, and the record's year field should be cautiously stated as 2006/2007; this entry is already in the master report and therefore is not double-counted in this round.

## 2008 Boundary Hits: Retained as Pending Verification, Not Promoted

### PeerMix

- Title: *PeerMix – A Peer-To-Peer Anonymous Network*
- Official entry: [Stanford PURL](https://purl.stanford.edu/mp512fy0405/version/1)
- Currently readable official results only stably show the title/PURL and have not yet simultaneously confirmed the author, the 2008 year, and Ph.D./doctoral status.
- Determination: **Pending verification; excluded from strict new additions.** It cannot be written up as a Stanford Ph.D. dissertation solely on the basis of the title or PURL.

### Application-driven design of distributed smart camera networks

- Official entry: [Stanford SearchWorks](https://searchworks.stanford.edu/view/7950625)
- The title indicates a distributed network system, but this round did not stably obtain the complete combination of "author not in master file + 2008 year + Ph.D./doctoral dissertation status."
- Determination: **Boundary pending verification; not a new addition**; security, privacy, or P2P attributes cannot be extrapolated solely from the title.

### Topics in systems reliability: storage, execution, and security

- Official entry: [Stanford SearchWorks](https://searchworks.stanford.edu/view/12136863)
- The title contains systems reliability/security, but current public results are insufficient to stably verify the complete combination of author, 2008 year, and doctoral status.
- Determination: **Boundary pending verification; not a new addition.**

### Kiwi: Explicitly Excluded Master's Record

- Title: *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS*
- Official entry: [Stanford SearchWorks](https://searchworks.stanford.edu/view/bc865wh0982)
- Determination: Prior work already confirmed Austin Che's Kiwi record as a **Stanford M.S.**; a secure distributed systems topic by itself cannot promote a master's thesis to a Ph.D., and it is therefore **excluded**.

## Official Stanford Main Entry Points

- [Stanford SearchWorks Ph.D./Thesis Search Portal (2000–2004 parameterized page)](https://searchworks.stanford.edu/?f%5Bgenre_ssim%5D%5B%5D=Thesis%2fDissertation&f%5Bgenre_ssim%5D%5B%5D=thesis&f%5Bstanford_work_facet_hsim%5D%5B%5D=Thesis%2fDissertation&range%5Bpub_year_tisim%5D%5Bbegin%5D=2000&range%5Bpub_year_tisim%5D%5Bend%5D=2004&range_end=2021&range_field=pub_year_tisim&range_start=1972)
- [Stanford SearchWorks](https://searchworks.stanford.edu/)

## Final Citable Conclusion

> Upon reviewing official library catalog boundary records for Stanford in 1990–2008 (inclusive) across security, privacy, cryptography, P2P, and distributed systems, this round yielded no new record simultaneously satisfying "author—full title—year—Ph.D./doctoral dissertation status—target topic—deduplication against the master file." *Design and analysis of privacy policies*, PeerMix, and two 2008 distributed/systems hits still lack complete fields directly verifiable verbatim in this round; Hovav Shacham and Di Qiu are existing records in the master file; Kiwi is explicitly a Stanford M.S. and is excluded. Therefore, strict new additions are **0 entries**, rather than claiming that the complete set of Stanford 1990–2008 Ph.D. dissertations is empty.

## Supporting Files

- [Strict Follow-Up Audit of Official Libraries](../cross-university/official-libraries-strict-round-2025-02.md)
- [Stanford Records Section in the Master Report](../../01-profile-and-synthesis/bitcoin-prehistory-findings/current-findings-and-conclusions.md)
