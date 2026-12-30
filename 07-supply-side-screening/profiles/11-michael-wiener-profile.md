# 候选人全景档案 #11：Michael J. Wiener

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/11-michael-wiener-profile.md)  
> **建档日期**：2026-12-29（**2026-12-30 专项深挖增补**，详见 [`wiener-deep-osint-vs-satoshi.md`](../reports/wiener-deep-osint-vs-satoshi.md)）  
> **样本来源**：供给侧 Stage 1–4 工业界密码学池 → Stage 4 Tier A → Tier A 10 人一手取证深审新晋 **Group 1B**  
> **一手存证清单**：[`provenance_manifest_tier_a.json`](../raw/provenance_manifest_tier_a.json)、[`provenance_manifest_tier_a_supp.json`](../raw/provenance_manifest_tier_a_supp.json)、[`provenance_manifest_wiener_deep.json`](../raw/profiles/michael_wiener_deep/provenance_manifest_wiener_deep.json)（745 篇 2007–2011 博文 / 242,578 词、187 条本人实时评论回复、3 篇比特币随笔全文、RDAP 与 Windows PDF 原件）  
> **证据纪律声明**：本档案严格依据公开学术发表、USPTO 公开专利、公开个人博客 `michaeljamesonmoney.com` 及会议官方履历整理，不含任何私人地址/电话等隐私信息，**绝不构成任何中本聪身份归因**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 实证事实 | 证据来源与置信度 |
|---|---|---|
| **法定全名与笔名** | **Michael James Wiener**（学术/专利署名 `Michael J. Wiener`；个人财经博客笔名 **`Michael James`**） | Queen's Univ. / OEIS / 公开专利与博客（**极高**） |
| **推算出生年** | 约 **1963–1964 年**（1986 年获滑铁卢大学电气工程本科 B.A.Sc.） | OEIS / 滑铁卢大学履历（高 — 位于 1965–1978 核心窗偏年长临界、落入 1962–1981 缓冲窗） |
| **教育背景** | **University of Waterloo（滑铁卢大学）B.A.Sc. in Electrical Engineering (Computer Science Option), 1986**（非博士工业界顶尖密码学家！） | OEIS / 学术会议官方简介（**极高**） |
| **2008–2011 核实时区** | **加拿大安大略省渥太华（Ottawa, Canada，美东时区 UTC-5 EST / UTC-4 EDT）** | `michaeljamesonmoney.com` ISO-8601 元数据 `-05:00` / `-04:00` 及 Irdeto/Entrust 办公地（**极高**） |
| **核心任职机构** | **Bell-Northern Research / Nortel**（1986 起）→ **Entrust** 创始首批员工与 PKI 架构师 → **Cloakware / Irdeto**（2007 收购后留任渥太华白盒密码研发）→ 退休专注财经数学写作 | Queen's Univ. / USPTO 专利受让人记录（**极高**） |
| **学术与专利体量** | 密码学经典论文多篇（含 *Wiener's Attack*、*Parallel Collision Search*、*Faster Attacks on ECC*）；**约 20 项 USPTO 授权专利**；IACR ePrint 3 篇（`2003/186`、`2005/318`、`2019/298`）；曾任 **CRYPTO '99** 与 **SAC 2007** 程序委员会主席 | IACR / USPTO / DBLP（**极高**） |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

### 1. 同名人物严格消歧（Homonym Disambiguation）
在 `wiener_crossref.json`（25 条原始命中）中仅 1 条属于目标密码学家，其余多条分属 3 位完全无关的同名学者，必须严格隔离：
- **无关同名 A**：**Michael Wiener**，联合国人权高专办（UN OHCHR）宗教或信仰自由法学研究员（德国/瑞士日内瓦）；
- **无关同名 B**：**Michael C. Wiener**，美国弗吉尼亚大学生物物理与膜蛋白结构生物学教授；
- **无关同名 C**：**Michael A. Wiener**，美国口腔与公共卫生合著学者（常与 R. Constance Wiener 合著）。

### 2. 目标本人公开数字足迹盘点
- **个人博客 `michaeljamesonmoney.com`（*Michael James on Money*，2007 年创立至今）**：以化名/中间名 **`Michael James`** 持续撰写面向加拿大投资者的第一性原理金融数学、指数投资、通胀、黄金、房贷、银行费率与退休测算文章（后续亦有专门的 `Bitcoin` 标签文章）。
- **GitHub / SourceForge / X (Twitter)**：无活跃公开开源密码库维护账号或以加密资产开发为主线的社媒账号，完全符合“闭源工业界资深密码架构师（Nortel → Entrust → Cloakware/Irdeto）”的低开源曝光特征。
- **公开访谈与会议记录**：仅见于早期密码学顶会（CRYPTO '88 / '93 / '99、SAC '98 / 2007）以及后期加拿大个人理财播客/YouTube 访谈（回顾其“拥有约 20 项密码学专利的工程师”背景）。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Resume & Archives）

