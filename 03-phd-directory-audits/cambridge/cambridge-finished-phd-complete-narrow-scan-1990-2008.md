# Cambridge finished-PhD 官方索引（1990–2008）完整窄主题扫描：按主文件作者+完整题名去重

## 口径与复核日期

- 官方来源：[University of Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)。本轮重新下载官方 HTML，逐行读取同一记录的 `author`、`title`、`submitted/approved` 字段。
- 时间窗：`submitted` 年份 **1990–2008（含）**；官方页面共解析到 **374 条**窗口记录。
- 窄主题：安全、密码学/密码协议、隐私/匿名、信任/访问控制、不可信代码、分布式系统、P2P/overlay、网络协议/路由/网络系统及直接相关的验证/并发基础设施。仅凭题名无法直接落入上述范围的泛系统/通信项不升级。
- 去重：作者与**完整官方题名**做 HTML/Unicode 解码、大小写折叠、连续空白及标点归一化；与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 主文件全文及工作区既有审计报告全文比对。主文件作者+完整题名已出现的记录不重复返回。

## 结论

**严格新增：0 条。** 本轮对官方索引 374 条窗口记录作完整扫描后，所有窄主题命中均已在主文件或既有 Cambridge 报告中出现；没有发现可按“主文件作者+完整题名”新增的遗漏。

这不是“Cambridge 1990–2008 全部博士题目已证明无任何遗漏”的数学断言，而是相对于当前主文件及工作区报告全文的增量为空。Cambridge 索引直接证明作者、题名和日期字段（目录证据 B），不自动证明论文全文、摘要、Bitcoin/P2P 实现经历或身份关联。

## 重点边界复核

以下仍是扫描中容易误纳入、但按窄主题不应新增的边界项（且已在工作区记录）：

- **Timothy L Harris** — *Extensible virtual machines*（2001）：虚拟机系统软件，题名不足以推出安全、分布式或 P2P 专题。
- **Xiaobao Chen** — *An end-to-end communication support architecture for multi-service applications*（1997）：通信架构邻接，但题名不足以推出目标窄主题。
- **Atif Alvi** — *Controlling pervasive domains with ontologies and rules*（2008）及 **Sofiane Naci** — *Controlling prevasive domains with ontologies and rules*（2008）：本体/规则控制题名，不能仅凭目录字段升级为安全、信任或分布式专题。

## 复核说明

本轮直接抓取的官方页面当前仍包含 374 条 `submitted` 年份在 1990–2008 的记录。对安全/密码/隐私/信任/访问控制/分布式/P2P/网络/协议/路由/通信/存储/验证等题名关键词进行初筛，再以作者+完整题名规范化结果与主文件和既有报告全文交叉去重，未产生新的严格窄主题组合。因此主文件无需修改。
