# Oxford ORA / Cambridge 官方索引继续核查（1990–2008）：严格字段全文去重

## 口径

本轮继续检查 Oxford ORA 与 Cambridge Department of Computer Science and Technology 官方博士索引，时间窗为 **1990–2008（含）**。仅保留官方页面直接给出的作者、完整题名和年份/提交日期；Oxford 另要求同页明确 `PhD thesis` / `DPhil` / `Doctoral`。候选主题限网络系统/协议、分布式系统、P2P、密码学、安全、隐私及软件/计算机系统直接邻接项。作者与题名做大小写、HTML 实体、空白和标点归一化后，与工作区**全部 Markdown 全文**去重，不仅对照主文件。

## 严格新增（1 条）

| 年份 | 官方作者字段 | 完整题名 | 官方字段证据 | 方向与去重 |
|---:|---|---|---|---|
| 2008 | Euan Harris | *Rate limiting in an event-driven BGP speaker* | [Cambridge finished-PhD 官方索引](https://www.cl.cam.ac.uk/lists/phd/#edh22)：`author=Euan Harris`；`title=Rate limiting in an event-driven BGP speaker`；`submitted=2008-01-31`（页面同时列出后续日期 `2009-05-26`） | BGP speaker、事件驱动网络路由与速率限制，属于网络协议/网络系统方向。按规范化作者+完整题名全文检索，工作区既有主文件及报告均未出现该组合；新增。 |

## 已核验但不计入新增

本轮官方索引中重新命中的多数安全、密码、匿名、分布式和网络题名已在主文件或既有报告全文出现，包括 Shishir Nagaraja（*Robust covert network topologies*）、Tyler Moore（*Cooperative attack and defense in distributed networks*）、Gerhard Hancke（*Security of proximity identification systems*）、Yu-En Lu（*Distributed proximity query processing*）、Feng Hao（*On using fuzzy data in security mechanisms*）、George Danezis（*Better anonymous communications*）、Piotr Zielinski（*Minimizing latency of agreement protocols*）等，均不重复返回。

Oxford ORA 本轮搜索命中未取得一条同时满足 1990–2008、作者/完整题名/年份及同页博士字段、且全文未重复的记录，因此 Oxford 本轮为 0 条新增。

## 结论

本轮严格字段、时间窗、主题和全文去重后返回 **1 条新增**：Euan Harris（2008）。Oxford ORA **0 条**。这表示本轮增量结果，不声称两库 1990–2008 全部博士记录已穷尽；主文件未修改。
