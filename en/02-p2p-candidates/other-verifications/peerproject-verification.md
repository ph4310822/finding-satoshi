# PeerProject Windows C++ Comparative Verification

## Conclusion

PeerProject is not the source code of a single early candidate, but rather a descendant Windows C++ codebase family from the Shareaza/Gnutella/eDonkey ecosystem. It exhibits some Windows C++ conventions shared with Bitcoin v0.1 (C-prefixed classes, Hungarian notation, `m_`, `NULL`, `//`), yet differs markedly in its use of tabs, `BOOL bFoo`, and MFC/large-scale GUI engineering conventions.

## Sample

Public PeerProject repository: 1,558 C/C++ files, 528,015 lines of code.

## Statistics

- Tabs 81.0%, 4 spaces 19.0%.
- `if ( x )` 58.4%, `if (x)` 17.4%, the opposite of Bitcoin.
- Allman 48.1%, close but slightly lower.
- `//` 171,330, `/*` 25,160.
- `BOOL bFoo` 2,381; C-prefixed classes 792; `m_` 146.2 per thousand lines; high Hungarian prefix usage; `NULL` 13,981.
- Type-side pointer placement 54.7%, closer to Bitcoin than many MFC projects, but still short of Bitcoin's ~91%.

## Interpretation

This class of Windows P2P projects can explain Bitcoin v0.1's C-prefix/Hungarian/`m_`/`NULL` conventions, yet Bitcoin's 4-space indentation, `if (x)`, zero tabs, `bool fFoo`, and hand-written lightweight GUI remain more distinctive. PeerProject cannot be attributed to Stokes, Gnucleus, or any single author, and therefore serves only as a codebase ecosystem comparison.
