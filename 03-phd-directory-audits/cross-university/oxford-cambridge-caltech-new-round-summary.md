# Oxford ORA / Cambridge finished-PhD / CaltechTHESIS：本轮新遗漏汇总（1990–2008）

检索口径：只纳入 1990–2008（含），官方记录明确给出完整作者、完整题名、年份及博士属性（PhD/Dissertation (Ph.D.)/DPhil/doctoral thesis）；再与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者+题名+年份去重。题名相关性分为直接/邻接，不把网络或分布式题名夸大成密码学、P2P 或身份依据。

## 本轮可安全新增

### Oxford ORA（1 条）

以下 ORA 对象页直接显示作者、年份、完整题名及 `PhD thesis`/`DPhil`/`Doctoral` 字段，并经主文件全文去重：

| 年份 | 作者 | 完整题名 | 相关性 | 官方记录 |
|---:|---|---|---|---|
| 2003 | Adetoye, A (Adedayo Adetoye) | *Design and Implementation of a Network Intrusion Detection and Active−Response System* | 网络入侵检测、主动响应；高相关安全/网络系统记录 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:dbceb505-ced2-49ea-94a1-128c25c14e7b) |

Faitelson（2008）已在主文件第320节出现，本轮不重复计数。详细核验与排除项见 [`oxford-ora-new-round.md`](oxford-ora-new-round.md)。

### Cambridge finished-PhD（8 条）

以下记录来自 Cambridge 官方 finished-PhD index 的 `author/title/submitted` 三字段，证据等级 B（目录字段，不等同逐本论文扉页），并经主文件全文去重：

