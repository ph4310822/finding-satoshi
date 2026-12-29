# MIT DSpace/OAI 1990–2008：安全、密码、分布式、P2P、网络、传感器续扫（官方字段严格闭合／主文件去重）

## 严格口径

- 时间窗为论文年份 **1990–2008（含）**；使用 MIT `citation_publication_date`，不以归档日期替代论文年份。
- 只接受 MIT DSpace 官方详情页同时闭合：`citation_author`、`citation_title`、`citation_publication_date`，以及正文明确 `Thesis (Ph. D.)`/`Thesis (Ph.D.)`。
- 主题限安全、隐私、密码学、分布式系统、技术性 P2P、网络系统或传感器网络；普通关键词命中不自动纳入。
- 与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区 Markdown 按规范化“作者+完整题名”全文去重；同作者不同题名仍视为不同论文。

## 严格新增（3 条）

| 作者（MIT `citation_author`） | 完整题名（MIT `citation_title`） | 年份 | 官方博士字段 | MIT 官方记录 | 主题判定 | 去重结论 |
|---|---|---:|---|---|---|---|
| **Enoch Peserico (Peserico Stecchini Negri de Salvi)** | *Huge networks, tiny faulty nodes* | **2007** | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2007.` | [MIT DSpace handle 1721.1/40506（官方详情页）](https://dspace.mit.edu/handle/1721.1/40506?show=full) | 大规模网络与故障节点，属于网络系统/分布式网络可靠性与故障模型 | 主文件及工作区按作者+完整题名检索未命中；**去重后新增** |
| **Seth Gilbert** | *Virtual infrastructure for wireless ad hoc networks* | **2007** | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2007.` | [MIT DSpace handle 1721.1/42228（官方详情页）](https://dspace.mit.edu/handle/1721.1/42228?show=full) | 无线 Ad Hoc 网络虚拟基础设施，属于网络/分布式系统；不外推为密码学或 P2P | 主文件虽已有 Seth Gilbert 的另一篇 *Convergence Speed in Distributed Consensus and Averaging*，但没有本完整题名；**不是同题重复，新增** |
| **Andrew Brzezinski** | *Scheduling algorithms for throughput maximization in data networks* | **2007** | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2007.` | [MIT DSpace handle 1721.1/40493（官方详情页）](https://dspace.mit.edu/handle/1721.1/40493?show=full) | 数据网络吞吐最大化与调度算法，属于网络系统/网络算法 | 主文件及工作区按作者+完整题名检索未命中；**去重后新增** |

## 复核说明

- 三条记录均由 MIT 官方详情页直接抽取作者、完整题名、2007 年份和 `Thesis (Ph. D.)` 字段；没有用 DBLP、搜索摘要或外部目录替代博士属性。
- `Virtual infrastructure for wireless ad hoc networks` 的作者字段为 MIT 官方 `Gilbert, Seth, 1976-`；该题名此前主文件仅作为“作者字段未可靠抽取”的未纳入候选出现，本轮完成官方四字段闭合后升级。
- *Huge networks, tiny faulty nodes* 的官方作者字段是 `Peserico, Enoch (Peserico Stecchini Negri de Salvi)`，保留 MIT 页面形式，不擅自缩写或改写作者。
- *Scheduling algorithms for throughput maximization in data networks* 的官方作者字段是 `Brzezinski, Andrew`；题名直接指向数据网络调度，不把它夸大为安全专论。

## 结论

本轮 MIT DSpace/OAI 严格新增 **3 条**：Enoch Peserico（2007）、Seth Gilbert（2007，另一完整题名）和 Andrew Brzezinski（2007）。三条均满足官方作者、题名、年份、Ph.D. 及主文件作者+题名去重要求。该结果不宣称 MIT 1990–2008 博士全集已数学意义穷尽。
