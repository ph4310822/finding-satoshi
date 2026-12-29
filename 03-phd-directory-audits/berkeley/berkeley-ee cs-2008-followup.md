# Berkeley EECS 2008 博士目录/论文扉页继续核查：安全、隐私、P2P、分布式

## 口径

- 官方入口限定为 Berkeley EECS 的 [2008 Ph.D. Dissertations 年度目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)。
- 记录须同时满足：完整作者、完整题名、2008 年、博士论文属性（年度目录归属及官方论文页 `@phdthesis`/dissertation 元数据），且主题直接落入安全、隐私、分布式系统、P2P 或紧邻的安全网络通信。
- 以工作区主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` **全文**按规范化作者+完整题名去重；不因 Tech Report 编号相近、摘要相似或已有待核条目而重复计数。

## 去重后新增完整记录（3 条）

| 作者 | 学校 | 年份 | 完整博士论文题名 | 方向 | 官方证据 |
|---|---|---:|---|---|---|
| **Marco Antonio Barreno** | UC Berkeley EECS | 2008 | *Evaluating the Security of Machine Learning Algorithms* | 对抗性/安全机器学习、系统安全 | [2008 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[官方论文页 EECS-2008-63](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-63.html)（页面作者为 Marco Antonio Barreno，BibTeX 明确 `@phdthesis`，题名和 Berkeley EECS 学校字段齐全） |
| **George Porter** | UC Berkeley EECS | 2008 | *Improving Distributed Application Reliability with End-to-End Datapath Tracing* | 分布式应用、互联网/overlay 系统、端到端可靠性与网络认证 | [2008 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[官方论文页 EECS-2008-68](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-68.html)（页面作者为 George Porter，BibTeX 明确 `@phdthesis`；摘要直接讨论 distributed applications、overlay applications、Hadoop/MapReduce 与 802.1X network authentication） |
| **Anand D. Sarwate** | UC Berkeley EECS | 2008 | *Robust and adaptive communication under uncertain interference* | 对抗性无线/Ad Hoc/传感器网络通信、秘密密钥与信息论安全通信 | [2008 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[官方论文页 EECS-2008-86](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-86.html)（页面作者为 Anand D. Sarwate，BibTeX 明确 `@phdthesis`；摘要明确涉及 cognitive radio、ad-hoc networks、sensor networks、adversarial jammer、secret keys） |

## 排除/不重复

- 2008 年目录中的 **Michael Demmer、Jonathan W. Hui、Tanya Gazelle Roosta、Ryan Jay Huebsch、Yaping Li、Jiajun Wang、Li Zhuang** 已在主文件第 266/268 节出现，全文去重后不再返回。
- **Tye Lawrence Rattenbury** 的 *An Activity Based Approach to Context-Aware Computing* 虽为官方 `@phdthesis`，但主题不直接属于安全、隐私、P2P 或分布式系统，本轮不纳入。
- 本轮没有把独立 Tech Report、会议论文或仅有题名的条目升级为博士记录；上述三条均由 Berkeley 年度博士目录和官方论文页共同支撑。

## 结论

本轮 Berkeley EECS 2008 严格去重后新增 **3 条完整博士记录**：Marco Antonio Barreno、George Porter、Anand D. Sarwate。
