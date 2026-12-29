# Pre-2008 FileZilla / aMule Version-Level Code Profile Blind Scan

## 1. Scope and Evidence

This round uses source packages located via the Debian Snapshot index, downloaded, and verified with SHA-1/SHA-256 checksums. See `blind-scan/batch/PROVENANCE-filezilla-amule-2008.md` for full provenance and `blind-scan/batch/SHA256SUMS-filezilla-amule-2008` for the checksum manifest.

Scan targets:

- FileZilla `2.9.4+cvs20060919` (2006-09-19 CVS snapshot)
- FileZilla `3.0.0~beta2` (2006-10)
- aMule `1.2.6+rc8` (2004-12)
- aMule `2.0.0` (2005-05)
- aMule `2.1.3` (2006-06)

No identity keywords or product-name keywords were used to search for targets; this round only ran uniform metrics on already identified historical source code.

## 2. Version-Level Results

| Project Version | Files | Lines | Tab Lines | `if (x)` / All if | `if(x)` / All if | C-Prefixed Classes | wx Markers | OpenSSL Markers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FileZilla 2.9.4 CVS | 227 | 87,195 | 45,644 / 52.3% | 305 / 6,251 = 4.9% | 5,946 / 6,251 = 95.1% | 200 | 4,719 | 38 |
| FileZilla 3.0 beta2 | 227 | 88,762 | 46,768 / 52.7% | 334 / 6,444 = 5.2% | 6,110 / 6,444 = 94.8% | 201 | 4,860 | 38 |
| aMule 1.2.6 rc8 | 285 | 131,765 | 64,493 / 48.9% | 1,711 / 6,397 = 26.7% | 4,686 / 6,397 = 73.3% | 452 | 16,373 | 8 |
| aMule 2.0.0 | 314 | 151,607 | 72,457 / 47.8% | 2,345 / 6,995 = 33.5% | 4,650 / 6,995 = 66.5% | 558 | 19,835 | 8 |
| aMule 2.1.3 | 371 | 173,650 | 88,169 / 50.8% | 2,373 / 7,716 = 30.8% | 5,343 / 7,716 = 69.2% | 676 | 20,029 | 8 |

Common metrics: All five versions are C++98-era code (`nullptr` is 0), and all contain `NULL`; the `bool fFoo` count is 0 across all five versions. Metric files are located in each version's directory under `blind-scan/batch/version-scan/`.

## 3. Profile Interpretation

The known baseline for Satoshi v0.1 is: 0 tabs, 4 spaces, `if (x)`, standalone braces, C-prefixed classes, `bool fFoo`, NULL, no namespaces, wxWidgets/Win32, and OpenSSL.

### FileZilla

The metrics across both FileZilla versions remain virtually unchanged:

- tabs ~52%;
- `if(x)` exceeds 94%;
- C-prefixed class names and wx/OpenSSL are present;
- `bool fFoo` is 0;
- major formatting metrics do not converge toward the Satoshi baseline between versions.

This indicates that it is indeed a tech-stack-overlapping sample, but not a code-formatting-similar sample. The project `AUTHORS` file lists Tim Kosse as Project leader; the source code also contains third-party TinyXML and PuTTY-derived code. Therefore, the style of the entire tree cannot be directly attributed to Tim Kosse.

### aMule

The trends across the three aMule versions from 2004 to 2006 are also stable:

- tabs ~48.9% → 50.8%;
- `if(x)` ~73.3% → 69.2%;
- C-prefixed classes increased from 452 to 676;
- wx markers increased from 16,373 to 20,029;
- `bool fFoo` remains 0;
- namespaces increased from 51 to 97.

This reflects a stable style of a large multi-author P2P project, rather than the formatting combination of Satoshi v0.1. `docs/AUTHORS` lists multiple maintainers and developers, and the source code also contains historical xMule/lMule provenance; project-level statistics cannot be assigned to a single individual.

## 4. Current Screening Conclusion

This round produced no high-similarity candidates. More specifically:

- **FileZilla**: partial match on wx/C++/OpenSSL/C-prefixed classes, but tabs and `if(x)` are strong conflicts, alongside multi-author/third-party code;
- **aMule**: partial match on wx/P2P/C++/C-prefixed classes, but tabs, `if(x)`, namespaces, and multi-author collaboration all conflict;
- **Version continuity** reinforces the exclusion conclusion: these conflicts are not accidental formatting in a single version, but persist consistently across multiple versions from 2004–2007.

Therefore, the next round should not continue whole-project scoring on these two large projects; any deeper investigation must rely on commit history or file-level blame to first isolate a core author's original files before measuring individual style.

## 5. Methodological Boundaries

- The current scanner uses regex heuristics suited for batch initial screening, not a full C++ parser.
- Multi-line `if` conditions, macros, and generated code may be undercounted.
- Project-level statistics do not equal individual author code statistics; this is the most important limitation of this round.
- Debian `.diff.gz` patches were not mixed into this round's upstream source metrics; only `.orig.tar.gz` archives were scanned to avoid contamination from Debian packaging patches.

## 6. Next Steps

Pivot to smaller historical projects and prioritize obtaining CVS/SVN version histories:

1. Single-author or two-author projects with a few thousand to tens of thousands of lines of code;
2. wxWidgets/Win32;
3. Network protocols, cryptographic tools, file-sharing, or distributed tools;
4. Accessible committer/copyright headers and file-level history;
5. Score "individual author file sets" rather than the entire project tree.
