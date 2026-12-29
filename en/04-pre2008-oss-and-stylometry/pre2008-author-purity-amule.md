# aMule Version History Layer: Author Purity and Personal Collection Review

## Conclusion First

This round successfully obtained the pre-2008 Git history of aMule and completed targeted blame analysis, while **not passing off an incomplete full-tree blame scan as a complete result**. Reliable results are concentrated in commit statistics, two independently created files, and one multi-author file.

The most valuable finding is not that a particular author "looks similar," but that provenance can correct file-level false positives:

- `Observable.h` / `ObservableQueue.h` form a feature cluster explicitly created by xaignar on 2005-02-19, with the majority of subsequent lines still attributed to xaignar;
- `DownloadQueue.cpp` is clearly a multi-author mix and cannot be attributed to a single person;
- xaignar's "ever-modified file collection" comprises about 112 files and 21,845 lines, with tabs at about 67.2% and `bool f*` at 0;
- File formatting scans must use the corrected patterns `\bif\s+\(` / `\bif\(`, as the legacy metric definition has been deprecated.

## 1. Historical Repository and Cutoff Point

- Repository: `https://github.com/amule-org/amule`
- Local path: `blind-scan/history/amule-git/`
- Cutoff commit: `1d0e97f2fbf699891d3ff14fdcde285cdd59172a`
- Cutoff time: 2007-12-31 23:59:59 UTC
- Visible commit count before the cutoff point: 7,520

Commit counts by Git author string:

| author | Commits |
|---|---:|
| `kry <kry@amule.org>` | 2,298 |
| `xaignar <xaignar@amule.org>` | 1,476 |
| `lfroen <lfroen@amule.org>` | 943 |
| `phoenix <phoenix@amule.org>` | 792 |
| `gonosztopi` | 599 |

These are repository metadata statistics, not identity conclusions.

## 2. High-Confidence File History

### `Observable.h` and `ObservableQueue.h`

Creation commit:

```text
commit a99de84e11f2a1a3ce1cc9e8c0828c36eb190b96
Author: xaignar <xaignar@amule.org>
Date:   2005-02-19 11:30:33 +0000
Subject: Adding a Observer/Observable pattern and a set of subclasses...
```

This commit added approximately 741 lines. Blame at the cutoff version:

| File | Blame lines by author |
|---|---:|
| `Observable.h` | xaignar 264; ken 39; kry 3; leio 1 |
| `ObservableQueue.h` | xaignar 418; ken 13; kry 3; leio 1 |

The file header of `Observable.h` at the cutoff version lists Mikkel Schubert / aMule Team and explicitly notes that parts of the code may originate from xMule, lMule, eMule, or third parties. Therefore, the most rigorous conclusion is:

> xaignar is the creator committer and primary subsequent modifier of the feature cluster formed by these two files; this is not proof that "all of the code was written solely by him."

### `DownloadQueue.cpp`

Blame shows a multi-author mix:

- xaignar: 507 lines;
- amulecvs: 207 lines;
- kry: 142 lines;
- ken: 61 lines;
- phoenix: 61 lines;
- small numbers of lines from other authors.

This file is excluded as a personal purity sample.

## 3. xaignar's Ever-Modified File Collection

Collecting files from pre-2008 `git log --author=xaignar -- src/` and extracting snapshots still present at the cutoff commit yields an upper-bound collection:

- 112 C/C++ files;
- 21,845 lines;
- 14,683 tab lines (about 67.2%);
- `if (` 1,211; `if(` 115;
- 74 C-prefixed class hits;
- `bool f*` 0;
- 2,014 wx tokens.

This is not a purely original collection, because each file may contain lines from other authors; it only answers the question "what does the code ever touched by xaignar look like overall?"

## 4. Profile Comparison

The strong combination of the target profile is:

```text
No tabs + if (x) + C-prefixed classes + bool fFoo + wx/Win32 + personal original provenance
```

The xaignar collection:

- More `if (` than `if(`: partial match;
- Has C-prefixed classes and wx: partial match in technical stack;
- Tabs at about 67.2%: conflicts with the target's 0 tabs;
- `bool f*` at 0: conflict;
- Provenance is stronger than project copyright headers, but the file collection has not yet been fully purified by blame purity.

Therefore, xaignar cannot be listed as a high-match author for the code profile.

## 5. Scanner Correction

The old logic erroneously determined whether there was a space after `if` based on the condition content. Both scripts now use direct patterns:

```regex
\bif\s+\(
\bif\(
```

Corrected scripts:

- `blind-scan/code_fingerprint.py`
- `blind-scan/file_metrics.py`

In this round, the overly time-consuming full-tree blame scan was aborted, and its unfinished state was not written up as a conclusion. The saved targeted blame results and xaignar's ever-modified file collection remain available for review.

## 6. Reproducible Artifacts

- `blind-scan/history/amule-git/`
- `blind-scan/history/amule-author-collections/xaignar/`
- `blind-scan/history/xaignar.metrics.json`
- `blind-scan/blame_collections.py`
- `pre2008-history-layer-amule.md`
- This report: `pre2008-author-purity-amule.md`

## 7. Next Steps

To obtain a truly personal original collection, a narrower strategy should be adopted:

1. Analyze only feature clusters clearly created by an author, rather than running a full-tree blame;
2. Save the commit list for creation commits and subsequent modifications on a per-file basis;
3. Exclude third-party lineage and project-migrated files;
4. Compute personal profiles only when ≥1,000 lines and primary blame attribution ≥80%;
5. Perform the same small-sample verification for kry, phoenix, and lfroen next.
