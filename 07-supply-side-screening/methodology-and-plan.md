# 供给侧跨学科初筛方案：从「能力 + 年龄 + 时区」构建大名单（Stage 1–4 路线图）

> **背景与动机**：本仓库前序工作与 Zigher Research（Edition 20，20,798 名 2009 年前公开作者 + 305/1,007 个开源代码库）的「归档先行（Archive-First）风格盲筛」均对中本聪全线弃权（ABSTAIN）。其根本盲区在于：**该方法要求中本聪曾在公开邮件列表或开源代码库中留下大量未伪装的自然文本/代码**；若他属于闭源工业界开发者、公开列表沉默潜水者，或刻意实施了文本/代码风格隔离，则风格盲筛天然失效（参见 [satoshi-confidence-synthesis-and-pool-estimation.md](../01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md) 与 [zigher-archive-first-pool-methodology-pr0duct-cypher.md](../06-external-references/zigher-archive-first-pool-methodology-pr0duct-cypher.md)）。
>
> **新路线核心**：不再从“公开文风/开源代码相似度”倒查，而是改从**供给侧硬条件**出发——筛选在 2008 年前**真正具备“读懂并整合密码学 + 概率论 + 货币/博弈文献”跨学科能力 + 1965–1978 世代 + 欧美时区（UTC-8 至 UTC+0）**的人群，先构建可公开枚举的数千人大名单，再逐层收口、交叉打标并保留完整可复现证据链。
>
> **创建日期**：2026-12-29

---

## 一、为何不直接查“高校本科/研究生全量花名册”

| 方案 | 可行性 | 说明 |
|---|---|---|
| 高校本科生 / 授课型硕士全量花名册 | ❌ 不可行 | 受美国 FERPA、英国 DPA 等隐私法规保护，无公开全集；且美/英/加前 50 校 1987–2005 届 CS+数学+EE+经济毕业生高达 50–150 万人，信噪比过低。 |
| **引文图谱 + 垂直跨学科会议 + 研究型硕博/技术报告 + 专利发明人 + 竞赛荣誉榜** | ✅ 高度可行 | 100% 公开可枚举，天然过滤至 **3,000–8,000 人**高密度池，且能覆盖“受过研究生/科研训练但未走教职、转入闭源工业界”的关键群体。 |

---

## 二、五大供给侧建池渠道

1. **渠道 1：白皮书引文图谱反向枚举（OpenAlex / Crossref）**
   - 批量拉取 **1990–2008 年**引用过中本聪白皮书核心参考文献的所有论文与学位论文作者：
     - `Haber & Stornetta` (1991, 1993, 1997) — 安全时间戳链
     - `Massias, Avila & Quisquater` (1999) — 极冷门低信任时间戳服务论文
     - `Adam Back` (2002) — Hashcash
     - `Wei Dai` (1998) — b-money（含正文/标题提及）
     - `Ralph Merkle` (1980) — 公钥密码协议 / Merkle 树
   - 优势：无需在 cypherpunks 发言，且直接覆盖应用数学、运筹概率、金融工程与非纯 CS 院系。
2. **渠道 2：跨学科垂直学术会议与预印本全量作者（1996–2008）**
   - **Financial Cryptography (FC, 1997–2008)**：电子现金、微支付、盲签名与加密金融核心会议（学术+欧美支付工业界）；
   - **IPTPS (2002–2008)**：P2P 系统核心研讨会；
   - **PET / PETS (2000–2008)**：隐私增强技术、匿名通信、Tor 与反追踪核心会议；
   - **WEIS (2002–2008)** & **ACM EC (1999–2008)**：信息安全经济学与电子商贸机制设计；
   - **IACR ePrint Archive (1996–2008)**：重点捕获只发过 1–3 篇预印本、含独立/企业邮箱或毕业后离开学术界的作者。
3. **渠道 3：高校研究型硕士（M.Eng./M.S.）、技术报告与数学/算法竞赛池**
   - 弥补 [03-phd-directory-audits/](../03-phd-directory-audits/) 仅覆盖 11 校 PhD 的缺口，补充 **MIT M.Eng.**、**University of Waterloo（应用密码学/组合概率/Certicom 发源地，UTC-5）**、英国 **EThOS**、CMU/Stanford/Berkeley 技术报告，以及 **Putnam / ACM ICPC 欧美荣誉榜（1985–2000，天然锁定 1965–1978 出生年份）**。
4. **渠道 4：欧美专利发明人池（USPTO, 1995–2008）——直击闭源工业界盲区**
   - 检索电子支付（`G06Q 20`）、密码通信（`H04L 9`）与安全（`G06F 21`）中涉及 `digital cash` / `timestamp` / `elliptic curve` / `peer-to-peer` / `proof of work` 的美/英/加专利发明人，自带真实姓名、居住城市（精准时区）与雇主公司（如 DigiCash、CyberCash、Certicom、PGP Corp、RSA、Counterpane、早期金融支付/交易公司）。
