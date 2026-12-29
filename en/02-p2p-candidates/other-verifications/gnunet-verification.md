# GNUnet Code Fingerprint Verification

## Conclusion

GNUnet is an early anonymous/decentralized networking project that shares two code-formatting characteristics very close to Bitcoin v0.1: **4 spaces with no tabs**, **`if (x)`**, and a similar proportion of Allman braces. However, it is written in pure C/Unix style, and its pointer asterisk placement, comments, and naming conventions differ markedly from Bitcoin's C++ style; its developer is also based in Germany, so the time zone does not match.

## Sample

Public GNUnet repository: 1,078 C/H files, 505,306 lines of code.

## Statistics

| Feature | Bitcoin v0.1 | GNUnet | Assessment |
|---|---:|---:|---|
| Indentation | 4 spaces, 0 tabs | **4 spaces 100%, 0 tabs** | ✓ |
| `if (x)` | ~100% | **98.4%** | ✓ Strong |
| `if ( x )` | Small amount | 1.6% | ✓ |
| Allman braces | ~55% | **53.8%** | ✓ |
| Comments | `//`-dominant | `//` 3,787, `/*` **34,213** | ✗ |
| Hungarian prefixes | Prominent | Nearly 0 | ✗ |
| C-prefixed classes | 76 | 0 (pure C) | N/A / ✗ |
| Pointer `Type* p` | ~91% | **1.2%**, almost all `Type *p` | ✗ Strong |
| `NULL`/`nullptr` | 446/0 | 22,022/0 | ✓ But C convention |
| `f` booleans | 139 | 0 | ✗ |

## Profile Comparison

- P2P/anonymous networking: Strong.
- 4 spaces, `if (x)`, Allman: Very close.
- Language/platform: Pure C, Unix, not Bitcoin v0.1's C++98 + wxWidgets/Win32.
- Comments and pointers: Markedly different; the GNUnet C project makes heavy use of block comments and attaches `*` to the variable name.
- Developer: Christian Grothoff / German academic and open-source network; time zone does not match.

## Rating

**Formatting skeleton: High match; C++ naming and pointers: Low match; Platform/time zone: Conflict.**

GNUnet illustrates an important result: the combination of 4 spaces, `if (x)`, and Allman braces can also appear in Unix C projects and cannot by itself prove a Windows C++ background; Satoshi's C-prefixed classes, Hungarian-notation variables, and type-side pointers form a much more discriminative combination.