| 年份 | 作者 | 官方题名 | 相关性 | 官方记录 |
|---:|---|---|---|---|
| 2006 | Gareth Stoyle | *A theory of dynamic software updates* | 软件系统理论 | [Cambridge index#gps23](https://www.cl.cam.ac.uk/lists/phd/#gps23) |
| 2006 | Alexander Ho | *Understanding systems with virtual machines* | 虚拟机/系统软件 | [Cambridge index#ach61](https://www.cl.cam.ac.uk/lists/phd/#ach61) |
| 2004 | James Roy Bulpin | *Operating system support for simultaneous multithreaded processors* | 操作系统/并发体系结构 | [Cambridge index#jrb44](https://www.cl.cam.ac.uk/lists/phd/#jrb44) |
| 1993 | Michael R Warner | *Charging and resource control for open dist systems* | 分布式系统资源控制 | [Cambridge index#mrw12](https://www.cl.cam.ac.uk/lists/phd/#mrw12) |
| 1992 | Paul W Jardetzky | *Network file server design for continuous media* | 网络文件/存储系统 | [Cambridge index#PJARDETZKY](https://www.cl.cam.ac.uk/lists/phd/#PJARDETZKY) |
| 1992 | Timothy D Wilson | *Increasing the performance of storage services for local area networks* | 局域网存储服务 | [Cambridge index#TWILSON](https://www.cl.cam.ac.uk/lists/phd/#TWILSON) |
| 1991 | Peter W Dickman | *Distributed Object Management In A Non-Small Graph Of Autonomous Networks With Few Failures* | 分布式对象管理/网络容错 | [Cambridge index#pwd3](https://www.cl.cam.ac.uk/lists/phd/#pwd3) |
| 2001 | Stephen O Childs | *Disk quality of service in a general purpose operating system* | 操作系统/存储系统 | [Cambridge index#soc20](https://www.cl.cam.ac.uk/lists/phd/#soc20) |
| 1996 | Paul Barham | *Devices in a multi-service operating system* | 操作系统/系统软件 | [Cambridge index#prb12](https://www.cl.cam.ac.uk/lists/phd/#prb12) |
| 1995 | Timothy Roscoe | *The structure of a multi-service operating system* | 操作系统 | [Cambridge index#tr104](https://www.cl.cam.ac.uk/lists/phd/#tr104) |
| 1994 | Eoin Andrew Hyden | *Operating System Support For Quality Of Service* | 操作系统/网络服务质量 | [Cambridge index#eh109](https://www.cl.cam.ac.uk/lists/phd/#eh109) |
| 1992 | Xiaofeng Jiang | *Multipoint digital video communications* | 网络通信 | [Cambridge index#xfj10](https://www.cl.cam.ac.uk/lists/phd/#xfj10) |

详细核验见 [`cambridge-finished-phd-new-round.md`](cambridge-finished-phd-new-round.md)。报告已按主文件全文去重删除 Warner、Jardetzky、Wilson、Dickman；当前表格应继续复核这些旧条目是否仍被保留，故以报告最终 8 条（Stoyle、Ho、Bulpin、Childs、Barham、Roscoe、Hyden、Jiang）为准。

### CaltechTHESIS（4 条）

以下条目由本地保存的 CaltechTHESIS 官方年度索引及条目页核验，均明确为 `Dissertation (Ph.D.)`，并经主文件全文去重：

| 年份 | 作者 | 完整题名 | 相关性 | 官方记录 |
|---:|---|---|---|---|
| 2001 | John Lindal | *An investigation of several document classification algorithms leading to the design of an autonomous software agent for locating specific, relevant information on the World Wide Web* | 网络信息检索、自主软件代理、Web 软件系统；高相关邻接，但非 P2P/密码学专论 | [CaltechTHESIS /6210/](https://thesis.caltech.edu/6210/)；[2001 年官方索引](https://thesis.caltech.edu/view/year/2001.html) |
| 2002 | Kevin E. Foltz | *Periodic Broadcast Scheduling for Data Distribution* | 网络数据分发、广播调度、系统资源调度；高相关邻接，但非 P2P/密码学专论 | [CaltechTHESIS /1777/](https://thesis.caltech.edu/1777/)；[2002 年官方索引](https://thesis.caltech.edu/view/year/2002.html) |
| 1996 | Barry E. Ambrose | *Dynamic routing of telephone traffic using network management tools* | 动态路由、电话网络流量、网络管理；网络系统邻接，不是 P2P/密码学专论 | [CaltechTHESIS /3641/](https://thesis.caltech.edu/3641/)；[1996 年官方索引](https://thesis.caltech.edu/view/year/1996.html) |
| 1995 | Paul J. Brewer | *Allocation and computation in rail networks : a binary conflicts ascending price mechanism (BICAP) for the decentralized allocation of the right to use railroad tracks* | 去中心化资源分配、网络计算与调度；铁路网络应用，不是互联网/P2P专论 | [CaltechTHESIS /3585/](https://thesis.caltech.edu/3585/)；[1995 年官方索引](https://thesis.caltech.edu/view/year/1995.html) |

详细核验与排除项见 [`caltechthesis-new-round.md`](caltechthesis-new-round.md)。

## 严格排除

- Peter Carlin（1994，*Distributed linear algebra on networks of workstations*，`/6873/`）、Daniel Maskit（1994，`/6903/`）、Cristian Țăpuș 的 KDIPC（2004，`/3290/`）均为 Master's thesis，不进入博士主表。
- Cambridge 的普通论文、TechReport、仅标题/PURL、缺作者或缺年份/学位字段的记录不升级为博士记录。
- 2023/2024 Oxford 安全/P2P 论文超出目标窗口；不得作为 1990–2008 新增。

## 结论

本轮严格新增：**13 条**：Oxford 1 条、Cambridge 8 条、Caltech 4 条。Oxford 的 Adetoye 是直接网络安全记录；其余多数是软件、系统、网络、存储、路由或分布式基础设施邻接证据，不证明密码学、匿名通信、P2P 实现或任何身份关联。Faitelson、Stokes-Rees、Namiluko、P. Ng 均已在主文件出现，已从本轮新增中剔除。Cambridge 7 条的目录证据为 B 级；Caltech 4 条以官方年度索引的 `Dissertation (Ph.D.)` 字段为依据。