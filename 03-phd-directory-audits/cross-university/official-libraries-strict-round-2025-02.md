# ETH / Saarland / MPI / MIT / Cornell / NYU / UW / Stanford / Berkeley：官方库严格续审

检索口径：仅纳入 1990–2008（含）且官方仓储或校方原始页面同时直接显示完整作者、完整题名、年份及 Ph.D./doctoral thesis/dissertation 属性；主题必须明确属于密码学、安全、隐私、P2P 或分布式系统。按工作区主报告全文以规范化“作者+题名”去重。搜索摘要、会议论文、技术报告、硕士论文均不升级。

## 结论

**严格新增：0 条。** 本轮没有发现可安全写入主表的新博士记录；各校结果如下。

## 逐库审计

### ETH / Saarland / MPI-INF

- ETH：继续命中 `Dynamics and Cooperation`、`A Generic Peer-to-Peer Architecture`、`Impact Analysis, Early Detection and Mitigation of Large-Scale Internet Attacks`、`Entropy-Based Worm Detection` 及 `Interference-Aware Routing in Wireless Multihop Networks` 等 TIK 记录；前四项已在工作区主文件或 ETH 既有表中，最后一项本轮仍未取得作者、年份、PhD 字段同时稳定的官方元数据，故不新增。
- Saarland：`Approximate Information Filtering in Structured P2P Networks`、`Advanced Methods for Query Routing in P2P Information Retrieval`、`Decentralized Link Analysis in P2P Web Search Networks` 对应已有/已审 Christian Zimmer、Matthias Bender 等记录；`Cryptography for Bitcoin and friends` 超出 2008 窗口。无新去重记录。
- MPI-INF/IMPRS-CS：官方博士索引没有出现主文件未收录、且能同时确认授予学位机构为博士的目标方向新条目。研究机构关联不能替代 Saarland 等授予校。

### MIT

搜索命中 MIT DSpace 的 *Efficient and Private Distance Approximation in the Communication and Streaming Models*（David P. Woodruff，2007），但工作区主文件已收录（主文件第310/后续审计节），不重复。MIT 的其他命中若为 M.Eng./S.M. 或已列记录，按严格口径排除；本轮没有主文件去重后的新 Ph.D.。

