# Saarland University / Universaar / SULB 与 MPI-INF / IMPRS-CS：严格增量审计（1990–2008）

## 审计范围与门槛

本轮继续核查 Saarland University（Universaar/SULB）与 Max Planck Institute for Informatics（MPI-INF）/International Max Planck Research School for Computer Science（IMPRS-CS）官方记录，时间范围为 **1990–2008（含）**，主题限于安全、隐私、分布式系统、网络或技术性 P2P。

只有在官方对象页或官方 PDF 扉页能够直接闭合以下字段时才计入：

1. 完整作者；
2. 完整题名；
3. 年份；
4. 明确的 Dissertation / Ph.D. / Dr.-Ing. / PhD thesis 字段。

随后按规范化“作者 + 完整题名”与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` **全文**及既有审计报告去重。本文件不修改主文件。

## 结果

**严格新增：0 条。**

本轮没有发现同时满足时间、主题、四项博士字段并且未出现在主文件全文中的 Saarland/Universaar/SULB 或 MPI-INF/IMPRS-CS 记录。因此本轮只返回空白和可操作的排除/未决说明，不复制既有条目。

## Saarland / Universaar / SULB

### 已去重、不可重复返回

以下官方记录已经在主文件或既有报告中出现，故不构成新增：

- Christian Zimmer，2008，*Approximate Information Filtering in Structured Peer-to-Peer Networks*：[SULB 对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en)；官方 PDF：[Dissertation_9395_Zimm_Chri_2008.pdf](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf)。
- Matthias Bender，2007，*Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval*：[SULB 对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25956?locale=en)；官方记录已在主文件去重。
- Sebastian Michel，2007，*Top-k Aggregation Queries in Large-Scale Distributed Systems*：[SULB 对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25948/?locale=en)；官方记录已在主文件去重。
- Michael Backes，2004，*Cryptographically Sound Analysis of Security Protocols*；Michael Steiner，2004，*Secure Group Key Agreement*；以及 Matthias Schunter、Peeter Laud、Ahmad-Reza Sadeghi、Heiko Mantel 等既有 Saarland 博士记录，均已在主文件或既有审计中出现，不重复返回。

### 未决候选与排除

- *Semantic search and composition in unstructured peer-to-peer networks*：[SULB 对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478?locale=en)；官方 DataCite/DOI 元数据：[DOI 10.22028/D291-25422](https://doi.org/10.22028/D291-25422)。该记录作者为 Xiaoqi Cao，年份为 **2015**，资源类型为 `doctoralThesis`，超出 1990–2008 窗口；且可读取元数据没有具体 Dissertation/Ph.D./Dr.-Ing. 学位名称，不能反向补写学位字段。因此排除，不是新增。
- *Decentralized link analysis in peer-to-peer web search networks*：[SULB 对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/26011/?locale=en)。本轮搜索可见题名入口，但没有在可稳定读取的官方对象页/PDF扉页中重新闭合一条相对主文件全新的四字段记录；不能用搜索摘要补写作者、年份或学位，暂不升级。
- 任何只显示题名、DBLP 书目线索、普通研究论文或缺少明确博士属性的 SULB 结果，均不作为严格博士记录。

## MPI-INF / IMPRS-CS

- 官方入口为 [MPI-INF/IMPRS-CS PhD Thesis Publications index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)。本轮按年份、主题和条目字段复查，未得到主文件全文去重后仍满足全部门槛的新条目。
- Bender、Michel、Zimmer 等出现在 MPI/IMPRS-CS 索引中的记录，其官方 `SCHOOL` 字段指向 **Universität des Saarlandes**；它们是 Saarland University 授予的博士，不能改写为 MPI-INF 授予博士。MPI-INF 的研究、培养或项目关联不能替代博士学位授予机构字段。
- Steffen Knapp（2008）*The Correctness of a Distributed Real-Time System* 可作为分布式实时系统边界记录，但本轮窄主题要求是安全、隐私、分布式/网络或技术性 P2P；该题名没有足够的安全、隐私或技术性 P2P闭合证据，且不是主文件去重后的新主题命中，故不返回。
- MPI 普通出版物中的匿名 overlay/P2P 或其他研究题名，若不是官方博士论文记录并且没有完整作者、年份、博士字段，均排除。

## 与既有报告的关系

已读取并对照：

- `bitcoin-prehistory-findings/current-findings-and-conclusions.md`；
- `mit-eth-saarland-mpi-strict-round.md`；
- `ora-ore-uw-eth-saarland-strict-round.md`。

既有报告已记录 Saarland 的 Zimmer/Bender/Michel 及安全博士节点，也已明确 MPI 研究关联不等于 MPI 授予博士。本文件不重复这些作者+完整题名，也不修改主文件。

## 结论

| 来源 | 严格新增 | 可操作空白/排除 |
|---|---:|---|
| Saarland University / Universaar / SULB | 0 | 2015 年 Xiaoqi Cao 记录超窗；另有题名入口字段无法闭合 |
| MPI-INF / IMPRS-CS | 0 | 相关条目已去重；SCHOOL 指向 Saarland，MPI 关联不能替代授予机构 |
| **合计** | **0** | 不宣称 1990–2008 官方全集已数学意义穷尽 |

本审计是增量结果：在严格字段和主文件全文去重后，本轮返回空白；主文件保持不变。
