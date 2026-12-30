# 候选人全景档案 #12：Michael Harkavy

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/12-michael-harkavy-profile.md)  
> **建档日期**：2026-12-29（**2026-12-30 专项深挖增补**，详见 [`harkavy-deep-osint-vs-satoshi.md`](../reports/harkavy-deep-osint-vs-satoshi.md)）  
> **样本来源**：Phase 3 上游扩容（CMU）→ Phase 3 Tier S 4 人一手深审新晋 **Group 1B**  
> **一手存证清单**：[`provenance_manifest_phase3_tier_s.json`](../raw/provenance_manifest_phase3_tier_s.json)、[`provenance_manifest_harkavy_deep.json`](../raw/profiles/michael_harkavy_deep/provenance_manifest_harkavy_deep.json)（含 Wayback `cs.berkeley.edu/~harkavy` 54 条 CDX 考古、USENIX EC '96 索引原件、`harkavy.com` RDAP 与 14 页原件审计）  
> **证据纪律声明**：本档案严格依据公开 USENIX 论文原件、OpenAlex、Crossref 与 IACR ePrint 公开记录整理，不含任何私人地址/电话等隐私信息，**绝不构成任何中本聪身份归因**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 实证事实 | 证据来源与置信度 |
|---|---|---|
| **法定全名与学术账号** | **Michael Harkavy**（CMU 学术邮箱 **`bif@cs.cmu.edu`**；OpenAlex 偶有拼写误差 `Michael Hakavy`） | `harkavy_ec98_auctions.pdf` 第 2 页（**极高**） |
| **推算出生年** | 约 **1972–1976 年**（1996–1998 年任 CMU 计算机科学系研究生，1998 年获 USENIX 最佳学生论文奖） | USENIX EC '96 / '98 归档（高 — 位于 1965–1978 核心窗正中） |
| **院校与迁移轨迹** | **Carnegie Mellon University (CMU)** CS 系 → **1998 年 9 月 1 日随导师 J. D. Tygar 迁至 University of California, Berkeley（加州大学伯克利分校计算机科学系）** | `harkavy_ec98_auctions.pdf` 第 2 页脚注（**极高**） |
| **核实时区轨迹** | **美东 UTC-5（CMU, 1996–1998-08）→ 美西 UTC-8（UC Berkeley, 1998-09 起）**；1999 后闭源去向未公开 | `harkavy_ec98_auctions.pdf` 第 2 页（高） |
| **导师与核心合作者** | **J. D. (Doug) Tygar**（NetBill / 电子支付安全泰斗）、**Dr. Bennet S. Yee**（本库 Tier S #02）、**L. Jean Camp**、**Hiroaki Kikuchi** | USENIX EC '96 / '98 原件（**极高**） |
| **1999 后公开学术产出** | **0 篇**（IACR ePrint = `0`、Crossref = `0`、OpenAlex 1999 后 = `0`；**彻底学术蒸发 27 年**） | `harkavy_cr.json` / `harkavy_eprint.html`（**极高**） |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

### 1. 同名人物严格消歧（Homonym Disambiguation）
- **无关同名 A（高频混淆源）**：**Michael David Harkavy**，长期任 **Warner Bros. Entertainment** 全球出版/音乐/互动娱乐高管，并撰写《*101 Careers*》等职场指南及主编百科全书——与 CMU/UC Berkeley 计算机科学密码学研究者 Michael Harkavy **完全无关**。
- **无关同名 B（Crossref 家族姓氏命中）**：Crossref 返回的 50 条 `Harkavy` 文献分属 Joseph Harkavy（医学）、Jonathan Harkavy（雇佣法）、Oscar Harkavy（人口学）、Ira Harkavy（社会学）、Albert Harkavy（19 世纪文献学），无一条属于目标本人。

### 2. 目标本人公开数字足迹
- **GitHub / SourceForge / X (Twitter) / Mastodon / 个人博客**：检索 `Michael Harkavy`、`bif@cs.cmu.edu`、`bif@cs.berkeley.edu`，在 1999 年后均**零公开开源仓库、零社媒账号、零技术博客**。属于教科书级“顶尖名校电子货币与安全多方计算研究生 → 1999 年后彻底转入闭源工业界或隐匿”的供给侧消失节点。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Resume & Archives）

