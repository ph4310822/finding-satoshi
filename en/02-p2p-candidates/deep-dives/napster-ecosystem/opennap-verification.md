# OpenNap / "Drscholl" Code Fingerprint Verification

## Conclusion

OpenNap is the sample in this round whose code is **closest to several of Bitcoin v0.1's parenthesis/brace habits, yet still does not match overall**. It is a C/Win32 network server from around 2000, with the author identified as `drscholl@users.sourceforge.net`; however, the code uses heavy C-style block comments, tabs, and `Type *p` pointer notation, with no C++ classes, Hungarian notation, or `f` boolean prefixes.

## Sample

Public repository: [JnrnZEDb/opennap](https://github.com/JnrnZEDb/opennap). The first visible commit in Git history is **2000-08-13**, with the commit message "updated win32 build files". There are 65 source files totaling approximately 14,863 lines; the `main.c` file header reads `Copyright (C) 2000 drscholl@users.sourceforge.net`.

## Statistics

| Feature | Bitcoin v0.1 | OpenNap | Assessment |
|---|---:|---:|---|
| Indentation | 4 spaces, 0 tabs | tabs **52.2%** | ✗ |
| `if (x)` | ~100% | **93.1%** | ✓ |
| `if ( x )` | few | 0 | ✓ |
| Allman braces | ~55% | **52.2%** | ✓ |
| Comments | `//` 4,145, `/*` 25 | `//` 3, `/*` **1,346** | ✗ Strong conflict |
| `BOOL bFoo` / `fFoo` | 139 f-style | 0 | ✗ |
| Hungarian prefixes | n/str/psz clearly present | all near 0 | ✗ |
| C-prefixed class names | 76 | 0 (C project) | N/A / ✗ |
| Pointers `Type* p` | ~91% | **0.7%**, almost all `Type *p` | ✗ |
| `NULL` | numerous | 31; also heavy use of `= 0` | Partial |

## Profile Comparison

- **P2P/Network Protocol Experience**: Strong; OpenNap is an open-source reimplementation of the Napster protocol, and Win32 build files are present.
- **Windows**: Has explicit `#ifdef WIN32` / Winsock code, but the main project is a cross-platform C server, not a Windows desktop C++ client.
- **Time Zone and Identity**: `drscholl` is a pseudonym/username, with no reliable birth year, location, or real name.
- **Code Style**: The `if (x)` and Allman ratios are close to Satoshi's, but the rest differs substantially: tabs, pure C, block comments, pointer asterisks attached to the variable name, and no C++ naming system.

## Rating

**P2P: Strong; Protocol/Networking: Strong; Local Parenthesis/Brace Style: Close; Windows C++: Weak; Overall Code Fingerprint: Mismatch; Identity/Time Zone: Unverifiable.**

OpenNap's main value lies in proving that "`if (x)` + opening brace on a new line" is not unique to Satoshi; what truly discriminates is the combination of 4 spaces with no tabs, pure `//` comments, C++ `C`-prefixed classes, Hungarian variables, and `f` boolean prefixes.
