# Oxford ORA 2008 ad hoc authentication and Historical Security Records: Follow-up Verification Results

## Strict Criteria

Only records from 1990–2008 (inclusive) where the same Oxford ORA object page simultaneously verifies: author, full title, year, and `PhD thesis` / `Type of award: DPhil` / `Level of award: Doctoral` are included. Subsequently, deduplication is performed against the main file `bitcoin-prehistory-findings/current-findings-and-conclusions.md` and workspace reports by author + full title + year/ORA UUID. Journal articles, conference items, records missing doctoral fields, and records outside the year window are not promoted.

## Direct Verification: ad hoc authentication

- [Authenticating ad hoc networks by comparison of short digests](https://ora.ox.ac.uk/objects/uuid:3e19d041-77a8-42de-a2d0-f464a6166b75)
- ORA page fields: `citation_author=Nguyen, L`, `citation_author=Roscoe, A`; `citation_title=Authenticating ad hoc networks by comparison of short digests`; `citation_date=2008`.
- On the same page, `Type of work` is **Journal article**, listing the journal *Information and Computation*, volume 206, issue 2–4; it is not a thesis, and the page does not have the `PhD thesis` / `Type of award: DPhil` / `Level of award: Doctoral` combination required under these criteria.
- Conclusion: The direction is highly relevant (authentication protocols via human–machine comparison of short digests, without PKI/shared secrets/trusted third parties), but this is a 2008 journal article, not an includable Oxford DPhil/Doctoral record; not added and not written to the main table.
- Oxford Computer Science's [corresponding publication page](https://www.cs.ox.ac.uk/publications/publication581-abstract.html) is consistent with the ORA object page and cannot substitute for doctoral degree evidence.

## Other Historical Security Hits

- [Practical security solutions for serial data bus networks](https://ora.ox.ac.uk/objects/uuid:c9144c13-7680-4f3d-ad01-fe7352e4ce28): The same page indeed has `PhD thesis`, `DPhil`, and `Doctoral`, but `citation_date=2022`, which is outside the 1990–2008 window; excluded.
- [Securing web services for deployment in health grids](https://ora.ox.ac.uk/objects/uuid:a3512de2-be6d-4afb-95d1-06416afb678f): 2006, but the same page has `Type of work=Journal article`, not a doctoral record; excluded.
- [Towards secure Grid-enabled healthcare](https://ora.ox.ac.uk/objects/uuid:4303f5a5-851b-4d0a-88a5-ac870e0d5518): 2005; the same page is an article-type record without closed doctoral fields; excluded.
- [Research directions for trust and security in human-centric computing](https://ora.ox.ac.uk/objects/uuid:386440f1-d98c-4758-a0bf-079723816a58): 2004; the same page is a research-directions/article-type record without closed doctoral fields; excluded.

## Deduplication Conclusion

This round adds **0** strict new entries for "Oxford ORA 2008 ad hoc authentication and other historical security records". `Authenticating ad hoc networks by comparison of short digests` is a highly relevant but non-doctoral object; the remaining historical security hits are either articles, outside the window, or missing same-page DPhil/Doctoral fields. The main file is unmodified; the returned result is **blank (0 strict new additions)**, though this does not constitute an exhaustive proof of the entire Oxford 1990–2008 repository.
