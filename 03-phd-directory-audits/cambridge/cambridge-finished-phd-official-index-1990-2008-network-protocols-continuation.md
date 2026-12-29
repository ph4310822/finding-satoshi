# Cambridge finished-PhD 官方索引继续核验（1990–2008）：网络协议/分布式/安全/隐私全文去重

## 口径

- 官方来源：[Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)。本轮重新抓取官方 HTML，读取同一行的 `author`、`title`、`submitted` 及行锚点。
- 时间窗：`submitted` 的最终日期年份 1990–2008（含）。主题筛选：网络协议、网络/通信系统、分布式系统、P2P/overlay、密码/安全/隐私/信任/访问控制及直接系统邻接。
- 去重：对作者与完整题名做 HTML/Unicode 解码、大小写折叠、连续空白及标点归一化；先与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文比对，再与工作区全部 Markdown 全文比对，避免把既有 Cambridge 报告中的记录重新返回。

## 结果：新增 1 条

官方页面本轮解析 873 行，按最终 `submitted` 日期落入 1990–2008 的记录逐行筛选。主文件全文及既有工作报告中均未检出以下作者+完整题名组合：

| submitted | 作者 | 官方完整题名 | 主题判断 | 官方证据 |
|---|---|---|---|---|
| 1993-05-27 | **J Matthew S Doar** | *Multicast In The Asynchronous Transfer Mode Environment* | 多播与 ATM 网络环境；属于网络通信/网络协议直接命中。仅据题名不外推为安全或 P2P。 | [Cambridge finished-PhD index#jmsd1](https://www.cl.cam.ac.uk/lists/phd/#jmsd1) |

该条的作者、题名和 `submitted` 日期均来自 Cambridge 官方索引同一行（证据等级 B）。本报告不修改主文件；如需整合，应在主文件 Cambridge 节加入该行并保留官方锚点。

## 排除的近命中

- Arasnath Kimis — *Generic event services middleware*（2004）：已在既有 Cambridge 严格续审报告出现；且题名主题较宽。
- Reuben R Thomas — *Mite: a basis for ubiquitous virtual machines*（2001）：已在既有 Cambridge 严格续审报告出现；属虚拟机邻接，不能仅据题名升级为目标主题核心。
- Gavin John Stark — *Stream handling in multimedia communication systems*（1997）：已在既有 Cambridge 报告/主文件覆盖，重复不返回。
- Xiaofeng Jiang — *Multipoint digital video communications*（1992）：已在既有 Cambridge 新轮报告及汇总出现，重复不返回。
- 其余安全、隐私、信任、访问控制、分布式、P2P、网络协议等命中，均在主文件或既有 Cambridge 报告全文中出现，未重复返回。

## 结论

**新增 1；空白 0。** 这里的“新增”是相对当前主文件及工作区既有报告全文的增量；Cambridge 官方索引只证明目录作者、题名和提交日期，不证明论文全文内容、实现经历、Bitcoin 关联或作者身份关联。
