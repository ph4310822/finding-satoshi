# Oxford ORA / Cambridge 官方目录：安全、隐私、分布式、P2P 1990–2008 续核（严格字段去重）

## 口径

本轮继续检查 Oxford ORA 对象页与 Cambridge Department of Computer Science and Technology 官方 finished-PhD 目录。仅计同时满足以下条件的记录：

- 完整作者字段、完整题名字段；
- 年份为 1990–2008（含）；
- Oxford ORA 同页有 `PhD thesis` / `Type of award: DPhil` / `Level of award: Doctoral` 等博士字段；Cambridge 官方目录有 `submitted` 日期及 PhD 目录属性；
- 题目直接属于安全、隐私、密码学、分布式系统、网络协议或技术性 P2P；
- 与主文件及工作区全部既有报告按规范化作者+完整题名（并核对年份/官方 UUID）全文去重。

不把搜索摘要、普通文章、硕士记录、缺博士字段、超出年份窗口或仅有泛化 network/system 词的项目升级为候选。

## Oxford ORA 结果

**严格新增：0 条。** 本轮搜索命中的主题对象均不满足时间窗或已在既有报告中处理：

- *Adding security and privacy guarantees in structured peer-to-peer networks* — Aktypi, A；ORA 页面明确 `citation_date=2023`，超出 1990–2008。见 [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:092a1fed-a0d9-438e-b75b-c1bc5d7ffdf6)。
- *Reliable peer to peer grid middleware* — Leslie, M；ORA 页面明确 `citation_date=2011`，超窗。见 [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:90d21e54-3849-46d1-aa8a-5f0c4f80d42a)。
- *Identification and mitigation of attacks in trust-based distributed communication networks* — Deshprabhu, T；ORA 页面明确 `citation_date=2024`，超窗。见 [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:34e2cd66-d405-48fd-aa39-f9fa36c2470e)。
- *Data-level privacy through data perturbation in distributed multi-application environments* — de Souza, T；ORA 页面明确 `citation_date=2016`，超窗。见 [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:2b818039-bde4-41d6-96ca-0367704a53f0)。
- *Formal Verification of a Clock Synchronization Method in a Distributed Automotive System* 等搜索命中未形成本轮可同时闭合的完整四字段博士记录，且未发现优于既有报告的 1990–2008 新增证据，故不计入。

## Cambridge 结果

**严格新增：0 条。** 官方 [finished-PhD 目录](https://www.cl.cam.ac.uk/lists/phd/) 的安全、隐私、密码、访问控制、分布式/P2P、网络协议命中，经既有 Cambridge 报告和主文件全文规范化去重后均已出现；此前未整合的 `Extensible virtual machines`、`An end-to-end communication support architecture for multi-service applications` 以及 2008 本体/规则控制边界项仍不足以仅凭目录题名证明目标窄主题，不升级。

## 结论

**本轮返回：空白（Oxford ORA 新增 0；Cambridge 新增 0）。** 主文件未修改。该空白表示在本轮严格字段、时间窗、主题和全文去重条件下没有可安全新增的记录，不等同于证明两库 1990–2008 博士全集已数学意义上穷尽。
