# Shareaza 2.0.0.0 Code Calibration Supplement

Re-running `/tmp/shareaza200` (SourceForge SVN tag, 662 recognizable source files, 158,591 lines) yields:

- Tabs 95.4%, 4 spaces 4.6%.
- `if ( x )` 99.7%, whereas Bitcoin uses `if (x)`; this is a strong conflict.
- Allman 53.8%, close to Bitcoin.
- `//` 105,310, `/*` 3,130; comment style orientation is close.
- `BOOL bFoo` 1,504, `bool fFoo` 6; Bitcoin's `f` boolean naming does not match.
- C-prefixed classes 390, Hungarian notation and `m_` very high, type-side pointers 84.4%, `NULL` 5,918; these are locally close to Bitcoin.

**Interpretation**: What Stokes/Shareaza shares with Bitcoin is the traditional Windows C++ skeleton (C prefix, Hungarian notation, member prefixes, type-side pointers, NULL, Allman, `//`), whereas tabs, `if ( x )`, MFC/Boost, and `BOOL bFoo` set them apart. This calibration further supports the assessment that "the core tradition is similar, while personal habits in parentheses/indentation are discriminative."