| 时间段 | 经核验学术/迁移记录 | 证据来源 |
|---|---|---|
| **1996** | 在 CMU 计算机科学系与 **L. Jean Camp、J. D. Tygar 及本库 Tier S #02 Bennet S. Yee** 合著 ***Anonymous Atomic Transactions***（USENIX Workshop on Electronic Commerce '96），解决电子现金交易中“强匿名性”与“ACID 原子性”的矛盾；并参与 **NetBill** 与 *Token and Notational Money in Electronic Commerce* 研究。 | USENIX EC '96 / CMU 归档 |
| **1998-08** | 第一作者发表 ***Electronic Auctions with Private Bids***（第 3 届 USENIX 电子商务研讨会，获 **Best Student Paper Award**），与 J. D. Tygar、Hiroaki Kikuchi 合作构建基于可验证秘密共享的二价隐私拍卖协议。 | `harkavy_ec98_auctions.pdf` |
| **1998-09-01** | 论文脚注明确标注：**自 1998 年 9 月 1 日起，Michael Harkavy 与 J. D. Tygar 双双迁至 UC Berkeley 计算机科学系（Berkeley, CA 94720，美西 UTC-8）**。 | `harkavy_ec98_auctions.pdf` p. 2 |
| **1999** | 在 *IEICE Transactions on Information and Systems* 发表 *Multi-round Anonymous Auction* 扩展版。 | IEICE / OpenAlex |
| **2000–2011（含 2008–2011 核心窗）** | **公开学术、专利与开源记录全部静默**（未完成公开可检索的 Berkeley Ph.D. 论文记录，极大概率未读完博士或硕士/ABD 提前离校进入闭源工业界；2007–2011 窗口**零公开时间线冲突**）。 | Crossref / OpenAlex / ePrint |

---

## 四、学术发表全集、核心合作者网络与专利清单

1. **L. Jean Camp, Michael Harkavy, J. D. Tygar & Bennet Yee** (1996). *Anonymous Atomic Transactions*. 2nd USENIX Workshop on Electronic Commerce, pp. 123–133.（直接关联电子现金原子性与不可追踪支付，且与 **Bennet S. Yee** 深度同组共事！）
2. **L. Jean Camp, Marvin Sirbu, J. D. Tygar & Michael Harkavy** (1995/1996). *Token and Notational Money in Electronic Commerce*（电子代币货币与记账货币分类理论，CMU NetBill 体系）。
3. **Michael Harkavy, J. D. Tygar & Hiroaki Kikuchi** (1998). *Electronic Auctions with Private Bids*. 3rd USENIX Workshop on Electronic Commerce (**Best Student Paper**), 14 pp.（本地存证：`harkavy_ec98_auctions.pdf`）。
4. **Hiroaki Kikuchi, Michael Harkavy & J. D. Tygar** (1999). *Multi-round Anonymous Auction*. IEICE Transactions on Information and Systems.
- **公开专利**：无以 `Michael Harkavy` 为公开第一发明人的独立专利记录（但其 1998 拍卖论文被 eBay 等商业电商专利广泛引用）。

---

## 五、一手文档取证：跨学科融合深度、工程线索与文风实测

