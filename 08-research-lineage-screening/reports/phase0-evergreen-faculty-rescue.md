# Phase 0 报告：对 `07` 轮次误剔除 386 位“活跃学者/长青教职”的 V4 回捞与学术休假静默窗（2007–2010 Lull）重筛

> **研究定位与合规声明**：本报告属于 V4 科研谱系排查漏斗（[`methodology-and-plan.md`](../methodology-and-plan.md)）的第 0 阶段。所有数据均源自公开学术目录（`07-supply-side-screening/data/rescreen_v2_full_pool.csv` 与 OpenAlex 公开作者年表接口），不包含任何非公开个人信息。本报告**不对任何真实个人作出中本聪身份认定**，仅进行学术谱系特征、时间窗与公开工程痕迹的客观统计复盘。

---

## 1. 回捞背景：为什么旧 `07` 方案会系统性误伤“高校教授 + 科研院所科学家”？

在 `07-supply-side-screening` 的第三轮筛选中，筛选器曾假定“中本聪必在 2006–2008 年间从学术界彻底断档消失”，因此直接将 `rescreen_v2_full_pool.csv` 中的 **386 个高产/活跃学者节点**一次性丢弃，包括：
- `FAMOUS_FACULTY_OR_CELEB`：**254 人**
- `PROLIFIC_CONTROL`：**132 人**

然而，我们在随后完成的全栈 6 子系统同期源码横向审计（`03-technical-and-engineering/full-stack-comparative-engineering-audit.md`）中得出了决定性的贝叶斯画像更新：
- 广义「博士/科研训练谱系」（非典型 Windows 教职 28% + 企业/国家实验室研究员 26% + 博士背景独立研究者 22% + 传统 CS 教授 12%）合计占 **~88%**；
- 在高校终身教职或企业/国家实验室（如 Microsoft Research、AT&T Labs、IBM Research、HP Labs、NIST）环境中，一位学者完全无需在 2006–2008 年“从学术界彻底消失”，而只需在 **2007–2010 年出现一次显著的学术休假 / 转组 / 产出低谷（Publication Lull）**，即可在业余或相对独立的科研时间内完成比特币 v0.1.0（~14,000 行原型 C++ 代码）。

因此，Phase 0 的核心目标是在进入新池扩容（Phase 1）之前，先用可复现脚本 [`phase0_rescue_386.py`](../scripts/phase0_rescue_386.py) 对这 386 名被误伤节点进行精细清洗与 2007–2010 Lull 量化测算。

---

## 2. 执行方法与漏斗统计

执行脚本：[`08-research-lineage-screening/scripts/phase0_rescue_386.py`](../scripts/phase0_rescue_386.py)  
原始输出：
- 全量回捞表：[`08-research-lineage-screening/data/phase0_rescued_386.csv`](../data/phase0_rescued_386.csv)
- 汇总统计 JSON：[`08-research-lineage-screening/data/phase0_summary.json`](../data/phase0_summary.json)
- OpenAlex 原始缓存：[`08-research-lineage-screening/raw/phase0_openalex_authors.json`](../raw/phase0_openalex_authors.json)

### 2.1 关键指标与“无缺失惩罚”原则

- **学术休假低谷指数（Lull Index）**：
  $$\text{Lull}_{07\text{--}10} = 1 - \frac{W_{2007\text{--}2010} / 4}{\max\bigl(W_{2002\text{--}2006}/5,\; W_{2011\text{--}2015}/5,\; 0.5\bigr)}$$
  - 强低谷（`strong_lull_07_10`）：$W_{02\text{--}06} \ge 3$ 且 $W_{07\text{--}10} \le 4$ 且 $\text{Lull} \ge 0.55$；
  - 中等低谷（`mod_lull_07_10`）：$W_{02\text{--}06} \ge 3$ 且 $W_{07\text{--}10} \le 8$ 且 $\text{Lull} \ge 0.40$；
  - 缺失 OpenAlex 年度计数时严格执行**不扣分（`0` 分）**原则，仅在后续 Phase 2/3 通过 Crossref 补充或人工查证。

### 2.2 Phase 0 清洗结果总览

