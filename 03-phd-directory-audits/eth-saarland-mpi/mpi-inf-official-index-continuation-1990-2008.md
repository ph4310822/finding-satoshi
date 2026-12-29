# MPI-INF / IMPRS-CS 官方索引继续审计（1990–2008）：严格去重结果

## 口径

本轮直接读取 MPI-INF/IMPRS-CS 官方 [PhD Thesis Publications 索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)，以官方 BibTeX/Endnote 字段为准。只接受：

- 1990–2008（含）年份；
- 完整作者、完整题名；
- `@phdthesis` / Endnote `%V phd` 或等价博士字段；
- 题名或官方摘要明确属于安全、密码学、隐私、P2P、分布式系统、网络、软件/计算机系统；
- 与工作区全部 Markdown 报告及主文件按规范化“作者 + 完整题名”严格去重。

MPI-INF/IMPRS-CS 是研究/培养机构，不自动等于博士授予机构；官方 `SCHOOL` 字段显示授予机构时，按该字段归类。

## 严格新增

**新增 0 条。** 本轮未发现同时满足四字段、目标方向、时间窗且未在工作区出现的记录。

### 直接复核到的边界记录

| 年份 | 作者 | 完整题名 | 官方字段 | 去重/结论 |
|---:|---|---|---|---|
| 2008 | Steffen Knapp | *The Correctness of a Distributed Real-Time System* | 官方索引 BibTeX：`@phdthesis`；`YEAR/DATE=2008`；`%V phd`；`SCHOOL=Universität des Saarlandes`；摘要明确异步分布式实时系统、操作系统、总线与系统软件 | 工作区既有报告已列为 Knapp 2008 边界对象；且学位授予机构是 Saarland，不是 MPI-INF。严格去重后不新增。 |
| 2007 | Sebastian Michel | *Top-k Aggregation Queries in Large-Scale Distributed Systems* | 官方索引 `@phdthesis`；`YEAR/DATE=2007`；`%V phd`；`SCHOOL=Universität des Saarlandes` | 既有主文件/续审记录已覆盖；不重复。 |
| 2008 | Christian Zimmer | *Approximate Information Filtering in Structured Peer-to-Peer Networks* | 官方索引/关联 SULB 记录为博士；授予机构归 Universität des Saarlandes | 既有主文件与 `eth-saarland-mpi-continuation-1990-2008.md` 已覆盖；不重复。 |

官方索引对 Knapp 的可复核记录同时给出题名、作者、2008、博士类型和授予机构： [MPI-INF PhD index（Knapp 记录）](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)。对应 Saarland 句柄为 `hdl:11858/00-001M-0000-0027-B580-A`，DOI 为 `10.22028/D291-25982`，可从该官方索引记录的 BibTeX/Endnote 链接进入。

## 结构性空白（保留，不升级为新增）

1. **研究机构与学位授予机构的结构性空白仍存在。** MPI-INF 官方索引将 IMPRS-CS 培养/研究归属与论文记录并列展示，但目标窗口内相关条目的 `SCHOOL` 为 `Universität des Saarlandes`。因此不能返回“MPI-INF 授予博士”的记录；应返回 Saarland University 博士记录并与 Saarland 线去重。
2. **索引不是 MPI-INF 博士授予目录。** `PhD Thesis Publications` 页的博士条目可以证明论文的博士属性、题名、年份和 `SCHOOL`，但不能把项目/导师/机构关联改写成学位授予机构。尤其 Knapp 的 `+ International Max Planck Research School, MPI for Informatics` 只是关联字段，不能替代 `SCHOOL=Universität des Saarlandes`。
3. **宽方向边界不能扩大为安全/P2P。** Knapp 2008 是分布式实时系统/系统软件，按宽口径可作为计算机系统邻接记录，但不是密码学、隐私或技术性 P2P 论文；既有记录已覆盖，不能作为新的安全博士线索。

## 最终返回

- **新增：0 条。**
- **结构性空白：MPI-INF 研究关联 ≠ 博士授予机构；目标窗口相关记录归 Saarland University，且已去重。**
- 本结论是相对当前工作区与主文件的增量结果，不声称 MPI-INF 1990–2008 博士全集在数学意义上已穷尽；只是严格门槛下本轮没有可安全新增的记录。

## 继续核验（本轮）：官方索引检索锚点与严格去重

本轮再次以 MPI-INF 官方 [PhD Thesis Publications 索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)为唯一主来源，并复查官方检索返回的 2001 年锚点（[#94](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#94)）、2008 年锚点（[#80](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#80)）以及与 SULB 句柄相关的锚点（[#73](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#73)）。检索命中主要是索引字段/单条目锚点，而不是新的、可独立计数的博士记录。

### 严格结果

**新增 0 条。** 以规范化“作者 + 完整题名”扫描主文件与本工作区报告后，Bender、Michel、Zimmer、Knapp 等命中均已覆盖；本轮没有发现同时满足 1990–2008、完整作者/题名、明确博士属性、目标方向且未去重的新记录。

### 本轮保留的结构性空白

1. **索引检索锚点不是新增书目。** 官方搜索结果会把 `YEAR`、`DATE`、`TITLE`、`Abstract`、句柄等字段分别作为命中锚点返回；这些锚点不能合并计为多条记录，也不能替代逐条 BibTeX/EndNote 字段核验。
2. **机构归属仍是核心空白。** `+ International Max Planck Research School, MPI for Informatics` 或 MPI-INF 研究关联不能替代 `SCHOOL=Universität des Saarlandes`。因此本轮任何可确认的相关博士仍归 Saarland University，不能返回为“MPI-INF 授予博士”。
3. **主题边界仍不升级。** Knapp 2008 的分布式实时系统/系统软件可作为宽系统邻接，但不是安全、隐私、密码学或技术性 P2P 新条目；MPI 事件/普通出版物中的匿名 overlay、P2P 题名也不能仅凭题名升级为博士论文。

**本轮最终返回：新增 0 条；结构性空白 3 类（索引锚点拆分、研究关联与授予机构错位、宽主题候选缺博士/主题闭合）。**

## 2026-12-22 继续核验：MPI-INF 未产生新增

再次按官方 [MPI-INF / IMPRS-CS PhD Thesis Publications 索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)复查 1990–2008 的安全、隐私、分布式与 P2P 相关命中，并以主文件及工作区报告全文按规范化作者+完整题名去重。Bender、Michel、Zimmer、Knapp 等仍是既有记录；其中可核验的 `SCHOOL` 仍指向 Universität des Saarlandes，不能将 MPI-INF 研究/培养关联改写为博士授予机构。未发现新的完整博士字段记录。

**本次返回：MPI-INF 新增 0 条。** 结构性空白保持不变：研究机构关联不等于博士授予机构；相关候选若归属 Saarland，必须与 Saarland 线合并去重。
