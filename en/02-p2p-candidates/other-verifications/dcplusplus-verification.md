# DC++ (Jacek Sieka) Code Fingerprint Verification

## Conclusion

DC++ is an important early Windows C++ P2P project, but its code style is only partially close to Bitcoin v0.1, and its author is in Poland, whose time zone does not fit Satoshi's activity time profile. It does not enter the strong candidates.

## Sample

Uses the public historical DC++ code mirror [BackupTheBerlios/ldcpp-svn](https://github.com/BackupTheBerlios/ldcpp-svn), with 390 C/C++ files and 125,512 lines of code. A newer StrongDC mirror is also used for cross-reference, while the primary statistics use the older ldcpp sample.

## Statistics

| Feature | Bitcoin v0.1 | DC++ Historical Sample | Assessment |
|---|---:|---:|---|
| Indentation | 4 spaces, tab 0 | tab **73.2%** | ✗ |
| `if (x)` | approx. 100% | 36.1% | ✗ |
| `if(x)` | 0 | 62.5% | ✗ |
| Allman braces | approx. 55% | 40.1% | Partially close |
| Comments | `//` dominant | `//` 17,683, `/*` 6,551 | ✓ Directionally consistent |
| `BOOL bFoo` | 0 | **365** | ✗ |
| Hungarian prefixes | n/str/psz frequent | n=33.2, str=0.7, psz=1.2 per 1k lines | Partially close |
| `m_` | 95.5/1k lines | 68.8/1k lines | Close |
| C-prefixed class names | 76 | **161** | ✓ |
| Pointer `Type* p` | approx. 91% | 77.5% | Close |
| `NULL`/`nullptr` | 446/0 | 3,239/0 | ✓ |

## Profile Comparison

- **P2P Experience**: Strong; DC++ has been a Direct Connect client since 2001.
- **Windows C++**: Strong.
- **Code Style**: Noticeably closer than Rohrer; `m_`, C-prefixed class names, type-side pointers, `NULL`, and `//` comments all match. However, tab indentation, `if(x)`, and `BOOL bFoo` are clear conflicts.
- **Platform Framework**: DC++ uses the Windows/WTL/ATL stack rather than Bitcoin's wxWidgets; however, compared with MFC projects, it is closer to the "lightweight Win32 C++" approach.
- **Location**: Jacek Sieka is a Polish developer; the European time zone conflicts with Satoshi's UTC-5/UTC-8 preference.
- **Birth Year**: Unverified.

## Rating

**P2P: strong; Windows C++: strong; local code style: moderate; time zone: conflict; birth year: unknown.**

DC++ demonstrates that looking solely at core C++ habits, European Windows developers can also share the tradition of C prefixes, `m_`, type-side pointers, and `NULL` with Bitcoin v0.1; however, Satoshi's combination of 4 spaces and `if (x)` remains more distinctive.