| 时间段 | 经核验职业与公开产出 | 证据来源 |
|---|---|---|
| **1986** | 获加拿大**滑铁卢大学（University of Waterloo）**电气工程（计算机科学方向）学士学位（`B.A.Sc.`），未攻读 Ph.D.，直接进入工业界密码研发。 | OEIS / 会议履历 |
| **1986–1994** | 任职渥太华 **Bell-Northern Research (BNR) / Northern Telecom (Nortel)** 密码学家：发表 CRYPTO '88 论文、1990 年提出著名的 **Wiener's Attack**（连分数攻破短私钥指数 RSA）、CRYPTO '93 设计百万美元级 DES 暴力破解机，获大数模乘专利 `US 5,121,431`。 | IEEE / CRYPTO / USPTO |
| **1994–2004** | 加拿大渥太华 **Entrust Technologies** 创始首批核心员工，负责设计初代企业级 **PKI（公钥基础设施）架构**；与 **Paul van Oorschot** 合著里程碑论文 ***Parallel Collision Search with Cryptanalytic Applications***（*Journal of Cryptology* 1999，涵盖哈希碰撞与椭圆曲线离散对数并行求解），与 **Robert Zuccherato** 合著 ***Faster Attacks on Elliptic Curve Cryptosystems***（SAC '98）；任 **CRYPTO '99** 程序主席。 | Queen's Univ. / J. Cryptology / USPTO `US 6,363,485` |
| **2004–2010s** | 转入渥太华软件反逆向与白盒密码先驱 **Cloakware**（2007 年被 **Irdeto** 收购），继续主导 **白盒密码（White-Box Cryptography）、软件防篡改、动态数据混淆（Dynamic Data Mangling）** 闭源 C/C++ 研发（代表专利 `US 9,698,973`）；2007 年任 **SAC 2007** 程序主席，同年创办个人财经博客 **`michaeljamesonmoney.com`**。 | Irdeto 专利 / SAC 2007 / 博客归档 |
| **2008–2010（核心重叠窗）** | **双重显性负载**：① 全职供职于 **Irdeto（原 Cloakware）渥太华**从事白盒密码与防逆向工程；② 在 `michaeljamesonmoney.com` 保持极高发文频率（仅 2009 年 11–12 月归档即含 **37 篇**、2010 年 10–12 月即含 **61 篇**，推算年发文约 **200 篇**），讨论黄金、通胀、银行、房贷与概率直觉。 | `wiener_blog_2009_archive.html` / `wiener_blog_2010_archive.html` |

---

## 四、学术发表全集、核心合作者网络与专利清单

### 1. 代表性密码学与概率论/碰撞分析文献
1. **Michael J. Wiener** (1990). *Cryptanalysis of Short RSA Secret Exponents*. IEEE Transactions on Information Theory, 36(3): 553–558.（**Wiener 攻击**原典）
2. **Michael J. Wiener** (1993). *Efficient DES Key Search*. CRYPTO '93 Rump Session / Technical Report TR-244.
3. **Paul C. van Oorschot & Michael J. Wiener** (1999). *Parallel Collision Search with Cryptanalytic Applications*. Journal of Cryptology, 12(1): 1–28.（深度概率分析：哈希碰撞期望、生日悖论扩展、椭圆曲线离散对数并行 Pollard rho 求解）
4. **Michael J. Wiener & Robert J. Zuccherato** (1998). *Faster Attacks on Elliptic Curve Cryptosystems*. SAC '98, LNCS 1556.（椭圆曲线加速攻击与自同态/等价类映射）
5. **Michael J. Wiener** (2003 / 2005 / 2019). IACR ePrint `2003/186`、`2005/318`、`2019/298`（密码学安全归约与白盒密码分析）。

### 2. 代表性 USPTO 工业界专利（约 20 项）
- **`US 5,121,431`**（Northern Telecom）：公钥密码高速大数乘法器；
- **`US 6,363,485`**（Entrust Technologies）：基于纠错/种子的安全密钥生成与存储；
- **`US 9,698,973`**（Irdeto B.V.）：*Securing accessible systems using dynamic data mangling*（面向不可信开放环境的动态数据混淆与白盒保护）。

### 3. 核心合作者网络
- **Paul C. van Oorschot**（Carleton Univ. 教授、《应用密码学手册》*Handbook of Applied Cryptography* 共同作者）、**Robert J. Zuccherato**（Entrust）、**Carlisle Adams**（Entrust / CAST 加密算法）。

---

## 五、一手文档取证：操作系统、工程工具链与文风实测

直接解析本库已存证的 `michaeljamesonmoney.com` 2009 年（479 KB）与 2010 年（695 KB）两份完整归档页面（共 **98 篇** 2009–2010 年一手博文），获得极为突出的文风与时间戳实测数据：

