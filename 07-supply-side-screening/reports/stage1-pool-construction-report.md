# Stage 1 报告：多通道供给侧候选大池构建与原始证据审计

> **日期**：2026-12-29  
> **状态**：已完成（本地可复现解析 + SHA-256 原始快照存证）  
> **上游方案**：[methodology-and-plan.md](../methodology-and-plan.md)  
> **核心产物**：
> - 抓取脚本：[stage1_fetch.py](../scripts/stage1_fetch.py)、[stage1b_enrich.py](../scripts/stage1b_enrich.py)
> - 统一解析脚本：[stage1_build.py](../scripts/stage1_build.py)
> - 原始快照溯源清单（90 份成功快照 + 35 次接口限流/失败日志）：[provenance_manifest.json](../raw/provenance_manifest.json)
> - 结构化汇总：[stage1_summary.json](../data/stage1_summary.json)、[stage1_pool.csv](../data/stage1_pool.csv)、[stage1_pool.json](../data/stage1_pool.json)

---

## 1. 本阶段核心结果总览

Stage 1 从**独立原始公开接口与官方归档**共拉取并留存 **93 份原始文件（15.22 MB）**，全部记录抓取 URL、HTTP 状态码、字节数、UTC 时间戳及 SHA-256 校验值；并合并本仓库已核验的 11 校博士与 P2P 开发者基线用于严格去重。

经统一实体规范化（保留原始姓名变体、避免单字母首字母缩写造成的误合并）后，构建出 **Stage 1 供给侧大池**：

| 指标 | 数量 | 说明 |
|---|---:|---|
| 解析有效文献 / 学位论文 / 竞赛获奖记录 | **4,738** | 全部严格限定在 **≤ 2008 年**（MIT 论文与部分 PhD 覆盖 1988–2008） |
| 去重后独立人物总数 | **4,864** | 以保守规范键 `(first_lower, last_lower)` 或 `(f., last_lower)` 聚合 |
| 本仓库此前未收录的**净新增人物** | **4,356** | 与 `01`/`02`/`03` 既有档案交叉比对后的净增量 |
| 已有仓库档案重叠人物 | **508** | 自动标记 `in_existing_repo = True`，便于后续区分「已知」与「盲区新发现」 |
| **直接含 Library of Congress / 仓库实证出生年** | **42** | 主要来自 MIT DSpace `dc.contributor.author` 权威出生年字段（如 `1976-`） |
| **Putnam 本科生强锚定出生区间（4 年窗）** | **446** | 来自 1985–1988、1994–2000 共 11 届官方榜单（本科生 18–22 岁反推） |
| 跨 ≥ 2 个宏观通道命中人物 | **189** | 4 通道 1 人；3 通道 25 人；2 通道 163 人 |

---

## 2. 分通道采集规模与原始证据来源

| 通道编码 | 数据源与时间窗 | 原始文件数 | 解析条目数 | 独立人物数 | 证据说明 |
|---|---|---:|---:|---:|---|
| `CH1_CITATION` | OpenCitations COCI + Meta（23 批）+ Semantic Scholar（Haber 1991 补集） | 29 | **255** | **490** | 引用 **Haber–Stornetta (1991)**、**Bayer–Haber–Stornetta (1993)**、**Haber–Stornetta (1997)**、**Merkle (1980)** 的 2008 年及以前全部可解析施引文献 |
| `CH2_EPRINT` | IACR Cryptology ePrint Archive 1996–2008 全量分页索引 | 27 | **2,079** | **1,999** | 完整覆盖 1996–2008 共 13 年，同时标记 `eprint_total` 与电子现金/时间戳/P2P/椭圆曲线主题命中数 `eprint_topic` |
| `CH2_VENUE` | Official FC（2002/2005/2007/2008）+ Official PET（2007/2008）+ Crossref 严格过滤的 IEEE S&P / PST | 16（含索引页） | **311** | **707** | 对 `cr_venue_pet.json` 严格白名单过滤至 `Security and Privacy` / `Privacy, Security and Trust`，剔除 Crossref 模糊匹配噪音 |
| `CH3_MIT_DSPACE` | MIT DSpace REST API（electronic cash / peer-to-peer / timestamping / byzantine，1988–2008） | 4 | **121** | **127** | 专门捕获此前「纯 PhD 审计」遗漏的 **S.B. / M.Eng. / S.M. 工程硕本论文**，并自带大量 Library of Congress 精确出生年 |
| `CH3_PUTNAM` | Putnam 数学竞赛官方归档（1985–1988、1994–2000 共 11 届） | 12 | **922** | **446** | 解析 Winning Teams、Putnam Fellows、Next Highest、Honorable Mention Teams & Individuals，精确锁定北美顶尖数学/概率论本科生群体 |
| `CH3_REPO_PHD` | 本仓库既有 11 校 PhD 总表 + P2P 开发者短名单 | 本地基线 | **508** | **508** | 动态表头解析 `current-findings-and-conclusions.md` 全部 ~60 张核验表 + `p2p-developer-shortlist.md` |
| `CH5_ARXIV` | arXiv Atom API（≤ 2008：`cs.CR` 电子现金/P2P/匿名/ECC + `math.PR`/`q-fin`/`cs.GT` 概率/破产/博弈） | 3 | **542** | **918** | 跨学科「密码学 × 概率论 × 金融/博弈」预印本作者库 |

