# ETH Research Collection / TIK、Saarland Universaar、MPI-INF 官方目录续审（1990–2008）

## 口径

本轮继续检查三个官方来源，严格要求每条同时具备：完整作者、完整题名、1990–2008（含）年份、明确博士属性（PhD/Ph.D./doctoral thesis/Dr.-Ing./Dr. sc. ETH Zurich 等），并且主题属于密码学、安全、隐私、分布式系统、P2P、网络或软件/计算机系统。随后以规范化作者+完整题名与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文去重。搜索结果摘要、普通论文、技术报告、项目/活动页、研究机构关联和硕士论文均不能替代博士字段。

## 严格新增

**本轮新增：0 条。**

| 来源 | 新增 | 结论 |
|---|---:|---|
| ETH Research Collection / TIK | 0 | 检索命中仍为既有记录或字段不足的边界候选；已收录的 ETH 博士记录不重复返回。官方 [ETH Research Collection Doctoral Thesis 检索](https://www.research-collection.ethz.ch/handle/20.500.11850/16/discover?filtertype_3=equals&filter_3=Doctoral%20Thesis) 与 [TIK Distributed Computing 年度目录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_list_selected_publications&wizard=&title=&author=&grp=Distributed+Computing&leader=&year=&type=&pub_key=&keyword=&rep_nbr=&format=Traditional&order=Year&submitIt=search)。 |
| Saarland Universaar / SULB | 0 | `Approximate information filtering in structured peer-to-peer networks` 等命中对应既有 Christian Zimmer / Matthias Bender 等，不能重复；其余命中未形成四字段齐全的新记录。官方 [Approximate information filtering](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en)。 |
| MPI-INF / IMPRS-CS | 0 | 官方博士索引没有发现相对主文件去重后仍满足全部字段的新条目。MPI 研究/项目关联不能替代学位授予机构；Saarland 学位记录仍归 Saarland。官方 [IMPRS-CS PhD Thesis Publications](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)。 |

## 去重与边界

- ETH 的 *Dynamics and Cooperation: Algorithmic Challenges in Peer-to-Peer Computing*、*Interference-Aware Routing in Wireless Multihop Networks* 以及此前列入工作区的其他 TIK 博士记录，均已在主文件第 337、342 节或既有 ETH 表中，不返回为新增。
- Saarland 的 *Approximate Information Filtering in Structured Peer-to-Peer Networks*、*Advanced Methods for Query Routing in P2P Information Retrieval*、*Decentralized Link Analysis in Peer-to-Peer Web Search Networks* 对应既有记录或超出窗口/字段未能稳定读取，不能再次写入。
- MPI-INF 索引中的 Bender、Michel、Zimmer 等已去重；其 `SCHOOL` 为 Universität des Saarlandes 时，不能把 MPI-INF 写成博士授予机构。普通 P2P/匿名 overlay 论文也不自动升级为博士论文。

## 空白 / 待核（不计新增）

1. **ETH：** `Interference-Aware Routing in Wireless Multihop Networks` 仍是值得继续核对的边界对象；只有在官方 Research Collection 记录或论文扉页同时稳定显示完整作者、年份和博士属性时，才可判断是否已被主文件覆盖或形成新增。
2. **Saarland：** P2P 三条落地页应继续逐条读取完整元数据或论文扉页；本轮不以搜索摘要补写作者、年份或学位字段。
3. **MPI-INF：** 结构性空白仍在于 MPI 研究关联不等于学位授予。应以官方记录的学位/`SCHOOL` 字段为准；本轮无可升级的新增博士记录。

**最终返回：新增 0 条；严格空白（ETH 0 / Saarland 0 / MPI-INF 0）。** 这只是相对当前主文件的增量审计，不声称三个官方目录在 1990–2008 的数学意义上已穷尽。

## 本次续核：待核项收口（2025-02）

### ETH：待核项已闭合，但不是新增

`Interference-Aware Routing in Wireless Multihop Networks` 已从此前的“待核”升级为可核验的官方博士记录：作者 **Georgios Parissidis**，年份 **2008**，题名完整，ETH TIK 官方类型为 `PhD Thesis`，论文记录/扉页给出 **Doctor of Sciences (Dr. sc. ETH Zurich)**。但作者+完整题名已存在于主文件第342.1节，因此严格字段主文件去重后 **不新增**。来源：[ETH TIK PhD记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3181)、[ETH Research Collection](https://www.research-collection.ethz.ch/handle/20.500.11850/13013?show=full)、[官方全文](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/13013/eth-30750-02.pdf?sequence=2&isAllowed=y)。

### Saarland：P2P 待核项不产生新增

`Approximate information filtering in structured peer-to-peer networks` 的官方对象页及论文 PDF 已稳定显示 **Christian Zimmer**、完整题名、**2008** 和 dissertation/博士属性；该作者+题名已在主文件（第342.2节及此前记录）覆盖，故 **不新增**。来源：[SULB对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en)、[官方 dissertation PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf)。此前的 `Advanced Methods for Query Routing...`、`Decentralized Link Analysis...` 要么已有记录、要么年份/学位字段未能同时闭合；不以搜索摘要补字段。

### MPI-INF：仍为空白，不把研究关联升级为学位记录

MPI-INF/IMPRS-CS 官方博士索引在目标窗口内的相关命中仍不能形成“主文件未收录 + 完整作者 + 完整题名 + 年份 + 明确博士属性 + MPI-INF授予学位”的新记录。Bender、Michel、Zimmer 等的 `SCHOOL`/授予学位归 Universität des Saarlandes，已按 Saarland 记录去重；MPI 项目、活动页或研究关联不能替代博士学位字段。`Steffen Knapp` 的 2008 分布式实时系统题名也只是宽泛边界项，不满足本轮安全/隐私/密码学/P2P主题门槛。来源：[MPI官方 PhD Thesis 索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)。

### 本次返回

- **新增：0 条**（ETH 0 / Saarland 0 / MPI-INF 0）。
- **待核收口：** ETH Parissidis 已闭合为“主文件重复”；Saarland Zimmer 已闭合为“主文件重复”。
- **仍保留的结构性空白：** MPI-INF 缺少可把研究机构关联直接认定为博士授予机构的新记录；Saarland 其余 P2P 题名若要继续，只能逐条取得官方扉页/学位字段，不能用摘要补写。
- 以上是相对 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 的严格增量审计；主文件未修改。