### 1. 句末双空格与英联邦拼写实测（全库罕见双命中！）
| 实测指标 | 2009 归档（37 篇） | 2010 归档（61 篇） | 与中本聪特征对照 |
|---|---:|---:|---|
| **句末双空格率（`<article>` 正文）** | **`85.9%`（`232 / 270`）** | **`97.6%`（`359 / 368`）** | **极高度契合**（中本聪论坛与邮件双空格率稳定在 90%–100%） |
| **英美拼写模式** | **纯正加拿大英美混拼**：实测高频使用 `behaviour`、`defence`、`honour`、`favour`、`cheque`，同时自然混用美式 `program`、`check` | 同左（2010 全年保持高度一致） | **极高度契合**（加拿大英语天然同时包含英式 `-our`/`-ce`/`cheque` 与北美 `program`） |
| **财经与数学话题词频（仅归档样本）** | `gold` (13), `inflation` (6), `bank` (6), `mortgage` (6), `probability` (2) | `bank` (22), `gold` (15), `inflation` (9), `mortgage` (3), `pension` (3) | 展现出极罕见的“资深工业界密码学家 × 长期钻研金融货币与通胀数学”双栖背景 |

### 2. 时间戳机制核查（防止误判昼夜作息！）
- 对归档中全部 `74 + 122 = 196` 条 ISO-8601 时间戳逐一解析后发现：
  - **2009 样本**：全部 `74 / 74` 均精确落在 **`00:01:00-05:00`（`05:01 UTC`）**；
  - **2010 样本**：`112 / 122` 落在 **`00:01:00-05:00`（`05:01 UTC`）** 或 **`00:01:00-04:00`（`04:01 UTC`）**，仅 10 条落在 `12:00–18:00 UTC`（对应渥太华白天 `07:00–14:00`）。
- **取证结论**：这明确证实他使用 Blogger **午夜定时发布队列（`00:01` 当地时间）**，一方面锁死了其**加拿大东部 UTC-5 / UTC-4 时区**，另一方面说明**绝不能用其博文发布时刻冒充真实熬夜作息做昼夜排除**。

### 3. 工程工具链与反逆向背景
- 从 BNR 硬件/C 密码实现、Entrust PKI 核心系统，到 Cloakware / Irdeto **C/C++ 白盒密码与软件代码混淆**，其 20 余年闭源工业界履历完全具备独立构建底层加密软件系统的能力；但未见其公开发表或主导分布式 P2P 网络 / 拜占庭容错 / 电子现金系统设计。

---

## 六、对照中本聪画像的综合客观评估

| 评估维度 | 结论 | 客观依据 |
|---|---|---|
| **硬约束 1：年代与年龄（1965–1978）** | **临界（略偏年长 1–2 岁）** | 1986 年获滑铁卢大学本科学位，推算生于约 **1963–1964 年**（2008 年约 44–45 岁，在 1962–1981 缓冲窗内） |
| **硬约束 2：时区与地理（UTC-8..UTC+0）** | **完美契合** | 长期驻留**加拿大渥太华（UTC-5 / UTC-4）**，与中本聪 `05:00–10:59 UTC` 睡眠谷底完全相容 |
| **核心能力 1：密码学 + 概率论 + 金融货币直觉** | **极高契合** | 哈希碰撞概率分析（*Parallel Collision Search*）、椭圆曲线密码分析（*Faster Attacks on ECC*）、PKI 与白盒 C/C++，叠加 2007 起持续撰写个人金融/通胀/黄金数学博客 |
| **核心能力 2：P2P 分布式网络与电子现金协议** | **缺失公开实证（主要短板）** | 公开学术与专利高度聚焦于密码分析、PKI 与白盒代码保护，未见 P2P 广播、拜占庭容错或电子现金协议研究记录 |
| **软信号（句末双空格 + 英联邦混拼）** | **全库罕见双重合** | 2009–2010 一手博文实测 **85.9%–97.6% 句末双空格** + 天然加拿大英美混拼 |
| **2008–2010 公开时间负载** | **显著软约束** | 全职 Irdeto 白盒密码研发 + 年均约 200 篇高密度理财博文写作，并行时间窗口较紧张 |

**综合定级**：**Group 1B（高契合跨学科工业界样本保留 · 2026-12-30 专项深挖补全）**。经 745 篇 2007–2011 博文（242,578 词）、187 条本人实时评论回复、3 篇比特币全文随笔及 Windows PDF 元数据深挖（详见 [`wiener-deep-osint-vs-satoshi.md`](../reports/wiener-deep-osint-vs-satoshi.md)），Wiener 进一步展现出全库罕见的正向组合：① **187 条实时回复实测 `05:00–10:59 UTC = 1.1%`（2/187）**，几乎逐小时吻合中本聪睡眠谷底；② **242,578 词零非语法双词重复 + 100% `cannot`（19:0）+ 91.0% 双空格 + 天然加拿大英美混拼**；③ **Windows PDF 实证（`Acrobat Distiller 2.1 for Windows`）**与 `leading zero bits` 碰撞搜索；④ 自述终生刻意拒绝管理岗以保自由工时与技术专注。严格按「缺公开能力实证 ≠ 无该项能力」原则，其未见公开 P2P/BFT 论文仅作信息缺口记录而非能力否决；将其继续定位于 **Group 1B** 的主要客观制约在于：① 2008–2011 每月不断更产出 18–27 篇博文 + Irdeto 全职研发的双重时间负载（仅 2011-04 降至 12 篇）；② 出生年略早于核心窗（~1963–1964）；③ 2018–2026 三篇比特币长文保持一贯的保守指数派旁观怀疑立场（软先验）。
