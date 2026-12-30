# 全库 5,669 人「缺失证据不扣分」二轮回捞重筛报告（Round 2 Rescue Screening）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/rescreen-no-missing-penalty-round2-report.md)  
> **报告日期**：2026-12-30  
> **执行脚本与结构化产物**：[`rescreen_no_missing_penalty.py`](../scripts/rescreen_no_missing_penalty.py)、[`rescreen_no_missing_penalty_summary.json`](../data/rescreen_no_missing_penalty_summary.json)、[`rescreen_no_missing_penalty_top60.csv`](../data/rescreen_no_missing_penalty_top60.csv)（全量明细：`rescreen_no_missing_penalty_full.csv`）  
> **方法论核心**：严格执行**「缺公开证据 = 0 分（绝不扣分），将其视为保留可能性」**原则——彻底取消旧版 Stage 2–4 中对 `UNKNOWN_REGION`（缺失地域标签）、`SINGLE_CHANNEL`（单一通道）、`DOMAINS <= 1`（单一学科标签）与 `SPARSE_VANISHING_1_2_WORKS`（仅 1–2 篇早期作品后消失）的隐性淘汰，只剔除**已证实的硬冲突、生物学噪声撞词与高产常青教授**，并对 4 条回捞赛道排名前列的 **14 位全新未审候选人**完成首轮 OSINT 核验。  
> **证据纪律声明**：全部数据基于本仓库已有合规公开归档与公开检索，不含任何私人隐私信息，**绝不对任何个人作出中本聪身份归因**。

---

## 一、旧筛选到底漏掉了多少「无证据但无反证」的沉默节点？

将 `stage2_filtered.csv`（4,864 行）、`phase2_expansion_pool.csv`（182 行）、`phase3_expansion_pool.csv`（364 行）与 `phase4_expansion_pool.csv`（562 行）按规范化人名合并去重后，得到 **`5,666` 名**独立人物。逐一审计旧版过滤标签发现，此前有大量人物**并非因为查出反证而被淘汰，而是纯粹因为公开资料太少而被压入底层备用池**：

| 合并池审计维度 | 人数 | 占比 / 方法论含义 |
|---|---:|---|
| **合并去重总人数** | **5,666** | 覆盖全球 13 所顶级高校、IACR 顶会、MIT 非博士论文、Putnam 与专利池 |
| **过滤生物学/医学撞词噪声** | 178 | 剔除 OpenAlex 因 `quorum` 撞出的细菌群体感应（`quorum-sensing` / `biofilm`）等非计算机论文 |
| **已证实硬冲突排除（年龄/东亚澳洲）** | **仅 6 人** | 真正有硬反证排除的极少 |
| **已深度建档/已审或知名常青教授** | 722 + 121 = **843** | 含 19 份全景档案（`#01`–`#19`）、既往审过样本及持续高产的知名高校终身教授 |
| **新口径「未被证伪的回捞幸存池」** | **4,639** | **全部未见硬反证的新增可观测沉默池** |
| — 其中：旧版被压入 `TIER3 / RESERVE / SINGLE_DOMAIN` | **4,182** | 占幸存池 **90.1%**——仅因单一学科或单一渠道就被旧漏斗搁置 |
| — 其中：旧版因 `UNKNOWN_REGION`（缺地域标签）吃亏 | **3,804** | 占幸存池 **82.0%** |
| — 其中：2007 年前仅发表 1–2 篇作品即消失 | **3,190** | 占幸存池 **68.8%**——恰是最符合“早年受训后彻底静默”特征的群体 |

---

## 二、四条「缺失不扣分」平行回捞赛道划分

为避免“单一领域但极高信号”的沉默节点被淹没，我们将 `4,639` 名回捞幸存者拆分为 4 条平行高信号赛道（缺失字段一律记 `0` 分，仅按**2007 前干净消失 + 单篇核心主题命中 + 非博士工程/专利/Putnam 正向锚点**排序）：

| 赛道编号 | 赛道定义 | 池内人数 | 核心瞄准盲区 |
|---|---|---:|---|
| **Track R1** | **电子现金 / 工作量证明 / 微支付消失节点** | **41** | 哪怕只写过 1–2 篇电子现金、PoW、盲签名或微支付论文且 `UNKNOWN_REGION` 就消失的人 |
| **Track R2** | **非博士工程学位（M.Eng. / S.B. / M.S.）消失节点** | **38** | MIT 等校写完 1 篇分布式支付/拜占庭/P2P 工程硕士论文即彻底退出学界的“Burstein 型”工程师 |
| **Track R3** | **时间戳 / Merkle / 拜占庭容错 / P2P / DHT 消失节点** | **451** | 单篇高引 P2P/BFT/DHT 核心设计者（旧漏斗因单域被压入 Reserve） |
| **Track R4** | **椭圆曲线 / 哈希 / 专利 / Putnam 数学静默节点** | **972** | UCL Louvain 椭圆曲线博士、Putnam 顶级数学竞赛得主与闭源工业界安全专利作者 |
| **Track R5** | 其余 2007 前稀疏静默储备池 | 3,137 | 留作后续泛化检索底池 |

