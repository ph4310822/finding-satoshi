# Pre-2008 C++/wxWidgets Project Code Blind Screening: First Batch of Source Code

> This round was executed strictly according to the revised direction: without using `Satoshi`, `Nakamoto`, or `Bitcoin` as recall terms; first enumerating source code by historical technology stack, and then screening with uniform metrics using the Satoshi v0.1 code profile.

## 1. Samples in This Round

| Project | Version / Date | Source | Scale |
|---|---|---|---:|
| Difro / wxDifro | 1.0, 2002-11-10 | SourceForge historical file entry; actually downloaded | 10 files / 1,056 lines |
| aMule | 2.1.3, original package date 2006-06-27; Debian snapshot 2007-06-15 | Debian Snapshot | 371 files / 173,650 lines |
| FileZilla | 3.0.0 beta2, Debian snapshot 2007-07-23 | Debian Snapshot | 227 files / 88,762 lines |

Source code artifacts are located in `blind-scan/batch/`; downloaded package SHA-256 hashes:

- Difro: `b0d67d77ad2c90f6e4683516a634c8a6a6eeefb864ea1b6e25eff57c386281a0`
- aMule: `088a1b3dbd4f51f09e2995d5d4f48c22ea25e555b483b40403e604b45e6074d0`
- FileZilla: `9c8e988825c7f5d265231ad5d679604c561a6ddbb36aa7b9cb5a024f08439ba9`

## 2. Code Profile Metrics

| Metric | Satoshi v0.1 | Difro | aMule 2.1.3 | FileZilla 3.0 beta2 |
|---|---:|---:|---:|---:|
| Tab line ratio | 0% | 333/1056 = **31.5%** | 88169/173650 = **50.8%** | 46768/88762 = **52.7%** |
| 4-space line ratio | Dominant | 77/1056 = 7.3% | 5.1% | 13.6% |
| `if (x)` | Dominant | 0/28 = **0%** | 2373/7716 = 30.8% | 334/6444 = 5.2% |
| `if(x)` | Few | 28/28 = **100%** | 5343/7716 = 69.2% | 6110/6444 = 94.8% |
| Same-line `) {` | Few | 31 | 13026 | 6568 |
| Next-line opening brace | Common | 30 | 4867 | 4434 |
| C-prefixed class names | 76 | 0 | 676 | 201 |
| `bool fFoo` | 139 | 0 | 0 | 0 |
| `NULL` | Present | 2 | 1523 | 1056 |
| `nullptr` | 0 | 0 | 0 | 0 |
| namespace | 0 | 0 | 97 | 0 |
| wxWidgets tokens | 3671 | 260 | 20029 | 4860 |
| OpenSSL tokens | 133 | 0 | 8 | 38 |
| STL container tokens | 355 | 3 | 2032 | 925 |

Scanner: `blind-scan/code_fingerprint.py`. The metrics are reproducible heuristic statistics and are not equivalent to author-level attribution; large projects contain multi-author code and third-party code, so project-wide metrics cannot be attributed to a project leader.

## 3. Author Provenance

### 3.1 Difro

The source code copyright header states:

```text
Copyright (C) 2001 J.R. Wessels and Jordan Wilberding
```

The source code also contains:

```text
jwessels@cse.unl.edu
reter7@hotmail.com
```

Difro is a GPL v2 wxWidgets encryption GUI, yet the source code actually exhibits: heavy use of tabs, exclusively `if(x)`, no C-prefixed classes, no `f`-prefixed booleans, and no OpenSSL. It matches the "project technical category," not the Satoshi coding style.

### 3.2 aMule

`docs/AUTHORS` lists multiple maintainers and developers. Current maintainers include Angel Vidal Veiga, K. B., Mikkel Schubert, and others; the project itself is a multi-author collaborative eDonkey/aMule P2P client.

The code clearly features C-prefixed classes, wxWidgets, network sockets, Kademlia, and cryptography/hashing-related tokens, but at the same time:

- Tab lines are around 50.8%;
- `if(x)` is around 69.2%;
- `bool fFoo` is 0;
- `namespace` appears 97 times;
- Project scale and multi-author provenance prevent overall metrics from being attributed to a single author.

Accordingly, this round does not list the aMule project leader or any of its developers as candidates, and uses it only as a control sample for "whether the code filter can rule out large P2P projects."

### 3.3 FileZilla

`AUTHORS` explicitly lists:

```text
Project leader:
Tim Kosse <tim.kosse@gmx.de>
```

FileZilla 3.0 beta2 possesses several surface features intersecting with the profile: wxWidgets, C-prefixed classes, OpenSSL tokens, and C++98-era code. However, the key conflicts are clear:

- Tab lines are around 52.7%;
- `if(x)` is around 94.8%;
- `bool fFoo` is 0;
- Same-line braces are relatively common;
- It is a multi-author project, and full-tree style cannot be attributed to Tim Kosse.

Therefore, FileZilla does not enter the high-similarity candidates either.

## 4. Ranking of the First Blind Screening Batch

Based on the current profile, the first batch of results is not about "finding an author," but about forming an exclusion layer:

1. **Difro: Smallest with the clearest single-author provenance, but directly conflicts on code axes.**
2. **FileZilla: Matches on several items such as wx/C++/OpenSSL/C-prefixed classes, but conflicts on tabs, `if(x)`, lack of `f`-booleans, and multi-author code.**
3. **aMule: Strong on P2P/networking/wx/C-prefixed classes, but as a large multi-author project with conflicts on tabs/`if(x)`/namespace, it cannot be attributed to an individual.**

Currently, no project satisfies both conditions simultaneously: "high code profile match + clear personal source provenance."

## 5. Methodological Boundaries

- The current scanner is a first-version heuristic and does not yet separate macro expansions, generated code, third-party directories, or file-level contributions by different authors.
- `if` statistics only count simple regex matches; complex conditions and multi-line conditions cause undercounting.
- Project-level metrics cannot be directly converted into personal metrics; the next round must move down to the commit/copyright/file-author level.
- None of these three projects can be elevated to a Satoshi candidate merely because of "wxWidgets + P2P/cryptography." The genuinely strong combination in the profile is: **no tabs + `if (x)` + C-prefixed classes + `f`-prefixed booleans + wx/Win32 + personal source provenance**.

## 6. Next Steps

Continue enumerating early small projects in SourceForge / SWH / Debian Snapshot, prioritizing:

1. Single-author or two-author projects;
2. Complete source code and copyright headers;
3. wxWidgets / Win32;
4. Networking / cryptography / distributed systems domains;
5. Source code scale of a few thousand to tens of thousands of lines, avoiding large multi-author projects that dilute personal style.

For projects entering the next batch, perform **file-level** rather than project-level scoring, and distinguish among: project leaders, core authors, third-party code, and generated code.
