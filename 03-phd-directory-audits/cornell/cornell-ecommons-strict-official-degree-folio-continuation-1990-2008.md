# Cornell eCommons 1990–2008 未决续审：官方 degree/Ph.D. 字段与扉页路径

复核目标：继续处理 Cornell eCommons 1990–2008 未决 thesis/dissertation；优先寻找官方 `degree`/`Ph.D.`/`doctoral` 字段或官方论文扉页证据。严格按主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区既有报告，以规范化完整作者+完整题名去重。只有官方证据同时闭合完整作者、完整题名、窗口年份、明确博士属性且主文件未收录，才算新增。

## 结论

- **严格新增：0 条。**
- **主文件未修改。**
- 本轮没有从 Cornell eCommons 公开 entity/full 页面取得独立 `degree`、`Ph.D.`、`PhD` 或 `doctoral dissertation` 字段；`dc.type = dissertation or thesis` 仍不能单独升级为博士。
- 新增复核到的高相关候选为 **Venugopalan Ramasubramanian — _Cost-Aware Resource Management for Decentralized Internet Services_ (2006)**，官方记录完整到作者/题名/年份/论文类型，但缺明确博士字段；按严格口径返回空白/待核，不写入主文件。

## 1. 新复核候选：Cost-Aware Resource Management for Decentralized Internet Services

- 官方 eCommons entity/full：[Cornell eCommons](https://ecommons.cornell.edu/entities/publication/bc773525-5699-442a-9df8-c10cd30e9352/full)
- 官方完整作者：**Venugopalan Ramasubramanian**（`citation_author = Ramasubramanian, Venugopalan`）。
- 官方完整题名：**Cost-Aware Resource Management for Decentralized Internet Services**。
- 官方日期：**2006-08-31**（页面 `citation_publication_date = 2006-08-31T14:12:16Z`）。
- 主题：官方关键词为 **Computer Science; Distributed Systems**；摘要讨论 decentralized network services、naming systems、content distribution networks、publish-subscribe systems，属于分布式系统方向。
- 论文性质：页面显示 `dc.type = dissertation or thesis`，并归入 **Cornell Theses and Dissertations**。
- 学位/扉页：公开 entity/full 页面未出现独立 `degree`、`Ph.D.`、`PhD` 或 `doctoral` 字段；本轮没有取得可直接引用的官方 PDF 扉页博士文字。
- 去重：以规范化作者+完整题名扫描主文件及已有 Cornell 报告，未见该作者+题名的既有主文件记录；但因博士字段未闭合，**仍不构成严格新增**。
- 判定：**高价值待核空白（B+），不升级、不写入主文件。**

## 2. 已知未决条目再次排除重复

以下条目本轮通过官方检索仍只得到 `dissertation or thesis` 或已知非博士类型，且此前已在主文件/续审报告中出现，故不重复返回：

- Ashwin Kumar VenkataNaga Machanavajjhala — _Defining and Enforcing Privacy in Data Sharing_ (2008)：官方页面有作者、题名、日期和 dissertation/thesis，仍无独立 Ph.D./degree 字段。
- Vivek Vishnumurthy — _Substrate Support for Peer-to-Peer Applications_ (2008)：官方页面有 dissertation/thesis，仍无独立博士字段。
- Adina Crainiceanu — _Answering Complex Queries in Peer-to-Peer Systems_ (2006)：官方页面有 dissertation/thesis，仍无独立博士字段。
- Ulfar Erlingsson — _The Inlined Reference Monitor Approach to Security Policy Enforcement_：Cornell entity/full 页面当前显示 **technical report**；主文件已有基于官方扉页/DBLP 的记录，不能作为新增。
- Zheng, Lantian / Myers, Andrew C. — _Dynamic Security Labels and Noninterference_ (2004)：官方页面显示 **technical report**，不是博士条目。
- Martin, David；Kifer, Daniel；Machanavajjhala, Ashwin；等 — _Worst-Case Background Knowledge in Privacy_ (2006)：官方页面显示 **technical report**，不是博士条目。
- Muthuramakrishnan Venkitasubramaniam — _A Universal Framework For Concurrent Security_ (2011)：超出 1990–2008 窗口。
- Kevin Walsh — _Authorization And Trust In Software Systems_ (2012)：超出窗口。
- Ymir Vigfusson — _Affinity In Distributed Systems_ (2010)：超出窗口。

## 去重与返回

| 候选 | 官方作者/题名/年份 | 官方博士证据 | 去重后结果 |
|---|---|---|---|
| Venugopalan Ramasubramanian — _Cost-Aware Resource Management for Decentralized Internet Services_ | 齐全；2006 | 仅 `dissertation or thesis`，无独立 Ph.D./degree/扉页证据 | 待核空白，0 新增 |
| Machanavajjhala / Vishnumurthy / Crainiceanu 已知三条 | 均已在既有材料中 | 仍缺独立博士字段 | 重复，跳过 |
| Erlingsson / Zheng–Myers / Martin–Kifer–Machanavajjhala 等 | 官方类型为 technical report | 非博士 | 排除 |

**最终：严格新增 0；返回空白（附 1 条新的待核候选）；主文件不变。**
