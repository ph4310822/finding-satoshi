# Stage 2 报告：硬字段过滤、年龄/地域锚定与「学术消失节点」分层

> **日期**：2026-12-29  
> **状态**：已完成  
> **执行脚本**：[stage2_filter.py](../scripts/stage2_filter.py)  
> **结构化产物**：[stage2_summary.json](../data/stage2_summary.json)、[stage2_filtered.csv](../data/stage2_filtered.csv)、[stage2_filtered.json](../data/stage2_filtered.json)

---

## 1. 过滤原则（遵循修正后的方法论边界）

依据本仓库主综合文档 [satoshi-confidence-synthesis-and-pool-estimation.md](../../01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md) 的方法论修正，Stage 2 仅使用**难以伪造的硬字段与结构性特征**进行分层，绝不以表层写作风格或代码命名习惯做硬排除：

1. **出生年代 / 活跃窗**：核心目标出生区间 `1965–1978`（缓冲带 `1962–1981`）；有 Library of Congress 权威出生年或 Putnam 本科年份者直接强锚定，其余以首篇 2008 年前记录作为代理窗。
2. **地域 / 时区**：显式确认北美/西欧高校与研究机构者标记 `VERIFIED_WEST`（996 人）；明确仅归属东亚/澳新机构者标记 `EXCLUDED_REGION`（4 人）；元数据未携带机构者保留为 `UNKNOWN_REGION`（3,864 人），留待 Stage 3 联网核查。
3. **「高曝光终身教授」与「学术消失/工程盲区节点」剥离**：
   - 已有极高学术产出（仅 2008 年前 ePrint ≥ 8 篇或总作品 ≥ 10 篇）或属于著名公开密码学家/公众人物者（177 人）划入 `CONTROL_ACADEMIC_OR_PUBLIC` 对照组（不删除，留作方法校准）。
   - 重点把**跨通道低曝光节点（Tier 1）**、**MIT 非博士工程硕本论文盲区（Tier 2A）**与**直接引用 Haber–Stornetta/Merkle 或三域跨学科的低产出节点（Tier 2B）**剥离出来。

---

## 2. Stage 2 分层漏斗统计（4,864 → 核心优先池 444 人 / 净新增 398 人）

| Stage 2 层级 | 总人数 | 其中本仓库**净新增**人数 | 定义与战略定位 |
|---|---:|---:|---|
| **`TIER_1_MULTI_CHANNEL_VANISHING`** | **137** | **92** | 命中 ≥ 2 个独立宏观通道（如 `Putnam ∩ Crypto/arXiv`、`Citation ∩ MIT/Crypto/arXiv`）且非高产终身教授 / 著名公众人物 |
| **`TIER_2A_MIT_ENG_MASTERS_BLINDSPOT`** | **45** | **45** | MIT `S.B.` / `M.Eng.` / `S.M.` 非 PhD 工程学位论文（电子现金、微支付、P2P、Byzantine、匿名系统），**100% 为既有 11 校 PhD 审计漏网盲区** |
| **`TIER_2B_INTERDISCIPLINARY_VANISHING`** | **262** | **261** | 单通道但直接引用 Haber–Stornetta/Merkle 且跨 ≥ 2 学科且作品 ≤ 4 篇，或单通道跨 ≥ 3 学科（密码+货币+概率+系统）的低曝光作者 |
| `TIER_3_BROAD_RESERVE` | 4,237 | 3,796 | 单通道在窗储备池（含未交叉命中其他通道的 Putnam 本科生与单篇 ePrint/arXiv 作者） |
| `CONTROL_ACADEMIC_OR_PUBLIC` | 177 | 156 | 著名公开密码学家与高产教授对照组（验证通道召回率） |
| `EXCLUDED_REGION` | 4 | 4 | 仅归属东亚/澳新机构者 |
| `EXCLUDED_AGE_OR_SENIOR` | 2 | 2 | 权威出生年明确落出 `1962–1981` 缓冲带者 |
| **合计** | **4,864** | **4,356** | **核心优先池（Tier 1 + 2A + 2B）= 444 人（净新增 398 人）** |

---

## 3. 方法论有效性验证：Putnam × 密码/系统/arXiv 交集实测

把「本科数学竞赛顶尖榜单（Putnam 1985–1988, 1994–2000）」与「密码学 / arXiv / 博士库」做冷交集，全库仅产生 **10 名精准交集人物**，其中 4 位为密码学与计算经济学界顶级已知人物（校准验证该通道极高纯度），6 位为进入 Tier 1 的非高产/净新增候选：

