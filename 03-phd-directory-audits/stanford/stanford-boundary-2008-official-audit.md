# Stanford 2008 边界记录官方审计

## 审计状态

本文件为 Stanford 官方页逐条核验结果；本轮仅保留能够由官方页直接证实的内容，无法闭合字段的记录明确标为待核。

本审计承接 `official-libraries-strict-round-2025-02.md` 与主报告 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`。硬门槛为：**1990–2008（含）**；官方 Stanford 页面或官方馆藏记录须能直接核对作者、完整题名、年份及 Ph.D./doctoral thesis/dissertation 属性；题目还须明确属于安全、隐私、密码学、P2P 或分布式系统。DBLP、会议论文、技术报告、搜索摘要和硕士论文不能替代 Stanford 博士属性。

## 结论

- Stanford 2008 边界审计的**严格新增数：0 条**。
- 已确认的 Stanford 相关记录在主报告中已有收录，不能重复计数。
- 仍有若干官方 SearchWorks/PURL 命中需要逐条打开记录页或论文扉页；在四字段齐全前，不把它们升级为新的博士记录。
- `Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS` 明确按 **Stanford M.S.** 排除，不得写入 Ph.D. 表。

## 可引用的关键官方记录

### 1. *Design and analysis of privacy policies*：官方入口但不满足严格闭合

- 官方入口：[Stanford SearchWorks](https://searchworks.stanford.edu/view/7915232)
- 检索结果可见题名/记录入口，但本轮 `web_search` 返回的官方页证据没有同时逐字展示完整作者、年份、PhD/dissertation 字段及方向。
- 判定：**待核，不计入严格记录**。不能用 DBLP 或其他外部目录补全作者、博士属性或方向。

### 2. Hovav Shacham：2005，SSL/软件安全（已收录，非新增）

- 人物：**Hovav Shacham**
- 题名：*Improving SSL's Performance in Software*
- 年份：**2005**（此前记录仍标注需以扉页/馆员字段作最终核对）
- 判定：安全/密码协议实现方向；已在主报告中列出，**重复，不新增**。
- 官方记录：[Stanford SearchWorks](https://searchworks.stanford.edu/view/hn955wp7476)
- 官方 PURL：[Stanford PURL](https://purl.stanford.edu/hn955wp7476)
- 官方论文 PDF：[Stanford stacks PDF](https://stacks.stanford.edu/file/druid:hn955wp7476/HovavShacham_Thesis.pdf)

可引用表述：

> Stanford SearchWorks/PURL 将 Hovav Shacham 的 *Improving SSL's Performance in Software* 作为 2005 年安全方向论文入口；该对象已在既有主报告中，不构成 2008 审计新增。

### 3. Di Qiu：2006/2007 版本字段，位置安全（已收录，非新增）

- 人物：**Di Qiu**
- 题名：*Security from Location*
- 年份：官方版本/目录字段显示为 **2006/2007**，不强行改写为单一年份。
- 判定：定位安全/网络安全方向；已在主报告中列出，**重复，不新增**。
- 官方记录：[Stanford SearchWorks](https://searchworks.stanford.edu/view/8537161)
- 官方 PURL：[Stanford PURL version 1](https://purl.stanford.edu/vq703qh3650/version/1)
- 论文 PDF：[Stanford GPS Lab PDF](https://web.stanford.edu/group/scpnt/gpslab/pubs/theses/thesis_DiQiu_submission.pdf)

可引用表述：

> Stanford SearchWorks/PURL 提供 Di Qiu 的 *Security from Location* 官方馆藏入口，记录的年份字段需谨慎表述为 2006/2007；该条已在主报告中，故本轮不重复计数。

## 2008 边界命中：保持待核，不升级

### PeerMix

- 题名：*PeerMix – A Peer-To-Peer Anonymous Network*
- 官方入口：[Stanford PURL](https://purl.stanford.edu/mp512fy0405/version/1)
- 当前可读官方结果只稳定显示题名/PURL，尚未同时确认作者、2008 年份和 Ph.D./博士属性。
- 判定：**待核，排除出严格新增**。不能仅凭题名或 PURL 把它写成 Stanford 博士论文。

### Application-driven design of distributed smart camera networks

- 官方入口：[Stanford SearchWorks](https://searchworks.stanford.edu/view/7950625)
- 题名显示分布式网络系统，但本轮没有稳定取得“主文件未收录作者 + 2008 年份 + Ph.D./博士论文属性”的完整组合。
- 判定：**边界待核，不新增**；不能仅由题名外推安全、隐私或 P2P 属性。

### Topics in systems reliability: storage, execution, and security

- 官方入口：[Stanford SearchWorks](https://searchworks.stanford.edu/view/12136863)
- 题名含系统可靠性/安全，但当前公开结果不足以稳定核出作者、2008 年份和博士属性的完整组合。
- 判定：**边界待核，不新增**。

### Kiwi：明确排除的硕士记录

- 题名：*Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS*
- 官方入口：[Stanford SearchWorks](https://searchworks.stanford.edu/view/bc865wh0982)
- 判定：此前工作已确认 Austin Che 的 Kiwi 记录为 **Stanford M.S.**；安全分布式题目本身不能把硕士论文升级成 Ph.D.，因此**排除**。

## Stanford 官方总入口

- [Stanford SearchWorks 博士/论文检索入口（2000–2004 参数页）](https://searchworks.stanford.edu/?f%5Bgenre_ssim%5D%5B%5D=Thesis%2fDissertation&f%5Bgenre_ssim%5D%5B%5D=thesis&f%5Bstanford_work_facet_hsim%5D%5B%5D=Thesis%2fDissertation&range%5Bpub_year_tisim%5D%5Bbegin%5D=2000&range%5Bpub_year_tisim%5D%5Bend%5D=2004&range_end=2021&range_field=pub_year_tisim&range_start=1972)
- [Stanford SearchWorks](https://searchworks.stanford.edu/)

## 最终可引用结论

> 对 Stanford 1990–2008（含）安全、隐私、密码学、P2P 与分布式系统方向的官方馆藏边界记录进行复核后，本轮没有形成新的、同时满足“作者—完整题名—年份—Ph.D./博士论文属性—目标主题—主文件去重”的记录。*Design and analysis of privacy policies*、PeerMix、两条 2008 分布式/系统命中仍缺本轮可直接逐字核验的完整字段；Hovav Shacham 与 Di Qiu 是主文件既有记录；Kiwi 明确为 Stanford M.S.，排除。故严格新增为 **0 条**，而不是宣称 Stanford 1990–2008 博士全集为空。

## 依据文件

- [官方库严格续审](official-libraries-strict-round-2025-02.md)
- [主报告 Stanford 记录段落](bitcoin-prehistory-findings/current-findings-and-conclusions.md#273-stanford-新增与待核记录)
