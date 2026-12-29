# CaltechTHESIS 1990–2008：新一轮未收录高相关博士记录

检索日期：2025-02-14（以工作区内保存的 CaltechTHESIS 官方年度 HTML 为入口）。

## 口径与去重方法

- 检查范围：工作区 `caltech-1990.html`、`caltech-1991.html`、`caltech-1992.html`、`caltech-1994.html`–`caltech-2008.html`（现有本地官方年度索引副本；1993 年文件不在工作区）。每条候选必须在年度索引中出现 `Dissertation (Ph.D.)`。
- 相关性范围：P2P、分布式系统、网络/协议/数据分发、密码学、安全、软件、计算机系统。仅凭“computer/system/data”宽泛词不纳入；网络、分布式、软件代理或数据分发题名可作为高相关邻接项，但不夸大为密码学或 P2P 专论。
- 严格全文去重：将候选的作者、题名、年份、Caltech eprint URL 与 `oxford-caltech-1990-2008-gap-records.md` 及工作区主报告 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文比对（不只查表格）。以下两条均未在这两个文件中出现作者+题名组合，也不属于 gap 文档已有的八条 Caltech 记录。
- 详情页链接使用年度索引实际给出的 Caltech eprint；年份和学位以年度索引为准。官方页面的题名大小写按索引保留。

## 新发现（严格博士记录）

