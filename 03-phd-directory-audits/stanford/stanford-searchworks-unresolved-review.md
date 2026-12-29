# Stanford SearchWorks 未决候选复核报告（官方页面、去重）

复核范围：工作区既有 Stanford SearchWorks/PURL 未决项，重点为 *Application-driven design of distributed smart camera networks*；硬门槛为官方 Stanford 页面直接闭合完整作者、完整题名、1990–2008（含）年份及 `Ph.D.`/doctoral dissertation 属性，再与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 按“规范化作者 + 完整题名”全文去重。本报告为独立报告，**未修改主文件**。

## 结论摘要

- **严格新增：0 条。**
- **仍有官方字段空白：1 条**：*Application-driven design of distributed smart camera networks*（SearchWorks 7950625）。官方页面在本轮仍被 TSPD/Imperva challenge 拦截，无法逐字取得作者、年份和 Ph.D. 字段；因此不能用外部记录替代 Stanford 官方字段。
- **明确排除/不再作为有效空白**：PeerMix 是 Stanford PURL/MODS 的 `Data/Dataset`、host 为 Undergraduate Theses，无 Ph.D. 属性；Kiwi 是 Stanford M.S.；*Topics in systems reliability* 是 Ali R. Mashtizadeh 的 2017 博士论文，超出窗口。
- **既有重复**：Adam Barth、Hovav Shacham、Di Qiu 等已在主文件，不能重复新增；*Secure Distributed Time for Secure Distributed Protocols* 也已有 Sean W. Smith 相关核验，且 SearchWorks 馆藏本身不能证明 Stanford Ph.D.。

## 重点项：Application-driven design of distributed smart camera networks

- **官方题名**：*Application-driven design of distributed smart camera networks*（SearchWorks 页面大小写）；官方入口：[SearchWorks 7950625](https://searchworks.stanford.edu/view/7950625)。
- **可直接取得的证据**：SearchWorks 记录入口/题名及分布式智能相机网络主题。
- **官方字段缺口**：本轮无法从 Stanford 官方可读页面同时取得完整作者、年份、`Ph.D.`/doctoral dissertation 属性。直接抓取页面返回 TSPD/Imperva challenge，而不是可引用的 MARC/MODS 字段。
- **外部线索的处理**：工作区旧文件曾引用 Mathematics Genealogy Project，将其关联到 Stephan Hengstler、Stanford、2009；但该信息不是 Stanford SearchWorks/PURL 官方字段，不能替代本项目的官方四字段门槛，也不能据此把它作为“官方已闭合的 2009 超窗”结论。
- **判定**：**待核/明确空白，不新增**。不能仅凭题名、搜索摘要或外部学术记录写入主文件。

## 其他既有待核项及收口

| 候选 | 官方 URL | 官方证据/字段状态 | 去重与处置 |
|---|---|---|---|
| *PeerMix – A Peer-To-Peer Anonymous Network* | [Stanford PURL mp512fy0405/version/1](https://purl.stanford.edu/mp512fy0405/version/1) | 官方 MODS/PURL 已识别作者 Robert McGrew，记录类型为 `Data/Dataset`，host 为 `Undergraduate Theses, School of Engineering`；没有 `Ph.D.`/doctoral dissertation 属性。 | **明确排除**，不再计为博士待核，不新增。 |
| *Topics in systems reliability: storage, execution, and security* | [SearchWorks 12136863](https://searchworks.stanford.edu/view/12136863)；[PURL pm201fc5284](https://purl.stanford.edu/pm201fc5284) | 官方记录/PURL 对应 Ali R. Mashtizadeh，2017 年博士论文；年份超出 1990–2008。 | **确认但超窗**，不属于有效窗口空白，不新增。 |
| *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS* | [SearchWorks bc865wh0982](https://searchworks.stanford.edu/view/bc865wh0982)；[官方论文 PDF](https://stacks.stanford.edu/file/druid:bc865wh0982/AustinChe_Thesis.pdf) | Stanford 官方论文材料确认 Austin Che 的 Stanford **M.S.**；题目相关性不能升级为 Ph.D.。 | **明确排除**，不新增。 |
| *Secure distributed time for secure distributed protocols* | [SearchWorks 4636382](https://searchworks.stanford.edu/view/4636382) | SearchWorks 馆藏题名相关，但馆藏页不能直接闭合 Stanford Ph.D.；公开论文材料呈 Dartmouth/DTIC 背景。工作区主文件已有 Sean W. Smith 核验对象。 | **官方学位字段未闭合 + 主文件相关对象已存在**，不新增。 |
| *Design and analysis of privacy policies* | [SearchWorks 7915232](https://searchworks.stanford.edu/view/7915232) | Stanford 官方入口已存在；Adam Barth 记录在工作区主文件/既有 Stanford 审计中。 | **主文件重复**，不新增。 |
| *Improving SSL's Performance in Software* | [SearchWorks hn955wp7476](https://searchworks.stanford.edu/view/hn955wp7476)；[PURL](https://purl.stanford.edu/hn955wp7476)；[论文 PDF](https://stacks.stanford.edu/file/druid:hn955wp7476/HovavShacham_Thesis.pdf) | Hovav Shacham，2005，SSL/软件安全；既有主文件已收录。 | **主文件重复**，不新增。 |
| *Security from Location* | [SearchWorks 8537161](https://searchworks.stanford.edu/view/8537161)；[PURL](https://purl.stanford.edu/vq703qh3650/version/1)；[论文 PDF](https://web.stanford.edu/group/scpnt/gpslab/pubs/theses/thesis_DiQiu_submission.pdf) | Di Qiu，官方版本/目录年份为 2006/2007；既有主文件已收录。 | **主文件重复**，不新增。 |

## 相关官方对照项（主题匹配但超窗）

这些项目有较完整的 Stanford 官方字段，但不应被误写成 1990–2008 新增：

- *Multi-camera vision for smart environments*：Chen Wu；官方 [SearchWorks 8931846](https://searchworks.stanford.edu/view/8931846) / [PURL](https://purl.stanford.edu/cj622yy8009) 的 MODS `note type="thesis"` 为 `Ph.D. Stanford University 2011`；主题涉及 smart-camera architecture、camera-node distributed processing 和 camera-network information sharing。**2011 超窗**。
- *Exploiting geometric information in camera networks*：Zixuan Wang；官方 [PURL dq647zk0913](https://purl.stanford.edu/dq647zk0913) / [SearchWorks 10530934](https://searchworks.stanford.edu/view/10530934) 的 MODS 为 `Thesis (Ph.D.)--Stanford University, 2014`。**2014 超窗**。

## 最终处置

1. 不向 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 写入任何新增。
2. 将 *Application-driven design of distributed smart camera networks* 保持为唯一仍未闭合的 Stanford 官方字段空白；下一步只有取得 SearchWorks/PURL 官方 MARC/MODS 或 Stanford 论文扉页中的作者、年份和明确 `Ph.D.` 字段，才可升级。
3. PeerMix、Kiwi、Topics 分别按数据集、硕士、超窗博士收口；SearchWorks 题名命中本身不再作为博士候选。