| 姓名 | Putnam 年份与推算出生窗 | 交叉命中的其他通道 | 代表作品（≤ 2008） | Stage 2 归类 |
|---|---|---|---|---|
| **Ian A. Goldberg** | 1994 Waterloo（1972–1977） | `CH2_CryptoVenue` + `CH3_11Univ_PhD` | Berkeley PhD (2000) 匿名通信 / 私有凭证 / Cypherpunk | 对照组（已核） |
| **Daniel J. Bernstein** | 1986–1988（1966–1970） | `CH2_CryptoVenue` | Curve25519 / 椭圆曲线快速运算 / qmail | 对照组 |
| **Yevgeniy Dodis** | 1994 NYU（1973–1977） | `CH2_CryptoVenue` + `CH3_11Univ_PhD` | NYU PhD (2000) 随机性与安全协议 | 对照组（已核） |
| **Robert D. Kleinberg** | 1994 Cornell（1974–1977） | `CH5_arXiv` | *Algorithmic Pricing via Virtual Valuations* | 对照组 |
| **David Y. Jao** | 1995–1997 MIT（1975–1978） | `CH2_CryptoVenue` + `CH5_arXiv` | 椭圆曲线离散对数随机可约性（2004） | **Tier 1 净新增** |
| **Eric H. Kuo** | 1995–1997 MIT（1976–1978） | `CH2_CryptoVenue` | *Small Odd Prime Field Multivariate PKCs* (2008) | **Tier 1 净新增** |
| **Hoeteck Wee** | 1998–2000 MIT（1978–1981） | `CH2_CryptoVenue` | *On Obfuscating Point Functions* (2005) | **Tier 1 净新增** |
| **Eric M. Smith** | 1994（1972–1977） | `CH5_arXiv` | *Statistical theory of the continuous double auction* (2002) | **Tier 1 净新增**（需核是否同名） |
| **David R. Steinsaltz** | 1985 Yale（1964–1968） | `CH5_arXiv` | 随机过程 / 概率论预印本 | **Tier 1 净新增** |
| **George J. Lee** | 1999–2000 MIT（1978–1983） | `CH3_11Univ_PhD` | MIT PhD (2007) CAPRI 分布式架构 | **Tier 1（已在库）** |

> **关键发现**：无需任何主观猜测，仅用「Putnam 本科榜单 ∩ 2008 年前密码/arXiv」就自动抓出了 **Ian Goldberg** 和 **Daniel J. Bernstein** 两位最典型的密码朋克级数学+系统大神——这证明供给侧上游通道的设计完全命中真实人才分布。

---

## 4. Tier 1 与 Tier 2A 重点净新增发现摘录

### 4.1 Tier 1 净新增 Top 15（跨多通道 + 非高产学界人物）

| 排名 | 姓名 | Stage 2 分数 | 命中通道 | 出生年 / 区间 | 活跃年窗 | 关键代表作（≤ 2008） |
|---:|---|---:|---|---|---|---|
| 1 | **Moses Liskov** | 138.0 | Citation + CryptoVenue + MIT | **1975** (LC) | 2001–2007 | *Amortized E-cash*（命中全部 4 域：密码+货币+概率+系统） |
| 2 | **Zulfikar Amin Ramzan** | 127.0 | Citation + CryptoVenue + MIT | **1975** (LC) | 1999–2006 | *Group blind digital signatures: theory and applications* |
| 3 | **David Y. Jao** | 93.0 | Putnam + CryptoVenue + arXiv | **1975–1978** | 1995–2004 | *Do All Elliptic Curves of the Same Order Have the Same...* |
| 4 | **Dilsun Kaynar** | 91.0 | Citation + CryptoVenue | 待核 | 2005–2008 | *Using Probabilistic I/O Automata to Analyze an Oblivious Transfer...* |
| 5 | **Ling Cheung** | 91.0 | Citation + CryptoVenue | 待核 | 2005–2008 | 同上（概率 I/O 自动机 + 密码协议 + 引用种子） |
| 6 | **Olivier Pereira** | 91.0 | Citation + CryptoVenue | 待核 | 2005–2008 | 同上（Louvain 密码学与安全投票/时间戳） |
| 7 | **Yacov Yacobi** | 80.0 | Citation + CryptoVenue | 待核 | 1999–2002 | *Risk Management For E-Cash Systems With Partial Real-Time...* |
| 8 | **Bogdan Carbunar** | 80.0 | Citation + CryptoVenue | 待核 | 2007 | *Verifiable Credit Based Transfers In Wireless Ad Hoc Networks* / *Conditional E-Cash* |
| 9 | **Venu Vasudevan** | 80.0 | Citation + CryptoVenue | 待核 | 2007 | *Verifiable Credit Based Transfers In Wireless Ad Hoc Networks* |
| 10 | **Eric M. Smith** | 78.0 | Putnam + arXiv | **1972–1977** | 1994–2002 | *Statistical theory of the continuous double auction*（需核同人） |
| 11 | **Victor Marius Costan** | 78.0 | Citation + MIT | 待核 | 2008 | *The Trusted Execution Module* |
| 12 | **Eric H. Kuo** | 76.0 | Putnam + CryptoVenue | **1976–1978** | 1995–2008 | *Small Odd Prime Field Multivariate PKCs* |
| 13 | **Radu Sion** | 76.0 | Citation + CryptoVenue | 待核 | 2007–2008 | *Conditional E-Cash* |
| 14 | **Bryan Ford** | 75.0 | MIT + arXiv | **1973** (LC) | 2006–2008 | *Peer-to-Peer Communication Across Network Address Translators* |
| 15 | **Sattam S. Al-Riyami** | 71.0 | Citation + CryptoVenue | 待核 | 2002–2003 | *Renewing Cryptographic Timestamps*（2003 年后学术消失） |

