# CaltechTHESIS Official Continuation Audit (1990–2008): Strict Doctoral Field, Title/Year, and Master File Deduplication

## Criteria

- Official scope: CaltechTHESIS 1990–2008 (inclusive) annual indexes and their item pages; example annual index entry points: [1990](https://thesis.caltech.edu/view/year/1990.html), [2008](https://thesis.caltech.edu/view/year/2008.html), [Computer Science option](https://thesis.caltech.edu/view/option/compsci.html).
- Accepted only records where the same official entry explicitly provides all together: full author, full title, thesis year, `Dissertation (Ph.D.)`.
- Topics are restricted to security, privacy, cryptography, distributed systems, P2P, networks/protocols, or direct/explicit adjacencies in software or computer systems; ordinary "network/system/computer" titles are not automatically promoted to security or P2P.
- Deduplicated against the full text of `bitcoin-prehistory-findings/current-findings-and-conclusions.md` and local Caltech continuation audit files by normalized "author + full title"; Caltech eprint URLs were also checked. Master's/Engineer's theses are not counted toward doctoral results.

## Result: Null (0 New Entries)

In this round, all annual HTML files for CaltechTHESIS 1990–2008 saved in the workspace and existing continuation audit results were re-verified for title/author/year/doctoral fields, and no record was found that simultaneously satisfies:

1. Official `Dissertation (Ph.D.)` field;
2. Thesis year within 1990–2008 (inclusive);
3. Target topic scope of security, privacy, distributed networks, or P2P;
4. Absent from both the master file and existing Caltech records.

Therefore, this round **returns no new records, and the master file is not modified**. "Null" here means the net increment after strict deduplication is empty, not a claim that the entire CaltechTHESIS repository has been mathematically exhausted.

## Re-verified Boundaries and Disposition

- Strongly relevant records already in the master file / continuation audits (for example, Mortada Mehyar 2007 on P2P file sharing, Lihao Xu 1999 on distributed storage, Chenggong Charles Fan 2001 on fault-tolerant clusters of networking elements, Eve Meryl Schooler 2001 on group communication protocols, as well as existing networking/routing/distributed systems entries) are all deduplicated by author + full title and not returned again.
- Other doctoral records whose titles contain `distributed`, `network`, `protocol`, `routing`, `fault-tolerant`, or `storage` are deduplicated if they already appear in the master file / existing Caltech reports; if they are merely general wireless propagation, control, network coding, parallel, or applied network adjacencies, they are not re-characterized as dedicated studies in security, privacy, or P2P.
- Official records such as Peter Carlin's *Distributed linear algebra on networks of workstations* and Cristian Țăpuș's *Kernel Level Distributed Inter-Process Communication System (KDIPC)* are Master's theses and continue to be excluded.
- Relevant Ph.D. records obtained from supplementary verification of the 1993 annual index are also already in the master file or existing summaries, forming no new entries.

## Conclusion

**CaltechTHESIS 1990–2008: 0 new entries; strictly null.**
