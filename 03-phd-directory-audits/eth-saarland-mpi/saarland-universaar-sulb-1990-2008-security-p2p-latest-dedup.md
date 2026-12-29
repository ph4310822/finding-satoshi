# Saarland Universaar / SULB：1990–2008 安全、分布式与 P2P 未决字段续核（最新去重）

## 核验口径

继续以 Saarland University / SULB（Universaar）官方对象页、官方 PDF 及可交叉定位的官方索引为准。只有在 1990–2008（含）范围内，同时闭合完整作者、完整题名、年份、明确博士属性（Dissertation / Dr.-Ing. / `@phdthesis`）和安全、隐私、密码学、分布式系统、网络或 P2P 主题的记录，才可进入增量。最后按规范化“作者 + 完整题名”扫描 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区报告全文去重。

## 结果：新增 0 条；主文件不改

本轮没有发现相对主文件的新、字段齐全的 Saarland / Universaar 博士记录。主文件不追加重复条目，返回：**Saarland / Universaar / SULB：新增 0 条**。

### 逐项闭合与去重

1. **Christian Zimmer（2008）— _Approximate Information Filtering in Structured Peer-to-Peer Networks_**
   - SULB 对象页与官方 dissertation PDF 可闭合作者、完整题名、2008、Dr.-Ing./博士属性。
   - 已在主文件第 317 节及后续审计覆盖；规范化作者+题名命中，**重复，不新增**。
   - [SULB对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf)

2. **Matthias Bender（2007）— _Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval_**
   - 官方对象页/PDF字段已闭合；记录已在主文件第 317 节及多份续审中出现，**重复，不新增**。
   - [SULB对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25956?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25956/1/Dissertation_1912_Bend_Matt_2007.pdf)

3. **Sebastian Michel（2007）— _Top-k Aggregation Queries in Large-Scale Distributed Systems_**
   - 官方对象页/PDF字段已闭合；已在主文件第 317 节及后续审计出现，**重复，不新增**。
   - [SULB对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25948/?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25948/1/Dissertation_9293_Mich_Seba_2007.pdf)

4. **_Semantic Search and Composition in Unstructured Peer-to-Peer Networks_**
   - 官方对象页仍可定位题名，但当前可引用结果没有稳定同时闭合完整作者、年份和博士扉页字段；不能用搜索摘要或题名补写缺失字段。
   - 保留为**待核空白**，不计新增：[SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478?locale=en)。

5. **_Secure Group Key Agreement_**
   - 对象页可定位安全/密码方向，但该记录对应 **Michael Steiner（2004）**，已在主文件既有 Saarland 安全博士表中；即使字段复核成功也只是去重，不是新增。
   - [SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25804/?locale=en)

6. **_Decentralized Link Analysis in Peer-to-Peer Web Search Networks_**
   - 现有官方 PDF 线索显示为 **Josiane Xavier Parreira（2009）**，超出 1990–2008 窗口；不纳入。
   - [SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/26011/?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/26011/1/Dissertation_5993_Parr_Josi_2009.pdf)

### 安全方向既有记录

Backes、Steiner、Schunter、Laud、Sadeghi、Mantel 等 Saarland 安全/密码/信息流论文已在主文件或既有工作记录中；本轮不重复写入。MPI-INF/IMPRS-CS 的研究或培养关联也不能改写为 MPI 授予的博士，相关 `SCHOOL=Universität des Saarlandes` 记录按 Saarland 归类并去重。

## 返回

- **新增：0 条**
- **主文件变更：无**（避免重复写入）
- **未决字段：1 组**——`Semantic Search and Composition in Unstructured Peer-to-Peer Networks` 仍缺本轮可稳定引用的完整作者、年份与博士属性组合。
- 这是一轮相对主文件的严格增量审计，不宣称 SULB 1990–2008 全库已数学意义穷尽。

## 2026-12-22 继续核验：未决候选仍为空白

再次检索 [SULB 官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478?locale=en) 与 [Deutsche Digitale Bibliothek 对应馆藏记录](https://www.deutsche-digitale-bibliothek.de/item/VO3WBJY3RHA6H2XKG74WVPBEQPWMQ7W2)，目标仍是 `Semantic Search and Composition in Unstructured Peer-to-Peer Networks`。SULB 当前对自动访问返回 Anubis 验证页，无法从官方对象页稳定取得完整作者、年份和博士字段组合；DDB 只能作为交叉定位，不能替代 SULB 扉页/博士字段。因此该项继续标记为**未决字段空白**，不升级、不写入主文件。

**本次返回：新增 0 条；Saarland / Universaar / SULB 严格博士新增为空白。** 已闭合的 Zimmer、Bender、Michel 及安全方向既有条目仍按作者+完整题名去重，不重复返回。
