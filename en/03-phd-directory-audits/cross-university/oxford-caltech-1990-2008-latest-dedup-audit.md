# Oxford ORA / CaltechTHESIS 1990–2008 Latest Full-Text Deduplication Audit

## Audit Scope and Criteria

This round re-read the latest full text of the workspace main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` and item-by-item re-verified the existing Oxford ORA and CaltechTHESIS continuation audit reports. Deduplication matches on author + full title (case-folded, consecutive whitespace normalized; also checking eprint/ORA UUIDs), rather than only checking the most recent table in the main file. Only records from 1990–2008 (inclusive) explicitly marked in official records as DPhil/PhD/Dissertation (Ph.D.) whose titles belong to security, distributed systems, networking, P2P, software, or computer systems and directly adjacent areas are retained.

## Results

| Repository | Latest Report Candidates | Already in Main File Full Text | Net New This Round | Conclusion |
|---|---:|---:|---:|---|
| Oxford ORA | 6 (Adetoye + continuation 5) | 5 | **1** | Dolbear 2004 has not yet appeared in the main file; all others have already appeared |
| CaltechTHESIS | Records listed in existing continuation and gap/final audits | All | **0** | No new author + full title combinations in this round |

## Oxford ORA: Sole Record Not Matched in Deduplication

| Year | Official Author Field | Full Title | Doctoral Field & Topic | Official Record |
|---:|---|---|---|---|
| 2004 | `Dolbear, C`; `Dolbear, Catherine` | *Personalised information filtering using event causality* | The ORA object page provides `PhD thesis`, `Type of award: DPhil`, and `Level of award: Doctoral`; information filtering / software & computing focus, falling under broad computer-systems adjacency and should not be overstated as security or P2P | [Oxford ORA Object Page](https://ora.ox.ac.uk/objects/uuid:31e94de4-5dda-4312-968b-d0ef34dea8e2) |

The main file full text already matches the authors or full titles of **Adetoye 2003, Drape 2004, Nakrani 2005, de Hoog 2007, Barany 2007**; none of `Dolbear`, `Catherine Dolbear`, or this full title matched. Therefore, Dolbear is the only new Oxford entry that can be safely reported in this round. The ORA page contains two author fields, which this report preserves faithfully without arbitrarily expanding the initial into another name.

## CaltechTHESIS: Strictly 0 Net New

The following existing Caltech candidates have been cross-checked against the latest full text of the main file: Mehyar, Xu, Fan, Franceschetti, Tang, Jiantao Wang, Vijay Gupta, Soedarmadji, as well as Gupta, Sayano, Sanouillet, Lim, Manohar, Mehta, Agassounon, Del Vecchio, Stojnic, Lindal, Foltz, Ambrose, Brewer, etc., from prior continuation audits. All of these author + full title pairs already appear in the main file and cannot be counted again.

Should still be excluded: Carlin (1994), Maskit (1994), and Țăpuș's KDIPC (2004), which are explicitly labeled Master's thesis in the official annual indexes, as well as other records that are only title-relevant without a `Dissertation (Ph.D.)` field.

## Explicit Gaps and Boundaries

1. **Missing local annual copy for Caltech 1993**: The workspace contains `caltech-1990.html`–`caltech-1992.html` and `caltech-1994.html`–`caltech-2008.html`, but lacks `caltech-1993.html`. Therefore, the local file set cannot be described as providing item-by-item coverage of 1990–2008; an explicit gap noting "1993 annual index copy pending addition/verification" should be retained. A missing file does not mean there were no relevant doctorates in that year.
2. **Oxford historical record enumeration is still not an exhaustive proof**: Object-page verification in the ORA continuation can confirm the listed fields, but cannot prove that all 1990–2008 doctoral records in ORA have been enumerated. Some search hits still lack complete author names or `PhD/DPhil/Doctoral` fields and are excluded under the strict threshold; "no qualifying new additions" must not be written as the entire Oxford repository being empty.
3. **Topic boundaries**: Dolbear, as well as most included Caltech records, represent adjacent evidence in software/systems/networking/communications/multi-agent systems; they do not independently prove cryptography, anonymous communications, P2P implementation, or any identity link. The most direct P2P record remains Mehyar (2007), which is already in the main file.

## Operational Conclusions

- Strictly net new this round: **1 from Oxford (Dolbear 2004), 0 from Caltech**.
- The main file already includes most of the Oxford/Caltech entries from previous reports; do not double-count historical round figures such as "5/9/13 new entries" from older reports.
- This report does not duplicate entries into the main file; if formal integration is needed, add a row for Dolbear to the Oxford section of the main file, retaining the above ORA object page link and the "information filtering / computing-adjacent" qualification.
