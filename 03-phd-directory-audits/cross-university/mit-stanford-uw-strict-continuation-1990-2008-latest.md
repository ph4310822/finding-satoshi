# MIT DSpace、Stanford SearchWorks、UW ResearchWorks：1990–2008 严格续核（官方字段与全文去重）

## 口径

本轮继续只接受三校官方仓储/馆藏页直接闭合的四项：完整作者、完整题名、1990–2008（含）年份、明确 `Ph.D.`/`Thesis (Ph.D.)`/doctoral dissertation 属性；主题限安全、隐私、密码学、分布式系统、网络系统、技术性 P2P 或相关匿名/保密通信。随后与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区既有报告按规范化“作者+完整题名”去重。搜索摘要、DBLP、普通技术报告、硕士论文和外部目录不能替代官方博士字段。

## MIT DSpace

本轮搜索再次返回 MIT 官方记录，包括：

- [Huge networks, tiny faulty nodes](https://dspace.mit.edu/handle/1721.1/40506?show=full)：Enoch Peserico，2007，`Thesis (Ph. D.)`；已在工作区 `mit-dspace-oai-1990-2008-security-privacy-p2p-continuation-7.md` 作为严格新增记录。
- [Scheduling algorithms for throughput maximization in data networks](https://dspace.mit.edu/handle/1721.1/40493?show=full)：Andrew Brzezinski，2007，`Thesis (Ph. D.)`；已在上述既有续审报告中记录，重复。
- [Agent organization in the knowledge plane](https://dspace.mit.edu/handle/1721.1/44414?show=full)：Ji Li，2008，官方四字段已闭合，但主文件已有同作者同题名记录，重复。
- [Storing and managing data in a distributed hash table](https://dspace.mit.edu/handle/1721.1/44711?show=full)：Emil Sit，2008，官方四字段已闭合，但主文件已有同题名记录，重复。
- [Integrity and access control in untrusted content distribution networks](https://dspace.mit.edu/handle/1721.1/34464?show=full)：Kevin Edward Fu，2005，官方记录已在工作区既有 MIT 续审中作为新增，重复。
- [Interoperable internet-scale security framework for RFID networks](https://dspace.mit.edu/handle/1721.1/47741?show=full)：搜索结果显示为 2009 年记录，超出 1990–2008 窗口，不纳入。

**MIT 严格新增：0 条。** 本轮没有发现既满足官方四字段、主题和时间窗、又未在工作区出现的新增记录。

## Stanford SearchWorks

本轮针对安全、隐私、分布式/网络方向的 SearchWorks 命中继续核对。已知的 *Application-driven design of distributed smart camera networks*（[SearchWorks 7950625](https://searchworks.stanford.edu/view/7950625)）仍无法从 Stanford 官方可读字段同时取得完整作者、1990–2008 年份和 Ph.D. 属性；保持待核，不升级。其他题名命中均为既有记录、硕士、数据集或超窗记录；例如此前已核定的 PeerMix（Data/Dataset）、Kiwi（M.S.）和 2017 年 *Topics in systems reliability* 不符合门槛。

**Stanford 严格新增：0 条。** 有效空白仍为 `Application-driven design of distributed smart camera networks` 的官方作者/年份/博士字段缺口；不能以外部目录替代。

## UW ResearchWorks

本轮未取得新的、可由 UW ResearchWorks item/full 或同域 REST 元数据直接闭合四字段且在窗口内的目标主题博士记录。既有条目状态保持：*Efficient and secure media delivery*（Justin Goshi，2004）是完整但主文件重复；*Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality*（Chouchang Yang）已由官方 API 闭合为 2015，超窗；*Essays on Regulations in Peer-To-Peer Markets*（Agraj Gupta）已闭合为 2019，超窗。官方入口可参见 [UW 2008 Dissertations 过滤页](https://digital.lib.washington.edu/researchworks/handle/1773/4888/discover?rpp=10&filtertype_0=dateIssued&filtertype_1=dateIssued&filtertype_2=dateIssued&filter_relational_operator_1=equals&filter_relational_operator_0=equals&filter_2=%5B2000+TO+2021%5D&filter_1=%5B2000+TO+2009%5D&filter_relational_operator_2=equals&filter_0=2008)。

**UW 严格新增：0 条。**

## 最终返回

| 馆藏 | 新增 | 空白/待核 | 备注 |
|---|---:|---|---|
| MIT DSpace | 0 | 0（本轮命中均重复或超窗） | 主文件不改 |
| Stanford SearchWorks | 0 | 1 | *Application-driven design of distributed smart camera networks* 缺官方四字段组合 |
| UW ResearchWorks | 0 | 0（旧候选已重复或超窗） | 主文件不改 |

**合计：新增 0 条；返回空白。** “空白”仅指本轮严格增量为空，不宣称三校 1990–2008 博士全集已数学意义穷尽。
