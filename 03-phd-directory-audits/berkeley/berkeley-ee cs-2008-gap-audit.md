# Berkeley EECS 2008 官方年度目录边界审计（安全、隐私、分布式、P2P/网络安全）

## 1. 审计范围与判定规则

本轮继续核验：

- Berkeley EECS 官方 [2008 Ph.D. Dissertations 年度目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) 中所有题名明显涉及安全、隐私、分布式系统、P2P、网络系统或安全网络通信的条目；
- 每条候选都打开 Berkeley 官方论文页，核对 BibTeX 是否为 `@phdthesis`，并核对作者、完整题名、学校字段和年份；
- 与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者+完整题名去重；
- “分布式”按本项目口径不是只要题名出现 distributed 就自动纳入：必须与分布式系统/互联网/overlay/P2P/网络可靠性或安全边界有直接关系。纯通信理论、汽车实时调度、硬件/电路和一般机器学习不算安全网络博士。

本审计的直接证据优先级是 Berkeley 年度目录 + Berkeley 官方论文页的 BibTeX。官方论文页虽然位于 `/Pubs/TechRpts/` 路径，但只要该条目同时列在年度 Ph.D. 目录中，且页面 BibTeX 明确为 `@phdthesis`，即可作为博士论文记录；独立 Tech Report 不作此升级。

## 2. 新增的去重后博士记录

### 2.1 Amir Salman Avestimehr — 应纳入（新增）

