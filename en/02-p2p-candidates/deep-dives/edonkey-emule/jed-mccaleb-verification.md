# Jed McCaleb / eDonkey2000 Verification

## New Primary / Contemporaneous Reporting: Los Angeles Times 2005

[The Los Angeles Times, “The Piracy Arms Race”, 2005-10-02](https://www.latimes.com/archives/la-xpm-2005-oct-02-fi-piracytwo2-story.html) provides the strongest evidence to date of McCaleb's early role:

- The article describes McCaleb as the **lead programmer** at MetaMachine, the company behind the eDonkey file-sharing software;
- MetaMachine had only a handful of employees, and McCaleb worked with the programming team in a small office on West 21st Street in Lower Manhattan;
- The article states that he and his team designed eDonkey to enable users to find and download files while avoiding bogus/broken files as much as possible;
- The article quotes his view on Napster: what truly appealed to him was combining a large number of users' hard drives into one giant shared resource, rather than simply free music;
- The article states that he is from Arkansas, studied physics at UC Berkeley for about a year before dropping out in 1994, and subsequently worked as a coding mercenary in San Francisco, writing Apple Macintosh shareware games;
- Around 2000, drawn by the Napster/P2P concept, he left his job and returned to his San Francisco apartment to develop his own file-sharing system.

This contemporaneous feature article confirms more reliably than later Wikipedia material that McCaleb was not merely a founder or CTO, but the **actual lead programmer**; it also confirms his US locations around 2000 and his Apple Macintosh programming background.

## Technical Descriptions

The article describes eDonkey's technical characteristics:

- Files are downloaded by segment;
- Each segment is verified;
- Built-in protections exist against mismatches between filenames and actual content;
- The team continuously dealt with search pollution and bogus files.

These points are a journalist's summary of product features and cannot be directly attributed to McCaleb's code, but they show his long-term involvement in P2P search, integrity verification, and anti-pollution problems.

## Profile Comparison Update

| Dimension | Result | Assessment |
|---|---|---|
| P2P experience | Developed eDonkey starting in 2000; still lead programmer in 2005 | **Very strong match** |
| Birth year | 1975-06-08; 2005 article states age 30, broadly consistent | Strong match |
| Location/Timezone | Arkansas→Berkeley→San Francisco; 2005 Lower Manhattan | North America match; possibly UTC-8 in 2000, later UTC-5 |
| Solo programming | 1990s Apple Macintosh shareware games; independent P2P development after 2000 | Strong match |
| C++/Windows | Original MetaMachine software was closed-source C++/Windows; however, article mentions early Mac shareware | Project matches; personal early platform history is mixed |
| Cryptography | Contemporaneous article does not directly mention cryptography; later sources mention Berkeley P2P/crypto exposure | Directional support only |
| Low profile | Still a small team and quiet lead programmer in 2005 | Match |
| Source code | Original source code remains unavailable | Critical gap |
| Writing fingerprint | A small number of interview quotes exist, far too few to quantify | Cannot be scored |

## Conclusion

McCaleb is now one of the strongest P2P coding candidates on the archival level: contemporaneous reporting directly calls him lead programmer and describes his personal development continuity from Apple Macintosh shareware to eDonkey. Compared with Hearn, McCaleb's actual code authorship and C++ project evidence are clearer; compared with Marshall, he has no comparable source code. He still cannot be identified as Satoshi because the original MetaMachine source code is missing, and early Macintosh experience does not map directly onto Bitcoin v0.1's wxWidgets/Win32 style.