---

## 三、首轮 14 位全新高信号回捞候选人 OSINT 核验结果

对 4 条赛道排名前列的 **14 位此前从未建档/从未审计的候选人**开展一手 OSINT 核验，将其精确分为三档：

### A 档：6 位极具价值的「全新高优先回捞发现」（此前被旧漏斗彻底漏掉！）

| 序号 | 候选人 | 所属赛道 & 旧池状态 | 经核验的核心履历与 2007–2011 去向 | 为何此前漏掉 / 新口径下为何高优先 |
|---:|---|---|---|---|
| **1** | **Ellis Y. Chi** | **Track R2**（MIT 1997 非博士，未审） | **MIT 1997 工程硕士**：同年写出 ***Clearinghouse: A Payment Framework for Distributed Object Systems*** 与 MIT/HP Labs ***Evaluation of Micropayment Schemes***（系统横评 Millicent、MicroMint、PayWord），并合持分布式数据管理专利 `US 6,202,060`；**约 1998–2001 后彻底告别学术出版 25 年！** | 仅 1–2 篇作品、缺公开 C++/社媒，旧漏斗未进深审；与 Jeffrey Burstein（`#10`）几乎完全同构的 MIT 1997–98 电子支付工程消失节点 |
| **2** | **Daniel Evans Stine** | **Track R2**（MIT 1995 非博士，未审） | **MIT EECS 1995 M.S.**（导师 Stephen A. Ward）：论文 ***Digital Signatures for a Byzantine Resilient Computer System***（数字签名 × 拜占庭容错共享内存系统架构）；**1995 年毕业后在公开学术界彻底静默近 30 年！** | 仅 1 篇硕士论文即彻底隐身，旧漏斗几乎给零关注；在「缺失不扣分」下属极高纯度零负证消失节点 |
| **3** | **Dr. Tomas Sander** | **Track R1**（`UNKNOWN_REGION`，未审） | 与 Amnon Ta-Shma 在 **CRYPTO '99** 发表里程碑论文 ***Auditable, Anonymous Electronic Cash***（**开创用 Merkle 哈希树实现公开可审计匿名电子现金！**）与 *Signature-Free E-Cash*；曾任硅谷 **Intertrust STAR Lab** 研究员，随后于 **HP Labs（新泽西普林斯顿，美东 UTC-5）任职 14 年（完全覆盖 2007–2010 核心窗）**，极低社媒暴露。 | 旧池中 `region_class = UNKNOWN_REGION` 且 2000 后转向企业实验室，未被纳入前两波；具备“哈希树可审计电子现金 + 美东 UTC-5 + 14 年闭源企业实验室”极强组合 |
| **4** | **Dr. Mathieu Ciet** | **Track R4**（旧 `P4_TIER2` / `UNKNOWN_REGION`） | **比利时 UCL Louvain 2003 博士**（**与比特币白皮书冷门文献 `[5]` 属同一个 UCL Crypto Group 实验室！**），博士论文专攻 **椭圆曲线密码高效安全算术**（*Aspects of fast and secure arithmetics for elliptic curve cryptography*）→ **Gemplus / Gemalto** 智能卡与侧信道防攻击 → 移居美国加入 **Apple Inc.（硅谷库比蒂诺，美西 UTC-8）** 从事核心系统安全与**白盒密码**研发！ | 旧池缺地域且仅 2003–2004 留有少量论文；同时命中 **UCL Louvain 实验室 + 椭圆曲线算术专家 + 闭源白盒安全 + 美西 UTC-8**（软张力：法国/比利时法语母语背景待验） |
| **5** | **Reuben Marbell Sterling** | **Track R2**（MIT 2006 M.Eng.，未审） | **MIT EECS 2006 M.Eng.**：论文 ***A Synchronous Communication System for a Software-Based Byzantine Fault Tolerant Computer***（用普通商用硬件 COTS + 点对点网络重构拜占庭容错系统与时钟同步）；**2006 年后在学术界完全消失**。 | 仅 1 篇非博士工程硕士论文，缺后期公开代码与社媒；零实证反证（仅出生年推算偏年轻约 ~1981–83 边缘） |
| **6** | **Thomas J. (T. J.) Giuli** | **Track R3**（Stanford 2005，未审） | **Stanford CS** 核心系统研究者：**LOCKSS**（点对点防消耗攻击/抗 Sybil 长期数字保存系统，SOSP '03 / USENIX '05 / ACM TOCS '05，282 引）核心作者，兼著 ***2 P2P Or Not 2 P2P?***；2006–2007 年后逐步淡出高校学术出版。 | 旧池因 `UNKNOWN_REGION` 未进深审；美西 UTC-8 + P2P 抗攻击/共识防御实战功底极深 |

