# Stanford SearchWorks Unresolved Candidate Review Report (Official Pages, Deduplication)

Review scope: existing Stanford SearchWorks/PURL unresolved items in the workspace, focusing on *Application-driven design of distributed smart camera networks*; the hard gate requires official Stanford pages to directly close the full author, full title, year within 1990–2008 (inclusive), and `Ph.D.`/doctoral dissertation attribute, followed by full-text deduplication against the master file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` by "normalized author + full title". This report is a standalone report, and **the master file was not modified**.

## Summary of Conclusions

- **Strict new additions: 0.**
- **Remaining official field gaps: 1**: *Application-driven design of distributed smart camera networks* (SearchWorks 7950625). The official page was still blocked by a TSPD/Imperva challenge in this round, making it impossible to retrieve the author, year, and Ph.D. fields verbatim; therefore, external records cannot substitute for official Stanford fields.
- **Explicitly excluded / no longer treated as valid gaps**: PeerMix is a `Data/Dataset` in Stanford PURL/MODS with host Undergraduate Theses and no Ph.D. attribute; Kiwi is a Stanford M.S.; *Topics in systems reliability* is Ali R. Mashtizadeh's 2017 doctoral dissertation, outside the window.
- **Existing duplicates**: Adam Barth, Hovav Shacham, Di Qiu, etc. are already in the master file and cannot be added again; *Secure Distributed Time for Secure Distributed Protocols* also already has Sean W. Smith-related verification, and a SearchWorks catalog holding by itself cannot prove a Stanford Ph.D.

## Priority Item: Application-driven design of distributed smart camera networks

- **Official title**: *Application-driven design of distributed smart camera networks* (SearchWorks page capitalization); official entry: [SearchWorks 7950625](https://searchworks.stanford.edu/view/7950625).
- **Directly obtainable evidence**: SearchWorks record entry/title and the distributed smart camera networks topic.
- **Official field gap**: In this round, it was not possible to simultaneously obtain the full author, year, and `Ph.D.`/doctoral dissertation attribute from a readable official Stanford page. Direct page fetching returned a TSPD/Imperva challenge rather than citable MARC/MODS fields.
- **Handling of external leads**: Older workspace files previously cited the Mathematics Genealogy Project, linking it to Stephan Hengstler, Stanford, 2009; however, that information is not an official Stanford SearchWorks/PURL field, cannot substitute for this project's official four-field gate, and cannot be used to conclude it is an "officially closed 2009 out-of-window" case.
- **Determination**: **Pending verification / explicit gap, do not add**. It cannot be written into the master file based solely on title, search snippets, or external academic records.

## Other Existing Pending Items and Closure

| Candidate | Official URL | Official Evidence / Field Status | Deduplication and Disposition |
|---|---|---|---|
| *PeerMix – A Peer-To-Peer Anonymous Network* | [Stanford PURL mp512fy0405/version/1](https://purl.stanford.edu/mp512fy0405/version/1) | Official MODS/PURL identifies author Robert McGrew, record type as `Data/Dataset`, and host as `Undergraduate Theses, School of Engineering`; no `Ph.D.`/doctoral dissertation attribute. | **Explicitly excluded**, no longer counted as pending Ph.D. verification, do not add. |
| *Topics in systems reliability: storage, execution, and security* | [SearchWorks 12136863](https://searchworks.stanford.edu/view/12136863); [PURL pm201fc5284](https://purl.stanford.edu/pm201fc5284) | Official record/PURL corresponds to Ali R. Mashtizadeh, 2017 doctoral dissertation; year exceeds 1990–2008. | **Confirmed but out-of-window**, not a valid in-window gap, do not add. |
| *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS* | [SearchWorks bc865wh0982](https://searchworks.stanford.edu/view/bc865wh0982); [Official Thesis PDF](https://stacks.stanford.edu/file/druid:bc865wh0982/AustinChe_Thesis.pdf) | Official Stanford thesis materials confirm Austin Che's Stanford **M.S.**; topic relevance cannot be upgraded to Ph.D. | **Explicitly excluded**, do not add. |
| *Secure distributed time for secure distributed protocols* | [SearchWorks 4636382](https://searchworks.stanford.edu/view/4636382) | SearchWorks catalog holding title is relevant, but the catalog page cannot directly close a Stanford Ph.D.; public thesis materials reflect a Dartmouth/DTIC background. The workspace master file already contains a verified entry for Sean W. Smith. | **Official degree field unclosed + related entry already exists in master file**, do not add. |
| *Design and analysis of privacy policies* | [SearchWorks 7915232](https://searchworks.stanford.edu/view/7915232) | Official Stanford entry exists; Adam Barth record is in the workspace master file / existing Stanford audit. | **Duplicate in master file**, do not add. |
| *Improving SSL's Performance in Software* | [SearchWorks hn955wp7476](https://searchworks.stanford.edu/view/hn955wp7476); [PURL](https://purl.stanford.edu/hn955wp7476); [Dissertation PDF](https://stacks.stanford.edu/file/druid:hn955wp7476/HovavShacham_Thesis.pdf) | Hovav Shacham, 2005, SSL/software security; already recorded in the existing master file. | **Duplicate in master file**, do not add. |
| *Security from Location* | [SearchWorks 8537161](https://searchworks.stanford.edu/view/8537161); [PURL](https://purl.stanford.edu/vq703qh3650/version/1); [Dissertation PDF](https://web.stanford.edu/group/scpnt/gpslab/pubs/theses/thesis_DiQiu_submission.pdf) | Di Qiu, official version/catalog year is 2006/2007; already recorded in the existing master file. | **Duplicate in master file**, do not add. |

## Related Official Reference Items (Topic-Matched but Out-of-Window)

These items have relatively complete official Stanford fields, but should not be mistakenly recorded as 1990–2008 additions:

- *Multi-camera vision for smart environments*: Chen Wu; official [SearchWorks 8931846](https://searchworks.stanford.edu/view/8931846) / [PURL](https://purl.stanford.edu/cj622yy8009) MODS `note type="thesis"` is `Ph.D. Stanford University 2011`; topics involve smart-camera architecture, camera-node distributed processing, and camera-network information sharing. **2011 out-of-window**.
- *Exploiting geometric information in camera networks*: Zixuan Wang; official [PURL dq647zk0913](https://purl.stanford.edu/dq647zk0913) / [SearchWorks 10530934](https://searchworks.stanford.edu/view/10530934) MODS is `Thesis (Ph.D.)--Stanford University, 2014`. **2014 out-of-window**.

## Final Disposition

1. Do not write any new additions to `bitcoin-prehistory-findings/current-findings-and-conclusions.md`.
2. Keep *Application-driven design of distributed smart camera networks* as the sole remaining unclosed official Stanford field gap; in the next step, it can only be promoted once the author, year, and explicit `Ph.D.` field are obtained from official SearchWorks/PURL MARC/MODS or the Stanford dissertation title page.
3. Close out PeerMix, Kiwi, and Topics as dataset, master's thesis, and out-of-window Ph.D., respectively; a SearchWorks title match by itself is no longer treated as a Ph.D. candidate.
