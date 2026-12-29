# MIT DSpace/OAI 1990–2008: Re-verification of Pending Candidates (Efficient threshold cryptosystems / RFID)

## Strict Criteria

- Time window: 1990–2008 (inclusive).
- Four fields must be simultaneously confirmed by official MIT DSpace/OAI: full author, full title, thesis year, and doctoral status (`Thesis (Ph.D.)` / `Thesis (Ph. D.)`).
- Full-text deduplication against the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md`; if an entry for the same author/title already exists, it is not returned again.
- Using MIT's new OAI-PMH endpoint: <https://dspace.mit.edu/server/oai/request>.

## Official Four-Field Re-verification

| Candidate | Author | Full Title | Thesis Year | Doctoral Field | Official Record | Deduplication Result |
|---|---|---|---:|---|---|---|
| Efficient threshold cryptosystems | Stanisław Jarecki (OAI `dc:creator` is `Jarecki, Stanisław (Stanisław Michal), 1971-`) | *Efficient threshold cryptosystems* | 2001 | OAI `dc:description`: `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2001.`; also lists `Ph.D.` | [MIT DSpace handle 1721.1/8370](https://dspace.mit.edu/handle/1721.1/8370); [MIT OAI GetRecord](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F8370) | **Duplicate**: The main file already contains Stanisław Jarecki, 2001, this title, and the same handle (Sections 492, 1404, etc.). |
| Interoperable internet-scale security framework for RFID networks | Tingting Mao | *Interoperable internet-scale security framework for RFID networks* (OAI also provides the expanded Radio Frequency Identification variant) | 2008 | OAI `dc:description`: `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Civil and Environmental Engineering, 2008.`; also lists `Ph.D.` | [MIT DSpace handle 1721.1/47741](https://dspace.mit.edu/handle/1721.1/47741?show=full); [MIT Entity Page](https://dspace.mit.edu/entities/publication/c8950506-36e7-413a-b54f-c28617fb0c11); [MIT OAI GetRecord](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F47741) | **Duplicate**: The main file already contains Tingting Mao, 2008, this title, and the same handle (Sections 910, 990, 1605, etc.). |

## Conclusion

**Strict new additions this round: 0; returning blank.**

Both previously "pending / awaiting separate verification" candidates have now been confirmed across all four fields by official MIT OAI, but both already exist in the main file, so they can only be recorded as post-deduplication duplicate re-verifications and cannot be returned again as new additions. Note in particular that the OAI `dc:date` of the RFID record also includes an archiving date of 2009-10-01, whereas the thesis description explicitly states the year as 2008; it is included within the window based on the thesis year, and is already recorded in the main file.