### B 档：4 位有明确软张力但仍值得留档的「次级回捞观察节点」

| 序号 | 候选人 | 所属赛道 | 核心发现与软张力 |
|---:|---|---|---|
| **7** | **Dr. Mårten Trolin** | Track R1 | 瑞典 **KTH** 2006 年 12 月博士（论文 ***Electronic Cash and Hierarchical Group Signatures***，另著 *A Universally Composable Scheme for Electronic Cash*），**2007 年正好离开学界！** 主要约束：瑞典 **UTC+1** 时区与瑞典语母语（与 Markus Stadler `#13` 同属欧洲电子现金消失节点标杆）。 |
| **8** | **Petar Maymounkov** | Track R3 | **NYU 2002 Kademlia P2P DHT 共同发明人**（3,565 引，旧漏斗因单域被压入 `P4_TIER3`！）。核明 2006–2011 正在 **MIT CSAIL（UTC-5）** 攻读概率/图论/分布式博士（2010 发表 *Blendenpik*），后入 Google / Amazon / Protocol Labs；软张力为保加利亚背景及后期高活跃 Go 开源开发者人格。 |
| **9** | **Michael Abd-El-Malek** | Track R3 | **CMU 2005 Q/U 拜占庭容错协议第一作者**（511 引）。核明 2006–2010 仍在 CMU 攻读 ECE 博士（2010-05 毕业），期间公开维护 Q/U 1.3 代码库并答疑，公开可见度略高于典型隐身节点。 |
| **10** | **Aaron F. Archer** | Track R4 | **Putnam 1995 Top ~25** + Cornell 2004 运筹/机制设计博士（导师 Éva Tardos）。核明 2004–2013 任职 **AT&T Shannon Labs（新泽西 UTC-5）**，2008 年发表机制设计论文 *Truthful germs are contagious*，后入 Google NYC；极强数学+博弈论但缺公开密码学/电子现金记录（新口径记 0 分不扣）。 |

### C 档：4 位经首轮 OSINT 迅速澄清/消歧的对照样本（防止假阳性）

| 候选人 | 核验结论 | 客观依据 |
|---|---|---|
| **Fabien Coelho** | **排除（法国常青高校教授）** | 虽在 2005/2008 发表 Merkle 树 Proof-of-Work 论文，实为法国 **Mines ParisTech（UTC+1）** 终身教授/CRI 副主任，2017 年仍在法任教发表 *Itsuku* PoW |
| **Yacov Yacobi** | **排除（年代明显偏早）** | Microsoft Research 资深电子现金密码学家，但早在 1980 年代初即已在 Technion/Bellcore 活跃，推算生于 1950s，远早于 1965–1978 窗 |
| **Jeffrey Steven Cohen** | **偏年轻边缘（~1983–84 生）** | MIT 2007 M.Eng. 论文 *FlowerPot: an anonymous BitTorrent client*，2008 年仅约 23–25 岁 |
| **David Margrave & Eric M. Smith** | **元数据误挂/同名消歧修正** | 核明 *Probabilistic Escrow* 实为 Jarecki & Shmatikov 所著（非 Margrave）；*Statistical theory of the continuous double auction* 作者 Eric Smith 系圣塔菲研究所物理学家，与 Putnam 1994 同名学生为两人 |

---

## 四、二轮回捞的方法论验证与后续建议

本轮「缺失证据不扣分」全池重筛有力证明了这一范式切换的巨大实战价值：
1. **旧漏斗的“单域/缺地域”一刀切确实漏掉了顶级样本**：仅仅解除对 `UNKNOWN_REGION`、单一学科与 1–2 篇作品的惩罚，就立即从 4,639 名幸存者中挖出了 **Ellis Y. Chi**（MIT 1997 微支付评估与分布式支付框架）、**Daniel Evans Stine**（MIT 1995 数字签名+拜占庭容错、失联 30 年）、**Dr. Tomas Sander**（CRYPTO '99 Merkle 哈希树可审计电子现金 + HP Labs 普林斯顿 UTC-5）以及 **Dr. Mathieu Ciet**（比利时 UCL Louvain 2003 椭圆曲线博士 → Apple Cupertino UTC-8）等一批此前从未进入任何媒体或旧榜单视野的高契合节点。
2. **建议下一步动作**：可将上述 **A 档 6 位新发现（尤其是 `Ellis Y. Chi`、`Daniel Evans Stine`、`Dr. Tomas Sander`、`Dr. Mathieu Ciet`）** 纳入第三波一手 PDF / Wayback / 文风深审与全景建档（`#20`–`#25`），同时继续下探 `rescreen_no_missing_penalty_top60.csv` 中尚未核验的 MIT/Cambridge/Berkeley 非博士工程与 Putnam 静默样本。