（此外，Tier 1 净新增还包含 **Stuart G. Stubblebine**、**Michael J. Wiener**、**Gerrit Bleumer**、**Aleksandr Yampolskiy**、**Chris Crutchfield**、**David Andrew Schultz**、**David S. H. Rosenthal** 等高信号工业界/低曝光节点，全部收录于 [stage2_filtered.csv](../data/stage2_filtered.csv)。）

### 4.2 Tier 2A 重点净新增：MIT `S.B.` / `M.Eng.` / `S.M.` 工程学位盲区（45 人中的高相关代表）

这一层直接打破了此前「只查 PhD」的结构性盲区——其中多位在 1997–2007 年完成电子现金、微支付、P2P DHT 或拜占庭容错工程实现后即离开学界，且 MIT DSpace 自带 **Library of Congress 精确出生年**：

| 姓名 | 学位 / 年份 | LC 精确出生年 | 论文题目（MIT DSpace 原始记录） |
|---|---|---|---|
| **Jeffrey Burstein** | `M.Eng.` (1998) | **1975** | *An implementation of MicroMint*（Rivest–Shamir 哈希碰撞电子币工程实现） |
| **William Robert Schneider** | `S.B./M.Eng.` (1999) | **1976** | *Enforcing honest bahavior in agent economics* |
| **Shih-Yu Wang** | `S.B./M.Eng.` (1999) | **1976** | *Automating the United States payment system* |
| **Todd C. Parnell** | `S.B./M.Eng.` (1999) | **1977** | *Anonymous authentication of membership in dynamic groups* |
| **Zheng Yang** | `S.M.` (1999) | **1973** | *Using a Byzantine-fault-tolerant algorithm to provide a secure DNS* |
| **Frank Dabek** | `M.Eng.` (2001) | **1977** | *A cooperative file system*（Chord / CFS P2P 系统） |
| **Xavier F. Brucker** | `S.M.` (2002) | **1976** | *Primitive-based payment systems for flexible value transfer...* |
| **Josh Cates** | `M.Eng.` (2003) | **1977** | *Robust and efficient data management for a distributed hash table* |
| **Dion M. Edge** | `S.M.` (2004) | **1975** | *Architecture and optimization for a peer-to-peer content management...* |
| **Ariel Lauren Rideout** | `M.Eng.` (2005) | 待核 | *An email spam filtering proxy using secure authentication and micro-payments* |
| **Reuben Marbell Sterling** | `M.Eng.` (2006) | 待核 | *A synchronous communication system for a software-based Byzantine fault-tolerant...* |
| **Binh D. Vo** | `M.Eng.` (2007) | 待核 | *A fair payment system with online anonymous transfer* |
| **Jeffrey Steven Cohen** | `M.Eng.` (2007) | 待核 | *Information Slicing: Anonymity Using Unreliable Overlays* |
| **Ellis Y. Chi** | `M.Eng.` (1997) | 待核 | *Clearninghouse--a payment framework for distributed object systems* |
| **Mark A. Herschberg** | `M.Eng.` (1997) | 待核 | *Secure electronic voting over the World Wide Web* |

---

## 5. 下一步（进入 Stage 3）

Stage 3 将从 Tier 1 / Tier 2A / Tier 2B 中选取 **30–36 名最高信号的净新增候选人**，通过公开履历、专利/开源代码与工业界轨迹做跨维度交叉打标（**工业界闭源背景、C++/Windows 工程能力、真实时区/出生年确认、2007–2011 公开活跃度缺口、以及是否触碰物理/时间线硬排除**），产出可进入 Stage 4 深度一手档案核验的精炼短名单。
