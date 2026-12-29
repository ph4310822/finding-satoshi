# Cambridge finished-PhD 官方索引：安全、密码、信任、网络协议、分布式/P2P 实时补漏（全文去重）

## 口径

- 官方索引：[Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)
- 本轮重新抓取官方 HTML，直接解析 `author`、`title`、`submitted` 字段；按 `submitted` 年份保留 1990–2008（含）。
- 主题关键词覆盖安全/密码/隐私/匿名/信任/不可信代码/分布式/P2P/协议/网络/路由/通信/拓扑/发布订阅等。
- 作者与题名均做 Unicode/HTML 解码、大小写折叠、标点和连续空白归一化；与工作区**全部 Markdown 全文**比对，而非只查主文件。已出现在任何旧报告中的记录不再算“未整合”。

## 结论：新增 0，空白

本次实时抓取并全文去重后，没有发现同时满足目标主题、1990–2008 年窗口且未在工作区任何报告出现的 Cambridge 记录。返回结果为：**新增 0；空白**。

## 复核到的候选

以下是官方索引中本轮关键词命中的主要候选；经全文规范化去重后均已在主文件或既有 Cambridge 报告出现，故不重复返回：

- Jolyon Clulow — 2007 — *On the security of real-world devices*（主文件已有）
- Arnab Banerjee — 2008 — *Communication flows in power-efficient networks-on-chips*（主文件已有）
- Andrew Twigg — 2006 — *Compact forbidden-set routing*（主文件已有）
- Tolga Uzuner — 2006 — *Effective network complexity*（主文件已有）
- Julian Chesterfield — 2005 — *Joint source-channel UEP coding for multimedia streaming in the wireless wide area network environment*（主文件已有）
- Jianxin Yan — 2004 — *Security for online games*（主文件已有；仅凭目录题名无法进一步判定技术安全范围）
- Ioannis Papaefstathiou — 2001 — *Increasing packet network bandwidth through low level compression*（主文件已有）
- David M Leask — 2000 — *Low power radio networking*（主文件已有）
- Gavin John Stark — 1996 — *Stream handling in multimedia communication systems*（既有报告/主文件已覆盖）
- Chai-keong Toh — 1996 — *Protocol aspects of mobile radio networks*（主文件已有）
- Richard J Black — 1994 — *Explicit network scheduling*（既有报告/主文件已覆盖）
- John Bates — 1994 — *Presentation support for distributed multimedia applications*（主文件已有）
- Sai Lai Lo — 1993 — *A modular and extensible network storage architecture*（主文件已有）
- Kamal Chaudhary — 1990 — *VLSI Routing*（主文件已有）
- Michael Luke Tunmer — 1990 — *Combinator reduction on networks of small processors*（主文件已有）
- Jonathan Billington — 1990 — *Extensions to coloured Petri Nets and their application to protocols*（主文件已有；形式化协议邻接，不能仅凭题名升级为安全/网络协议核心记录）

另有 *Networks and disputes*、*Animation manifolds for representing topological alteration* 等关键词误命中或主题过宽项；均已在旧报告中记录或不满足窄主题，不新增。

## 边界说明

- Cambridge 索引只直接证明作者、题名和提交日期（证据等级 B），不等于论文全文、摘要或密码学深度证据。
- `Security for online games` 虽含 security，但工作区已有该条，且若要判断其是否属于计算机安全技术仍需论文摘要/全文；本轮不重复、不扩展推断。
- 本文件是增量审计记录，不修改主文件。
