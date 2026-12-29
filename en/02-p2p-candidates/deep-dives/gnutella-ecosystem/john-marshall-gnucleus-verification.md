# John Marshall / "Swabby" / Gnucleus Verification

## Identity Verified

The historical Gnucleus forum page [For Swabby: Question about push routes](https://www.gnutellaforums.com/gnucleus-windows/2866-swabby-question-about-push-routes.html) directly shows:

- Username: `swabby`;
- Title: Gnucleus Developer;
- Location: Boston, MA;
- Reply signature: **John Marshall**;
- The reply content discusses GUIDs, push routes, bug fixes, and the current CVS build.

Another 2002 [Gnucleus status page](https://www.gnutellaforums.com/gnucleus-windows/7576-current-status.html?mode=hybrid) likewise displays `swabby`'s title and Boston, MA, and links to the `c0re.net` homepage.

## Historical GnucDNA Source Code Obtained

The GitHub mirror [swax/GnucDNA](https://github.com/swax/GnucDNA) preserves a historical snapshot of the official CVS, with commit logs showing use of the `swabby` identity as late as 2006; the source code copyright headers state directly:

```text
Copyright (C) 2000-2005 John Marshall Group
E-Mail: swabby@c0re.net
```

This advances author attribution from forum signatures to the level of source code copyright and email address. The repository contains 162 C/C++ files and approximately 46,260 lines, serving as a sample of the GnucDNA code family; it is not the complete 2001 Gnucleus GUI project, but it is attributable source code credited to the John Marshall Group.

## Standardized Code Metrics

- Tabs 86.8%, 4 spaces 13.2%;
- `if(x)` 81.8%, `if (x)` 16.8%;
- Allman 52.3%;
- `//` 4,378, `/*` 2,719;
- `m_` approx. 275.6 per 1,000 lines;
- Pointer on type side 64.6%;
- `C`-prefixed classes 61;
- `NULL` 582, `nullptr` 0;
- `BOOL bFoo` 4, `bool fFoo` 0.

## Comparison with Bitcoin v0.1

| Axis | GnucDNA/Marshall Group | Assessment |
|---|---|---|
| P2P | Gnutella/G2 core library | Strong match |
| Era | Copyright 2000–2005; 2006 CVS commits | Strong match |
| Location | Boston, MA | UTC-5 strong match |
| Windows C++ | C++, WinSock/MFC tradition | Match, but MFC/wxWidgets conflict |
| 4 spaces / no tabs | Tabs 86.8% | **Strong conflict** |
| `if (x)` | Only 16.8%, `if(x)` 81.8% | **Strong conflict** |
| Allman | 52.3% | Partial proximity |
| `C` prefix / pointers / `NULL` | Partially close | Partial match |
| `bool fFoo` | 0 | Conflict |

## Conclusion

John Marshall now has **attributable historical C++ source code**, but the code fingerprint makes the negation against Bitcoin v0.1 even clearer: heavy tabs, `if(x)`, no `f` boolean naming, and the original Gnucleus project uses MFC. His Boston / low-profile / P2P / Windows C++ profile remains strong, yet the code axis should be explicitly judged a non-match.