---

## 3. 跨通道两两交集矩阵（高价值交叉信号）

下表展示同一人物在**两个以上完全独立通道**同时出现的真实交集规模（已采用保守规范化键防误合并）：

| 跨通道交集组合 | 命中人数 | 战略意义 |
|---|---:|---|
| `CH1_Citation ∩ CH2_CryptoVenue` | **86** | 既发表过密码学/金融密码学/隐私会议或 ePrint，又直接引用过 Haber–Stornetta / Merkle 种子文献 |
| `CH2_CryptoVenue ∩ CH3_11Univ_PhD` | **47** | 顶尖 11 校博士与密码学预印本/会议重叠（高置信度交叉校准集） |
| `CH2_CryptoVenue ∩ CH5_arXiv` | **39** | 同时在密码学专业社区与 arXiv（含概率/博弈/系统）发文的跨学科研究者 |
| `CH1_Citation ∩ CH3_11Univ_PhD` | **16** | 顶尖 11 校博士中直接引用时间戳/Merkle 种子文献者 |
| `CH2_CryptoVenue ∩ CH3_MIT_Thesis` | **16** | MIT 硕博论文作者且活跃于 IACR ePrint / FC / PET |
| `CH1_Citation ∩ CH5_arXiv` | **8** | 直接引用时间戳/Merkle 文献且在 arXiv 发表跨学科预印本者 |
| `CH1_Citation ∩ CH3_MIT_Thesis` | **6** | MIT 学位论文作者且引用过 Haber–Stornetta / Merkle 种子文献 |
| `CH2_CryptoVenue ∩ CH3_Putnam` | **6** | **极强跨学科信号**：Putnam 顶尖数学本科生（精确锚定年龄）且在 2008 年前发表密码学/隐私论文 |
| `CH3_Putnam ∩ CH5_arXiv` | **4** | Putnam 顶尖数学本科生且在 2008 年前于 arXiv 发表密码/概率/经济预印本 |
| `CH3_11Univ_PhD ∩ CH3_Putnam` | **3** | Putnam 顶尖数学本科生后进入 11 校安全/密码学博士项目（如 Ian Goldberg、Yevgeniy Dodis） |

---

## 4. 覆盖边界与数据源缺口透明记录（证据纪律）

为避免将「未覆盖」误判为「不存在」，本阶段所有第三方接口故障与归档缺口均已如实记录在 [provenance_manifest.json](../raw/provenance_manifest.json) 中：

1. **OpenAlex (`api.openalex.org`)**：抓取当日返回 `HTTP 503`，已完全改由 **OpenCitations COCI + Meta（23/23 批成功）** 与 **Semantic Scholar 缓存**替代，完成全部 226 篇 pre-2009 施引 DOI 元数据解析。
2. **DBLP (`dblp.org` / `dblp.uni-trier.de`)**：当日触发 `HTTP 202` WAF 队列限流，未作为主数据源，改由官方 FC/PET 会议网页 + IACR ePrint 全量索引 + Crossref IEEE S&P/PST 覆盖。
3. **Putnam 1989–1993 缺失**：Kiran Kedlaya 的官方 Putnam 归档仅在线提供 `1985–1988` 与 `1994–2001` 的 HTML 榜单（`1989–1993` 仅存试题 PDF，无公开获奖人名录 HTML）。这意味着出生在约 `1969–1973` 的 Putnam 本科生未出现在 `CH3_PUTNAM` 通道中，但仍可通过 `CH1`/`CH2`/`CH3_MIT`/`CH5` 被捕获。
4. **Channel 4（US Patent / PatentsView）与 WEIS 2006–2008**：`api.patentsview.org` 当日无响应、`weis2006-2008.econinfosec.org` 返回 403/500，将在 **Stage 3/4 的定向核验阶段**针对进入短名单的重点人物单独通过专利与工业界公开档案补齐，不作为 Stage 1 硬过滤门槛。

---

## 5. 下一步（进入 Stage 2）

接下来执行 `scripts/stage2_filter.py`，基于**不可伪造的硬边界（年龄/年代窗、西方时区、学术低曝光/消失节点分层）**对 4,864 名 Stage 1 人物进行结构化分层，把最可能藏匿「工业界闭源高手 / 非博士工程硕士 / 离开学界的跨学科人才」的 **Tier 1 / Tier 2A / Tier 2B** 名单从高曝光终身教授群体中彻底剥离出来。
