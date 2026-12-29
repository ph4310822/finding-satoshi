# Tier A #1 Verification: Jason Rohrer (MUTE)

**Bottom line up front**: **Extremely high match at the profile level, severe mismatch at the code-fingerprint level.** Across 12 code features, only 2–3 match Bitcoin v0.1, while 8–9 explicitly conflict. On the prose level, by contrast, he is fairly close.

## 1. Sampling Notes

The official MUTE tarballs could not be retrieved this time: SourceForge (including all mirror domains), OSDN, Gentoo distfiles, and FreeBSD distcache all returned 403/404, and the Wayback Machine only archived the download page without the archive files themselves.

**Substitute sample**: Rohrer's own cross-platform library **minorGems** (`github.com/jasonrohrer/minorGems`)—MUTE's networking/protocol code lives directly inside it (`network/p2pParts/`, `protocol/p2p/`, with file headers recording 2003–2008 modification logs and noting "Copied from the konspire2b project").

- Total: 637 files / 118,040 lines
- **Filtered to files with earliest header date ≤ 2008**: **485 files / 87,755 lines of code** (the figures in the table below use this "pre-2008 subset")

## 2. Code Fingerprint Comparison (Same Script)

| Feature | Bitcoin v0.1.0 | Rohrer (≤2008 subset) | Verdict |
|---|---|---|---|
| Indentation | 4 spaces **100%**, tabs 0 | **tabs 42.5%** / 4 spaces 57.5% | ✗ Mixed tabs |
| `if` style | `if (x)` **100%** | **`if(x)` 85.8%** (no space) | ✗ Opposite habit |
| Spaces inside parentheses | 11 occurrences | 4,122 occurrences | ✗ |
| Braces | Functions Allman (55% line-leading `{` overall) | **K&R same-line 71.6%** (same-line `{` for functions too) | ✗ |
| Comments | `//` 4,145 vs `/*` **25** | `//` 7,942 vs **`/*` 6,020** (each file carries a "Modification History" block) | ✗ |
| Hungarian prefixes | n=118 / str=29 / psz=9.7 (per 1k lines) | **n=1.0 / str=0 / psz=0** | ✗ |
| `C`-prefixed class names | **76** (CBlock, CTransaction…) | **1** (COMPort) | ✗ |
| Boolean prefix | `bool fFoo` **139** | **0** (Rohrer uses `char` as boolean) | ✗ |
| `m_` member prefix | 95.5/1k lines | **0** (he writes `mAddress`, without underscore) | ✗ |
| Pointer asterisk | Type-attached `Type* p` **91%** | **Variable-attached `Type *p` 88%** | ✗ Completely opposite |
| Null pointer | `NULL` 446, `nullptr` 0 | `NULL` 1,590, `nullptr` 0 | ✓ |
| Method naming | `GetHeight()` (PascalCase) | `isLookupDone()`, `copy()` (camelCase) | ✗ |

Note: His file headers feature item-by-item `Modification History` changelogs ("2003-August-7 Jason Rohrer / Created."), a habit completely absent from Bitcoin v0.1.

## 3. Prose Fingerprint Comparison (His Protocol Documentation)

Sample: `protocol/p2p/` inside minorGems (including "Generic peer-to-peer protocol notes", 2001 LaTeX) + `doc/`, totaling 3,547 words.

| Feature | Satoshi | Rohrer | Verdict |
|---|---|---|---|
| Double space after period | 96.1% | **88.7%** | ✓ Very close |
| `peer-to-peer` hyphenated | 6 / unhyphenated 0 | **4 / 0** | ✓ |
| Contraction density | Emails 19/1k words, whitepaper 0 | Technical docs 2.5/1k words | ~ Same formal register |
| British spelling | neighbour / colour (in code) | 0 | ~ |
| e-mail | 4 | No sample | — |

## 4. Remaining Profile Axes (Recap)

| Axis | Rohrer | Verdict |
|---|---|---|
| Birth year | **1977-11-14** | ✓ Within window (upper edge) |
| Timezone | 2004 US East Potsdam NY → 2008 New Mexico (UTC-7) | ✓ Americas |
| Platform | **C++ + wxWidgets** (MUTE's GUI is wxWidgets), MinGW/CodeWarrior | ✓ Textbook match |
| P2P experience | Konspire2b(2002), MUTE(2003), Ants; **already writing P2P protocol notes in 2001** | ✓ |
| Cryptography | Wrote **HardEncrypt** (encryption tool) in 2001; MUTE has built-in anonymous routing and encryption layer | ✓ |
| Visibility | Virtually unknown before 2008 (only became well-known after 2007 for indie games) | ✓ |
| Solo development | Entirely solo, public-domain releases | ✓ |

## 5. Assessment

- **Passes six of seven profile axes**, hitting "wxWidgets + C++ + birth year + Americas timezone + anonymous P2P + cryptographic literacy" almost item by item—making him the closest fit so far.
- However, **code fingerprinting rules him out**: mixed tab indentation, spaceless `if(x)`, K&R same-line braces, large `/* */` changelog blocks, no Hungarian notation, no `C`-prefixed class names, no `f` prefix for booleans, and variable-attached pointer asterisks. These are not things "editor settings can change"—**naming and brace culture operate at the habit level**.
- In turn, this actually validates the hardest part of the profile: **Bitcoin v0.1's combination of "all-Allman + `if (x)` + `C` prefix + Hungarian notation + type-attached pointer asterisk + pure `//` comments" is a minority style even among Windows C++ developers**; Rohrer's "Unix-like personal C++ style" is actually the more typical hand-written style. Therefore, in the next round of screening, **code fingerprinting remains a single-vote veto**, and the profile is only used to shortlist candidates.

## 6. Next Steps

1. Run the same method on **Falco** (BearShare is closed-source → can only substitute with the DSPFilters audio library, weak representativeness) and **Gnucleus ("Swabby")** (Windows C++, need to confirm whether it uses WTL rather than MFC; if so, its match would exceed Rohrer's).
2. Among Tier A candidates with confirmed birth year/timezone, the only ones left with testable code are really Gnucleus, WASTE (Frankel), and a few pseudonymous projects.
3. If all candidates with available source code fail on the code axis, it indicates the target is more likely **someone who left no open-source code behind**—at which point the evaluation path must shift to "archive archaeology + text fingerprinting" rather than code fingerprinting.
