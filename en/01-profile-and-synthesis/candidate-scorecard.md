# Candidate Scorecard (Quantified by Axis Based on `satoshi-profile.md`)

> Methodology: **The score measures "profile fit" against the Satoshi Nakamoto profile, not "the probability of being Satoshi."**
> The profile itself was reverse-engineered from Bitcoin v0.1 + Satoshi Nakamoto's text corpus, so by definition Satoshi himself = 100 points; this 100 is merely the zero point of the scale, not a conclusion.
> Unverified items are **conservatively credited at 50% of that axis's weight and marked with `?`** (this is neither a judgment of "match" nor "mismatch").

## 0. Weight Table (Total 100)

| # | Axis | Weight | Full-Score Criteria (from `satoshi-profile.md` §5/§3) |
|---|---|---:|---|
| 1 | Era: Mature P2P system prior to 2008-01 | 15 | Self-written P2P protocol/client from 2000–2003, and not purely centralized |
| 2 | Platform & Language: Windows desktop C++ | 15 | Win32 desktop C++ (supported by source code or first-hand technical self-accounts) |
| 3 | GUI Toolchain: wxWidgets route > MFC | 8 | Confirmed wxWidgets or non-MFC custom-drawn Win32 |
| 4 | **Code Fingerprint** (4 spaces / `if (x)` / Allman / C-prefixed classes / `f` booleans / `NULL` / raw pointers / `//`-only comments / Hungarian prefixes / pointer attached to type / penalty for pointer attached to variable) | **18** | Matches v0.1 item by item |
| 5 | **Textual Fingerprint** (double space after periods 96% / `e-mail` / no em dash / mixed British/American spelling / short sentences with minimal pleasantries) | 9 | Sufficiently long contemporaneous personal text available for statistical analysis |
| 6 | Capabilities: Cryptographic primitives + custom serialization/network stack | 12 | Wrote their own encryption layer and network stack |
| 7 | Literature: b-money / Hashcash / monetary theory | 5 | Reading history or evidence of use |
| 8 | Time Zone: UTC-5/-6 nocturnal schedule | 8 | North America Eastern/Central and schedule aligns |
| 9 | Generation: 1965–1978 (median 1971–75) | 5 | Credible birth year falling within the range |
| 10 | Low Exposure / Solo Independent | 5 | Virtually unknown around 2008, completed solo |

## 1. Main Leaderboard (Tier A + Newly Added This Round)

| Candidate | Total | 1 Era | 2 Platform | 3 GUI | **4 Code** | **5 Text** | 6 Capability | 7 Literature | 8 Time Zone | 9 Generation | 10 Low Exposure | Code Axis Status | Biggest Gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **Jason Rohrer** (MUTE 2003) | **76** | 15 | 15 | 8 | **3** | 7 | 11 | 2 | 7 | 4 | 4 | **Clear Conflict** (8–9 of 12 items inverted) | Disqualified outright by code fingerprint; no trace of b-money/Hashcash |
| **Vincent Falco** (BearShare 2000) | **66** | 15 | 13 | 4 | 5? | 5 | 10 | 0 | 8 | 4 | 2 | **Unverified** (no contemporaneous source/PE; modern proxy partially conflicts) | No direct quote on GUI toolchain and "not using MFC"; high exposure after 2001 |
| **Justin Frankel** (Gnutella 2000 / WASTE 2003) | **63** | 15 | 14 | 3 | 8? | 1 | 11 | 1 | 6 | 4 | 0 | **Proxy Sample Partially Close** (4 spaces 96%, `if (x)` 97%, `NULL`; but pointer attached to variable 85%, few C-prefixed classes) | Original source code never released; extremely high exposure |
| **John Marshall "Swabby"** (Gnucleus 2000) | **58** | 15 | 14 | 0 | 6 | 2 | 9 | 0 | 7 | 0? | 5 | **Clear Conflict** (tabs 86.8%, `if(x)` 81.8%, no `f` booleans) | GUI is **MFC** (opposite of profile); birth year unverified |
| **Kevin Hearn** (WinMX 2000) | **53** | 15 | 11? | 2 | 0 | 3 | 9 | 0 | 8 | 0? | 5 | **Unverified** (fully closed-source) | **Generation gap** (earlier 1969-07-03 was a namesake mix-up, retracted); company stack is MFC; no source code |
| **Tom Pepper** (Gnutella 2000) | **52** | 15 | 11 | 3 | 4? | 0 | 8 | 0 | 5? | 2? | 4 | Proxy sample partially close (NINJAM is non-contemporaneous and non-solo) | Source code unreleased; birth year/time zone rely on a single Wikipedia source; no text sample |
| **Jed McCaleb** (eDonkey2000 2000) | **52** | 15 | 12 | 3 | 0 | 0 | 10 | 0 | 6 | 4 | 2 | **Unverified** (closed-source) | No source code; extremely high later exposure (Mt.Gox/Ripple/Stellar) |
| **Zooko Wilcox-O'Hearn** (Mojo Nation 2000) | **51** | 15 | 4 | 0 | 2 | 3 | 12 | 4 | 6 | 4 | 1 | Mismatch (C/Python/Unix) | Non-Windows, non-C++ desktop; high exposure |
| **Nir Arbel** (Soulseek 2000–) | **44** | 15 | 8 | 2 | 0 | 4 | 10 | 0 | 0? | 0? | 5 | **Unverified** (closed-source) | Time zone/birth year completely unverified; architecture is a centralized Linux server |