| 阶段 | 人数 | 说明 |
|---|---:|---|
| 输入集合（`07` 丢弃桶） | **386** | `FAMOUS_FACULTY_OR_CELEB` (254) + `PROLIFIC_CONTROL` (132) |
| 剔除无争议顶流名人/图灵奖/密码学鼻祖 | **83** | 如 Mihir Bellare, Dan Boneh, Leslie Lamport, Adi Shamir, Bruce Schneier, Cynthia Dwork（部分变体在 Phase 2 进一步对齐去重）等 |
| 非名人长青教职/研究员回捞查询 | **299** | 全部进入 Phase 0 评分并并入 Phase 2 联合池 |
| 西方/未知地域留存 | **299** | 无明显非西方硬冲突节点被误丢 |
| 检出 2007–2010 强低谷（`strong_lull`） | **1** | Neil Daswani (`lull=0.712`, 02–06: 13 篇 → 07–10: 3 篇) |
| 检出 2007–2010 中等低谷（`mod_lull`） | **2** | Ilya Mironov (`lull=0.485`, MSR 2005–2014), Fabien Coelho (`lull=0.750`, 02–06: 9 → 07–10: 5 → 11–15: 25) |

> **工程注记**：OpenAlex 在批量请求后期触发了 IP 级 `HTTP 429` 限流，导致部分学者（如 Breno de Medeiros, George Danezis, Steven J. Murdoch, Hovav Shacham 等）在 Phase 0 标记为 `no_oa_counts`。所有这些节点均按“缺失不扣分”完整保留，并在 Phase 2 中统一通过 Crossref 精确年度直方图（`facet=published:*`）补齐。

---

## 3. Phase 0 Top 15 回捞高亮节点（进入 Phase 2 联合重排）