| 年份 | 作者 | 官方完整题名 | 相关性 | 官方记录与核验依据 |
|---:|---|---|---|---|
| 2001 | John Lindal | *An investigation of several document classification algorithms leading to the design of an autonomous software agent for locating specific, relevant information on the World Wide Web* | **高相关（软件/网络信息检索）**：题名明确包含自主软件代理、算法，以及在 World Wide Web 上定位相关信息；属于网络软件系统与信息检索的直接邻接，但不能据此称为 P2P、密码学或安全论文。 | [CaltechTHESIS /6210/](https://thesis.caltech.edu/6210/)；年度官方索引 [2001](https://thesis.caltech.edu/view/year/2001.html) 的记录为 `Lindal, John — ...`，并标注 `Dissertation (Ph.D.)`。本地副本 `caltech-2001.html` 第 123 行同样保留完整作者、题名、eprint `/6210/` 和博士标记。 |
| 2002 | Kevin E. Foltz | *Periodic Broadcast Scheduling for Data Distribution* | **高相关（网络/数据分发/系统调度）**：周期广播调度直接涉及网络数据分发和系统资源调度；是分布式/网络基础设施的邻接记录，不应升级为 P2P 或密码学专论。 | [CaltechTHESIS /1777/](https://thesis.caltech.edu/1777/)；年度官方索引 [2002](https://thesis.caltech.edu/view/year/2002.html) 的记录为 `Foltz, Kevin E. — ...`，并标注 `Dissertation (Ph.D.)`。本地副本 `caltech-2002.html` 第 82 行给出完整作者、题名、eprint `/1777/` 和博士标记。 |

## 去重核验与排除记录

### 主文件全文去重结果

- `oxford-caltech-1990-2008-gap-records.md` 的 Caltech 表只有 Xu（1999）、Fan（2001）、Franceschetti（2003）、Tang（2006）、Jiantao Wang（2006）、Mehyar（2007）、Vijay Gupta（2007）、Soedarmadji（2008）；其全文没有 `Lindal`、`Foltz`、`6210`、`1777` 或上述完整题名。
- 对工作区主报告 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 进行全文检索后，未发现 John Lindal 的完整题名或 eprint `/6210/`，也未发现 Kevin E. Foltz 的完整题名或 eprint `/1777/`。因此两条不是已有章节的复制。
- 其他看似匹配但已在主报告全文出现的 Caltech 记录（例如 Anthony Skjellum、Jakov N. Seizovic、Paolo A. G. Sivilotti、Berna Linda Massingill、Eve Meryl Schooler、Roman Ginis、Ravi Palanki、Yuval Cassuto 等）均不重复写入本轮文件。

### 明确排除

- Peter Carlin，*Distributed linear algebra on networks of workstations*（1994，`/6873/`）：官方年度索引标为 `Master's thesis`，不是 Ph.D.。
- Daniel Maskit，*A Message-Driven Programming System for Fine-Grain Multicomputers*（1994，`/6903/`）：主报告已注明为 Master's thesis，排除。
- Cristian Țăpuș，*Kernel Level Distributed Inter-Process Communication System (KDIPC)*（2004，`/3290/`）：官方标为 Master's thesis，排除；不能因“distributed inter-process communication”题名而纳入博士表。
- 仅标题含 `system`、`computer`、`network` 但与目标方向不足够直接的论文没有列入；本轮也没有把网络编码、无线传播或一般控制论文自动解释成密码学/P2P。

## 结论

本轮在严格 Ph.D.、1990–2008、官方 CaltechTHESIS 记录和主文件全文去重条件下，新增 **2 条**：John Lindal（2001，网络信息检索/自主软件代理）和 Kevin E. Foltz（2002，周期广播数据分发）。两条均是网络/软件/分布式基础设施的高相关邻接证据，不是密码学或 P2P 直接证明。

## 对主文件第 332/330 节之后版本的增量复核

复核对象：当前工作区 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文（截至第 334 节），以及全部本地 `caltech-1990.html`–`caltech-2008.html` 年度索引。按规范化作者+题名逐字阅读全文去重；已在主文件出现的 Lindal、Foltz、Skjellum、Schweizer、Seizovic、Dunbar、Florens、Palanki、Jing、Spanos、Farajidana、Gowaikar、Jin、Feng、Zhao、Fleming、Chou、Sharif、Naeimi 等不再重复报告。

本次仅发现以下此前仍未出现在主文件全文的候选：

| 年份 | 作者 | 官方完整题名 | 相关性 | 官方记录与去重依据 |
|---:|---|---|---|---|
| 1996 | Barry E. Ambrose | *Dynamic routing of telephone traffic using network management tools* | **高相关（网络/路由/网络管理）**：题名直接涉及动态路由、电话网络流量和网络管理工具；属于网络系统与路由算法邻接，不将其解释为 P2P 或密码学。 | [CaltechTHESIS /3641/](https://thesis.caltech.edu/3641/)；[1996 官方年度索引](https://thesis.caltech.edu/view/year/1996.html) 标注 `Dissertation (Ph.D.)`；本地 `caltech-1996.html` 第 44 行。全文检索主文件未发现作者+题名组合。 |
| 1995 | Paul J. Brewer | *Allocation and computation in rail networks : a binary conflicts ascending price mechanism (BICAP) for the decentralized allocation of the right to use railroad tracks* | **中高相关（去中心化分配/网络计算）**：题名明确包含 decentralized allocation、allocation and computation 及 network；核心应用为铁路网络，不是互联网/P2P，但与分布式资源分配和网络调度直接邻接。 | [CaltechTHESIS /3585/](https://thesis.caltech.edu/3585/)；[1995 官方年度索引](https://thesis.caltech.edu/view/year/1995.html) 标注 `Dissertation (Ph.D.)`；本地 `caltech-1995.html` 第 55 行。全文检索主文件未发现作者+题名组合。 |

### 本次排除

- `Craig Stanley Steele — Affinity: a Concurrent Programming System for Multicomputers` 已在主文件第 1539 行，排除。
- `Sanjeev K. Deora — Channel assignment algorithms in cellular radio networks` 已在主文件第 1827 行，排除。
- `Anthony Skjellum`、`David Lawrence Schweizer`、`Timothy X. Brown`、`Jakov N. Seizovic`、`William Bruce Dunbar`、`Ravi Palanki` 等均已在主文件较新章节出现，排除。
- Peter Carlin、Daniel Maskit、Cristian Țăpuș 等年度索引明确为 Master's thesis，仍排除。

本次增量新增 **2 条**；严格按作者+题名全文去重后，未将任何已收录条目复制写入。

## 继续审计：安全 / 分布式 / 网络博士（严格字段去重）

检索范围：本地 `caltech-1990.html`–`caltech-2008.html` 全部年度官方索引；只保留同时具备完整作者、完整题名、年份、`Dissertation (Ph.D.)` 和安全/分布式/网络目标方向的记录。将规范化的作者+题名、年份与 eprint URL 同 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`、`oxford-caltech-1990-2008-gap-records.md` 及本文件全文比对；已出现字段不再次返回。

### 结果：严格新增 **0 条（空白）**

- 年度索引中可见的网络、分布式、容错、通信或数据相关博士条目，要么已在主文件/本文件出现（例如 Schweizer、Steele、Su、Xu、Schooler、Jiang、Mehyar、Foltz、Lindal 等），要么属于已记录的网络编码、无线通信、路由、控制或存储邻接项。
- 未发现一条同时满足“未整合 + 明确安全/分布式网络博士 + 四字段齐全”的新记录；尤其没有新增可称为密码学、安全、隐私或 P2P 专论的 Caltech 博士。
- 仅凭题名含 `network`、`fault`、`coding`、`parallel` 或 `computer` 的记录不升级纳入；Master's/Engineer's thesis 继续排除。该空白是本轮严格增量结果，不声称 1990–2008 全集已穷举。
