# Oxford ORA 1990–2008 continuation：计算机/安全/分布式/网络/软件博士记录

## 严格口径与去重

本轮只采用 Oxford ORA 官方对象页；页面直接提供 `citation_author`、完整 `citation_title`、`citation_date`，并在 citation/APA/MLA 或 Bibliographic Details 中提供 `PhD thesis`、`Type of award: DPhil`、`Level of award: Doctoral`。年份限定 1990–2008（含）。已读取并全文检索工作区已有 Oxford 文件、`bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及相关汇总，按作者/题名/年份/UUID 去重；不修改主文件。

## 本轮新增（5 条）

| 年份 | ORA 作者字段 | 完整题名 | 四字段证据（官方 ORA 对象页） | 方向与去重结果 |
|---:|---|---|---|---|
| 2004 | Drape, S | *Obfuscation of Abstract Data−Types* | [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:fa574ce9-4ed2-41f5-86d8-78113828b9ab)：`citation_author=Drape, S`; `citation_title=Obfuscation of Abstract Data−Types`; `citation_date=2004`; citation/APA/MLA=`PhD thesis`，`Type of award=DPhil`，`Level of award=Doctoral` | 数据类型混淆，直接属于计算机安全/软件领域。全文去重未见该作者、题名或 UUID；新增。 |
| 2005 | Nakrani, S | *Biomimetic and autonomic server ensemble orchestration* | [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:289d186f-c426-42a8-812e-51d7b856d5e5)：`citation_author=Nakrani, S`; `citation_title=Biomimetic and autonomic server ensemble orchestration`; `citation_date=2005`; citation/APA/MLA=`PhD thesis`，`Type of award=DPhil`，`Level of award=Doctoral` | 服务器集群编排、分布式/自治系统。工作区旧文件只把该条列为待核（因未确认学位字段），没有正式收录；本轮补齐 ORA 博士字段后新增。 |
| 2007 | de Hoog, J | *Machine Learning Techniques Applied to Multi−Agent Cooperation* | [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:5095a7a8-992e-4f4b-819b-845fddb5960d)：`citation_author=de Hoog, J`; `citation_title=Machine Learning Techniques Applied to Multi−Agent Cooperation`; `citation_date=2007`; citation/APA/MLA=`PhD thesis`，`Type of award=DPhil`，`Level of award=Doctoral` | 多智能体合作，计算机/分布式智能体邻接方向。全文检索未见该题名、作者或 UUID；新增。 |
| 2007 | Barany, V | *Automatic Presentations of Infinite Structures* | [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:389dd272-035c-46a8-927b-3481823bbd11)：`citation_author=Barany, V`; `citation_title=Automatic Presentations of Infinite Structures`; `citation_date=2007`; citation/APA/MLA=`PhD thesis`，`Type of award=DPhil`，`Level of award=Doctoral` | 自动结构表示、理论计算机科学/形式系统；属于宽口径计算机科学，但不是安全或网络专论。全文去重未见该记录；新增。 |
| 2004 | Dolbear, C；Catherine Dolbear | *Personalised information filtering using event causality* | [ORA 对象页](https://ora.ox.ac.uk/objects/uuid:31e94de4-5dda-4312-968b-d0ef34dea8e2)：页面含两个 `citation_author`（`Dolbear, C`、`Dolbear, Catherine`）；`citation_title=Personalised information filtering using event causality`; `citation_date=2004`; citation/APA/MLA=`PhD thesis`，`Type of award=DPhil`，`Level of award=Doctoral` | 个性化信息过滤、软件/信息检索计算机方向；非安全或分布式专论。全文未见该题名、作者或 UUID；新增。 |

## 已核验但不计入新增

- **Cornelius Namiluko**，*Trusted Infrastructure for the Campus Grid*（2008）与 **P. Ng**，*Link-directionalities in carrier sense wireless networks*（2008）已在工作区主文件/`oxford-ora-new-round.md` 记录，重复排除。
- **D. Faitelson**，*Program synthesis from domain specific object models*（2008）、**Adetoye, A**，*Design and Implementation of a Network Intrusion Detection and Active−Response System*（2003）、**Ian Stokes-Rees**（2006）已在既有 Oxford 轮次或主文件出现，重复排除。
- **Y. Lau**，*Towards a unified methodology for the design and development of distributed control system software*（1991）虽为方向候选，但 ORA 页面仅首字母且工作区已有待核说明；本轮未将其重复升级。
- **Human−centred computer security**（Roscoe, A；2006）、**Securing web services for deployment in health grids**（Power 等；2006）及 **Computationally-intensive econometrics using a distributed matrix-programming language**（Doornik 等；2002）可由 ORA 搜索到，但当前对象页未能直接呈现完整的 `PhD thesis`/DPhil/Doctoral 字段组合，按严格门槛不纳入。

## 结论与空白说明

本轮严格新增 **5 条**，不是空白：Drape（2004）、Nakrani（2005）、de Hoog（2007）、Barany（2007）、Dolbear（2004）。其中最直接的安全/系统相关是 Drape（数据类型混淆）与 Nakrani（服务器集群编排）；de Hoog、Barany、Dolbear 属于计算机科学宽口径邻接记录。所有新增条目均保留官方 ORA 对象页作为四字段直接核验 URL，并已与工作区全文去重；主文件未修改。

仍存在的检索空白：ORA 的 `citation_author` 对多数历史对象只给首字母（本文件忠实保留官方字段，不把外部姓名扩展冒充 ORA 字段）；本轮也不声称枚举了 Oxford 1990–2008 全部博士记录。缺少直接博士字段的搜索命中继续作为排除/待核，而不计入新增。

## 最终状态

**新增：5 条。空白：未完成全量枚举，但本轮并非无新增。** 主文件未修改。