| 排名 | 姓名 | 原丢弃桶 | Phase 0 分 | 地域/国家 | 02–06 / 07–10 / 11–15 | Lull 指数 | 核心机构（公开记录） | 关键研究交叉点 |
|---:|---|---|---:|---|---|---:|---|---|
| 1 | **Ilya Mironov** | FAMOUS_FACULTY | **84** | PRIMARY_WEST (`IL;US`) | `15 / 7 / 17` | **0.485** | Microsoft Research Silicon Valley (2005–2014), Google, Meta | P2P 激励机制（*Incentives for sharing in peer-to-peer networks*）、RC4 随机洗牌、流密码与 NTRU 密码分析 |
| 2 | **Yih-Farn Chen** | FAMOUS_FACULTY | **74** | PRIMARY_WEST (`US`) | `8 / 12 / 10` | -0.500 | AT&T Labs Research (1990–2021) | *WhoPay: a Scalable and Anonymous Payment System for Peer-to-Peer Environments* |
| 3 | **Neil Daswani** | PROLIFIC_CONTROL | **62** | PRIMARY_WEST (`US`) | `13 / 3 / 1` | **0.712** | Stanford PhD (2005), Google (2007), Twitter | *Denial-of-Service Attacks and Commerce Infrastructure in P2P Networks*；07–10 显著学术低谷 |
| 4 | **Avishai Wool** | FAMOUS_FACULTY | **62** | PRIMARY_WEST (`FR;IL;US`) | `35 / 14 / 18` | 0.500 | Bell/AT&T Labs, Tel Aviv Univ. | Byzantine Quorum Systems、一次性签名、智能卡安全 |
| 5 | **Vwani P. Roychowdhury** | FAMOUS_FACULTY | **56** | PRIMARY_WEST (`US`) | `60 / 41 / 16` | 0.146 | UCLA, AT&T Bell Labs | P2P DHT 随机结构、博弈与拍卖机制（07–10 极高产 41 篇，带宽冲突偏高） |
| 6 | **Daniele Micciancio** | FAMOUS_FACULTY | **54** | PRIMARY_WEST (`US`) | `48 / 22 / 19` | 0.427 | UCSD, IBM Research | 抗碰撞增量哈希、格密码学（07–10 较忙，22 篇） |
| 7 | **Erez Petrank** | FAMOUS_FACULTY | **54** | PRIMARY_WEST (`IL;US`) | `32 / 18 / 37` | 0.392 | Microsoft (2007–2008), Technion | 并发零知识证明、身份托管、实时 MAC |
| 8 | **Mema Roussopoulos** | FAMOUS_FACULTY | **54** | PRIMARY_WEST (`GR;US`) | `27 / 14 / 20` | 0.352 | Harvard (2003–2009), AT&T, Univ. of Athens | LOCKSS P2P 数字保存与抗损耗投票防御 |
| 9 | **John Kelsey** | FAMOUS_FACULTY | **50** | PRIMARY_WEST (`US;BE`) | `6 / 11 / 10` | -0.375 | NIST (2005–), KU Leuven | SHA/哈希函数原像与 Nostradamus 攻击、Twofish、Yarrow/Fortuna PRNG |
| 10 | **Marc Rennhard** | PROLIFIC_CONTROL | **50** | PRIMARY_WEST (`CH;GB`) | `13 / 10 / 5` | 0.038 | ETH Zürich PhD (2004), ZHAW | *MorphMix: peer-to-peer based anonymous Internet usage with collusion detection* |
| 11 | **Fabien Coelho** | FAMOUS_FACULTY | **46** | EUROPE_OR_WEST (`FR`) | `9 / 5 / 25` | **0.750** | École des Mines de Paris (1994–2024) | 2005–2007 直接发表基于 Merkle Tree 的 Proof-of-Work 协议与内存受限 PoW，且 07–10 出现 `0.75` 低谷 |
| 12 | **Yacov Yacobi** | FAMOUS_FACULTY | **46** | PRIMARY_WEST (`US;GB;IL`) | `9 / 17 / 0` | -1.361 | Microsoft Research (1996–2009), MSR UK (2004) | *Risk Management For E-Cash Systems With Partial Real-Time Audit*（2010 后彻底淡出） |
| 13 | **David S. H. Rosenthal** | FAMOUS_FACULTY | **42** | PRIMARY_WEST (`US`) | `30 / 9 / 12` | 0.625 | LOCKSS / Stanford / CUNY（同名混合需复核） | LOCKSS P2P 数字保存与采样投票 |
| 14 | **Yannis Bakos** | FAMOUS_FACULTY | **42** | PRIMARY_WEST (`US`) | `3 / 4 / 2` | -0.667 | NYU Stern | 微支付系统经济学（纯经管背景，工程属性偏弱） |
| 15 | **Breno de Medeiros** | PROLIFIC_CONTROL | **46** | UNKNOWN | `no_oa_counts` | — | Florida State / Google（待 Phase 2/3 核实） | 群签名、变色龙哈希、密钥暴露问题 |

---

## 4. Phase 0 阶段性发现与向 Phase 1/2 的衔接

1. **验证了 V4 回捞机制的必要性**：仅在原本被直接丢弃的 386 人中，就立即浮现出 **Ilya Mironov**（Microsoft Research Silicon Valley 2005–2014，横跨密码分析 + P2P 激励机制 + `lull=0.485`）、**Neil Daswani**（Stanford P2P 商业基础设施与 DoS 防御博士，`lull=0.712`）、**Fabien Coelho**（2005–2007 专攻 Merkle Tree PoW，且出现 `0.750` 论文低谷）、**Yacov Yacobi**（MSR 电子现金风控专家，2009 后从学界淡出）等极具价值的回捞样本。
2. **明确了 Phase 0 的局限**：这 386 人仍全部受限于旧 `07` 池的原始采样范围（以 IACR ePrint 和少数高校博士论文为主），尚未覆盖企业/国家实验室大规模技术报告库（MSR UK/Redmond、HP Labs、IBM Research、Bell/AT&T Labs、PARC、SRI、MITRE、Sandia）以及英国/北美应用安全重镇（RHUL、Bristol、Waterloo、Purdue、JHU、Imperial、Edinburgh 等）。
3. **下一步流向**：这 299 名非顶流回捞学者全部注入 Phase 2 联合候选池，与 Phase 1 四大全新通道（企业/国家实验室 + 英国/北美应用安全重镇 + BFT/安全顶会 + 高命中定向关键词/arXiv）的数千名净新增研究者接受完全对称的 V4 双峰工程评分与 Crossref 精确时间线审计。
