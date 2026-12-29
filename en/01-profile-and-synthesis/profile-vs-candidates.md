# Profile vs. Candidate List (Axis-by-Axis Comparison)

For the profile basis, see `satoshi-profile.md`; for candidate scores, see `satoshi-fingerprint-comparison.md`; and for the Stokes verification, see `stokes-verification.md`.

## Seven Axes of the Profile (Used for Comparison)

| # | Axis | Profile Value (Measured) |
|---|---|---|
| A | **Birth Year** | **ca. 1965–1978**, median 1971–1975; ≥1985 essentially ruled out |
| B | **Timezone / Schedule** | Sleep window 05–13 UTC, peaks at 16–18 and 21–23 UTC → **Americas (UTC-5 to -8 all compatible, UTC-5 best fit)**; Europe (UTC+0/+1) and Asia-Pacific (UTC+8/+9/+11) **ruled out** |
| C | **Code Formatting** | 4 spaces (0% tabs), `if (x)` without inner spaces, `return x`, predominantly `//` comments, C-prefixed class names, **`f` booleans**, lowercase `pnode`, `NULL`, raw pointers, no namespaces |
| D | **Tech Stack** | 2000s Windows desktop C++; **wxWidgets (not MFC)** + Win32 + OpenSSL + STL + C++98 dialect |
| E | **Domain Knowledge** | Cryptography (ECDSA/PoW/Merkle/timestamp chain) + P2P networking (DoS/topology) + monetary theory (seigniorage, deflation, trusted third parties) |
| F | **Circles / Motivation** | Read b-money(1998), Hashcash(2002), Merkle(1980), Haber–Stornetta(1991/93/97), Feller(1957); **but not active on public forums** (all 539 posts were on the bitcoin forum; first appeared on metzdowd only in 2008-10) |
| G | **Language & Persona** | **Double space after sentences 96.1%**, writes `e-mail` (9/9), hyphenated `peer-to-peer`, mixed UK/US spelling, contractions 28.3/1,000 words, 17-word sentence length, predominantly first-person singular, minimalist and restrained, zero self-disclosure |

## Axis-by-Axis Comparison

Legend: ✓ Matches / ~ Does not conflict but does not support / ✗ Conflicts

| Candidate | A Birth Year | B Timezone | C Code Formatting | D Tech Stack | E Domain Knowledge | F Circles / Motivation | G Language & Persona |
|---|---|---|---|---|---|---|---|
| **Michael Stokes** | ✗ **Born 1981–82** (Mercora official page 2004-11 "22 years old", first-party) | ✗ **Australia** (Perth WA 6014) | ✗ tabs 95.4%, `if ( x )` 99.7%, `BOOL bFoo` 1504, `pFoo` camelCase | ~ Windows ✓, but MFC/ATL stack | ✗ No cryptography track record | ✗ Outside the circle, 0 posts | ✗ Double spaces 52.9%, `peer to peer` 22/22, never uses e-mail |
| **Vincent Falco** | ? Unknown | ? Unknown (BearShare, US) | ~ ② Source code unavailable (9/11 compensated using DSPFilters) | ✓ Windows P2P | ✗ None | ✗ | ? |
| **Gavin Andresen** | ~ ca. 1970s (public sources vary) | ✓ **US East UTC-5 (best fit)** | ✗ Unix style, 4 spaces ✓ but no C prefix (CScheduler came later) | ✗ Unix/cross-platform, not Windows desktop | ~ Strong engineering, weak cryptography | ✗ Got involved only in 2010, outside the circle | ✗ Blog writes `email` rather than `e-mail`, contractions 15.6/1,000 words (lower than 28.3) |
| **Wei Dai** | ~ ca. mid-1970s (inferred from having released Crypto++ in 1995) | ✓ **Plausible**, Seattle UTC-8 | ✗ **tabs** (measured in cryptlib.cpp: 536 tabs / 20 spaces), no C prefix, no `f` booleans | ~ Superb C++, but Unix/cross-platform | ✓✓ Cryptography + b-money | ✓ Core insider (b-money 1998) | ✗ b-money text has **only 23% double spaces** (vs 96.1%), strictly American spelling |
| **Paul Le Roux** | ✓ ca. 1974 (public reports) | ✗ Peripatetic worldwide | ✗ C rather than C++, tabs, large `/* */` block comments | ✗ Non-MFC stack | ~ Knows cryptography (E4M) | ✗ Not a cypherpunk | ? No public text corpus |
| **Jed McCaleb** | ✓ ca. 1974–75 (public reports) | ✓ Plausible, US West UTC-8 | ✗ camelCase, tabs, `return(x)`, not Windows-first | ✗ Cross-platform | ✗ No cryptography track record | ✗ Outside the circle | ? |
| **Len Sassaman** | ✗ **Born 1980** (outside the range; age 28 in 2008) | ✓ Plausible, US West UTC-8 | ✗ **C rather than C++**, block comments; Allman braces and `if (x)` both ✓ | ✗ Unix | ✓ Cryptography + anonymity networks | ✓✓ Core insider | ? |
| **Kevin Hearn** | ? Unknown | ✓ **Ontario UTC-5 (second best fit)** | ? Closed-source, **cannot be scored** | ✓ Independent Windows C++ developer | ~ Background with "cryptographic applets" | ✗ No record in the circle | ? |
| **Adam Back** | ✓ ca. 1970 (public reports) | ✗ **UK UTC+0**: European daytime (hours 06–14) is precisely his lowest-posting window | ✗ C, snake_case, tabs, `/* */`, no C prefix | ✗ Unix/C | ✓✓✓ Hashcash | ✓✓✓ Core insider | ~ Frequent talks/public appearances (at odds with the "zero self-disclosure" persona, though not hard evidence) |

