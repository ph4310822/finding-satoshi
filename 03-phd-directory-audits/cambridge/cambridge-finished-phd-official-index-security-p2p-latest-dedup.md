# Cambridge finished-PhD 官方索引：安全/密码/隐私/分布式/P2P 最新去重轮

## 口径

- 官方来源：[Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)。本轮实时抓取页面 HTML，读取 `author`、`title`、`submitted` 和官方行锚点。
- 时间窗口：`submitted` 年份 1990–2008（含）。主题筛选覆盖密码/安全/隐私/信任/访问控制、分布式系统、P2P/overlay、网络/路由/通信/协议等。
- 去重：作者与完整题名均做 HTML/Unicode 解码、大小写折叠、连续空白及标点归一化；与工作区全部 Markdown 全文（主文件及所有 Cambridge 审计/续审报告）比较。

## 结论：新增 0，空白

官方索引本轮解析 872 条记录；窗口内主题关键词初筛 111 条。严格全文去重后，没有发现“未整合”的目标主题记录：**新增 0；空白**。

本轮初筛后看似未在单一主文件直接出现的 9 条，均已在工作区既有 Cambridge 报告或主文件出现，因此不重复返回：

- Arnab Banerjee（2008），*Communication flows in power-efficient networks-on-chips*（`#ab420`）
- Ioannis Papaefstathiou（2001），*Increasing packet network bandwidth through low level compression*（`#ip207`）
- David M Leask（2000），*Low power radio networking*（`#dml25`）
- Gavin John Stark（1996），*Stream handling in multimedia communication systems*（`#gjs12`）
- Richard J Black（1994），*Explicit network scheduling*（`#rjb17`）
- Sai Lai Lo（1993），*A modular and extensible network storage architecture*（`#sll10`）
- Kamal Chaudhary（1990），*VLSI Routing*（`#kc106`）
- Michael Luke Tunmer（1990），*Combinator reduction on networks of small processors*（`#mlt10`）
- Derek McAuley（1990），*Configuration and binding in distributed systems*（`#drm10`）

## 边界与证据限制

- 关键词初筛的网络、通信、路由、虚拟机等项目不自动等于安全、密码学或 P2P；本轮不据题名扩大推断。
- Cambridge 目录直接证明的只有作者、题名、提交日期（证据等级 B）；不证明论文全文内容、实现经历、Bitcoin 关联或身份关联。
- 因新增为 0，本轮不修改 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`。