5. **渠道 5：概率论 / 量化金融交叉池（Feller 1957 + 货币敏感度 + Windows C++）**
   - 补充 `arXiv q-fin / math.PR / cs.CR`（1996–2008）等兼具概率建模、金融衍生品/货币敏感度与 C++ 工程背景的跨界研究者。

---

## 三、四阶段执行漏斗（Stage 1 – Stage 4）

### Stage 1：多渠道批量建池与证据留存（目标 $N \approx 3,000\text{–}8,000$ 人）
- 编写可复现抓取脚本（`scripts/`），保存所有 API 原始响应（`raw/`）与 SHA-256 校验记录。
- 优先拉取结构化覆盖度最高的 **渠道 1（OpenAlex 引文图谱）+ 渠道 2（DBLP `FC`/`IPTPS`/`PETS`/`WEIS`/`ACM EC` + IACR ePrint 1996–2008）+ 渠道 3（OpenAlex/Institutional 硕博论文与 Putnam 榜单）**，并探测渠道 4（专利 API）可得性。
- 输出：`data/stage1_pool.json` / `.csv` 与 `reports/stage1-pool-construction-report.md`。

### Stage 2：硬字段自动化初滤与「学术消失节点」标星（目标缩至 ~800–1,500 人）
- **作者去重归一化**：统一 OpenAlex Author ID / DBLP 姓名变体。
- **年龄代理过滤**：依据首篇公开论文/硕士/博士/专利/参赛年份落在 `1988–2007`（对应约 `1965–1978` 出生，宽窗 `1962–1980`），剔除 1980 年前已资深成名教授与 2009 后才入行者。
- **地域/时区过滤**：通过机构国家码（`US`/`GB`/`CA`/`IE` 等欧美时区为主，保留未标注国家项待核），排除明确常驻东亚（JP/CN/KR/TW）或澳洲（AU/NZ）的记录。
- **核心优先级分层（重点！）**：
  - **Priority 1（多渠道交叉 + 学术消失/低产出节点）**：跨 ≥2 个主题/渠道（如既命中时间戳/电子现金引文，又命中 FC/IPTPS/PETS/IACR），且在 **2008 年前仅发表 1–6 篇后大幅减少或停止学术发表（疑似转入工业界/独立研究）**；
  - **Priority 2（单渠道强相关 + 学术消失节点）**：命中 `Massias 1999` / `Hashcash` / `b-money` / `FC` 等极窄核心节点且在 2003–2009 年间退出学术发表；
  - **Priority 3（高产资深学者/知名公众人物）**：归档保留对照，不作为主攻盲区对象。
- 输出：`data/stage2_filtered.json` / `.csv` 与 `reports/stage2-hard-filter-and-vanishing-nodes.md`。

### Stage 3：能力、C++/工业界履历与低曝光交叉打标（目标缩至 ~30–100 人短名单）
- 将 Stage 2 的 Priority 1 / 2 节点与本仓库既有记录（[01-profile-and-synthesis/](../01-profile-and-synthesis/)、[02-p2p-candidates/](../02-p2p-candidates/)、[03-phd-directory-audits/](../03-phd-directory-audits/)）交叉去重；
- 通过论文主题、机构/企业隶属、硕士/博士论文关键词、专利/公开履历检索，对重点候选人逐项打标：
  1. 是否展现 **C++ / Windows / 系统实现能力**（非纯理论密码学）；
  2. 是否展现 **跨学科复合度**（密码/安全 × 分布式/P2P × 货币/支付/概率论）；
  3. **2007–2011 公开活动特征**（是否存在低曝光/转入闭源工业界/学术消失）；
  4. **地域与时区核验**（UTC-8 至 UTC+0）。
- 输出：`data/stage3_shortlist.json` / `.csv` 与 `reports/stage3-cross-tagging-and-shortlist.md`。

### Stage 4：一手证据深度复核（防“风格伪装误杀”原则）
- 对 Stage 3 浮现的最高优先级未充分核查节点进行一手公开档案核验（官方论文页/PDF、个人主页/Wayback、公司/专利记录、生年与时间线）。
- **严格遵守本仓库修正后的证据口径**：
  - 事实与推理分离，未核实绝不写成事实，绝不下身份定论；
  - **只用物理时间线冲突与能力上限做硬排除**；表层文风（如双空格、英美拼写）或开源代码格式差异**只作加分参考，不作一票否决**，防止误杀可能实施主动风格伪装的真实对象。
- 输出：`reports/stage4-dossier-verification.md`。
