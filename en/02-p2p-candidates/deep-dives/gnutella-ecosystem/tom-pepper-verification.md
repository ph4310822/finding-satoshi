# Tom Pepper / Gnutella Verification

## Contemporaneous Authors and Roles

[CNET, 2000-03-14](https://www.cnet.com/tech/services-and-software/aols-nullsoft-creates-software-for-swapping-mp3s/) directly interviewed Tom Pepper and identified him as **Nullsoft product manager**. Pepper explained the architectural difference between Gnutella and Napster: users connect to one another to form a web/tree, rather than relying on centralized content sites. He also said Nullsoft planned to release the source code so users could view and modify the program, and expected to support systems such as Windows and Linux.

[Washington Post 2000-05-18 full-text archive](https://marc.info/?l=cypherpunks&m=95920612410047&q=mbox) describes Justin Frankel as the creator of Gnutella, and refers to Tom Pepper as "software co-creator" and another Nullsoft employee. The article also distinguishes later clone authors such as Bryan Mayland, Gene Kan, Ian Hall-Beyer, and Spencer Kimball from the original Nullsoft authors.

[WIRED 2000-03-15](https://www.wired.com/2000/03/open-source-napster-shut-down/) further states that Frankel/Pepper developed Gnutella, and that AOL characterized the project as an unauthorized freelance project and shut down the download page.

## Source Audit of Personal Background Leads

[Tom Pepper Wikipedia page](https://en.wikipedia.org/wiki/Tom_Pepper) records:

- Born 1975-08-24 in Des Moines, Iowa;
- Co-founded Nullsoft with Frankel;
- Later developed SHOUTcast at AOL with Frankel and Stephen "Tag" Loomis;
- Left AOL in 2004 and joined RAZZ;
- Continued collaborating with Frankel on NINJAM.

In this round, the page's wikitext was inspected: the sole reference for the birth date and birthplace is Andrew Oram's *Peer-to-peer: harnessing the benefits of a disruptive technology* (O’Reilly, 2001), while parts of the remaining career details on the page are marked citation needed. That is, 1975/Iowa is not unsourced, but currently remains a secondary bibliographic citation from a 2001 book, and no independent contemporaneous archive or primary personal record has yet been found. It should be recorded as "bibliographically sourced but not independently verified" and cannot be treated directly as a high-confidence time-zone fact.

## NINJAM Code Provenance Check

Retrieved [Justin Frankel's NINJAM repository](https://github.com/justinfrankel/ninjam). The repository README and historical files show:

- The earliest visible commit date in the current repository is 2010-08-16, though it includes historical snapshots such as `wdl_20070509.zip`;
- The copyright header of `ninjam/njclient.cpp` is `Copyright (C) 2005 Cockos Incorporated`;
- The earliest committer in the git history is Justin Frankel, with no commit identity or email found for Tom Pepper;
- There is no reliable `Tom Pepper`/`Pepper` attribution in the repository.

This means NINJAM can serve as a personal code proxy for the Frankel/WDL ecosystem, but **cannot serve as a personal code proxy for Tom Pepper**.

## Code and Tech Stack

The original Nullsoft Gnutella source code remains unfound. Wayback's `gnutella.nullsoft.com` CDX currently returns empty results/is unavailable, and direct attempts to fetch the original `gnutella.exe` are also blocked with 429 or 404.

Therefore:

- The Windows/Linux multi-platform plan comes from contemporaneous CNET reporting;
- The language and compiler Pepper personally used are unverified;
- Subsequent clone code cannot serve as a personal code proxy for Pepper;
- NINJAM/WDL can only serve as a non-contemporaneous, non-exclusively attributed proxy for the Frankel ecosystem and shared project environment.

## Profile Comparison

| Dimension | Result | Assessment |
|---|---|---|
| P2P Experience | Co-creator of the original Gnutella project / Nullsoft product lead | Strong Match |
| Era | 2000 | Strong Match |
| Birth Year | 1975-08-24, O’Reilly 2001 bibliographic source cited by Wikipedia, not yet independently verified | Tentative Match, Low-to-Medium Confidence |
| Location / Time Zone | Des Moines, Iowa, UTC-6 if confirmed | Low-to-Medium Confidence |
| Network Understanding | Directly explained decentralized web/tree architecture | Strong Match |
| Language / Platform | Planned support for Windows and Linux; personal language unknown | Partial Match |
| Low Profile | Lower than Frankel, yet still a Nullsoft/AOL employee and public spokesperson | Partial Match |
| Source Code | Original source code missing; NINJAM code cannot be attributed to Pepper | Critical Gap |

## Conclusion

CNET, the Washington Post, and Wired elevate Pepper's role to **contemporaneously established Gnutella co-creator / Nullsoft project lead**. The 1975/Iowa lead has a 2001 O’Reilly bibliographic source, but has not yet been independently verified; it should not be treated as confirmed birth-date/time-zone evidence. Without personal source code, compiler information, or a code fingerprint that can be reliably measured, Pepper remains a strong P2P/authorship candidate, but not a completed code-match candidate.
