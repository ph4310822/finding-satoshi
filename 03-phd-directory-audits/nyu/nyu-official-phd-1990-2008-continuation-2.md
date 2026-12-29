# NYU 官方博士论文库继续审计（1990–2008）：密码、安全、隐私、分布式网络

## 严格字段与去重口径

本轮继续检查 NYU Computer Science 官方 **Theses & Reports** 入口及 NYU CS 官方论文/论文 PDF 页面。仅返回同时满足以下条件的记录：

1. NYU 官方页面或 NYU 原始论文扉页直接给出完整作者；
2. 直接给出完整题名；
3. 年份为 1990–2008（含）；
4. 直接给出 `Ph.D.` / `Doctor of Philosophy` / 明确博士论文属性；
5. 题目属于密码学、安全、隐私、分布式系统、网络协议或技术性 P2P；
6. 与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文，以及已有 NYU 续审报告按规范化“作者+完整题名”去重。

DBLP、搜索摘要、普通论文、技术报告、仅标注 `dissertation or thesis`、以及缺少 NYU 直接博士字段的条目均不升级为新增博士记录。

## 官方入口

- [NYU CS Theses & Reports（PhD 类型筛选）](https://cs.nyu.edu/dynamic/reports/?type=PhD&year=all)
- [NYU CS 官方论文目录](https://cs.nyu.edu/media/publications/)
- [NYU 2001 年度目录](https://cs.nyu.edu/dynamic/reports/?year=2001)

## 去重核验结果

本轮官方入口/论文目录再次核对到的目标方向记录，均已在主文件或既有报告中出现，包括：

- Shabsi Walfish — *Enhanced Security Models for Network Protocols*；
- Antonio R. Nicolosi — *Authentication Mechanisms for Open Distributed Systems*；
- Jinyuan Li — *Building Trustworthy Storage Services out of Untrusted Infrastructure*；
- Fabian Monrose — *Toward(s) Stronger User Authentication*；
- Marc Waldman — *Secure and Robust Censorship-Resistant Publishing Systems*；
- Ninghui Li — *Delegation Logic: A Logic-based Approach to Distributed Authorization*；
- Anca Ivan — *Partitionable Services Framework: Seamless Access to Distributed Applications*；
- Mehmet Karaul — *Metacomputing and Resource Allocation on the World Wide Web*；
- Ying Zhao — *Distribution of Route-Impacting Control Information in a Publish/Subscribe System with Delivery Guarantees*。

上述记录不重复返回。

## 仍未闭合的候选

- **Arash Baratloo** — *Mechanisms for Just-in-Time Allocation of Resources to Adaptive Parallel Programs*（1999）：NYU PDF 可定位，但当前可读官方材料未稳定直接显示博士字段；不纳入。
- **Alexander Totok** — *Exploiting Service Usage Information for Optimizing Server Resource Management*（2005）：方向邻接，但未取得可直接核验的 NYU Ph.D. 字段；不纳入。
- 其他搜索命中若为普通论文、研究报告、非 CS 博士、超出时间窗或仅有 `dissertation or thesis` 类型，均不替代明确 Ph.D. 字段。

## 结论

**新增：0 条。结果：空白。**

这是在 NYU 官方来源、1990–2008 时间窗、密码/安全/隐私/分布式网络主题以及主文件和既有报告全文严格字段去重后的增量为空；不表示 NYU 该时期博士论文全集为空。主文件不修改。
