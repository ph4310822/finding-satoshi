# CaltechTHESIS 官方博士论文目录继续审计（1990–2008）：字段核验与主文件去重

## 审计范围与硬门槛

- 官方来源：Caltech Library CaltechTHESIS 年度索引，1990–2008（含）。本轮直接补核此前本地缺失的 [1993 年官方年度索引](https://thesis.caltech.edu/view/year/1993.html)。
- 每条记录必须同时具备：完整作者、完整题名、1990–2008 年份，以及官方索引明确的 `Dissertation (Ph.D.)` 字段。
- 主题限密码学、安全、隐私、P2P、分布式系统、网络/通信协议、软件或计算机系统直接邻接项；不因单独出现 `system`、`computer` 或 `network` 而机械纳入。
- 去重对象为主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文，按规范化作者+完整题名核对，并同时检查 Caltech eprint URL。Master's/Engineer's/Senior thesis 不升级为博士论文。

## 结论：严格新增 0 条（空白）

本轮没有发现同时满足“官方 Ph.D. 字段 + 1990–2008 + 目标主题 + 主文件全文未出现”的新记录。这里的“空白”是指**去重后的新增为空**，不是断言 Caltech 该时期不存在相关博士论文。

## 1993 年补核结果

此前缺少本地 `caltech-1993.html` 副本；本轮直接读取官方年度页。1993 年年度索引包含以下与计算机/网络/分布式邻接的 Ph.D. 记录：

| 年份 | 作者 | 官方完整题名 | 官方字段 | 去重结果 |
|---:|---|---|---|---|
| 1993 | Nanette Jackson Boden | *Runtime systems for fine-grain multicomputers* | `Dissertation (Ph.D.)` | 主文件已有（第 343 节） |
| 1993 | Petros N. Mouchtaris | *Analysis of an interactive video architecture* | `Dissertation (Ph.D.)` | 主文件已有（第 343 节） |
| 1993 | Tsz-Mei Ko | *On the VLSI decompositions for complete graphs, DeBruijn graphs, hypercubes, hyperplanes, meshes, and shuffle-exchange graphs* | `Dissertation (Ph.D.)` | 主文件已有（第 343 节） |

官方 1993 年页面还显示，Peter Carlin、Daniel Maskit、Cristian Țăpuș 等相关题名记录分别是 `Master's thesis` 或其他非 Ph.D. 类型，按硬门槛排除。

## 已核对的主要候选与去重

此前续核文件中的 Caltech 候选均已在主文件全文出现，不能再次写入，包括：

- 直接 P2P：Mortada Mehyar（2007），*Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*。
- 分布式/网络系统：Lihao Xu、Chenggong Charles Fan、Massimo Franceschetti、Tang Ao/Kevin、Jiantao Wang、Vijay Gupta、Edwin Soedarmadji。
- 网络/软件/数据分发邻接：John Lindal、Kevin E. Foltz、Barry E. Ambrose、Paul J. Brewer。
- 计算机系统、并行、通信、多智能体及网络邻接：Rajiv Gupta、Masahiro Sayano、Remy D. Sanouillet、Kian-Tat Lim、Rajit Manohar、Neelesh B. Mehta、William B. G. Agassounon、Domitilla Del Vecchio、Mihailo Stojnic，以及 1993 年 Boden、Mouchtaris、Ko。

上述作者+完整题名均能在主文件或既有 Caltech 汇总章节中找到；重复项不计新增。

## 字段与主题边界

- `Dissertation (Ph.D.)` 只证明博士论文属性；网络、通信、软件或并行题名不自动证明密码学、隐私、匿名通信或 P2P 实现。
- 最直接的 Caltech P2P 记录仍是主文件已有的 Mehyar（2007）。
- 本轮没有将 Master's thesis、普通论文、技术报告或仅凭关键词相关的记录升级为博士记录。

## 最终返回

**新增：0 条。空白。** 1993 年官方年度索引已补核，之前的“年度文件缺失”不再是未核状态；但本轮仍无主文件去重后的新增记录。
