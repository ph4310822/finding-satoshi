# Tom Pepper / Gnutella Contemporaneous Archive Follow-Up

## Contemporaneous 2000 Coverage

### CNET, 2000-03-14

The [original CNET report](https://www.cnet.com/tech/services-and-software/aols-nullsoft-creates-software-for-swapping-mp3s/) directly interviewed Tom Pepper, identifying him as **Nullsoft product manager**. Pepper explained the architectural difference between Gnutella and Napster: users connect directly to one another, forming a web/tree, rather than relying on a centralized content site. He also stated that Nullsoft planned to release the source code so users could inspect and modify the program, with expected support for Windows, Linux, and other systems.

### Washington Post, 2000-05-18

The [full Washington Post text in the Cypherpunks mailing list archive](https://marc.info/?l=cypherpunks&m=95920612410047&q=mbox) identifies Justin Frankel as the creator of Gnutella, and refers to Tom Pepper as a "software co-creator" and another Nullsoft employee. The article also distinguishes later clone authors such as Bryan Mayland, Gene Kan, Ian Hall-Beyer, and Spencer Kimball from the original Nullsoft authors.

## New Personal Background Leads

The [Tom Pepper profile page](https://en.wikipedia.org/wiki/Tom_Pepper) currently records:

- Born 1975-08-24 in Des Moines, Iowa;
- Co-founded Nullsoft with Frankel;
- Later developed SHOUTcast at AOL with Frankel and Stephen "Tag" Loomis;
- Joined RAZZ after leaving AOL in 2004;
- Continued collaborating with Frankel on NINJAM.

However, the Wikipedia page itself is tagged as an **insufficiently sourced stub**, so the birth date, birthplace, and career details cannot be treated as independently verified primary evidence. They can therefore only be recorded as "public secondary leads," not as confirmed time zone/birth date facts.

## NINJAM Code Provenance Check

Obtained [Justin Frankel's NINJAM repository](https://github.com/justinfrankel/ninjam). The repository README and historical files show:

- The earliest visible commit date in the current repository is 2010-08-16, though the commit contents include historical snapshots such as `wdl_20070509.zip`;
- The copyright header of `ninjam/njclient.cpp` reads `Copyright (C) 2005 Cockos Incorporated`;
- The earliest committer in the git history is Justin Frankel, with no commit identity or email address found for Tom Pepper;
- There is no reliable `Tom Pepper`/`Pepper` attribution in the repository.

This means NINJAM can serve as a personal code proxy for the Frankel/WDL ecosystem, but **cannot serve as a personal code proxy for Tom Pepper**. Previous uses of NINJAM/WDL statistics should be strictly labeled as shared/adjacent project samples rather than Pepper's code fingerprint.

## Code and Tech Stack

The original Nullsoft Gnutella source code remains unlocated. Wayback's `gnutella.nullsoft.com` CDX currently returns empty results/is unavailable, and direct attempts to fetch the original `gnutella.exe` are also blocked by 429 or 404 responses.

Therefore:

- The Windows/Linux multi-platform plan comes from contemporaneous CNET reporting;
- The language and compiler personally used by Pepper remain unverified;
- Subsequent clone code cannot serve as a personal code proxy for Pepper;
- NINJAM/WDL can only serve as a non-contemporaneous, non-exclusively attributed proxy for the Frankel ecosystem and shared project environment.

## Profile Comparison

| Dimension | Result | Assessment |
|---|---|---|
| P2P experience | Co-creator of the original Gnutella project / Nullsoft product lead | Strong match |
| Era | 2000 | Strong match |
| Birth year | 1975-08-24, only from an insufficiently sourced secondary page | Tentative match, low confidence |
| Location/Time zone | Des Moines, Iowa; if true, UTC-6 | Low confidence |
| Network understanding | Directly explained decentralized web/tree architecture | Strong match |
| Language/Platform | Planned support for Windows, Linux; personal language unknown | Partial match |
| Low profile | Lower than Frankel, though still a Nullsoft/AOL employee and public spokesperson | Partial match |
| Source code | Original source missing; NINJAM code cannot be attributed to Pepper | Critical gap |

## Conclusion

CNET and the Washington Post elevate Pepper's role to a **contemporaneously confirmed Gnutella co-creator / Nullsoft project lead**. However, the NINJAM historical repository contains no personal commits or attributions for Pepper, so that project cannot be used to establish his C++ style. Without personal source code, a compiler, or a reliably measurable code fingerprint, Pepper remains a strong P2P/authorship candidate, but not a completed code-matching candidate.
