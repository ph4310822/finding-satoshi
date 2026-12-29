# Cambridge finished-PhD 官方索引：安全/密码/匿名/访问控制/分布式/P2P 继续审计

## 结论：严格主文件去重后为空白

本轮继续核查 Cambridge Department of Computer Science and Technology 的官方 [List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)；窗口为 **1990–2008（含）**，主题为安全、密码、匿名/隐私、访问控制、分布式系统及 P2P/overlay。

按官方表的 `author`、`title`、`submitted` 字段复核，并将作者与题名做 HTML 实体解码、大小写折叠、连续空白和标点归一化后，与主文件 [`bitcoin-prehistory-findings/current-findings-and-conclusions.md`](bitcoin-prehistory-findings/current-findings-and-conclusions.md) 全文及既有 Cambridge 报告交叉核对：

- 官方目录窗口内的 `submitted` 记录：**374 条**。
- 主题关键词初筛后逐条复核；安全、密码、匿名、访问控制、分布式/P2P 的直接命中均已在主文件正式表或既有审计表中出现。
- **主文件严格去重后的新增：0 条。**
- 因此本轮按要求返回：**空白（无新增）**。

## 去重后的边界残留

以下两条仍可在旧报告中作为“目录有记录、主文件未整合”的边界候选保留，但题名不足以直接证明安全、密码、匿名、访问控制、分布式或 P2P 专题；本轮不把它们塞入目标主题主表：

| submitted | official author | official title | 判定 | 官方来源 |
|---|---|---|---|---|
| 2001-04-01 | Timothy L Harris | *Extensible virtual machines* | 边界：虚拟机系统软件，目标主题不足 | [Cambridge index#12](https://www.cl.cam.ac.uk/lists/phd/#12) |
| 1997-08-01 | Xiaobao Chen | *An end-to-end communication support architecture for multi-service applications* | 边界：端到端通信架构，不能据题名推出分布式/P2P或安全专题 | [Cambridge index#11](https://www.cl.cam.ac.uk/lists/phd/#11) |

## 已核对并排除重复的代表性主题组

- **安全/密码**：Ross J Anderson — *Robust Computer Security*；T Mark A Lomas — *Aspects of Computer Network Security*；Hui-Yun Li — *Security Evaluation at Design Time for Cryptographic Hardware*；Li Gong — *Cryptographic Protocols for Distributed Systems*；Michael Roe — *Cryptography and Evidence*；Giampaola Bella — *The Inductive Verification of Cryptographic Protocols*；Hyun Jin Choi — *Security Protocol Design by Composition*；Michael Bond — *Understanding Security APIs*；Feng Hao — *On Using Fuzzy Data in Security Mechanisms*；Jacques Fournier — *Vector Microprocessors for Cryptography*。
- **匿名/隐私**：George Danezis — *Better Anonymous Communications*；Andrei Serjantov — *On the Anonymity of Anonymity Systems*；Ian Jackson — *Who Goes Here? Confidentiality of Location Through Anonymity*；Steven Murdoch — *Covert Channel Vulnerabilities in Anonymity Systems*。
- **访问控制/信任**：Lauri Pesonen — *A Capability-Based Access Control Architecture for Multi-Domain Publish/Subscribe Systems*；David Eyers — *Active Privilege Management for Distributed Access Control Systems*；Nathan Dimmock — *Using Trust and Risk for Access Control in Global Computing*；Andras Belokosztolszki — *Role-Based Access Control Policy Administration*；Moritz Becker — *CASSANDRA: Flexible Trust Management and Its Application to Electronic Health Records*；Walt Yao — *Trust Management for Widely Distributed Systems*。
- **分布式/P2P/overlay**：Eng Keong Lua — *Massive Scale Collaborative Grid Environments through P2P*；Minor Gordon — *Small-scale, event-based overlays*；Tyler Moore — *Cooperative Attack and Defense in Distributed Networks*；Yu-En Lu — *Distributed Proximity Query Processing*；Pan Hui — *People are the Network: Experimental Design and Evaluation of Social Based Forwarding Algorithms*；Peter W Dickman — *Distributed Object Management in a Non-Small Graph of Autonomous Networks with Few Failures*；Duncan P Grisby — *A Distributed Adaptive Window System*；David A Halls — *Applying Mobile Code to Distributed Systems*。

这些条目均是**重复核对结果，不是本轮新增**。官方目录证据等级为 B：直接支持作者、题名和提交日期，不等于逐本论文全文扉页，也不证明 Bitcoin 关联、作者身份或具体实现经历。

## 审计边界

- `submitted` 年份用于窗口筛选；不把 `approved` 日期另算为另一条博士记录。
- 题名含 `network`、`system`、`protocol` 等宽泛词但未达到目标专题门槛的记录不升级。
- 本结论是相对当前主文件的增量审计：**新增 0，空白**；不声称 Cambridge 历史目录之外的博士全集已穷举。

## 继续补漏轮（官方页面实时重抓，全文去重）

本轮再次直接抓取官方 finished-PhD 页面，解析全部 `author`、`title`、`submitted` 三字段，保留 `submitted` 年份为 1990–2008（含）的记录；作者和题名经过 HTML 实体解码、大小写折叠、连续空白及标点归一化后，与主文件全文（而非仅表格）比较，并同时检查既有 Cambridge 报告。

- 目标关键词命中记录中，安全、密码、信任、访问控制、分布式、匿名/隐私及网络协议的直接条目均已在主文件或既有审计中出现。
- **相对主文件的严格新增：0 条。** 主文件无需改写。
- 复核后仍有 2 条“标题缺失/未整合”但不满足本轮窄主题门槛的边界记录，故只返回空白，不硬塞入主表：

| submitted | official author | official title | 判定 | 官方来源 |
|---|---|---|---|---|
| 2008-01-01 | Atif Alvi | *Controlling pervasive domains with ontologies and rules* | 边界：普适域本体/规则控制；题名没有直接安全、密码、信任、分布式或协议专题指向 | [Cambridge index#aa396](https://www.cl.cam.ac.uk/lists/phd/#aa396) |
| 2008-01-01 | Sofiane Naci | *Controlling prevasive domains with ontologies and rules* | 边界：官方页面拼写为 `prevasive`；同为本体/规则控制，不能据题名升级为目标主题 | [Cambridge index#sn307](https://www.cl.cam.ac.uk/lists/phd/#sn307) |

以上两条虽未在主文件发现规范化同作者+题名组合，但属于“未整合边界”而非本轮目标主题新增。官方页面只支持目录字段，不外推论文全文、密码学深度、P2P 实现或身份关系。
