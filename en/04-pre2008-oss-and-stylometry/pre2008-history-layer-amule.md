# Version History Layer: aMule Pre-2008 Commits and Per-Author File Collections

## 1. Progress in This Round

Previous rounds examined only release packages and overall project code. This round enters accessible Git history for the first time:

- Repository: `https://github.com/amule-org/amule`
- Local clone: `blind-scan/history/amule-git/`
- Cutoff point: **2007-12-31 23:59:59 UTC**
- Cutoff commit: `1d0e97f2fbf699891d3ff14fdcde285cdd59172a`
- Total commits before cutoff: `7,520`
- Among pre-2008 commit author counts (by Git author string), the top contributors are:
  - `kry <kry@amule.org>`: 2,298
  - `xaignar <xaignar@amule.org>`: 1,476
  - `lfroen <lfroen@amule.org>`: 943
  - `phoenix <phoenix@amule.org>`: 792
  - `gonosztopi`: 599

These are version-control metadata facts, not identity inferences.

## 2. Concrete Provenance Provided by Version History

`src/Observable.h` and `src/ObservableQueue.h` are the most suitable samples for small-file history verification:

```text
commit a99de84e11f2a1a3ce1cc9e8c0828c36eb190b96
Author: xaignar <xaignar@amule.org>
Date:   2005-02-19 11:30:33 +0000
Subject: Adding a Observer/Observable pattern and a set of subclasses...
```

This commit added:

- `src/Observable.h`: around 310 lines;
- `src/ObservableQueue.h`: around 431 lines;
- approximately 741 lines in total.

Blame statistics as of the end of 2007:

| File | Primary author strings | Line count |
|---|---|---:|
| `Observable.h` | xaignar 264; ken 39; kry 3; leio 1 | 307 |
| `ObservableQueue.h` | xaignar 418; ken 13; kry 3; leio 1 | 435 |

This is stronger than project copyright headers because it provides both the creating commit and subsequent line-by-line attribution. However, it should still be noted that Git blame attributes the last modifier, which is not equivalent to the original designer or sole author.

## 3. The xaignar File Collection

Based on pre-2008 `git log --author=xaignar -- src/`, collecting the C/C++ files he had modified and extracting snapshots of files still present at the cutoff commit yields an **upper-bound collection**:

- 112 files;
- 21,845 lines;
- These files are not a "pure xaignar original collection," but rather a "collection of files modified by xaignar";
- Lines by other authors were not removed, so not all metrics can be attributed to xaignar.

File-level metrics:

| Metric | xaignar-modified file collection |
|---|---:|
| File count | 112 |
| Line count | 21,845 |
| Tab lines | 14,683 (approx. 67.2%) |
| `if (` | 1,211 |
| `if(` | 115 |
| C-prefixed class hits | 74 |
| `bool f*` | 0 |
| wx markers | 2,014 |

There is an important shift in this dataset: after correcting the scanner, the aMule/xaignar collection has more `if (` than `if(`, which differs from the conclusion under the earlier erroneous definition; however, tabs still account for a high proportion, and `bool f*` remains 0. A high score on the single axis of "space after `if`" cannot be interpreted as author identity.

## 4. Code and History Verification of Selected Files

### 4.1 `Observable.h`

- Initial creation commit: 2005-02-19, author `xaignar`;
- The copyright header in the cutoff version lists Mikkel Schubert / aMule Team;
- The majority of lines in blame still belong to xaignar;
- The code uses templates, wxMutex, and the Observer/Observable mechanism, making it an actual core design file.

It is currently one of the files in the sample **closest to "personally authored original file + technically relevant + has historical commits."** However, it is only around 307 lines long, and the file header explicitly permits/acknowledges aMule/xMule/lMule/third-party lineage, so it can only be listed as a subject for subsequent verification and not as an identity candidate.

### 4.2 `ObservableQueue.h`

- Added in the same 2005-02-19 commit;
- Primary blame in the cutoff version is xaignar;
- Approximately 435 lines;
- Forms a single functional cluster of approximately 741 lines together with `Observable.h`.

Combining these two files is more meaningful than scoring a single project as a whole, yet the scale is still insufficient to support author-level conclusions.

### 4.3 `DownloadQueue.cpp`

Blame at the cutoff version shows a mix of multiple authors:

- xaignar 507 lines;
- amulecvs 207 lines;
- kry 142 lines;
- ken 61 lines;
- phoenix 61 lines;
- plus several minor authors.

It cannot serve as a single-author code sample, even though xaignar is the largest contributor by line count.

## 5. Profile Assessment

Within the target code profile, the stronger combination is:

```text
No tabs
+ if (x)
+ C-prefixed classes
+ bool fFoo
+ wx/Win32
+ personal original provenance
```

The xaignar file collection currently shows:

- `if (` outnumbers `if(`: partial match;
- C-prefixed classes and wx markers are present: partial match in technical trajectory;
- Tabs at approx. 67.2%: conflicts with the target "tab 0";
- `bool f*` at 0: conflicts;
- Personal provenance has been obtained from Git history, yet the collection remains "modified files" rather than purely original code.

Therefore, the conclusion of this round is:

> xaignar has attained the status of a "technical author sample verifiable via version history," but does not meet the standard of a "high-degree code profile match," nor can any identity judgment be made on this basis.

## 6. Important Methodological Correction

The older version of the scanner previously treated whether the condition content captured after `if (` began with a space as whether there was a space between `if` and the parenthesis. This was an erroneous metric definition. It has now been changed to count directly and separately:

```regex
\bif\s+\(
\bif\(
```

Corrected versions:

- `blind-scan/code_fingerprint.py`
- `blind-scan/file_metrics.py`

Ratios in earlier reports based on the old `if_inner_space` / `if_inner_nospace` should be superseded by the corrected results in this round.

## 7. Boundaries

1. Access to some blobs in the GitHub clone was affected by network/partial-clone fetch fluctuations; this report uses only commits, logs, blame, and file objects that were successfully read, and does not treat unfetched objects as zero.
2. The xaignar file collection is an author-touch collection, not a purely personal original collection.
3. Blame attributes the last modifier, which is not equivalent to the designer or all authors.
4. aMule itself is a multi-author project evolved from lMule/xMule/eMule, so historical lineage contaminates project-level code style.
5. This round did not use target personal names or subject names as recall keywords.

## 8. Next Steps

- Extract the creation version, subsequent modifications, and author changes commit-by-commit for `Observable.h` and `ObservableQueue.h`;
- Filter xaignar's 112 files by blame line ratio to isolate files with ≥80% attribution and recalculate the profile;
- Construct the same per-author collections for `kry`, `phoenix`, and `lfroen`;
- Repeat the same workflow after obtaining accessible history from FileZilla SVN;
- Send only file collections with "sufficient line count + high blame purity + close profile match" into cross-validation of prose and technical background.