① Most entries in the Birth Year column reflect **commonly cited public figures, without primary-source records obtained for each individual**; only Stokes's 1981–82 is from a **first-party document** (the Mercora team page), and Sassaman's 1980 is also a matter of public record.
② Falcon's 9/11 score was compensated using DSPFilters (an audio library, not P2P code), so its representativeness is inherently weak.

## Conclusion

**Not a single candidate satisfies A+B+C+D+E+F simultaneously.**

Looking axis by axis at who is ruled out by what:
- **B Timezone** (Americas window) → directly rules out Back (UK) and Stokes (Australia); retains Andresen, Dai, McCaleb, Sassaman, and Hearn in US East/West.
- **A Birth Year** (1965–1978) → pushes Sassaman (1980) and **Stokes (1981–82)** outside the range; Back (1970), Le Roux (1974), and McCaleb (1974) fall within the range.
- **C+D Code & Platform** (2000s Windows desktop C++ + wxWidgets stack + 4 spaces + C prefix + `f` booleans) → rules out Back, Dai, Le Roux, Sassaman, and McCaleb (all tabs / Unix / C stacks); leaving only the Windows camp of Falco, Hearn, and Stokes, with Stokes further eliminated threefold by A, B, and C.
- **E+F Domain Knowledge & Circles** → the only remaining candidates with a genuine cypherpunk reading history are Dai, Back, and Sassaman, and all three fail on C+D.
- **G Language** → in the measured samples, only Stokes (52.9%) and Dai (23%) have measurable text, and both are far from 96.1%.

**Thus, this profile instead yields a consistent conclusion**: the closest fit for Satoshi Nakamoto is — **an independent developer born in 1965–1978, in an Americas timezone (leaning US East), who wrote Windows desktop C++ around the year 2000 (using wxWidgets rather than MFC), privately read the b-money/Hashcash/Merkle academic lineage, and did not post on the cypherpunk mailing list**.

**This person is not on this list.** Everyone already named has a hard conflict on at least one axis; Hearn is the only one who is "neither ruled out nor verifiable" (closed-source + timezone fit + unknown birth year), so what is genuinely worth following up on are his birth year and code.

## A Methodological Correction (From This Comparison)

Axis B of the profile can only narrow the range to the "**Americas**" and cannot lock it to UTC-5:
- If UTC-5: sleep hours 00–08, peaks at hours 11–13 and 16–18 — most natural.
- If UTC-8: sleep hours 21–05, peaks at hours 08–10 and 13–15 — also plausible, just an early sleeper.
- UTC+0 (Europe): 05–13 UTC is hours 06–14 (virtually no posts during daytime) → **ruled out**.
Therefore, the Pacific timezone of Dai / McCaleb / Sassaman **cannot** be ruled out by the timezone axis; they are ruled out by the code and writing axes.
