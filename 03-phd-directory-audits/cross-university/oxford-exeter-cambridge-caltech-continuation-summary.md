# Oxford ORA / Exeter ORE / Cambridge finished-PhD / CaltechTHESIS 继续汇总（1990–2008）

## 严格口径

仅接受目标官方库直接字段：完整作者、完整题名、1990–2008（含）年份，以及明确博士属性（DPhil/PhD/doctoral thesis/Dissertation (Ph.D.)）。题名范围限 P2P、分布式系统、网络、密码学/安全、软件或计算机系统。与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区既有轮次报告全文按规范化作者+题名去重；不把 Master's/MPhil/Engineer’s、普通论文、缺博士字段或超窗记录升级。以下文件均为增量报告，不修改主文件。

## 本轮严格新增统计

| 官方库 | 新增数 | 结果文件 | 结论 |
|---|---:|---|---|
| Oxford ORA | **6** | [`oxford-ora-new-round.md`](oxford-ora-new-round.md)、[`oxford-ora-continuation.md`](oxford-ora-continuation.md) | Adetoye 2003 加本轮 ORA continuation 的 5 条；Faitelson 等旧候选经主文件复核后排除重复 |
| Exeter ORE | **0** | [`exeter-ore-continuation.md`](exeter-ore-continuation.md) | 证据门槛下未找到四字段齐全的新记录；不等于全库不存在 |
| Cambridge finished-PhD | **73** | [`cambridge-finished-phd-continuation.md`](cambridge-finished-phd-continuation.md) | 官方目录 374 条窗口内记录逐行复核，73 条作者+题名经全文去重后仍为新增 |
| CaltechTHESIS | **9** | [`caltechthesis-continuation.md`](caltechthesis-continuation.md) | 9 条年度索引明确标为 `Dissertation (Ph.D.)`，严格去重后新增 |
| **合计** | **88** |  | 仅统计本轮四库增量，不代表直接 P2P/密码学记录数量 |

## 代表性新增

### Oxford ORA（6）

首轮新增：

- **Adetoye, A — 2003**, *Design and Implementation of a Network Intrusion Detection and Active−Response System*。ORA 对象页直接给出 citation 的 `PhD thesis`、`Type of award: DPhil`、`Level of award: Doctoral`；属于网络安全/入侵检测。官方：[ORA 对象页](https://ora.ox.ac.uk/objects/uuid:dbceb505-ced2-49ea-94a1-128c25c14e7b)。

后续 continuation 又严格新增 5 条：

- **Drape, S — 2004**, *Obfuscation of Abstract Data−Types*；[ORA](https://ora.ox.ac.uk/objects/uuid:fa574ce9-4ed2-41f5-86d8-78113828b9ab)。
- **Nakrani, S — 2005**, *Biomimetic and autonomic server ensemble orchestration*；[ORA](https://ora.ox.ac.uk/objects/uuid:289d186f-c426-42a8-812e-51d7b856d5e5)。
- **de Hoog, J — 2007**, *Machine Learning Techniques Applied to Multi−Agent Cooperation*；[ORA](https://ora.ox.ac.uk/objects/uuid:5095a7a8-992e-4f4b-819b-845fddb5960d)。
- **Barany, V — 2007**, *Automatic Presentations of Infinite Structures*；[ORA](https://ora.ox.ac.uk/objects/uuid:389dd272-035c-46a8-927b-3481823bbd11)。
- **Dolbear, C — 2004**, *Personalised information filtering using event causality*；[ORA](https://ora.ox.ac.uk/objects/uuid:31e94de4-5dda-4312-968b-d0ef34dea8e2)。

上述 5 条均有 ORA `citation_author/title/date` 及 `PhD thesis`、`DPhil`、`Doctoral` 字段，且已与主文件全文去重。

### Cambridge finished-PhD（73）

新增覆盖 1990–2008 的网络、分布式、系统、软件及安全题名。强相关示例包括：

- **Li Gong — 1990**, *Cryptographic protocols for distributed systems*；
- **T. Mark A. Lomas — 1992**, *Aspects of Computer Network Security*；
- **Ross J Anderson — 1994**, *Robust computer security*；
- **Kan Zhang — 2000**, *On Secure Information Flow in Computer Systems*；
- **Hui-Yun Li — 2005**, *Security evaluation at design time for cryptographic hardware*；
- **Manuel Costa — 2007**, *End-to-end containment of Internet worm epidemics*；
- **Lauri Pesonen — 2007**, *A capability-based access control architecture for multi-domain publish/subscribe systems*；
- **Wenjun Hu — 2007**, *A tale of two prototypes: Practical network coding for wireless mesh networks*；
- **Jonathan Davies — 2008**, *Programming networks of vehicles*；
- **Yu-En Lu — 2008**, *Distributed proximity query processing*。

完整 73 条、官方 `author/title/submitted` 字段及排除项见 [`cambridge-finished-phd-continuation.md`](cambridge-finished-phd-continuation.md)。证据等级为官方目录三字段（B），不是逐本论文扉页证据。

### CaltechTHESIS（9）

- **Rajiv Gupta 1991**，*Compiler Optimization of Data Storage*；
- **Masahiro Sayano 1992**，*Analyses of coding and compression strategies for data storage and transmission*；
- **Remy D. Sanouillet 1994**，*Computer mediated communication*；
- **Kian-Tat Lim 1995**，*Mega-molecular dynamics on highly parallel computers : methods and applications*；
- **Rajit Manohar 1999**，*The impact of asynchrony on computer architecture*；
- **Neelesh B. Mehta 2001**，*Impact of User Mobility on Resource Allocation Schemes in Cellular Radio Systems*；
- **William B. G. Agassounon 2003**，*Modeling Artificial, Mobile Swarm Systems*；
- **Domitilla Del Vecchio 2005**，*State Estimation in Multi-Agent Decision and Control Systems*；
- **Mihailo Stojnic 2008**，*Optimization Algorithms in Wireless and Quantum Communications*。

每条均有官方年度索引和详情页，且明确 `Dissertation (Ph.D.)`；完整 URL、重复项和排除项见 [`caltechthesis-continuation.md`](caltechthesis-continuation.md)。工作区缺少 `caltech-1993.html`，所以 1993 是明确的年度核查空白，不应推断为无记录。

## Exeter ORE 空白

[`exeter-ore-continuation.md`](exeter-ore-continuation.md) 记录了官方 Doctoral Theses 作者/题名浏览入口和检索边界。本轮严格新增为 0：例如 Jonathan Mwaura 的机器人/软件题名虽有 ORE 页面和 PDF，但本轮不能从可直接读取的官方记录同时确认完整年份与明确 PhD 字段，故不升级。法律/版权 P2P 材料、现代安全记录和缺字段候选均排除。

## 总结与下一步

1. 本轮共找到 **88 条**主文件未收录的官方博士目录/仓储增量；其中 Cambridge 73 条是目录级新增，Caltech 9 条是年度索引级新增，Oxford 6 条为 ORA 元数据级新增，Exeter 为空白。
2. 不能把 83 条全部表述为 P2P、密码学或 Bitcoin 直接证据：大量是网络、软件、计算机系统、通信、并行或多智能体的邻接记录；应在主表中保留“直接/邻接”分级。
3. 明确需要补查的空白是 **Caltech 1993 年官方年度索引缺失**，以及 Exeter 仍需逐页打开候选记录补齐年份与博士字段；Oxford 的主要风险是历史记录对象页字段不统一。
4. 本汇总不修改主文件；若要写入主文件，应按各库分别建节并逐条保留官方 URL、博士字段和去重说明。
