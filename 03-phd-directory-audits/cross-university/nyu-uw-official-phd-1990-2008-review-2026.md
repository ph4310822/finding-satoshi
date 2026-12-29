# NYU 与 UW ResearchWorks 官方库复核（1990–2008）：待核候选字段收口

## 严格口径

本轮复核 NYU CS 官方 Theses & Reports / 原始论文页，以及 University of Washington ResearchWorks 官方 item/full 页。仅在官方来源直接闭合以下字段时升级：完整作者、完整题名、1990–2008（含）年份、明确 `Ph.D.` / `Doctor of Philosophy` / `Thesis (Ph.D.)` / doctoral dissertation 属性；主题限密码学、安全、隐私、分布式系统、网络协议或技术性 P2P。随后与主文件及工作区既有报告按规范化作者+完整题名全文去重。搜索摘要、DBLP、普通论文/技术报告、仅 `dissertation or thesis`、缺年份或缺直接博士字段者不升级。

## NYU

### 已复核但仍未闭合

- **Arash Baratloo** — *Mechanisms for Just-in-Time Allocation of Resources to Adaptive Parallel Programs*（1999）。NYU 原始 PDF 可定位，但本轮从可稳定引用的 NYU 公开页面/目录仍未取得直接 `Ph.D.` 字段；保持待核，不新增。
- **Alexander Totok** — *Exploiting Service Usage Information for Optimizing Server Resource Management*（2005）。NYU 原始 PDF 可定位：[官方 PDF](https://cs.nyu.edu/media/publications/totok_alexander.pdf#1)。题目方向邻接，但本轮未取得可直接引用的 NYU `Ph.D.`/博士字段；保持待核，不新增。
- **Sze-Ming Chow** — *New Privacy-Preserving Architectures for Identity-/Attribute-based Encryption*。安全/隐私方向明确，但本轮官方可读页面未同时闭合窗口年份与博士字段；不升级。

NYU 官方 [PhD 类型入口](https://cs.nyu.edu/dynamic/reports/?type=PhD&year=all) 与 [1999 年目录](https://cs.nyu.edu/dynamic/reports/?year=1999)、[2005 年目录](https://cs.nyu.edu/dynamic/reports/?year=2005) 复核到的其他目标记录（Walfish、Nicolosi、Jinyuan Li、Monrose、Waldman、Ninghui Li、Ivan、Karaul、Ying Zhao 等）均已在主文件或既有报告中，去重后不返还。

**NYU 严格新增：0 条。**

## UW ResearchWorks

### 已复核但仍未闭合

- *Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality*：[ResearchWorks item](https://digital.lib.washington.edu/researchworks/items/7fe29471-9412-4ba8-9423-6583eec90800#1)。匿名/保密方向明确，但官方可读结果仍未同时给出 1990–2008 年份与直接博士字段；保持待核，不新增。
- *Essays on Regulations in Peer-To-Peer Markets*：[ResearchWorks full](https://digital.lib.washington.edu/researchworks/items/09657bab-f7a1-4add-b106-f7c483406a05/full#1)。命中 P2P 方向，但本轮未从官方页面闭合完整四字段和明确 Ph.D. 属性；保持待核，不新增。
- *Efficient and secure media delivery*：[ResearchWorks full](https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full#1)。官方记录为 2004 博士，但作者+完整题名已在主文件，重复，不返还。
- *Privacy and Performance in Social Overlay Networks*：[ResearchWorks item](https://digital.lib.washington.edu/researchworks/items/1ef8c568-f4ff-441e-a5ae-ba9880426efb#1)。年份在 2008 后，排除。

既有 Chouchang Yang 的匿名/保密题目已由 UW 官方 API 闭合为 2015 年 `Thesis (Ph.D.)`，超出窗口，不是 1990–2008 缺口；不返还。

**UW ResearchWorks 严格新增：0 条。**

## 返回

| 库 | 新增 | 本轮可升级的待核项 |
|---|---:|---|
| NYU | 0 | 无；Baratloo、Totok、Chow 仍缺直接博士字段或年份组合 |
| UW ResearchWorks | 0 | 无；匿名/保密与 P2P 候选仍缺四字段，Yang 已确认超窗 |

**总计：新增 0 条；结果为空白。** 主文件不修改。此空白仅表示本轮严格字段、时间窗、主题和全文去重后的安全增量为空，不表示两库 1990–2008 博士全集已穷尽。
