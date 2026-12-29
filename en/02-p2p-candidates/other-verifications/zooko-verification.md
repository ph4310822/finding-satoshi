# Zooko Wilcox-O'Hearn / Tahoe-LAFS Verification

## Conclusion

Zooko has strong experience in cypherpunk circles, anonymous storage, and P2P, but the available Tahoe-LAFS code is primarily Python, which does not match Bitcoin v0.1's Windows C++/wxWidgets/Win32 tech stack. The code sample can only serve as a "cryptographic protocol author" reference, not as a direct code fingerprint match.

## Sample

Uses the public [tahoe-lafs/tahoe-lafs](https://github.com/tahoe-lafs/tahoe-lafs) repository: 358 Python files, approximately 132,322 lines. The current repository contains many years of subsequent code and is not equivalent to the initial 2006 Mnet/Tahoe version.

## Python Sample Characteristics

- 0 tab-indented lines, predominantly 4-space indentation.
- `if (` clearly outnumbers `if(` (51 to 1), superficially consistent with Satoshi's parenthesis-spacing habit.
- Python has no comparable C++ class prefixes, pointer asterisks, `NULL`, Hungarian notation variables, or `f` boolean prefixes.
- Double spaces after periods appear approximately 5,761 times in code/comments, but this is a mixed code-and-documentation statistic and cannot be directly compared with Satoshi's natural-language corpus.

## Profile Comparison

| Dimension | Zooko | Assessment |
|---|---|---|
| P2P / Anonymous systems | Mojo Nation, Mnet, Tahoe-LAFS | ✓ Strong |
| Cypherpunk / Cryptography | Very strong | ✓ |
| Birth year | 1974-05-13 | ✓ |
| North America | Colorado, USA | ✓ |
| Windows C++ | Mainly Python/C/Unix | **✗** |
| Public exposure | Very high | ✗ |
| Code fingerprint | No comparable C++ sample; Python cannot substitute | Not assessed |

## Rating

**P2P: Strong; Cryptography: Strong; Birth year / North America: Match; Windows C++: Conflict; Low exposure: Conflict.**

Zooko is retained as a cypherpunk/P2P historical reference and does not enter the current Windows C++ code-matching ranking.
