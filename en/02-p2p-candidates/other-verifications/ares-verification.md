# Ares Galaxy / Alberto Treves Verification

## Conclusion

Ares Galaxy source code is available, but it is written in **Delphi/Pascal**, not the C++98/Win32/wxWidgets stack of Bitcoin v0.1. Code statistics do not support a candidate match.

## Sample

Uses the public [CWBudde/AresGalaxy](https://github.com/CWBudde/AresGalaxy) mirror: 141 `.pas` files, approximately 157,684 lines. This mirror is a later maintained version, so not all code can be directly attributed to the early 2002 author, but it is sufficient to confirm the language and style.

## Statistics

- Lines starting with tab: 901; lines starting with 4 spaces: 47,694.
- Pascal `if ... then`/`begin ... end` structure rather than C++ curly braces; `begin` appears 13,792 times.
- `//` comments: 13,574; `{` also heavily serves comment/syntactic roles.
- Extensive `class`, `nil`, and Pascal type/procedure structures across the 141 files.

## Profile Comparison

Strong P2P experience, but Alberto Treves/Italy, Delphi/Kylix, and the European time zone all mismatch the profile's Windows C++/North America axis. Ares is retained as P2P historical material and does not enter the code-matching shortlist.