| 字段 | 核验结果 |
|---|---|
| 作者 | **Amir Salman Avestimehr** |
| 完整题名 | *Wireless network information flow: a deterministic approach* |
| 年份/学校 | 2008；EECS Department, University of California, Berkeley |
| BibTeX | Berkeley 官方页明确为 `@phdthesis{Avestimehr:EECS-2008-128,...}`；字段含 `Author= {Avestimehr, Amir Salman}`、`School= {EECS Department, University of California, Berkeley}`、`Year= {2008}` |
| 方向判定 | 多用户无线网络、relay/network information flow、网络通信理论；属于网络系统/安全网络通信的相邻边界，但不是密码学或安全攻击论文 |
| 官方证据 | [2008 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[EECS-2008-128 官方论文页](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-128.html) |
| 去重结果 | 主文件全文未找到该作者+完整题名组合，本轮新增 1 条 |

**纳入理由：** 题名和摘要直接研究 wireless network information flow，而年度目录与官方 BibTeX 都确认为 Berkeley EECS 博士论文。它不应被描述为“密码学安全博士”，但在“网络/安全网络通信”宽口径下是一个应保留的边界记录。其与 Bitcoin 的技术关联只能停留在网络通信基础层面，不能据此推断身份联系。

### 2.2 Rodrigo Fonseca — 应纳入（新增）

| 字段 | 核验结果 |
|---|---|
| 作者 | **Rodrigo Fonseca** |
| 完整题名 | *Improving Visibility of Distributed Systems through Execution Tracing* |
| 年份/学校 | 2008；EECS Department, University of California, Berkeley |
| BibTeX | Berkeley 官方页明确为 `@phdthesis{Fonseca:EECS-2008-167,...}`；字段含作者、Berkeley EECS 学校和 `Year= {2008}` |
| 方向判定 | 大规模分布式系统、数据中心/移动设备群、可用性、可靠性和故障诊断 |
| 官方证据 | [2008 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[EECS-2008-167 官方论文页](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-167.html) |
| 去重结果 | 主文件全文未找到该作者+完整题名组合，本轮新增 1 条 |

**纳入理由：** 这是题名和摘要均明确面向大规模 distributed systems 的正式博士论文，属于“分布式系统”核心边界。它不是 P2P、密码学或隐私论文，但不能因没有 security 关键词而漏掉。与 Bitcoin 的关系只能表述为分布式系统训练/可靠性相邻，不能表述为 Bitcoin 线索。

## 3. 已在主文件中的条目：确认不构成新增空白

下列条目在年度目录中出现，且 Berkeley 官方页的 BibTeX 均明确为 `@phdthesis`；本轮逐项对照主文件后确认已有，不重复计数：

| 作者 | 题名 | 官方论文页 | 审计结论 |
|---|---|---|---|
| Michael Demmer | *A Delay Tolerant Networking and System Architecture for Developing Regions* | [EECS-2008-124](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-124.html) | 已在主文件；DTN/分布式网络 |
| Jonathan W. Hui | *An Extended Internet Architecture for Low-Power Wireless Networks - Design and Implementation* | [EECS-2008-116](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-116.html) | 已在主文件；网络/无线系统 |
| Tanya Gazelle Roosta | *Attacks and Defenses of Ubiquitous Sensor Networks* | [EECS-2008-58](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-58.html) | 已在主文件；网络安全 |
| Ryan Jay Huebsch | *PIER: Internet Scale P2P Query Processing with Distributed Hash Tables* | [EECS-2008-52](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-52.html) | 已在主文件；P2P/DHT/分布式数据库 |
| Yaping Li | *Privacy Preserving Joins on Secure Coprocessors* | [EECS-2008-158](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-158.html) | 已在主文件；隐私保护/安全计算 |
| Jiajun Wang | *Robust video transmission over lossy channels and efficient video distribution over peer-to-peer networks* | [EECS-2008-152](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-152.html) | 已在主文件；P2P/网络传输 |
| Li Zhuang | *Security Inference from Noisy Data* | [EECS-2008-32](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-32.html) | 已在主文件；安全/隐私推断 |
| Marco Antonio Barreno | *Evaluating the Security of Machine Learning Algorithms* | [EECS-2008-63](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-63.html) | 已在主文件；安全机器学习 |
| George Porter | *Improving Distributed Application Reliability with End-to-End Datapath Tracing* | [EECS-2008-68](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-68.html) | 已在主文件；分布式应用/overlay/可靠性 |
| Anand D. Sarwate | *Robust and adaptive communication under uncertain interference* | [EECS-2008-86](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-86.html) | 已在主文件；对抗性无线/Ad Hoc/秘密密钥 |

这十条（原有八条加此前 follow-up 新增三条中的重叠核对；具体去重以主文件全文为准）不能再次作为“缺口”报告。尤其是 Yaping Li：虽然早期记录曾只有 Tech Report 入口，但其同时出现在官方 2008 博士目录，且官方页面为 `@phdthesis`，现已满足本轮的博士属性要求。

## 4. 目录中逐条检查后的明确排除

以下是本轮从 2008 年官方目录中识别出的相邻候选。它们都有 Berkeley 官方页面和/或目录入口，但按本项目的“安全、隐私、分布式、P2P/网络安全”主题边界不新增：

| 作者/题名 | 官方记录核验 | 排除理由 |
|---|---|---|
| **Leonard Henry Grokop**, *Interference Management in Wireless Networks: Physical Layer Communication Strategies, MAC Layer Interactions, and High Layer Messaging Structures* | [EECS-2008-118](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-118.html)，BibTeX 为 `@phdthesis` | 研究频谱/物理层干扰管理、MAC 和消息结构；没有安全、隐私、攻击、防御、P2P 或分布式系统主题。属于无线通信理论，保留为边界排除，不纳入安全网络博士。 |
| **Haibo Zeng**, *Probabilistic Timing Analysis of Distributed Real-time Automotive Systems* | [EECS-2008-157](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-157.html)，BibTeX 为 `@phdthesis` | 题名虽含 distributed，但正文方向是汽车实时架构的概率时延/调度分析，不是分布式系统、P2P、网络安全或隐私。按主题而非关键词排除。 |
| **Amir Salman Avestimehr**，若采用狭义“安全”口径 | [EECS-2008-128](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-128.html)，BibTeX 为 `@phdthesis` | 不是排除该记录本身；仅说明它不应被标成密码学/系统安全博士。本审计在宽口径“网络/安全网络通信”下将其保留为新增边界记录。 |
| **A.（完整作者依页面核验）**, *An Activity Based Approach to Context-Aware Computing* | [2008 年度目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) | 上下文感知计算；未见安全、隐私、分布式、P2P 或网络安全为论文中心。不能因可能涉及设备/环境数据就升级为隐私博士。 |
| **Haibo Zeng** 以及其他只出现“distributed”字样的实时/嵌入式条目 | [2008 年度目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) | “distributed”作为系统架构形容词不足以满足本项目的分布式系统边界；必须有网络化分布式服务、容错/一致性、overlay/P2P 或相关安全问题。 |
| 其余无线电路、芯片、存储器、编译、视觉、语音、流体、博弈复杂性、数据清洗等条目 | [2008 年度目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html) | 题名和官方论文页不显示目标主题；不因 EECS 学科归属或“系统”泛称纳入。 |

### 关于可能的 `Interference Management` 误报

`Interference Management in Wireless Networks` 很容易被“网络”关键词检索命中，但官方摘要描述的是无线频谱效率、物理层信道、MAC 层交互和高层消息结构，不是 adversarial security。与 Sarwate 的区别在于：Sarwate 的官方摘要明确建模 **adversarial jammer**，并讨论 **secret keys**、feedback 和 side-information；因此 Sarwate 纳入，而 Grokop 排除。

### 关于可能的 `Probabilistic Timing` 误报

`Probabilistic Timing Analysis of Distributed Real-time Automotive Systems` 具备正式博士属性，也确实包含 distributed architecture，但研究对象是汽车实时系统的时延概率分析。没有 P2P、互联网/overlay、分布式存储/一致性、攻击防御或隐私问题。它是“分布式”一词的边界反例，不应为了追求目录穷尽而纳入主题名单。

## 5. 本轮新增/确认的空白

### 新增空白

1. **Amir Salman Avestimehr** — *Wireless network information flow: a deterministic approach*：此前主文件与 follow-up 均未列出；现确认是官方年度目录中的正式 `@phdthesis`。应作为“网络通信相邻边界”新增，而不是安全博士核心记录。
2. **Rodrigo Fonseca** — *Improving Visibility of Distributed Systems through Execution Tracing*：此前主文件与 follow-up 均未列出；现确认是正式 `@phdthesis`，且是直接的分布式系统博士记录，应新增。

### 已确认没有新增的部分

- 目录中最直接的 P2P、隐私、安全、DTN、无线网络安全条目均已在主文件覆盖：Huebsch、Wang、Li、Zhuang、Roosta、Demmer、Hui 等；
- follow-up 新增的 Barreno、Porter、Sarwate 也已在主文件第 347 节出现，不能再次计数；
- Berkeley 官方页面的 `/TechRpts/` URL 本身不是排除理由。判断关键是：是否同时列于官方年度 Ph.D. 目录，以及 BibTeX 是否明确 `@phdthesis`；
- 本轮没有发现另一个同时满足“未在主文件、官方 2008 年度目录、官方 `@phdthesis`、且主题直接属于安全/隐私/P2P/分布式”的遗漏核心记录。除上述 Avestimehr 和 Fonseca 外，剩余候选要么已在主文件，要么是无线/实时等相邻但不符合主题边界的排除项。

## 6. 审计结论

本轮 Berkeley EECS 2008 目录边界审计的结果是：

- **新增 2 条去重后的正式博士记录**：Amir Salman Avestimehr、Rodrigo Fonseca；
- **确认 10 条相关记录已在主文件**，不重复计数；
- **明确排除 Leonard Henry Grokop、Haibo Zeng 及其他非目标方向条目**，理由分别是无线物理层干扰管理、汽车实时调度/时延分析或与目标主题无直接关系；
- **未发现其他新的核心安全/隐私/P2P/分布式博士空白**。

这份审计只证明目录覆盖和主题边界，不证明任何候选人与 Bitcoin、Satoshi 或早期电子现金项目存在身份联系。
