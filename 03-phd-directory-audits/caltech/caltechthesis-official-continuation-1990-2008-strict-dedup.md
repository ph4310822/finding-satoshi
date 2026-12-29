# CaltechTHESIS 官方继续审计（1990–2008）：严格博士字段、题名年份、主文件去重

## 口径

- 官方范围：CaltechTHESIS 1990–2008（含）年度索引及其条目页；年度索引入口示例：[1990](https://thesis.caltech.edu/view/year/1990.html)、[2008](https://thesis.caltech.edu/view/year/2008.html)、[Computer Science option](https://thesis.caltech.edu/view/option/compsci.html)。
- 只接受同一官方记录明确闭合的：完整作者、完整题名、论文年份、`Dissertation (Ph.D.)`。
- 主题限安全、隐私、密码学、分布式系统、P2P、网络/协议、软件或计算机系统的直接/明确邻接；不把普通“network/system/computer”题名自动升级为安全或 P2P。
- 与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文及本地 Caltech 续审文件按规范化“作者 + 完整题名”去重；也核对 Caltech eprint URL。Master's/Engineer's thesis 不计入博士结果。

## 结果：空白（新增 0 条）

本轮对工作区保存的 CaltechTHESIS 1990–2008 全部年度 HTML 及既有续审结果进行再次题名/作者/年份/博士字段核对，没有发现一条同时满足：

1. 官方 `Dissertation (Ph.D.)` 字段；
2. 论文年份在 1990–2008（含）；
3. 目标安全、隐私、分布式网络或 P2P 主题范围；
4. 主文件和既有 Caltech 记录均未出现。

因此本轮**不返回新增记录，主文件不修改**。这里的“空白”是严格去重后的增量为空，不是声称 CaltechTHESIS 全库在数学意义上已穷尽。

## 复核到的边界与处置

- 已有主文件/续审中的强相关记录（例如 Mortada Mehyar 2007 的 P2P 文件分享、Lihao Xu 1999 的分布式存储、Chenggong Charles Fan 2001 的容错网络集群、Eve Meryl Schooler 2001 的组通信协议、以及既有网络/路由/分布式系统条目）均按作者+完整题名去重，不重复返回。
- 题名含 `distributed`、`network`、`protocol`、`routing`、`fault-tolerant` 或 `storage` 的其他博士记录，若已在主文件/既有 Caltech 报告中出现则排重；若仅为一般无线传播、控制、网络编码、并行或应用网络邻接，则不改写为安全、隐私或 P2P 专论。
- Peter Carlin 的 *Distributed linear algebra on networks of workstations*、Cristian Țăpuș 的 *Kernel Level Distributed Inter-Process Communication System (KDIPC)* 等官方记录是 Master's thesis，继续排除。
- 1993 年年度索引补核所得的相关 Ph.D. 记录也已在主文件或既有汇总中，未形成新条目。

## 结论

**CaltechTHESIS 1990–2008：新增 0 条；严格空白。**
