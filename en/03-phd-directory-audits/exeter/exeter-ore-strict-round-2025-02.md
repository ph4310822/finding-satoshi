# Exeter ORE 1990–2008 Strict Follow-up Audit (Official Record Page Field Threshold)

## Criteria

In this round, `web_search` was used to query official Exeter Open Research Exeter (ORE) pages and cross-check full text against `bitcoin-prehistory-findings/current-findings-and-conclusions.md` in the workspace as well as existing Exeter/Oxford/Cambridge reports. Only entries directly verifiable from official record pages/metadata are accepted: full author name, full title, year within 1990–2008 (inclusive), and a `PhD`/`doctoral thesis`/`dissertation` field; topics are limited to security, privacy, distributed systems, P2P, network protocols, software, or computer systems. Search snippets, unofficial pages, regular papers, technical reports, MPhil/MSc theses, legal/copyright topics, and entries missing fields are not promoted. The main file was not modified.

## Conclusion

**Strict additions: 0.** This round found no Exeter ORE doctoral thesis that simultaneously satisfies all required fields, the time window, and the technical topics while remaining a new record after full-text deduplication against existing reports. This conclusion reflects a blank result among directly verifiable records in this round and does not claim that no qualifying entries exist in Exeter's full historical doctoral corpus.

## Official Search Entry Points

- [ORE Doctoral Theses by author](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&sort_by=-1&type=author&offset=1926&etal=-1&order=ASC)
- [ORE Doctoral Theses by title (L page)](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&offset=80&etal=-1&sort_by=1&type=title&starts_with=L&order=ASC)
- [ORE Doctoral Theses by title (Q page)](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&sort_by=1&type=title&offset=0&etal=-1&sort_by=1&type=title&starts_with=Q&order=ASC)
- [ORE Doctoral Theses by title (E page)](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&sort_by=1&type=title&etal=-1&starts_with=E&order=ASC)
- [ORE Doctoral College by title (S page)](https://ore.exeter.ac.uk/repository/handle/10036/105/browse?rpp=20&offset=40&etal=-1&sort_by=1&type=title&starts_with=S&order=ASC)

## Candidates and Exclusions

### 1. Jonathan Mwaura — *Evolution of Robotic Behaviour Using Gene Expression Programming*

- Official ORE record: [handle/10036/3493?show=full](https://ore.exeter.ac.uk/repository/handle/10036/3493?show=full#1)
- Official ORE new-style record page: [thesis/29693051](https://ore.exeter.ac.uk/articles/thesis/Evolution_of_Robotic_Behaviour_Using_Gene_Expression_Programming/29693051#1)
- Official PDF: [MwauraJ.pdf](https://ore.exeter.ac.uk/repository/bitstream/handle/10036/3493/MwauraJ.pdf?sequence=2#1)

The title clearly falls under computer/software/robotics, and the author and full title can be identified from the official pages; however, the official record snippet returned by `web_search` in this round did not simultaneously display a directly verifiable full year and an explicit `PhD`/`doctoral thesis` field. Therefore, it is excluded under the strict threshold and not counted as an addition. Unofficial GP bibliographies or search snippets cannot substitute for official four-field ORE evidence.

### 2. *Improving Confidentiality in Inter-Organizational Collaborations*

Official record: [ORE handle/10871/134294?show=full](https://ore.exeter.ac.uk/repository/handle/10871/134294?show=full#1). The topic relates to confidentiality, but the record is a modern entry outside the 1990–2008 window, so it is excluded.

### 3. *Community Detection in Complex Networks*

Official record: [ORE handle/10871/35500?show=full](https://ore.exeter.ac.uk/repository/handle/10871/35500?show=full#1). The title relates to networking/distributed topics, but the search results in this round did not provide a directly verifiable complete four-field combination (especially the target year and an explicit doctoral field); under the strict threshold, it is not promoted.

### 4. *Queuing Modelling and Performance Analysis of Content Transfer in Information Centric Networks*

Official record: [ORE handle/10871/132729?show=full](https://ore.exeter.ac.uk/repository/handle/10871/132729?show=full#1). Related to networking topics, but the search results did not simultaneously display a 1990–2008 year and an explicit PhD/doctoral thesis field, so it is not included.

### 5. *An historical solution to the legal challenges posed by peer-to-peer file sharing and DRM*

Official PDF: [ORE PDF](https://ore.exeter.ac.uk/repository/bitstream/handle/10036/3405/GRIFFIN%20AN%20HISTORICAL%20SOLUTION%20TO%20THE%20LEGAL%20CHALLENGES%20POSED%20BY%20PEER-TO-PEER%20FILE%20SHARING%20AND%20DIGITAL%20RIGHTS%20MANAGEMENT%20TECHNOLOGY.pdf?sequence=9&isAllowed=y). Although it contains peer-to-peer, it is actually legal/copyright research rather than the technical P2P, network protocols, software, or computer systems focus required by this project, so it is excluded.

### 6. Modern Datasets / Doctoral Records

Records such as [Log-Driven Robust Anomaly Detection and Root Cause Localisation for Distributed Computing Systems](https://ore.exeter.ac.uk/articles/dataset/Log-Driven_Robust_Anomaly_Detection_and_Root_Cause_Localisation_for_Distributed_Computing_Systems/32025231#1) and [Resource-Efficient Collaborative Training and Inference of Foundation Models in Edge-AI](https://ore.exeter.ac.uk/articles/dataset/Resource-Efficient_Collaborative_Training_and_Inference_of_Foundation_Models_in_Edge-AI/31096063#1) are modern datasets / outside the target time range and are not verifiable 1990–2008 doctoral records in this round, so they are excluded.

## Deduplication

Candidate names/titles were compared in full text against `bitcoin-prehistory-findings/current-findings-and-conclusions.md`, `exeter-ore-continuation.md`, `uw-researchworks-exeter-ore-cornell-ecommons-strict-round.md`, `ora-ore-uw-eth-saarland-strict-round.md`, and the summary report. Mwaura and the borderline candidates above have already appeared in existing reports; no new entries can be written into the main file. Only this standalone temporary report was created in this round, and the main file was not modified.
