# Exeter ORE 1990–2008 严格续检（官方记录页字段门槛）

## 口径

本轮通过 `web_search` 检索 Exeter Open Research Exeter（ORE）官方页面，并与工作区 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及既有 Exeter/Oxford/Cambridge 报告全文对照。仅接受官方记录页/元数据可直接核验：完整作者、完整题名、1990–2008（含）年份、`PhD`/`doctoral thesis`/`dissertation` 字段；主题限安全、隐私、分布式系统、P2P、网络协议、软件或计算机系统。搜索摘要、非官方页面、普通论文、技术报告、MPhil/MSc、法律版权方向和缺字段条目均不升级。未修改主文件。

## 结论

**严格新增：0 条。** 本轮没有发现同时满足全部字段、时间窗口、技术主题且与既有报告全文去重后仍为新记录的 Exeter ORE 博士论文。该结论是本轮可直接核验记录的空白，不宣称 Exeter 历史博士全集不存在合格条目。

## 官方检索入口

- [ORE Doctoral Theses by author](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&sort_by=-1&type=author&offset=1926&etal=-1&order=ASC)
- [ORE Doctoral Theses by title（L 分页）](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&offset=80&etal=-1&sort_by=1&type=title&starts_with=L&order=ASC)
- [ORE Doctoral Theses by title（Q 分页）](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&sort_by=1&type=title&offset=0&etal=-1&sort_by=1&type=title&starts_with=Q&order=ASC)
- [ORE Doctoral Theses by title（E 分页）](https://ore.exeter.ac.uk/repository/handle/10036/13624/browse?rpp=20&sort_by=1&type=title&etal=-1&starts_with=E&order=ASC)
- [ORE Doctoral College by title（S 分页）](https://ore.exeter.ac.uk/repository/handle/10036/105/browse?rpp=20&offset=40&etal=-1&sort_by=1&type=title&starts_with=S&order=ASC)

## 候选与排除

### 1. Jonathan Mwaura — *Evolution of Robotic Behaviour Using Gene Expression Programming*

- 官方 ORE 记录：[handle/10036/3493?show=full](https://ore.exeter.ac.uk/repository/handle/10036/3493?show=full#1)
- 官方 ORE 新式记录页：[thesis/29693051](https://ore.exeter.ac.uk/articles/thesis/Evolution_of_Robotic_Behaviour_Using_Gene_Expression_Programming/29693051#1)
- 官方 PDF：[MwauraJ.pdf](https://ore.exeter.ac.uk/repository/bitstream/handle/10036/3493/MwauraJ.pdf?sequence=2#1)

题名明显属于计算机/软件/机器人方向，且作者和完整题名可由官方页面识别；但本轮 `web_search` 返回的官方记录摘要没有同时直接显示可核验的完整年份与明确 `PhD`/`doctoral thesis` 字段。因此按严格门槛排除，不计入新增。不能用非官方 GP bibliography 或搜索摘要替代 ORE 官方四字段证据。

### 2. *Improving Confidentiality in Inter-Organizational Collaborations*

官方记录：[ORE handle/10871/134294?show=full](https://ore.exeter.ac.uk/repository/handle/10871/134294?show=full#1)。主题与保密性相关，但记录属于现代条目，超出 1990–2008 窗口，排除。

### 3. *Community Detection in Complex Networks*

官方记录：[ORE handle/10871/35500?show=full](https://ore.exeter.ac.uk/repository/handle/10871/35500?show=full#1)。题目与网络/分布式主题相关，但本轮搜索结果没有提供可直接核验的完整四字段组合（尤其目标年份与明确博士字段）；在严格门槛下不升级。

### 4. *Queuing Modelling and Performance Analysis of Content Transfer in Information Centric Networks*

官方记录：[ORE handle/10871/132729?show=full](https://ore.exeter.ac.uk/repository/handle/10871/132729?show=full#1)。网络主题相关，但搜索结果未同时显示 1990–2008 年份及明确 PhD/doctoral thesis 字段，故不纳入。

### 5. *An historical solution to the legal challenges posed by peer-to-peer file sharing and DRM*

官方 PDF：[ORE PDF](https://ore.exeter.ac.uk/repository/bitstream/handle/10036/3405/GRIFFIN%20AN%20HISTORICAL%20SOLUTION%20TO%20THE%20LEGAL%20CHALLENGES%20POSED%20BY%20PEER-TO-PEER%20FILE%20SHARING%20AND%20DIGITAL%20RIGHTS%20MANAGEMENT%20TECHNOLOGY.pdf?sequence=9&isAllowed=y)。虽含 peer-to-peer，实际为法律/版权研究，不是本项目所要求的技术 P2P、网络协议、软件或计算机系统方向，排除。

### 6. 现代数据集/博士记录

如 [Log-Driven Robust Anomaly Detection and Root Cause Localisation for Distributed Computing Systems](https://ore.exeter.ac.uk/articles/dataset/Log-Driven_Robust_Anomaly_Detection_and_Root_Cause_Localisation_for_Distributed_Computing_Systems/32025231#1)、[Resource-Efficient Collaborative Training and Inference of Foundation Models in Edge-AI](https://ore.exeter.ac.uk/articles/dataset/Resource-Efficient_Collaborative_Training_and_Inference_of_Foundation_Models_in_Edge-AI/31096063#1) 等，属于现代数据集/超出目标时间范围，且不是本轮可核验的 1990–2008 博士记录，排除。

## 去重

候选姓名/题名与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`、`exeter-ore-continuation.md`、`uw-researchworks-exeter-ore-cornell-ecommons-strict-round.md`、`ora-ore-uw-eth-saarland-strict-round.md` 及汇总报告全文比对。Mwaura 和上述边界候选已在既有报告中出现；没有新条目可写入主文件。本轮仅创建本独立临时报告，未修改主文件。
