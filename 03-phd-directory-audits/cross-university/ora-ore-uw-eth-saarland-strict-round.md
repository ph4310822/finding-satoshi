# Oxford ORA / Exeter ORE / UW ResearchWorks / ETH-Saarland：严格复核轮次

## 口径

只纳入 1990–2008（含）且官方仓储或校方原始记录同时能直接读出：作者、完整题名、年份、博士学位字段（PhD/doctoral thesis/dissertation），并且题目或摘要明确属于安全、隐私、密码学、分布式系统或 P2P。博士年份推导的出生区间仅作筛选先验，不是出生事实。搜索摘要、会议论文、技术报告、MPhil/MSc 不升级为博士记录。

## 本轮可安全保留的新记录

**没有发现可以在四个目标库中无争议新增、且四字段全部直接核实的记录。** 现有工作文件中的 ETH 记录（Cachin 1997、Wattenhofer 1998、Hirt 2001、Weiler 2002、Rennhard 2004、Sjödin 2007、Beerliová‑Trubiniová 2008）已在 `eth-research-new-records.md` 列出，本轮不重复计数。ETH 官方全文入口仍可复核，例如 [MorphMix全文](https://www.research-collection.ethz.ch/server/api/core/bitstreams/b2c4fdd7-bb7f-419a-bf5f-6c7c5454b3f9/content)、[SANGRIA全文](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/147151/eth-26145-01.pdf?isAllowed=y&sequence=1)、[Camenisch论文](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143589/eth-22590-01.pdf?sequence=1&isAllowed=y)。

## 逐库结果

### Oxford ORA

- [Design and Implementation of a Network Intrusion Detection and Active‑Response System](https://ora.ox.ac.uk/objects/uuid:dbceb505-ced2-49ea-94a1-128c25c14e7b) 是强方向命中，但本轮搜索结果没有同时提供可直接核对的 1990–2008 年份、学位字段和作者完整论文元数据，因此不升级为严格新增记录。Oxford Computer Science 的相关题名页可作交叉入口：[Oxford publication page](https://www.cs.ox.ac.uk/publications/publication5515-abstract.html)。
- [Adding security and privacy guarantees in structured peer-to-peer networks](https://ora.ox.ac.uk/objects/uuid:092a1fed-a0d9-438e-b75b-c1bc5d7ffdf6) 已核为 2023 PhD，超出窗口，排除。
- [Identification and mitigation of attacks in trust-based distributed communication networks](https://ora.ox.ac.uk/objects/uuid:34e2cd66-d405-48fd-aa39-f9fa36c2470e) 已核为 2024 PhD，超出窗口，排除。

### Exeter ORE

- [ORE 博士论文作者浏览入口](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?order=ASC&rpp=20&sort_by=-1&etal=-1&offset=2340&type=author) 已找到，但普通关键词结果主要返回 P2P 法律/版权材料或现代条目；本轮没有得到同时具备完整作者、题名、1990–2008 年份及 PhD 字段的安全/隐私/密码学/分布式记录。
- [An historical solution to the legal challenges posed by peer-to-peer file sharing and DRM](https://ore.exeter.ac.uk/repository/bitstream/handle/10036/3405/GRIFFIN%20AN%20HISTORICAL%20SOLUTION%20TO%20THE%20LEGAL%20CHALLENGES%20POSED%20BY%20PEER-TO-PEER%20FILE%20SHARING%20AND%20DIGITAL%20RIGHTS%20MANAGEMENT%20TECHNOLOGY.pdf?sequence=9&isAllowed=y) 属法律/版权方向，不能按技术 P2P 安全博士纳入；且本轮未核出合格博士元数据字段。

### University of Washington ResearchWorks

- 本轮网络结果没有命中可直接读取的 UW ResearchWorks 条目元数据；ArchiveGrid 的 [UW 安全主题检索](https://researchworks.oclc.org/archivegrid/?q=topic_sort%3A%22Hackers%22&offset=10&label=&sort=&limit=10&extentsize=50) 不是 UW 博士论文仓储记录，不能替代 ResearchWorks 的作者/年份/学位字段。
- 因此不把已有 DBLP 线索（如 `E. Can`、`N. Kapadia`、`Giuseppe Giuli`）在本轮升级为 UW 官方严格记录；它们继续保持待核状态。

### ETH / Saarland

- ETH 本轮未发现相对于 `eth-research-new-records.md` 的新去重博士记录；已有条目继续按官方全文/研究组页面等级保留。
- Saarland 本轮未得到可同时核验完整题名、作者、年份和博士字段的新仓储记录。已有 [Backes 2004](https://universaar.uni-saarland.de/handle/20.500.11880/25833) 与 [Steiner 2004](https://dblp.org/rec/phd/de/Steiner2004a.html?view=bibtex) 已在主文件列出，不重复计数。

## 结论

本轮严格新增数：**0**。这是证据门槛导致的结果，不是断言四个库在 1990–2008 没有合格论文。Oxford 的入侵检测题名是下一轮应优先打开其 ORA `show/full` 元数据的对象；Exeter 应从“Doctoral Theses”集合按年份分页，而非依赖通用搜索；UW 应直接调用 ResearchWorks/DSpace 元数据；ETH/Saarland 应继续按仓储作者页去重。

## 2025-02 继续审计：定向检索结果与新增判定

### 可复核的候选，但仍未达到“新记录”门槛

- **Oxford ORA**：定向检索再次命中 [Design and Implementation of a Network Intrusion Detection and Active-Response System](https://ora.ox.ac.uk/objects/uuid:dbceb505-ced2-49ea-94a1-128c25c14e7b) 与 [Practical security solutions for serial data bus networks](https://ora.ox.ac.uk/objects/uuid:c9144c13-7680-4f3d-ad01-fe7352e4ce28)。搜索结果能证明题目方向，但本轮无法从 ORA 页面同时直接读出完整作者、1990–2008 年份和 PhD/DPhil 字段；不升级。另命中 [Towards a trusted grid architecture](https://ora.ox.ac.uk/objects/uuid:42268964-c1db-4599-9dbc-a1ceb1015ef1)，同样缺少本轮可稳定核验的四字段组合。
- **Exeter ORE**：结果仍主要是 Doctoral College/Doctoral Theses 的标题浏览页（例如 [S 开头分页](https://ore.exeter.ac.uk/repository/handle/10036/105/browse?rpp=20&offset=40&etal=-1&sort_by=1&type=title&starts_with=S&order=ASC) 和 [D 开头分页](https://ore.exeter.ac.uk/repository/handle/10036/105/browse?rpp=20&offset=220&etal=-1&sort_by=1&type=title&starts_with=D&order=ASC)），没有取得目标方向且四字段齐全的 1990–2008 新条目。命中现代的 *Improving Confidentiality in Inter-Organizational Collaborations* 不在窗口，排除。
- **UW ResearchWorks**：直接发现库的 Dissertations and Theses 过滤/浏览入口（[2008过滤页](https://digital.lib.washington.edu/researchworks/handle/1773/4888/discover?rpp=10&filtertype_0=dateIssued&filtertype_1=dateIssued&filtertype_2=dateIssued&filter_relational_operator_1=equals&filter_relational_operator_0=equals&filter_2=%5B2000+TO+2021%5D&filter_1=%5B2000+TO+2009%5D&filter_relational_operator_2=equals&filter_0=2008)），但本轮没有从条目页核出目标主题、年份和 Ph.D. 字段同时成立的新记录。Chouchang Yang 的匿名/保密题目仍按既有主文件结论待核，不计入。
- **Saarland**：定向检索命中 [Secure fingerprinting on sound foundations](https://universaar.uni-saarland.de/handle/20.500.11880/25783?locale=en)、[Secure group key agreement](https://universaar.uni-saarland.de/handle/20.500.11880/25804?locale=en)、[Computationally secure information flow](https://universaar.uni-saarland.de/handle/20.500.11880/25768?locale=de) 和 [Novel classes of side channels and covert channels](https://universaar.uni-saarland.de/handle/20.500.11880/26018?locale=en)。这些分别对应 Sadeghi、Steiner、Laud 与 Dür 等已在主文件出现/已有待核记录；Dür 的官方 PDF 标为 2009，超出窗口。不能重复计数或把待核条目升级为新条目。

### 本次严格计数

- Oxford ORA：0
- Exeter ORE：0
- UW ResearchWorks：0
- ETH：0（未发现相对既有 ETH 表的新去重记录）
- Saarland：0（上述安全/密码候选均已存在、待核或超窗）

**继续审计新增合计：0 条。** 搜索结果提供了下一轮可人工打开 `show/full`、条目元数据或全文扉页的候选，但没有改变严格主表。