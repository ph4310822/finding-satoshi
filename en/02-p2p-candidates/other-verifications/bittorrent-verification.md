# Bram Cohen / BitTorrent Code and Profile Verification

## Conclusion

Bram Cohen is one of the strongest candidates in terms of early P2P experience, but BitTorrent's technical approach differs markedly from Bitcoin v0.1: **Python, rather than Windows C++/wxWidgets/Win32**. Therefore, his platform code profile essentially rules him out; here he serves only as a point of comparison for P2P protocol experience and algorithmic ideas.

## Sample

Uses the early BitTorrent Python code mirror `mbologna/BitFountain` (107 `.py` files, approx. 23,252 lines, approx. 101,004 words). The sample includes core modules such as BitTorrent/Tracker/Downloader, and Bram Cohen's `Written by Bram Cohen` file header can be found in it. It is not a complete snapshot of the original 2001 commits, so it serves only as a representative style sample.

## Code and Writing Features

- The Python code uses **space indentation**, with no tabs; however, this cannot be directly equated with the C++ 4-space metric.
- `if (` appears about 48 times, and `if(` only 1 time; this indicates he prefers leaving a space between the keyword and the opening parenthesis, which superficially aligns with Satoshi's `if (x)`.
- There are no comparable metrics such as C++ C-prefixed classes, Hungarian-notation variables, pointer asterisks, `NULL`, or `f` boolean prefixes.
- Python functions mostly use lowercase naming, differing from Bitcoin v0.1's PascalCase methods/`C`-prefixed types.
- The count of double spaces after periods in the sample's documentation/comments is 399, but this is a mixed sample of code-file comments and cannot be directly treated as a natural-language fingerprint.

## Profile Comparison

| Axis | Bram Cohen | Assessment |
|---|---|---|
| P2P Experience | BitTorrent(2001), Mojo Nation | ✓ Very strong |
| Birth Year | 1975-10-12 | ✓ |
| Location | United States | ✓ Broadly consistent |
| Platform | **Python/Unix** | **✗ Hard conflict with Windows C++** |
| Cryptography | Has protocol/distributed-systems competence, but not a strong cypherpunk coder type | Medium |
| Exposure | Very high | ✗ Conflicts with low-exposure profile |

## Rating

**P2P experience: very strong; birth year/North America: match; code platform: strong conflict; low exposure: conflict.**

BitTorrent cannot explain Bitcoin v0.1's combination of wxWidgets, Win32, C++98, Hungarian notation, and C-prefixed class names, so it does not enter the code-matching candidates.
