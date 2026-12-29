# pre-2008 Personal File Collection Blind Scan: File-Level Results

## 1. Purpose and Methodology

Scoring the entire project tree in previous rounds mixed in third-party libraries, generated code, and multi-author contributions. This round switches to file-by-file scanning, prioritizing:

- Difro `src/`
- xMule 1.9.5 `src/`
- BOINC 5.4.11 `clientgui/`
- FileZilla 3.0.0 beta2 source tree
- aMule 2.1.3 `src/`

Scanner: `blind-scan/file_metrics.py`. It outputs per-file metrics including tabs, 4 spaces, `if (` / `if(`, braces, comments, C-prefixed classes, `bool f*`, NULL, wx, OpenSSL, and others. All results are heuristic statistics, not author attribution.

## 2. Summary of File-Level Rankings

A minimum size threshold was applied: at least 80 lines and at least 3 `if` statements. Below are the top-ranked files sorted by a transparent initial screening score. This score is used only for file discovery, not as an identity probability:

| Project | Highest-Scoring File | Lines | Primary Reasons | Provenance Conclusion |
|---|---|---:|---|---|
| Difro | `maindialog.cpp` | 173 | No tabs, all 3 `if`s have spaces, many wx calls | Small project, but no C-prefixed classes and no `f`-prefixed booleans; cannot support author matching |
| xMule | `listbase.h` | 481 | No tabs, 3/3 are `if (`, many wx references | The file header actually states this is a wxListCtrl-derived/modified file, original author Vadim Zeitlin, xMule copyright header Theodore R. Smith; style cannot be attributed to a single person |
| BOINC | `wizardex.cpp` | 739 | No tabs, 34/34 are `if (` | The file header explicitly states: original wxWizard author Vadim Zeitlin, modified by Robert Cavanaugh / Robert Vazan; this is third-party wx code, not a core BOINC author file |
| aMule | `Observable.h` | 307 | No tabs, 3/3 are `if (` | The file header explicitly lists Mikkel Schubert and aMule Team, with an xMule/lMule/eMule derivation notice; a small file that is not representative of the entire project |
| FileZilla | `viewheader.cpp` | 496 | No local `if (` match advantage, wx/C++ | Actually uses tabs; no personal copyright header seen in this file, cannot be attributed to the Project Leader |

## 3. Most Important Provenance Corrections

### 3.1 xMule `listbase.h` Cannot Be Treated as an Original Style Sample of Theodore Smith

The file header simultaneously contains:

```text
Copyright (c) 2004 Theodore R. Smith
Name: wx/listctrl.h
Author: Vadim Zeitlin
```

Therefore, it is a file derived from, copied from, or modified from wxWidgets `wxListCtrl`. Its "no tabs + `if (`" style may well come directly from upstream wxWidgets rather than from the xMule maintainer. This file should be downweighted or excluded from personal code samples.

### 3.2 BOINC `wizardex.cpp` Is Derived from Upstream wxWidgets Code

The file header states:

```text
Author: Vadim Zeitlin
Modified by: Robert Cavanaugh / Robert Vazan
Licence: wxWindows licence
```

Therefore, it cannot serve as code evidence for BOINC authors. It is the highest-ranking BOINC file in this file-level round, but its provenance explicitly rules it out as a personal BOINC sample.

### 3.3 aMule `Observable.h` Has an Explicit but Mixed Copyright Header

The file header states:

```text
Copyright (C) 2005-2006 Mikkel Schubert
Copyright (C) 2005-2006 aMule Team
Any parts ... derived from the xMule, lMule or eMule project...
```

It can be treated as a file "pending further splitting using version history," but all 307 lines cannot be attributed to Mikkel Schubert.

### 3.4 FileZilla File-Level Ranking Remains Dominated by Tab Style

FileZilla's file headers and code generally use tabs. Even when certain files rank high in simple regex scoring, no file collection appeared that simultaneously satisfies:

```text
no tabs + if (x) + f-prefixed booleans + clear personal original provenance
```

## 4. Blind Scan Conclusions

The file-level scan produced several files that "looked more similar," but provenance inspection immediately explained the two strongest ones:

1. The style of xMule `listbase.h` comes from the upstream wxWidgets `wx/listctrl.h` tradition;
2. BOINC `wizardex.cpp` directly declares Vadim Zeitlin as the original author and is wxWidgets-derived code.

This validates the value of the file-level approach: it can not only find high-scoring files, but also detect third-party code contamination in project trees. **Currently, no file collection simultaneously possesses both a high profile score and reliable personal original provenance for a target project.**

## 5. Conclusions That Cannot Currently Be Drawn

- Theodore Smith cannot be linked to the target profile simply because his copyright header appears in an xMule file;
- Vadim Zeitlin or BOINC developers cannot be listed as candidates simply because a wx file in BOINC has a similar style;
- Mikkel Schubert's copyright header in aMule cannot be equated with sole authorship of the entire file;
- Local code style similarity cannot be interpreted as indicating the same author.

## 6. Next Steps

The next phase should shift from project source packages to actual historical version control records:

1. Obtain pre-2008 revision history from CVS/SVN/Git;
2. Perform `blame`/revision aggregation for each candidate author to build their personal original file collection;
3. Exclude third-party directories such as wxWidgets, TinyXML, PuTTY, libjpeg, and libpng;
4. Compute profiles only after a personal original file collection reaches sufficient scale;
5. Cross-check email writing and technical background for high-scoring collections.