逐页审阅 14 页原件 `harkavy_ec98_auctions.pdf`（1998 年 8 月）发现其罕见的**四维跨学科融合能力**：
1. **货币经济学与机制设计（参考文献 [5, 9, 10, 11, 13, 14]）**：直接援引 **Mas-Colell, Whinston & Green**《微观经济理论》、诺奖得主 **William Vickrey (1961)**、**Paul Milgrom (1985)**、**Robert Wilson (1987)**；第 12 页专门讨论**匿名数字现金保证金（digital cash deposits）被锁定时产生的资金机会成本（opportunity cost）与利息损失**，第 14 页深入剖析连续时间双向拍卖市场与市场出清均衡价格。
2. **拜占庭/容错安全分布式计算（第 3–4 节）**：熟练运用 **Ben-Or, Goldwasser & Wigderson (BGW 1988)**、**Shamir (1979)** 有限域多项式秘密共享、单位原根纠错码与 **`3t < m` 拜占庭容错（t-resilience + t-privacy）**（明确推导在诚实多数下对抗恶意串谋节点）。
3. **匿名公钥密码与数字现金防抵赖（第 4.1、4.6 节）**：明确提出**伪名公钥（pseudonymous public keys）+ 匿名数字现金保证金 + 可验证签名共享 + 抗女巫/抗作弊争议仲裁协议**，并指出需叠加匿名转发网络保护网络层身份。
4. **概率误差分析（第 4.8 节）**：严谨给出有限域随机非零元素求和误归零的概率上界推导（$\le \frac{1}{p-1}$ 与累计联合界 $\frac{6d}{p-1}$，据此反推素数比特长度 $p \in [64, 128]$ bits）。
5. **拼写与文风细节**：
   - 论文整体以美式拼写为主（`behaviors` p. 4、`behavior` p. 5、`flavor` p. 4），但第 13 页赫然出现英式双 L 拼写 **`totalling`**（`totalling 6d/(p-1)`）；
   - 存在少量手写 LaTeX 拼写笔误（`poilicies` p. 2、`particpants` p. 3、`crytographically` p. 6、`Thew` p. 7、`biddders` p. 8、`compressesd` p. 10、`communicaiton` p. 11、`constaints` p. 14），属年轻研究生赶截稿期的自然特征；
   - **关键缺失证据**：原件仅给出渐近与字节通信量测算（第 4.5.2 节，声明 *"We plan to build a prototype system"*），**尚未检出其 C/C++ 或 Windows 系统工程源码样本**。

---

## 六、对照中本聪画像的综合客观评估

| 评估维度 | 结论 | 客观依据 |
|---|---|---|
| **硬约束 1：年代与年龄（1965–1978）** | **高度契合** | 1996–1998 CMU/Berkeley 研究生，推算生于约 **1972–1976 年** |
| **硬约束 2：时区与地理（UTC-8..UTC+0）** | **高度契合** | CMU（美东 UTC-5）→ 1998-09 迁入 **UC Berkeley（美西 UTC-8）** |
| **核心能力：电子现金 + 博弈经济学 + 容错分布式计算 + 概率界** | **极高契合（全库罕见四维齐备）** | 1996–1998 三篇论文横跨 **NetBill/匿名原子电子货币（合著 Bennet Yee）+ Vickrey/Mas-Colell 机制经济学 + `3t < m` 拜占庭容错计算 + 伪名公钥与数字现金保证金 + 概率误差上界** |
| **反伪装与消失节点特征** | **极高（27 年彻底蒸发）** | 1999 年后全网学术、开源与社媒归零，2007–2011 无公开时间线冲突 |
| **主要信息缺口** | **缺乏 1999 后 C/C++ 与系统实现证据** | 公开文献停留在 1999 年协议设计阶段，缺乏其后 10 年工程技术栈与真实职业去向实证 |

**综合定级**：**Group 1B（Phase 3 最高优先级净增保留样本 · 2026-12-30 专项深挖补全）**。新增 Wayback CDX 考古首次将其离开 UC Berkeley 计算机系（`~harkavy` 从 `2000-08-15` 0 字节空壳主页变为 `2001-05-01` 永久 404）的窗口钉死在 **`2000-08` 至 `2001-04`**，并新发现其作为第一署名者参与撰写的 USENIX EC '96 技术报告 *Reports on the Technical Presentations*（详见 [`harkavy-deep-osint-vs-satoshi.md`](../reports/harkavy-deep-osint-vs-satoshi.md)）。严格贯彻「缺公开能力实证 ≠ 无该项能力」原则，其 2001 年后零公开 C++/Windows 足迹属极致隐匿下的**可观测性真空**而非能力否决；因无 2001–2011 年可验证工程/时区/文风样本，审慎稳居 **Group 1B**。
