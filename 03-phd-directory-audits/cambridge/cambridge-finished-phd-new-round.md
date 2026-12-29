# Cambridge finished-PhD 官方目录：新一轮增量记录

## 检索口径

- **官方来源**：University of Cambridge Department of Computer Science and Technology 的 [List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)。该页说明这是已向 Board of Graduate Studies 推荐批准的计算机科学博士论文清单；表格直接提供 `author`、`title`、`submitted`（提交/批准日期）字段。
- **时间范围**：1990–2008（含）。年份取官方 `submitted` 日期的年份；不把 started 日期当作完成年份。
- **主题范围**：P2P、分布式系统、密码学、网络、软件、计算机科学。以下优先保留题名直接命中分布式对象、网络/存储系统、操作系统或软件系统的记录；不把一般显示、语言学、图形学或仅有宽泛“computing”的题名硬纳入。
- **严格去重**：先将作者和题名做大小写折叠、HTML 实体解码和连续空白归一化，再与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文及 `oxford-caltech-1990-2008-gap-records.md` 比对。已排除主文件已有的 **Andy Ozment**、**David B. Stewart** 等；本文件只写本轮尚未在主文件正式表中出现的作者+题名组合。官方题名拼写保留原样。

## 新发现（主文件未收录）

本次按主文件最新全文（含第332/330节）重新做作者+题名规范化去重；以下仅保留重新核验后仍未出现、且题名与目标方向直接相关的记录。

| 年份 | 作者（官方 author） | 官方题名（官方 title） | 相关性判定 | 官方 URL |
|---:|---|---|---|---|
| 2006 | **Gareth Stoyle** | *A theory of dynamic software updates* | **软件系统：高相关**。直接研究软件动态更新的理论基础，属于软件/系统方向；不是密码学专论。 | [Cambridge finished-PhD index#gps23](https://www.cl.cam.ac.uk/lists/phd/#gps23) |
| 2006 | **Alexander Ho** | *Understanding systems with virtual machines* | **计算机系统：高相关**。直接研究虚拟机系统，属于操作系统/系统软件基础；题名不支持进一步推断安全或分布式专门内容。 | [Cambridge finished-PhD index#ach61](https://www.cl.cam.ac.uk/lists/phd/#ach61) |
| 2004 | **James Roy Bulpin** | *Operating system support for simultaneous multithreaded processors* | **操作系统/计算机体系结构：高相关**。直接涉及操作系统对并发硬件的支持，属于系统软件与并行计算邻接方向。 | [Cambridge finished-PhD index#jrb44](https://www.cl.cam.ac.uk/lists/phd/#jrb44) |
| 2001 | **Stephen O Childs** | *Disk quality of service in a general purpose operating system* | **操作系统/存储系统：高相关**。直接研究通用操作系统中的磁盘 QoS，属于系统软件与存储基础设施。 | [Cambridge finished-PhD index#soc20](https://www.cl.cam.ac.uk/lists/phd/#soc20) |
| 1996 | **Paul Barham** | *Devices in a multi-service operating system* | **操作系统/系统软件：高相关**。直接研究多服务操作系统中的设备支持。 | [Cambridge finished-PhD index#prb12](https://www.cl.cam.ac.uk/lists/phd/#prb12) |
| 1995 | **Timothy Roscoe** | *The structure of a multi-service operating system* | **操作系统：高相关**。直接研究多服务操作系统结构。 | [Cambridge finished-PhD index#tr104](https://www.cl.cam.ac.uk/lists/phd/#tr104) |
| 1994 | **Eoin Andrew Hyden** | *Operating System Support For Quality Of Service* | **操作系统/网络服务质量：高相关**。直接研究操作系统 QoS 支持。 | [Cambridge finished-PhD index#eh109](https://www.cl.cam.ac.uk/lists/phd/#eh109) |
| 1992 | **Xiaofeng Jiang** | *Multipoint digital video communications* | **网络通信：相关**。直接涉及多点数字视频通信，属于网络通信系统；不外推为 P2P。 | [Cambridge finished-PhD index#xfj10](https://www.cl.cam.ac.uk/lists/phd/#xfj10) |

## 日期核对

官方页面对应记录的 `submitted` 字段为：Stoyle `2006-04-07`；Ho `2006-12-15`；Bulpin `2004-10-08`；Warner `1993-05-01`；Jardetzky `1992-08-01`；Wilson `1992-02-01`；Dickman `1991-09-01`；Childs `2001-03-05`；Barham `1996-07-05`；Roscoe `1995-04-01`；Hyden `1994-01-01`；Jiang `1992-01-01`。表格年份均取这些日期的年份。页面同时列出后续日期（通常为 approved），本报告不将其误写为另一个年份。

## 严格去重与排除说明

1. **与主文件的去重**：本轮对 Cambridge 官方页面重新抓取并解析全部 `author/title/submitted` 行；用规范化作者+题名与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文比对。上述 8 条均未找到同作者同题名的主文件正式记录，因此写入本轮新报告。
2. **明确排除的 Cambridge 命中**：
   - **Andy Ozment**, *Vulnerability discovery & software security*（2007）已在主文件 Cambridge 第330节，排除重复；
   - **David B Stewart**, *Quality of Service for Storage Systems*（2001）已在主文件 Cambridge 第318节，排除重复；
   - 已在主文件出现的 Duncan P Grisby、David A Halls、Karen L Wrench、Susan E Thompson、Paul B Menage、Richard J Black、David M Evers 等其他同题名记录不再次计数；本轮表中仅保留经全文核对后未出现的组合（注意：Evers 本轮正式核对后确认主文件没有该组合，故纳入）。
3. **相关性边界**：这些条目证明 Cambridge 官方 finished-PhD 目录中的作者、题名和完成日期字段，以及题名所显示的研究邻接方向；它们不自动证明密码学研究、P2P 实现、Bitcoin 经验、作者身份或任何出生事实。`submitted` 年份也不是论文出版年之外的其他个人事实。
4. 本轮新增 **8 条** Cambridge 官方目录记录；证据等级为 **B（官方 finished-PhD 索引三字段）**，不是逐本论文扉页或全文学位字段证据。
