# UW ResearchWorks 未决候选与 2008 过滤页复核报告

日期：2026-12-22

## 口径

本报告只作独立审计，不修改主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`。严格纳入条件为：UW ResearchWorks 官方 item/full 或官方 DSpace REST item 元数据直接闭合完整作者、完整题名、1990–2008（含）年份、明确 `Ph.D.`/doctoral dissertation 字段，且题目/摘要属于安全、隐私、密码学、分布式系统、网络协议或技术性 P2P。随后按作者+完整题名与主文件全文去重。当前旧版 `/researchworks/items/.../full` 页面在本环境返回 HTTP 403；因此可读证据采用同一官方域名的 DSpace REST `server/api/core/items/{uuid}`，并同时保留官方 item/full URL。

## 结论摘要

- **严格新增：0 条。**
- **已闭合但重复：1 条**（Justin Goshi，2004）。
- **明确空白/排除：**既有未决的 Chouchang Yang 与 Agraj Gupta 均由官方 API 闭合为 2015/2019，超出窗口；2008 过滤页的 API 定向检查未发现目标主题的 2008 Ph.D. 新记录。
- `query=2008` 的官方发现 API 返回大量同年资料，但可见命中主要是音乐节目、地理资料、非目标学科或其他年份记录；用官方 Ph.D. 描述筛选时唯一显式 2008 命中是 Daniel B. Lewis 的地质教育论文，非目标主题，排除。

## 逐项证据

### 1. Chouchang Yang — 明确排除（超窗，不是空缺字段）

- 题名：*Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality*
- 官方 item/full：[ResearchWorks item/full](https://digital.lib.washington.edu/researchworks/items/7fe29471-9412-4ba8-9423-6583eec90800/full)
- 官方 API：[REST item](https://digital.lib.washington.edu/server/api/core/items/7fe29471-9412-4ba8-9423-6583eec90800)
- API 证据：`dc.contributor.author = Yang, Chouchang`；`dc.date.submitted = 2015`；`dc.description = Thesis (Ph.D.)--University of Washington, 2015`；摘要明确 anonymity/confidentiality、anonymous networks、file sharing。
- 判定：作者、题名和 Ph.D. 已闭合，但年份为 **2015**，不在 1990–2008；不新增，也不再称为“缺年份/缺学位”的未决项。

### 2. Agraj Gupta — 明确排除（超窗，不是空缺字段）

- 题名：*Essays on Regulations in Peer-To-Peer Markets*
- 官方 item/full：[ResearchWorks item/full](https://digital.lib.washington.edu/researchworks/items/09657bab-f7a1-4add-b106-f7c483406a05/full)
- 官方 API：[REST item](https://digital.lib.washington.edu/server/api/core/items/09657bab-f7a1-4add-b106-f7c483406a05)
- API 证据：`dc.contributor.author = Gupta, Agraj`；`dc.date.submitted = 2019`；`dc.description = Thesis (Ph.D.)--University of Washington, 2019`；摘要讨论 Peer-to-Peer markets。
- 判定：作者、题名和 Ph.D. 已闭合，但年份为 **2019**，超出窗口；不新增。此前“缺四字段/缺博士属性”的状态可更新为“官方字段已闭合、因超窗排除”。

### 3. Justin Goshi — 完整闭合但全文重复

- 题名：*Efficient and secure media delivery*
- 官方 item/full：[ResearchWorks item/full](https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full)
- 官方 API：[REST item](https://digital.lib.washington.edu/server/api/core/items/f98cece9-9fa1-43f5-938f-737ed66ba00a)
- API 证据：`dc.contributor.author = Goshi, Justin`；`dc.date.issued = 2004`；`dc.description = Thesis (Ph. D.)--University of Washington, 2004`；摘要涉及媒体分发、网络负载、group key 加密。
- 判定：满足作者、完整题名、2004、明确 Ph.D. 与主题，但主文件已收录 Justin Goshi + 同题名（主文件约第 835 行及后续复核），故为 **重复，不新增**。

### 4. 2008 过滤页项目 — 无合格新增

- 官方过滤入口：[ResearchWorks Dissertations and Theses 2008 filter](https://digital.lib.washington.edu/researchworks/handle/1773/4888/discover?rpp=10&filtertype_0=dateIssued&filtertype_1=dateIssued&filtertype_2=dateIssued&filter_relational_operator_1=equals&filter_relational_operator_0=equals&filter_2=%5B2000+TO+2021%5D&filter_1=%5B2000+TO+2009%5D&filter_relational_operator_2=equals&filter_0=2008)
- 官方发现 API：[ResearchWorks REST discovery](https://digital.lib.washington.edu/server/api/discover/search/objects?query=2008&dsoType=item)
- 复核结果：`query=2008` 返回的可见条目主要是 2008 音乐会节目、地理/环境资料和非目标学科项目；未见同时满足目标主题与 2008 Ph.D. 的新记录。用官方 API 查询显式 `Thesis (Ph. D.)` 描述并检查 2008 命中时，唯一可见项为 **Daniel B. Lewis — *Can virtual field trips be substituted for real-world field trips in an eighth grade geology curriculum?***，官方 REST item 为 [c5ea6969...](https://digital.lib.washington.edu/researchworks/items/c5ea6969-7ca4-4f70-8fc6-45119814319c/full)，元数据为 `Thesis (Ph. D.)--University of Washington, 2008`，但题目是地质教育，非安全/隐私/密码学/分布式/P2P，故排除。

## 既有主文件未决线索的状态更新

主文件中 UW 未决线索包括 E. Can、N. Kapadia、Giuseppe Giuli、Daniel McDaniel、Katrina Frikken 等（约第 462–465、503–507 行）。本轮官方发现 API 的精确题名查询未找到与这些 DBLP 线索对应的官方旧条目；不能用搜索摘要或 DBLP 替代 item/full 的直接字段，因此这些仍是**未闭合空白**，但没有证据支持新增。特别是 2008 过滤页不能被解释为完成 UW 1990–2008 全量穷举：本轮结论是“未发现可安全新增”，不是“库中不存在”。

## 最终返回

| 类别 | 数量 | 处理 |
|---|---:|---|
| 新增 | 0 | 主文件不变 |
| 完整但重复 | 1 | Justin Goshi，2004 |
| 明确超窗排除 | 2 | Chouchang Yang，2015；Agraj Gupta，2019 |
| 2008 过滤页目标主题合格新增 | 0 | Daniel B. Lewis 为非目标主题 |
| 仍未闭合的旧线索 | 多项 | 仅保留空白，不以 DBLP 升级 |