**Note on Unverified Items (`?`)**: Hearn's axes 2/9, Tom Pepper's axes 8/9, and Arbel's axes 8/9 are all "not found" and credited at 50%. Even if these are filled in with concrete data, the scores will only shift within ±10 unless the discovered answers turn out to be "North America + 1965–78".

## 2. Newly Unearthed Candidates This Round (Tier B+, Originating from Litigation Records)

| Candidate | Total | 1 Era | 2 Platform | 3 GUI | 4 Code | 5 Text | 6 Capability | 7 Literature | 8 Time Zone | 9 Generation | 10 Low Exposure | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Darrell Smith** (Morpheus 1.x/2.0) | **45** | 15 | 13 | 3 | 0 | 0 | 9 | 0 | 5 | 0? | 0 | Platform/era fit the profile closely, but **named under oath twice in federal court → hard disqualification on exposure**; Scottsdale AZ = UTC-7 |
| **Rob Adamson** (Morpheus 2.0, 2002) | **44** | 15 | 12 | 3 | 0 | 1 | 8 | 0 | 0? | 0? | 5 | **Highest uncertainty and most worth filling out the dossier**: native Win32 C++ + ultra-low exposure, but birth year/location/full name all blank |
| **Paul Panetti** (Morpheus, 2001–) | **41** | 15 | 12 | 3 | 0 | 0 | 7 | 0 | 0? | 0? | 4 | Same as above, with an even thinner identity trail (only a single "software engineer" mention in the court ruling) |

> All three scores are held down by "axes 8/9 unverified." If **Adamson or Panetti is confirmed to be in the Eastern/Central US and born in 1965–78**, their score would jump to **approx. 65–70**, moving straight into the top two.

## 3. Tier B / Excluded Controls (Checking Whether the Scale Is Reasonable)

| Candidate | Total | Disqualified By |
|---|---:|---|
| **David Mazières** (Kademlia 2002) | 49 | Unix/academic, non-Windows desktop, no GUI |
| **Bram Cohen** (BitTorrent 2001) | 46 | Python/Unix, extremely high exposure |
| **Ludvig Strigeus** (µTorrent 2005) | 44 | Full score on platform, but born 1981 + Sweden, code axis closed-source |
| **Ian Clarke** (Freenet 2000) | 37 | Java + Ireland |
| **Juergen Buchmueller** (Entropy 2002–06) | 31 | ANSI C + Cygwin + browser UI + Germany; identified by name this round |
| **LimeWire Team (18 named members)** | ≤33 | Java/Swing team + high exposure; identified by name this round |

→ The ranking is internally consistent overall: **only three people reach 60+ (Rohrer, Falco, Frankel), and each of the three is blocked by "code conflict," "no code," and "original code unreleased," respectively.**

## 4. Four Caveats When Reading This Scorecard

1. **On the 27-point code + text axes, the vast majority of candidates have a blank sheet.** The only ones with usable contemporaneous samples are Rohrer (87,755 lines of ≤2008 code), Frankel/Pepper (later NINJAM proxy), Marshall (46,260 lines of GnucDNA), and non-candidates such as eMule/DC++. Consequently, score differences are actually driven mainly by "**whether source code exists**," rather than by "how similar they look."
2. **A high score does not equal high suspicion.** Out of Rohrer's 76 points, he scores only 3 on the 18-point code axis — his high score comes from being "the type of person most easily described by public information in the profile," yet he fails precisely on the make-or-break axis.
3. **The confidence level of the profile itself is "low-to-medium"** (as noted in `satoshi-profile.md` §7.3 itself). Therefore, the upper bound of precision for this table is at best ±10 points; do not treat it as a precision instrument.
4. **Ranking Takeaways (After This Round)**:
   - The only person who simultaneously has a "high profile score + has not been falsified" is **Falco (66)**; his score is still missing those 4 points for the GUI toolchain and 13 points for code.
   - **Rob Adamson (44) is the one with the lowest score yet the "highest potential ceiling"** — because he has the most unverified items, while all of his known items (native Win32 C++, ultra-low exposure) lie squarely on the positive axes of the profile.
   - If "we can only do one thing in the next round": **verify the birth years and locations of Adamson / Panetti**, as that is the only action across the entire table capable of producing a structural jump (+20 or more) in someone's score.