官方入口：[MIT DSpace 记录](https://dspace.mit.edu/handle/1721.1/42243?show=full)。

### Cornell

命中 Cornell eCommons 的 *Herbivore: A Scalable and Efficient Protocol for Anonymous Communication*。题名方向确属匿名通信/P2P，但本轮结果页未能稳定同时读出“博士论文/Ph.D.”字段；它首先表现为项目/论文记录，不能把论文题名自动升级成博士记录。Cornell 其余命中均为主文件已有、论文/技术报告或缺少博士字段。严格新增 0。

官方入口：[Cornell eCommons Herbivore](https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full)。

### NYU

本轮没有命中能够在 NYU 官方页面同时核验四字段且主文件未收录的新条目；已有 Walfish、Waldman、Ivan、Monrose、Ninghui Li 等继续按既有等级处理。

### University of Washington

命中 `Efficient and Secure Media Delivery` 等 ResearchWorks 页面，但该记录已在主文件（Justin Goshi，2004）中；其他搜索结果为后窗记录、非目标主题或已收录的 Saito/Qin/Grimm 等。无新增。

官方入口：[ResearchWorks Efficient and Secure Media Delivery](https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full)。

### Stanford

命中 *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS*。这是方向高度相关的安全分布式文件系统记录，但现有公开检索结果未能满足严格博士属性；工作区此前已明确 Austin Che 的 Kiwi 记录为 **Stanford M.S.**，故排除，不得写入 Ph.D. 表。其余命中为超窗、缺字段或已知记录。

官方入口：[Stanford SearchWorks Kiwi](https://searchworks.stanford.edu/view/bc865wh0982)。

### Berkeley

本轮没有发现超出工作区已列 Berkeley EECS 年度博士页名单的新去重条目。现有年度页覆盖仍应按主文件说明理解：历史年度页面尚需逐篇扉页核验，不能以独立 Tech Report/会议论文替代博士记录。

## 空白与下一步

1. Cornell 的 Herbivore 页面值得直接读取完整元数据与 PDF 扉页；只有扉页明确 Cornell Ph.D./博士论文且作者、年份齐全，才可能升级。
2. Stanford Kiwi 已有硕士排除证据，不应因题目相关而回收。
3. ETH 的 *Interference-Aware Routing in Wireless Multihop Networks* 仍是最值得打开全文扉页/Research Collection 元数据的边界对象。
4. MPI-INF 继续坚持“研究机构关联 ≠ 学位授予机构”的排除规则。

**本轮严格计数：ETH 0 / Saarland 0 / MPI 0 / MIT 0 / Cornell 0 / NYU 0 / UW 0 / Stanford 0 / Berkeley 0。**

## 2025-02 续审（MIT OAI、Cornell、NYU、UW、Stanford/Berkeley、ETH/Saarland/MPI）

### 检索范围与判定

继续按同一硬门槛审计：仅接受 1990–2008（含），且官方学校仓储/官方论文页必须同时直接给出作者、完整题名、年份和 Ph.D./doctoral thesis/dissertation 属性；主题须明确属于密码学、安全、隐私、P2P 或分布式系统。搜索结果页、DBLP、会议论文、技术报告、硕士论文、研究机构关联记录均不替代学位字段；作者+题名与工作区主文件规范化去重。

### MIT DSpace / OAI：严格新增 0

本轮搜索重新命中 MIT DSpace 的 *Statistical Learning in Network Architecture*（Robert E. Beverly，2008）以及 *Information Flow Control for Secure Web Sites*（Maxwell N. Krohn，2008）。两者已在主文件既有表中（Beverly 见主文件第 911/991 节；Krohn 见第 1365 节），故均为重复而非新增。相关 MIT 结果（包括 *Defending Networked Resources Against Floods of Unwelcome Requests*）未形成“主文件未收录 + 四字段同时稳定”的新条目。本轮 MIT：**0**。

官方复核入口：[Beverly MIT DSpace](https://dspace.mit.edu/handle/1721.1/44210?show=full)、[Krohn MIT DSpace](https://dspace.mit.edu/entities/publication/5fc6a071-3aab-4b5b-a657-cef5505c486f)、[MIT DSpace 2008 结果](https://dspace.mit.edu/entities/publication/9dfa63c5-05db-460c-af1f-e6bf1c495b1f)。

### Cornell：严格新增 0

本轮命中 *Techniques for increasing reliability and scalability of live streaming systems*，但当前结果不足以证明其为主文件未收录、且四字段齐全的目标方向博士记录；另命中 *Defining and Enforcing Privacy in Data Sharing*，仍需直接读取官方条目/论文扉页才能确认博士属性和窗口年份。按严格口径均不升级。Cornell：**0**。

官方入口：[live streaming 条目](https://ecommons.cornell.edu/entities/publication/99abd82b-64bb-406c-b09a-7c95417ec247/full)、[Defining and Enforcing Privacy in Data Sharing](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553)。

### NYU：严格新增 0

搜索命中仍为 Walfish 等已有记录或非四字段稳定的结果；未发现可以在 NYU 官方页面同时确认作者、题名、1990–2008 年份、Ph.D. 属性且经主文件去重后新增的条目。NYU：**0**。

### UW ResearchWorks：严格新增 0

命中 *Privacy and Performance in Social Overlay Networks*（Tomas Isdal），但官方检索结果将该条目置于 2012–2014 范围，超出 1990–2008 窗口，故不纳入；其余结果为已收录、非目标主题或字段不足。UW：**0**。

官方入口：[ResearchWorks 条目](https://digital.lib.washington.edu/researchworks/items/1ef8c568-f4ff-441e-a5ae-ba9880426efb/full)、[UW 作者/年份检索](https://digital.lib.washington.edu/researchworks/search?f.author=Isdal,%20Tomas,equals&f.dateIssued.min=2012&f.subject=Computer%20science,equals&scope=24db75a0-2e2f-4bd6-bf81-9ae52decdf3d&spc.page=1)。

### Stanford：严格新增 0

本轮命中 Stanford SearchWorks 的 *Application-driven design of distributed smart camera networks*、*Topics in systems reliability: storage, execution, and security* 等，但搜索结果未同时稳定显示主文件未收录的作者、年份及 Ph.D./博士论文字段；未升级。Kiwi 仍是既有 Stanford M.S. 排除项。Stanford：**0**。

官方入口：[Stanford dissertation 目录](https://searchworks.stanford.edu/?f%5Bgenre_ssim%5D%5B%5D=Thesis%2fDissertation&f%5Bgenre_ssim%5D%5B%5D=thesis&f%5Bstanford_work_facet_hsim%5D%5B%5D=Thesis%2fDissertation&range%5Bpub_year_tisim%5D%5Bbegin%5D=2000&range%5Bpub_year_tisim%5D%5Bend%5D=2004&range_end=2021&range_field=pub_year_tisim&range_start=1972)、[Topics in systems reliability](https://searchworks.stanford.edu/view/12136863)。

### Berkeley：严格新增 0

直接命中 Berkeley EECS **2008 Ph.D. Dissertations** 年度入口，但本轮搜索没有取得超出主文件、且能从官方年度页/论文扉页同时确认四字段的新去重记录；Berkeley 技术报告仍不替代博士论文。Berkeley：**0**。

官方入口：[Berkeley EECS 2008 Ph.D. Dissertations](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)。

### ETH / Saarland / MPI-INF：严格新增 0

ETH 继续命中 *Dynamics and Cooperation: Algorithmic Challenges in Peer-to-Peer Computing*，已在 ETH 表中；未出现新的去重博士记录。Saarland 命中 *Decentralized Link Analysis in Peer-to-Peer Web Search Networks*，对应既有审计记录；MPI-INF 命中 *Anonymity and Censorship-resistance in Semantic Overlay Networks* 等研究活动/事件页，但未同时提供授予博士学位的官方四字段，不能将 MPI 研究关联当作博士学位记录。三库均：**0**。

官方入口：[ETH Dynamics and Cooperation](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3141)、[Saarland Decentralized Link Analysis](https://universaar.uni-saarland.de/handle/20.500.11880/26011?locale=en)、[MPI semantic overlay event](https://notes.mpi-inf.mpg.de/internet/events.nsf/3802238747b751e6c12564c10080ba87/e2ef7cfa5895b264c125745c002b9ebe?OpenDocument)。

## 本续审结论

**严格新增合计：0 条。** 分库计数：MIT **0** / Cornell **0** / NYU **0** / UW **0** / Stanford **0** / Berkeley **0** / ETH **0** / Saarland **0** / MPI-INF **0**。本续审产生的唯一可操作空白仍是：Cornell *Defining and Enforcing Privacy in Data Sharing*、Stanford 2008 年度目录逐条扉页、Berkeley 2008 年度目录逐条扉页，以及 ETH *Interference-Aware Routing in Wireless Multihop Networks*；在四字段直接齐全前保持“待核”，不计入新增。

## Stanford SearchWorks / PURL 续核：2008 安全、隐私、分布式与 P2P（本次）

### 逐条核验结果

| 条目 | 官方作者/题名/年份/学位核验 | 主文件去重 | 判定 |
|---|---|---|---|
| **Adam Barth** | Stanford SearchWorks 正式记录：*Design and Analysis of Privacy Policies*，2008；DBLP 博士论文交叉记录为 `Barth08`。方向为隐私策略/系统安全。官方：[SearchWorks](https://searchworks.stanford.edu/view/7915232)，交叉：[DBLP](https://dblp.org/rec/phd/us/Barth08.html)。 | 主文件第 919、1057、1930 行已出现作者、题名、年份和 Stanford 链接。 | **重复，不新增**。 |
| **Hovav Shacham** | Stanford SearchWorks/PURL 记录：*Improving SSL's Performance in Software*，2005；方向为软件/网络安全。官方：[SearchWorks](https://searchworks.stanford.edu/view/hn955wp7476)，[PURL](https://purl.stanford.edu/hn955wp7476)。 | 主文件第 1930 行已列。 | **重复，不新增**。 |
| **Di Qiu** | Stanford SearchWorks/PURL 记录：*Security from Location*，2006/2007 版本字段；方向为位置安全/隐私。官方：[SearchWorks](https://searchworks.stanford.edu/view/8537161)，[PURL](https://purl.stanford.edu/vq703qh3650/version/1)。 | 主文件第 1930 行已列。 | **重复，不新增**；年份字段仍按官方版本/目录字段谨慎表述，不强行改写为单一年份。 |
| **PeerMix** | Stanford PURL 仅稳定显示题名 *PeerMix – A Peer-To-Peer Anonymous Network*：[PURL](https://purl.stanford.edu/mp512fy0405/version/1)。当前可读官方结果未同时给出可确认的作者、2008 内年份和博士/Ph.D. 属性。 | 主文件未发现可规范化去重的作者+题名博士记录，但缺字段不能升级。 | **待核/排除出新增**；不能把题名或 PURL 自动当博士论文。 |
| **Application-driven design of distributed smart camera networks** | Stanford SearchWorks 命中：[SearchWorks](https://searchworks.stanford.edu/view/7950625)。题名显示分布式网络系统，但本次公开可读结果未稳定同时给出主文件未收录作者、2008 年份和 Ph.D./博士论文字段。 | 未形成四字段齐全的可去重记录。 | **边界待核，不新增**；题名不能外推安全、隐私或 P2P。 |
| **Topics in systems reliability: storage, execution, and security** | Stanford SearchWorks 命中：[SearchWorks](https://searchworks.stanford.edu/view/12136863)。题名含系统可靠性/安全，但本次结果不足以稳定核出作者、2008 年份与博士属性的完整组合。 | 未形成四字段齐全的可去重记录。 | **边界待核，不新增**。 |

### 本轮结论

- Stanford SearchWorks/PURL 本次严格新增：**0 条**。
- 可确认的 2008 隐私博士 **Adam Barth** 已在主文件，不能重复写入。
- 2005 安全博士 **Hovav Shacham**、2006/2007 位置安全 **Di Qiu** 也已在主文件。
- **PeerMix** 是最接近目标的 P2P/匿名网络空白，但目前只有题名/PURL，缺作者、年份、博士属性三项中的至少一项；保持“待核”，不写入主表。
- 2008 年度 Stanford 目录仍需逐条打开记录页或论文扉页，才能把 `Application-driven design of distributed smart camera networks` 等边界命中升级为可核验记录。
