# CaltechTHESIS 官方博士记录继续审计（1990–2008）：严格去重结果

> 本文件是一次新的、独立的 CaltechTHESIS 审计记录；不修改主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`。

## 审计范围与硬门槛

- 检查 Caltech Library CaltechTHESIS 官方年度索引 **1990–2008（含）**。工作区已有官方年度 HTML：`caltech-1990.html`–`caltech-1992.html`、`caltech-1994.html`–`caltech-2008.html`；1993 年直接以官方页面核对：<https://thesis.caltech.edu/view/year/1993.html>。
- 只接受官方年度页面明确同时给出：**完整作者、完整题名、年份、`Dissertation (Ph.D.)`**。
- 主题限安全、隐私、密码学、分布式系统、网络/协议、技术性 P2P，以及软件/计算机系统的直接邻接项。仅因题名含 `system`、`computer`、`network`、`parallel`、`communication` 或 `fault` 而命中者，不自动升级为目标主题。
- 将候选按“规范化作者 + 完整题名”（大小写折叠、连续空白归一化；同时检查官方 eprint URL）与主文件全文比对，并与既有 Caltech 报告全文交叉核对：
  - `bitcoin-prehistory-findings/current-findings-and-conclusions.md`
  - `caltechthesis-continuation.md`
  - `caltechthesis-new-round.md`
  - `caltechthesis-continuation-audit-1990-2008.md`
  - `caltechthesis-strict-continuation-2.md`
  - `caltechthesis-final-gap-audit.md`
  - `oxford-caltech-1990-2008-gap-records.md`
- Master's、Engineer's、Senior thesis，缺少博士字段的记录，以及仅有普通论文/技术报告性质的记录，均不计入。

## 结果：严格新增 0 条（明确空白）

本轮没有发现一条同时满足以下全部条件的记录：

1. Caltech 官方页面明确标为 `Dissertation (Ph.D.)`；
2. 年份在 1990–2008；
3. 作者、完整题名、年份和官方 URL 可完整提取；
4. 题目与安全、隐私、分布式、网络/协议、技术性 P2P 或直接计算机系统邻接有关；
5. 按规范化作者+完整题名与主文件全文及既有 Caltech 审计报告均不重复。

**最终增量：0 条。主文件未修改。**

这里的“空白”只表示本轮严格去重后的新增为空，不声称 CaltechTHESIS 1990–2008 的相关博士全集在数学意义上已被穷举。

## 已复核但不重复返回的官方记录

以下记录均可从官方年度页面或官方 eprint 入口核对，但作者+完整题名已经出现在主文件或既有审计中：

- **Mortada Mehyar（2007）** — *Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*，`Dissertation (Ph.D.)`，<https://thesis.caltech.edu/104/>；当前最直接的技术性 P2P 记录。
- **Lihao Xu（1999）** — *Highly available distributed storage systems*，<https://thesis.caltech.edu/1834/>。
- **Chenggong Charles Fan（2001）** — *Fault-tolerant cluster of networking elements*，<https://thesis.caltech.edu/3121/>。
- **Eve Meryl Schooler（2001）** — *Why multicast protocols (Don't) Scale: An Analysis of Multipoint Algorithms for Scalable Group Communication*，<https://thesis.caltech.edu/3236/>。
- **Tang Ao (Kevin)（2006）** — *Heterogeneous Congestion Control Protocols*，<https://thesis.caltech.edu/2011/>；**Jiantao Wang（2006）** — *Internet Congestion Control*，<https://thesis.caltech.edu/4530/>。
- **Vijay Gupta（2007）** — *Distributed Estimation and Control in Networked Systems*，<https://thesis.caltech.edu/3157/>；**Edwin Soedarmadji（2008）** — *Generalized Network Routing Metrics and Algorithms*，<https://thesis.caltech.edu/2313/>。
- 既有审计还已覆盖 John Lindal、Kevin E. Foltz、Barry E. Ambrose、Paul J. Brewer、Wen-King Su、Craig Stanley Steele、David Lawrence Schweizer、Michael Steven Epstein、Anxiao (Andrew) Jiang、Sidharth Jaggi、Tao Cui 等作者+完整题名组合；因此本轮不再次计数。

## 明确排除说明

- **学位类型排除**：Peter Carlin 的 *Distributed linear algebra on networks of workstations*、Daniel Maskit 的相关多机编程记录、Cristian Țăpuș 的 *Kernel Level Distributed Inter-Process Communication System (KDIPC)*，以及 David Alexander Noblet 的群通信协议记录，在官方索引中是 Master's thesis 或其他非 Ph.D. 类型，不能纳入博士表。
- **弱主题排除**：一般无线传播/通信编码、无线信道、控制系统、多智能体控制、并行数值计算、存储材料或生物网络等记录，即使题名包含 `network`、`system`、`distributed` 或 `algorithm`，也不能仅凭关键词写成安全、隐私、密码学或 P2P 博士记录。
- **重复排除**：主文件第 308、312、319、321、327、336、338、343、368、377、391 等相关章节已经收录的 Caltech 作者+完整题名，本轮全部按规范化作者+完整题名排除；不能把既有报告的历史“新增”数字再次累加。
- **年份文件边界**：工作区没有 `caltech-1993.html` 本地副本，但 1993 官方年度页面已直接核对；其中相关 Ph.D. 记录 Nanette Jackson Boden、Petros N. Mouchtaris、Tsz-Mei Ko 均已在主文件/既有报告出现。缺少本地副本不等于该年没有论文。

## 官方入口

- CaltechTHESIS 年度浏览：<https://thesis.caltech.edu/view/year/index.html>
- 1990 年官方索引：<https://thesis.caltech.edu/view/year/1990.html>
- 1993 年官方索引：<https://thesis.caltech.edu/view/year/1993.html>
- 2008 年官方索引：<https://thesis.caltech.edu/view/year/2008.html>
- Ph.D. 年度浏览入口：<https://thesis.caltech.edu/view/degree/phd/1990.html>
