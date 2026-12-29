# Oxford ORA / CaltechTHESIS 1990–2008 最新全文去重审计

## 审计对象与口径

本轮重新读取工作区主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 的最新全文，并逐条复核现有 Oxford ORA、CaltechTHESIS 续核报告。去重采用作者+完整题名（大小写折叠、连续空白归一化；同时检查 eprint/ORA UUID），不是只看主文件最近一张表。仅保留 1990–2008（含）、官方记录明确为 DPhil/PhD/Dissertation (Ph.D.)、且题名属于安全、分布式、网络、P2P、软件或计算机系统及直接邻接项的记录。

## 结果

| 库 | 最新报告候选 | 主文件全文已出现 | 本轮真正新增 | 结论 |
|---|---:|---:|---:|---|
| Oxford ORA | 6（Adetoye + continuation 5） | 5 | **1** | Dolbear 2004 尚未在主文件出现；其余均已出现 |
| CaltechTHESIS | 既有续核及 gap/final audit 所列记录 | 全部 | **0** | 本轮没有新的作者+完整题名组合 |

## Oxford ORA：唯一未去重命中的记录

| 年份 | 官方作者字段 | 完整题名 | 博士字段与方向 | 官方记录 |
|---:|---|---|---|---|
| 2004 | `Dolbear, C`；`Dolbear, Catherine` | *Personalised information filtering using event causality* | ORA 对象页同时给出 `PhD thesis`、`Type of award: DPhil`、`Level of award: Doctoral`；信息过滤/软件计算机方向，属于宽口径计算机系统邻接，不应夸大为安全或 P2P | [Oxford ORA 对象页](https://ora.ox.ac.uk/objects/uuid:31e94de4-5dda-4312-968b-d0ef34dea8e2) |

主文件全文已命中 **Adetoye 2003、Drape 2004、Nakrani 2005、de Hoog 2007、Barany 2007** 的作者或完整题名；`Dolbear`、`Catherine Dolbear` 及该完整题名均未命中。因此 Dolbear 是本轮唯一可安全报告的 Oxford 新条目。ORA 页面含两个作者字段，本报告忠实保留，不把首字母擅自扩展为其他姓名。

## CaltechTHESIS：严格新增 0

已将以下现有 Caltech 候选与主文件最新全文复核：Mehyar、Xu、Fan、Franceschetti、Tang、Jiantao Wang、Vijay Gupta、Soedarmadji，以及此前续核的 Gupta、Sayano、Sanouillet、Lim、Manohar、Mehta、Agassounon、Del Vecchio、Stojnic、Lindal、Foltz、Ambrose、Brewer 等。作者+完整题名均已在主文件出现，不能再次计数。

仍应排除：官方年度索引明确为 Master's thesis 的 Carlin（1994）、Maskit（1994）、Țăpuș 的 KDIPC（2004）及其他仅题名相关但没有 `Dissertation (Ph.D.)` 字段的记录。

## 明确空白与边界

1. **Caltech 1993 本地年度副本缺失**：工作区有 `caltech-1990.html`–`caltech-1992.html` 和 `caltech-1994.html`–`caltech-2008.html`，没有 `caltech-1993.html`。因此不能把本地文件集合描述为逐条覆盖 1990–2008；应保留“1993 年年度索引副本待补/待复核”的明确空白。缺文件不等于该年没有相关博士。
2. **Oxford 历史记录枚举仍非穷尽证明**：ORA continuation 的对象页核验能确认列出的字段，但不能证明已枚举 ORA 1990–2008 全部博士记录。仍有搜索命中缺完整作者或缺 `PhD/DPhil/Doctoral` 字段，按严格门槛排除，不把“无合格新增”写成 Oxford 全库为空。
3. **主题边界**：Dolbear、以及 Caltech 多数已收录记录属于软件/系统/网络/通信/多智能体邻接证据；它们不单独证明密码学、匿名通信、P2P 实现或任何身份关联。最直接的 P2P 记录仍是主文件已有的 Mehyar（2007）。

## 操作结论

- 本轮严格新增：**Oxford 1 条（Dolbear 2004），Caltech 0 条**。
- 主文件当前已包含此前报告的大部分 Oxford/Caltech 条目；不要把旧报告中的“新增 5/9/13 条”等历史轮次数字再次累加。
- 本报告不重复写入主文件；如需正式整合，应在主文件 Oxford 节新增 Dolbear 一行，并保留上述 ORA 对象页与“信息过滤/计算机邻接”限定。
