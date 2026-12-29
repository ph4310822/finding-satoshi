# aMule 版本历史层：作者纯度与个人集合复核

## 结论先行

本轮成功取得 aMule pre-2008 Git 历史并完成针对性 blame，但**没有把未完成的全树 blame 扫描冒充为完整结果**。可靠结果集中在提交统计、两个单独创建的文件和一个多作者文件上。

最有价值的发现不是某个作者“像”，而是 provenance 可以纠正文件级假阳性：

- `Observable.h` / `ObservableQueue.h` 是 xaignar 在 2005-02-19 明确创建的功能簇，后续主要行仍归 xaignar；
- `DownloadQueue.cpp` 明确是多作者混合，不能归给单人；
- xaignar 的“曾修改文件集合”约 112 文件、21,845 行，tab 约 67.2%，`bool f*` 为 0；
- 文件格式扫描必须使用修正版 `\bif\s+\(` / `\bif\(`，旧版口径已废弃。

## 1. 历史仓库与截止点

- 仓库：`https://github.com/amule-org/amule`
- 本地：`blind-scan/history/amule-git/`
- 截止提交：`1d0e97f2fbf699891d3ff14fdcde285cdd59172a`
- 截止时间：2007-12-31 23:59:59 UTC
- 截止点前可见提交计数：7,520

按 Git author 字符串的提交量：

| author | 提交数 |
|---|---:|
| `kry <kry@amule.org>` | 2,298 |
| `xaignar <xaignar@amule.org>` | 1,476 |
| `lfroen <lfroen@amule.org>` | 943 |
| `phoenix <phoenix@amule.org>` | 792 |
| `gonosztopi` | 599 |

这是仓库元数据统计，不是身份结论。

## 2. 高可信文件历史

### `Observable.h` 与 `ObservableQueue.h`

创建提交：

```text
commit a99de84e11f2a1a3ce1cc9e8c0828c36eb190b96
Author: xaignar <xaignar@amule.org>
Date:   2005-02-19 11:30:33 +0000
Subject: Adding a Observer/Observable pattern and a set of subclasses...
```

该提交新增约 741 行。截止版本 blame：

| 文件 | blame author 行数 |
|---|---:|
| `Observable.h` | xaignar 264；ken 39；kry 3；leio 1 |
| `ObservableQueue.h` | xaignar 418；ken 13；kry 3；leio 1 |

`Observable.h` 截止版本文件头写 Mikkel Schubert / aMule Team，并明确提示部分代码可能来自 xMule、lMule、eMule 或第三方。因而最严谨的结论是：

> xaignar 是这两个文件功能簇的创建提交者和主要后续修改者；这不是“全部代码都由他单独写成”的证明。

### `DownloadQueue.cpp`

blame 显示多作者混合：

- xaignar 507 行；
- amulecvs 207 行；
- kry 142 行；
- ken 61 行；
- phoenix 61 行；
- 其他作者少量行。

该文件排除为个人纯度样本。

## 3. xaignar 曾修改文件集合

从 2008 年前 `git log --author=xaignar -- src/` 收集文件，并提取截止提交仍存在的快照，得到上界集合：

- 112 个 C/C++ 文件；
- 21,845 行；
- tab 行 14,683（约 67.2%）；
- `if (` 1,211；`if(` 115；
- C 前缀类命中 74；
- `bool f*` 0；
- wx 标记 2,014。

这不是纯原创集合，因为每个文件可能有其他作者的行；它只能回答“xaignar 曾经触碰的代码整体是什么样”。

## 4. 画像比较

目标画像的强组合是：

```text
无 tab + if (x) + C 前缀类 + bool fFoo + wx/Win32 + 个人原创 provenance
```

xaignar 集合：

- `if (` 比 `if(` 多：局部相符；
- 有 C 前缀类和 wx：技术路线部分相符；
- tab 约 67.2%：与目标 0 tab 冲突；
- `bool f*` 为 0：冲突；
- provenance 比项目版权头更强，但文件集合尚未按 blame 纯度完全净化。

因此不能将 xaignar 列为代码画像高匹配作者。

## 5. 扫描器修正

旧逻辑错误地通过条件内容判断 `if` 后是否有空格。现在两个脚本均使用直接模式：

```regex
\bif\s+\(
\bif\(
```

修正版：

- `blind-scan/code_fingerprint.py`
- `blind-scan/file_metrics.py`

本轮中止了耗时过长的全树 blame 扫描，没有把它的未完成状态写成结论。已保存的 targeted blame 结果和 xaignar 曾修改文件集合仍然可复核。

## 6. 可复算产物

- `blind-scan/history/amule-git/`
- `blind-scan/history/amule-author-collections/xaignar/`
- `blind-scan/history/xaignar.metrics.json`
- `blind-scan/blame_collections.py`
- `pre2008-history-layer-amule.md`
- 本报告 `pre2008-author-purity-amule.md`

## 7. 下一步

要得到真正的个人原创集合，应采用更窄的策略：

1. 只分析明确由作者创建的功能簇，而非全树 blame；
2. 对创建提交和后续修改逐文件保存 commit 列表；
3. 把第三方 lineage 与项目迁移文件排除；
4. 只在 ≥1,000 行且主要 blame 归属 ≥80% 时计算个人画像；
5. 再对 kry、phoenix、lfroen 做同样的小样本核查。
