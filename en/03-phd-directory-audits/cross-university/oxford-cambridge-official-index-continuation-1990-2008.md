# Oxford ORA / Cambridge Official Index Continuation Check (1990–2008): Strict Field and Full-Text Deduplication

## Scope

This round continues checking Oxford ORA and the Cambridge Department of Computer Science and Technology official PhD index, with a time window of **1990–2008 (inclusive)**. Only entries with author, full title, and year/submission date directly provided on the official page are retained; Oxford additionally requires `PhD thesis` / `DPhil` / `Doctoral` to be explicitly stated on the same page. Candidate topics are limited to networked systems/protocols, distributed systems, P2P, cryptography, security, privacy, and directly adjacent software/computer systems topics. After normalizing case, HTML entities, whitespace, and punctuation for authors and titles, entries are deduplicated against the **full text of all Markdown files** in the workspace, rather than against the master file alone.

## Strict Additions (1 entry)

| Year | Official Author Field | Full Title | Official Field Evidence | Area and Deduplication |
|---:|---|---|---|---|
| 2008 | Euan Harris | *Rate limiting in an event-driven BGP speaker* | [Cambridge finished-PhD Official Index](https://www.cl.cam.ac.uk/lists/phd/#edh22): `author=Euan Harris`; `title=Rate limiting in an event-driven BGP speaker`; `submitted=2008-01-31` (the page also lists a subsequent date `2009-05-26`) | BGP speaker, event-driven network routing, and rate limiting, falling under network protocols / networked systems. Full-text search by normalized author + full title showed that this combination had not appeared in existing master files or reports in the workspace; added. |

## Verified but Not Counted as Additions

Most of the security, cryptography, anonymity, distributed systems, and networking titles re-matched in the official indexes during this round already appear in the full text of the master file or existing reports, including Shishir Nagaraja (*Robust covert network topologies*), Tyler Moore (*Cooperative attack and defense in distributed networks*), Gerhard Hancke (*Security of proximity identification systems*), Yu-En Lu (*Distributed proximity query processing*), Feng Hao (*On using fuzzy data in security mechanisms*), George Danezis (*Better anonymous communications*), and Piotr Zielinski (*Minimizing latency of agreement protocols*), among others, and are not returned again.

No search hits in Oxford ORA during this round yielded a record simultaneously satisfying 1990–2008, author/full title/year plus same-page doctoral fields, and non-duplication across the full text; therefore, Oxford has 0 additions in this round.

## Conclusion

After strict field, time-window, topic, and full-text deduplication in this round, **1 addition** is returned: Euan Harris (2008). Oxford ORA has **0 entries**. This represents the incremental result of this round and does not claim that all 1990–2008 doctoral records in both repositories have been exhausted; the master file was not modified.
