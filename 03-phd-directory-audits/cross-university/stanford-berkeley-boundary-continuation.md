# Stanford SearchWorks/PURL 与 Berkeley 2008 博士目录：边界项续核

## 核验口径

继续采用严格门槛：记录必须能由 Stanford SearchWorks/PURL 或 Berkeley 官方 2008 Ph.D. Dissertations 目录及其官方论文页支持完整作者、完整题名、1990–2008（含）年份、博士属性/博士目录归属和目标主题。随后与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 按规范化作者+完整题名全文去重。搜索结果、题名相关性、独立 Tech Report 或 PURL 题名不能单独升级为博士记录。

## Stanford SearchWorks/PURL 边界项

| 边界项 | 本轮可确认情况 | 主文件去重/处理 |
|---|---|---|
| *PeerMix – A Peer-To-Peer Anonymous Network* | Stanford PURL 只稳定呈现题名入口，未能同时从官方可读字段确认作者、1990–2008 年份及 Ph.D./博士属性。[PURL](https://purl.stanford.edu/mp512fy0405/version/1) | 主文件没有可规范化去重的完整博士记录；**待核/空白，不新增**。 |
| *Application-driven design of distributed smart camera networks* | SearchWorks 页面可确认题名及分布式网络主题，但本轮公开可读结果未稳定同时取得完整作者、2008 年份和博士属性。[SearchWorks](https://searchworks.stanford.edu/view/7950625#1) | 无四字段完整记录；**边界待核，不新增**。 |
| *Topics in systems reliability: storage, execution, and security* | SearchWorks 页面可确认题名含系统可靠性/安全，但本轮结果未稳定同时取得主文件未收录作者、2008 年份和 Ph.D./博士论文字段。[SearchWorks](https://searchworks.stanford.edu/view/12136863#1) | 无四字段完整记录；**边界待核，不新增**。 |

已在主文件中的 Stanford 记录不重复返回：Adam Barth（2008）、Hovav Shacham（2005）和 Di Qiu（2006/2007）。本轮 Stanford 严格新增 **0 条**。

## Berkeley 2008 边界项与去重

官方入口仍为 [Berkeley 2008 Ph.D. Dissertations](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html#1)。此前核验出的三条完整记录已经存在于主文件第 347 节（当前行约 2162–2164），逐条检索确认未重复：

- **Marco Antonio Barreno** — 2008, *Evaluating the Security of Machine Learning Algorithms*；安全机器学习/系统安全；EECS-2008-63。
- **George Porter** — 2008, *Improving Distributed Application Reliability with End-to-End Datapath Tracing*；分布式应用、overlay 与端到端可靠性；EECS-2008-68。
- **Anand D. Sarwate** — 2008, *Robust and adaptive communication under uncertain interference*；对抗性无线/Ad Hoc/传感器网络与安全通信；EECS-2008-86。

上述三条在主文件中各出现一次，故本轮均为**重复，不新增**。2008 目录中的 Michael Demmer、Jonathan W. Hui、Tanya Gazelle Roosta、Ryan Jay Huebsch、Yaping Li、Jiajun Wang、Li Zhuang 也已在主文件既有 Berkeley 表中；不再返回。非目标主题的 Tye Lawrence Rattenbury 不纳入。

## 本轮返回

- **新增：0 条**。
- **主文件状态：无写入、无重复新增**；已核对的 Berkeley 三条均保留为主文件既有唯一记录。
- **空白/待核：3 个 Stanford 边界项**：PeerMix；Application-driven design of distributed smart camera networks；Topics in systems reliability: storage, execution, and security。
- 继续核验时，应直接取得 Stanford 记录页的作者、年份和学位/论文类型字段，或读取论文扉页；在此之前不得将三项写入博士主表。
