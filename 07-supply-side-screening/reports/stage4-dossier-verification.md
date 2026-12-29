# Stage 4 报告：Top 10 净新增候选人一手档案核验与总评估

> **日期**：2026-12-29  
> **状态**：已完成（Stage 1–4 闭环交付）  
> **上游报告**：[Stage 1](stage1-pool-construction-report.md) → [Stage 2](stage2-hard-filter-and-vanishing-nodes.md) → [Stage 3](stage3-cross-tagging-and-shortlist.md)  
> **结构化底座**：[stage3_shortlist.csv](../data/stage3_shortlist.csv) | [provenance_manifest.json](../raw/provenance_manifest.json)

---

## 0. 证据纪律与方法声明

1. **绝不做身份归因**：本报告所有人物均**仅**作为「满足供给侧跨学科能力 + 年代 + 西方时区 + 工业界/学术消失结构条件」的**高契合度未排除候选样本**记录，**不构成且绝不暗示任何身份指认**。
2. **严格区分事实与缺口**：每份档案分为「已核实一手事实」「未核实缺口」「硬排除 / 软约束评估」三栏。
3. **遵循反伪装修正原则**：依据 [satoshi-confidence-synthesis-and-pool-estimation.md](../../01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md)，仅以**物理/生命状态、真实地理位置/时区、不可伪造的年代与能力边界**作为硬筛依据；**不以**表层代码命名风格、英文拼写或公开常用编程语言做硬否决。

---

## 1. Stage 4 核验总览矩阵（Top 10 净新增 + 2 名 MIT 备选）

| 排名 | 人物 | 实证/推算出生年 | 2008–2010 核实时区 | 学术消失 / 工业界转向 | Stage 4 处置分级 | 核心依据 |
|---:|---|---|---|---|---|---|
| **1** | **Dr. Michael Szydlo** | 约 1971–1973（Harvard 数学 PhD 1999） | **美东 UTC-5**（麻省 Cambridge） | **2007 年离 RSA Labs 转 Akamai 高级软件开发（2007–2009）** | **Tier S（核心保留）** | Merkle Tree $O(\log N)$ 遍历算法权威 + 密码/拍卖 + 2007 转向分布式网络工程 |
| **2** | **Dr. Bennet S. Yee** | 约 1966–1970（CMU PhD 1994） | **美西 UTC-8**（加州 Google） | **2003 年离 UCSD 转 Google SWE（曾任职 Microsoft）** | **Tier S（核心保留）** | 电子商贸/密码邮资 + Microsoft 经历 + Google Native Client (C++ 底层沙箱) + ALTS |
| **3** | **Dr. Moses Liskov** | **1975**（LC 权威） | **美东 UTC-5**（VA/MA） | **2009 年离 William & Mary 转 MITRE** | **Tier S（核心保留）** | MIT *Amortized E-cash*（Micali 指导）+ *Tweakable Block Ciphers* + 分布式秘密共享；需核 MITRE/NSA 涉密边界 |
| **4** | **Todd C. Parnell** | **1977**（LC 权威） | **美中 UTC-6**（Austin TX） | **1999 年 MIT M.Eng. 毕业即离学界入 Trilogy** | **Tier S（核心保留）** | Ron Rivest 安全课笔记员 + 匿名群认证 + **P2P 共享对象专利 US 6,629,153** + **2008 年向 Apache Commons Math 贡献负二项/Pascal 概率分布代码** |
| **5** | **Michael J. Wiener** | 约 1963–1964（Waterloo 1986，上界缓冲） | **加拿大东部 UTC-5**（渥太华） | **终生工业界密码架构师**（Entrust → Irdeto） | **Tier A（高信号保留）** | 哈希与椭圆曲线离散对数并行碰撞搜索 + 白盒 C/C++ 防篡改 + 同期撰写金融博客 *Michael James on Money* |
| **6** | **Jeffrey Robert Burstein** | **1975**（LC 权威） | 美东（MIT 1998；**1998 后完全失踪**） | **1998 年 MIT M.Eng. 毕业后零公开学术/媒体足迹** | **Tier A（彻底消失盲区保留）** | Ron Rivest 指导硕士论文 ***An Implementation of MicroMint***（1998 年亲手工程实现哈希碰撞电子币）；毕业后履历全空白 |
| **7** | **Dr. Stuart G. Stubblebine** | 约 1964–1968（USC 1992 助教） | **美东 UTC-5**（NJ/NY） | **2001–2015 独立运营 Stubblebine Research Labs LLC** | **Tier A（独立实验室保留）** | CertCo VP/密码学家 + 时间戳/比特承诺/多源证明 + 极罕见的 14 年完全独立自主工作制 |
| **8** | **Dr. Zulfikar Amin Ramzan** | **1975**（LC 权威） | **美西 UTC-8**（加州） | MIT PhD (Rivest) → Symantec STAR 技术总监（2007–2009） | **Tier B（高企业负载降级）** | 盲签名论文 + Windows 恶意软件架构高度契合，但 2008 出版《Crimeware》+ 2010 任 Crypto 主席与创业 CTO，高管负载极重 |
| **9** | **Dr. Aleksandr Yampolskiy** | 约 1978–1980（Yale PhD 2006） | **美东 UTC-5**（纽约） | 2006 离学界 → Microsoft/Oracle/Goldman Sachs → Gilt CISO | **Tier B（背景/负载降级）** | *Data Entanglement* 抗审查存储 + 华尔街安全，但少年期（12–14 岁）自乌克兰移民美国，且 2009–2010 任高增长电商 CISO |
| **10** | **Dr. Sattam S. Al-Riyami** | 约 1974–1979（RHUL PhD 2004） | **阿曼 UTC+4**（2005–2008 移往阿曼高校/机构！） | 2006 后从国际密码文献消失 | **降级（时区偏离）** | Stage 4 核查发现其 2004 年伦敦博士毕业后转向**阿曼（Sultan Qaboos Univ.，UTC+4）**，偏离 `UTC-8..UTC+0` 核心睡眠窗 |
| *备选 11* | *Xavier F. Brucker* | **1976**（LC 权威） | MIT 2002（后续失踪） | 2002 年 MIT S.M. 后从公开网络消失 | *备选消失节点* | 电子支付分类与防双花微支付论文（MIT `1721.1/16878`），偏政策与系统分类，缺底层 C++ 实证 |
| *备选 12* | *Ariel Lauren Rideout* | 约 1981–1982（偏年轻） | MIT 2005（后续低曝光） | 2005 年 MIT M.Eng. 后离开学界 | *备选消失节点* | MIT `1721.1/33348` 开发 Apuma 邮件代理，直接结合 **Hashcash PoW + 微支付**；年代略偏小 |

---

## 2. Top 10 候选人逐人一手核验档案

### 2.1 Dr. Michael Szydlo — `Tier S（核心保留）`
- **已核实一手事实**：
  1. **学历与年代**：Boston University 数学本科，**Harvard University 数学 Ph.D.（1999）**（反推出生约 1971–1973，精准落在 `1965–1978` 核心窗）。
  2. **Merkle Tree 与哈希签名权威**：2000–2007 年任 **RSA Laboratories（麻省 Bedford）高级研究科学家**。代表作包括与 Markus Jakobsson、Tom Leighton、Silvio Micali 合著的 *Fractal Merkle Tree Representation and Traversal*，单人论文 ***Merkle Tree Traversal in Log Space and Time***（EUROCRYPT / CT-RSA，证明了 $O(\log N)$ 空间与时间的最优遍历），以及 2009 年《Post-Quantum Cryptography》中的 *Hash-based Digital Signatures Schemes* 章节（与 Buchmann、Dahmen 合著）；同时涉足密封拍卖协议（Stage 1 命中 *A Two-Server, Sealed-Bid Auction Protocol*）与格密码。
  3. **2007 年精准转向分布式网络工程**：2007 年离开 RSA Labs 学术研究岗位，加入麻省 Cambridge 的 **Akamai Technologies**，**2007–2009 年任 Senior Software Developer**，负责全球 CDN 限流与流量防护系统；2009–2011 年任 Akamai 工程经理，掌管全球中心控制软件。
  4. **地域与时区**：2000–2011 年全程位于麻省 Bedford / Cambridge，**严格处于美东 UTC-5**。
- **未核实缺口**：
  - 精确出生年份（需查公开记录或 Harvard 学位档案确认）；
  - 2007–2009 年在 Akamai 的具体代码栈是否为 C++（Akamai 核心 edge/controller 历史上以 C/C++ 为主，但个人源码样本待查）及是否接触 Windows/wxWidgets；
  - 是否有独立金融/奥地利学派或早期密码朋克邮件列表交集。
- **硬排除评估**：**无硬物理或时间线排除**。极高跨学科契合度（数学博士 + Merkle Tree 顶配专家 + 2007 年从密码学学术圈消失并转入大规模分布式网络工程 + 美东 UTC-5）。

---

### 2.2 Dr. Bennet S. Yee — `Tier S（核心保留）`
- **已核实一手事实**：
  1. **学历与年代**：Oregon State University 数学与计算机工程双学士；**CMU 计算机科学 Ph.D.（1994）**，导师 **J. Doug Tygar**，博士论文 *Using Secure Coprocessors*（反推出生约 1966–1968，精准落在 `1965–1978` 核心窗）。
  2. **电子商贸、数字邮资与密码系统**：在 CMU 期间与 Doug Tygar 合作发表早期**电子商贸与密码学数字邮资（cryptographic postage indicia）**及 Dyad 安全协处理器研究；此后先在 **Microsoft 任职一年（cryptographer & software design engineer）**，熟悉 Windows 工程环境。
  3. **2003 年离开学界进入 Google 底层 C++ 安全工程**：1996–2003 年任 UCSD 计算机系教职，2003 年离开学界加入 **Google** 任软件工程师（加州，**美西 UTC-8**）。2007–2010 年核心参与 **Google Native Client（NaCl）**（IEEE S&P 2009，以 C++ 实现的跨平台原生 x86 代码沙箱，涵盖 Windows/Linux/Mac）及 Google 应用层传输安全（ALTS）。
- **未核实缺口**：
  - 精确出生年份；
  - 2008–2010 年在 Google 从事 NaCl 研发期间的公开提交时间戳分布（可作为后续反证或校准基线）；
  - 是否有概率论/货币经济学独立阅读轨迹。
- **硬排除评估**：**无硬物理或时间线排除**。同时具备「微软工程背景 + CMU 电子商贸密码博士 + 2003 年离学界转向工业界 C++ 底层系统」的罕见组合。

---

### 2.3 Dr. Moses Liskov — `Tier S（核心保留）`
- **已核实一手事实**：
  1. **权威出生年与 MIT 原始档案**：MIT DSpace 原始记录 `Liskov, Moses, 1975-`（`hdl.handle.net/1721.1/86589`），**LC 实证生于 1975 年**（精准落于 1965–1978 中位数）。
  2. **全四域跨学科实绩（Stage 2 Tier 1 全库第 1 名）**：2001 年在 **Silvio Micali** 指导下完成 MIT 论文 ***Amortized E-cash***（解决 Okamoto 提出的可分电子现金匿名性与效率权衡难题）；2004 年获 MIT CS 博士；与 Ron Rivest、David Wagner 合著经典论文 *Tweakable Block Ciphers*；2008 年与 David Schultz、Barbara Liskov 合著 *Mobile Proactive Secret Sharing*；2010 年合著 *Automatic Reconfiguration for Large-Scale Reliable Storage Systems*（`hdl.handle.net/1721.1/72134`）。
  3. **2009 年离开学界与地域**：原任 College of William & Mary 助理教授，**2009 年离职加入 The MITRE Corporation**（后任密码与信任能力域负责人，支持 NSA/DHS/DoD 项目），全程位于**美东 UTC-5**。
- **未核实缺口**：
  - 工业级 C++ / Windows 独立大型客户端开发实证（目前公开记录偏理论密码协议与分布式容错设计）；
  - 2009 年加入 MITRE 为美国政府/国防机构服务后的涉密合规背景（软约束：高涉密联邦合同背景通常不利于匿名发布颠覆性去中心化货币，但非物理硬排除）。
- **硬排除评估**：**无硬物理排除**。在「1975 年生 + 电子现金 + 密码学 + 分布式系统 + 美东 UTC-5 + 2009 离校」维度上几乎满分。

---

### 2.4 Todd C. Parnell — `Tier S（核心保留 — MIT M.Eng. 盲区惊人发现）`
- **已核实一手事实**：
  1. **权威出生年与 MIT 密码学背景**：MIT DSpace 原始记录 `Parnell, Todd C., 1977-`（`hdl.handle.net/1721.1/80196`），**LC 实证生于 1977 年**。1999 年获 MIT EECS `S.B.` 与 `M.Eng.` 学位，曾任 **Ron Rivest 计算机与网络安全课程记录员（scribe）**，合作发表 *Anonymous Authentication of Membership in Dynamic Groups*（LNCS 1999）。
  2. **1999 年彻底离开学界入闭源企业软件界**：毕业后即加入德州奥斯汀（**美中 UTC-6**）的 **Trilogy Development Group** 任软件工程师，拥有分布式/对等对象架构美国专利 **US Patent 6,629,153**（*"Method and apparatus for providing peer ownership of shared objects"*）。
  3. **2008 年亲手编写负二项/Pascal 概率分布开源代码**：Stage 4 一手检索意外发现，Parnell 在 **2008 年**向 **Apache Commons Math** 开源数学库贡献了概率分布实现（明确包含 **Pascal distribution / 负二项分布** —— 而中本聪白皮书第 11 节正是以 Feller 概率论中的负二项/泊松赌徒破产模型做双花概率推导！）。
- **未核实缺口**：
  - 公开开源代码见于 Java（Apache Commons Math / Hipparchus），尚无公开的 C++ / Windows Win32 / wxWidgets 作品记录（按反伪装原则不作为硬排除，但记为重要待核缺口）；
  - 2005–2011 年间在 Austin 的完整雇主与工作轨迹；
  - 是否有电子现金/货币经济学兴趣线索。
- **硬排除评估**：**无硬物理排除**。这是本次「非 PhD 工程硕士盲区扫描」挖出的最具代表性的跨学科样本：同时具备 **1977 实证生年 + MIT Rivest 门下密码学 + P2P 共享对象专利 + 2008 概率分布代码贡献 + 美中 UTC-6 + 1999 年学术消失**。

---

### 2.5 Michael J. Wiener — `Tier A（高信号工业界保留）`
- **已核实一手事实**：
  1. **学历与年代**：**University of Waterloo B.A.Sc.（1986）**，电子工程与计算机方向（推算生于约 **1963–1964 年**，位于 `1962–1981` 缓冲带极上缘）。
  2. **顶配工业界密码学与 C/C++ 防篡改工程**：长期居住于**加拿大渥太华（UTC-5）**。历任 Bell-Northern Research → **Entrust 早期核心成员（主导 PKI 初始架构设计）** → **Irdeto / Cloakware 高级研发（专注白盒密码与软件防篡改）**，拥有约 20 项安全专利。
  3. **哈希碰撞、椭圆曲线与金融兴趣**：提出著名 RSA 小私钥攻击（Wiener's attack）、1993 年 DES 硬件暴力破解架构、以及与 Paul van Oorschot 合著的**哈希函数与椭圆曲线离散对数并行碰撞搜索**经典论文。更为独特的是，他在 2008–2010 年代同期开始以数据分析视角撰写知名加拿大个人金融博客 ***Michael James on Money***，显示极强的定量金融与货币理财兴趣。
- **未核实缺口**：
  - 精确出生年份（确认是否 1963/1964）；
  - 2007–2011 年在 Irdeto 的全职负载与 SAC 2007/2011 学术委员会活动时间冲突比对。
- **硬排除评估**：**无硬物理排除**（年代略偏早 1–2 年属边界项）。

---

### 2.6 Jeffrey Robert Burstein — `Tier A（彻底消失盲区保留）`
- **已核实一手事实**：
  1. **权威出生年与 MIT 原始档案**：MIT DSpace 原始记录 `Burstein, Jeffrey (Jeffrey Robert), 1975-`（`hdl.handle.net/1721.1/46203`），**LC 实证生于 1975 年**。
  2. **1998 年亲手工程实现哈希碰撞电子币 MicroMint**：1998 年 5 月在 **Ronald L. Rivest** 指导下完成 MIT EECS `M.Eng.` 论文 ***An Implementation of MicroMint***（Rivest & Shamir 1996 年提出的基于哈希碰撞铸币与防伪的电子微支付货币系统）。
  3. **彻底的公开学术与媒体消失**：1998 年毕业后，在公开学术数据库、会议论文集与主流科技媒体中完全查不到其后续软件工程职业轨迹（同名者多为律师或牙医）。
- **未核实缺口**：
  - 1998 年毕业后的真实就业去向、所在时区、编程语言栈（论文原件 `1721.1/46203` 内含实现语言，尚未拉取全文 PDF）；
  - 1998–2011 年全部个人轨迹均为空白。
- **硬排除评估**：**无硬排除**。此类「1975 年生 + 在 Rivest 组亲手实现过哈希电子币 + 随后从公开网络彻底隐身」的硕士工程样本，恰恰是此前所有公开搜捕（包括 Zigher、PhD 审计、开源 P2P 审计）100% 漏掉的典型盲区。

---

### 2.7 Dr. Stuart G. Stubblebine — `Tier A（独立实验室保留）`
- **已核实一手事实**：
  1. **履历与独立自主工作制**：1992–1994 年任 USC 计算机系研究助理教授及 ISI 计算机科学家（主持 NSA 流量保密项目）；后入 AT&T Labs–Research；1998–2001 年任 **CertCo Inc. 副总裁兼密码学家**；2002–2004 年任 UC Davis 教授级研究员；**2001–2015 年独立创办并运营 Stubblebine Research Labs, LLC 与 Stubblebine Consulting**（美东 NJ/NY，**UTC-5**）。
  2. **高度贴合的密码学专题**：发表多源数据认证、时间戳证书撤销、在线字典攻击防护（2006）、以及与 Goldschlag、Syverson 合著的 ***Temporarily hidden bit commitment and lottery applications***（2010）。
- **未核实缺口**：
  - 精确出生年份（1992 年已任研究助理教授，推算生于约 1962–1966，处于目标区间上缘）；
  - 2008–2010 年频繁出任专利诉讼专家证人（如 *Monec v. Apple*、*Digital-Vending Services v. Univ. of Phoenix*）的时间负荷与底层 C++ 编码能力实证。
- **硬排除评估**：**无硬物理排除**。

---

### 2.8 Dr. Zulfikar Amin Ramzan — `Tier B（高企业负载降级）`
- **已核实一手事实**：
  - MIT DSpace `Ramzan, Zulfikar Amin, 1975-`（`hdl.handle.net/1721.1/80561`），**LC 实证 1975 年生**；MIT EECS Ph.D.（2001，导师 Ron Rivest），论文 *Group blind digital signatures: theory and applications*；历任 Bell Labs → DoCoMo USA Labs（与 Craig Gentry 合作）→ **Symantec STAR 技术总监（2007–2009，加州 UTC-8）**，主导 Windows 恶意软件声誉检测架构 → 2010 年任 Immunet / Sourcefire 首席科学家 → 2015 年任 RSA Security CTO。
- **软约束与降级原因**：
  - 2008 年出版专著《Crimeware》、2007–2009 年担任 Symantec 核心高管、2010 年同时担任 **Crypto 2010 大会主席**并主导创业公司 Immunet 被 Sourcefire 收购——公开高管与会议日程极其密集，与低曝光独立开发者画像存在较高张力（保留记录，不作硬排除）。

---

### 2.9 Dr. Aleksandr Yampolskiy — `Tier B（背景与负载降级）`
- **已核实一手事实**：
  - 少年期（约 12–14 岁）随家庭自乌克兰移民美国；NYU 数学/计算机本科；**Yale 密码学 Ph.D.（2006）**，合著 ***Towards a Theory of Data Entanglement***（2004/2007，分布式存储全有或全无抗审查完整性）及 VRF 研究；2006 年离校后先后在 Microsoft、Oracle、**Goldman Sachs**（搭建交易系统认证与权限基础设施）任职，约 2009–2010 年任高速扩张期电商 Gilt Groupe CISO（纽约 **UTC-5**），2014 年创立 SecurityScorecard。
- **软约束与降级原因**：
  - 少年期（12–14 岁）移民美国（母语非英语，与中本聪高度原生英/美式书面语感存在一定张力，但按反伪装纪律仅记为软信号）；且 2009–2010 年任高管 CISO 负载极重。

---

### 2.10 Dr. Sattam S. Al-Riyami — `降级（Stage 4 核实时区偏离）`
- **已核实一手事实**：
  - 2002 年在英国 Royal Holloway, University of London（信息安全组 ISG）与 Chris Mitchell 发表 ***Renewing Cryptographic Timestamps***；2003 年与 Kenneth Paterson 在 ASIACRYPT 提出**无证书公钥密码（CL-PKC）**；2004 年获 Royal Holloway 博士学位（*Cryptographic Schemes based on Elliptic Curve Pairings*）。
  - **Stage 4 关键地域核查**：2005–2008 年间，其职业与机构关联转向**阿曼苏丹国（包括 Sultan Qaboos University 等阿曼本土高校与技术机构，时区 UTC+4）**，并非继续滞留英国（UTC+0）。
- **降级结论**：阿曼时区 **UTC+4** 显著偏离中本聪发帖/提交记录锁定的 `UTC-8` 至 `UTC+0` 西方睡眠窗，故由高优先候选降级。

---

## 3. 全流程（Stage 1–4）漏斗总结与方法论复盘

| 阶段 | 输入规模 | 输出规模 | 核心动作与净产出 |
|---|---:|---:|---|
| **Stage 1（供给侧建池）** | 93 份原始快照（15.22 MB）+ 本地基线 | **4,864 人**（净新增 **4,356 人**） | 跨 6 个宏观通道（引用图谱、IACR ePrint 13 年全量、FC/PET/S&P、MIT DSpace 硕博、Putnam 11 届榜单、arXiv 跨学科、11 校 PhD 基线），全部 SHA-256 存证 |
| **Stage 2（硬边界与消失节点分层）** | 4,864 人 | 核心优先池 **444 人**（净新增 **398 人**） | 剥离 177 名高产教授/公众人物对照组；定位 **92 名净新增跨通道低曝光节点** + **45 名 MIT 非博士工程硕本盲区** + **261 名三域/引文节点** |
| **Stage 3（交叉打标与清洗）** | 398 名净新增高优先池 → 抽样 **34 人** | **Top 10 短名单**（+2 备选） | 核出 **1 例硬物理排除**（Josh Cates 2004 去世）、**2 例同名撞人**（Eric M. Smith / Eric H. Kuo）、数例年代/时区偏离 |
| **Stage 4（一手档案核验）** | Top 10（+2 备选） | **4 名 Tier S 核心保留 + 3 名 Tier A 保留** | 挖掘出此前全部仓库审计从未触及的 **Michael Szydlo**、**Bennet S. Yee**、**Moses Liskov**、**Todd C. Parnell**、**Michael J. Wiener**、**Jeffrey Burstein**、**Stuart Stubblebine**；并将 Al-Riyami 核实为阿曼 UTC+4 降级 |

### 本轮供给侧实验证实的 3 个关键结论
1. **「供给侧上游通道」有效且可校准**：Putnam 11 届榜单与密码学/arXiv 做冷交集，无需任何人工引导就自动抓出了 **Ian Goldberg** 与 **Daniel J. Bernstein**，证实了上游通道的高纯度。
2. **「非 PhD 工程硕士 + 离校入工业界」确实是真实大盲区**：仅 MIT DSpace 的 4 次检索就立刻挖出 **45 名 100% 净新增的 S.B./M.Eng./S.M. 电子现金/P2P/拜占庭工程师**（如 1998 年亲手实现 MicroMint 的 **Jeffrey Burstein**、2008 年贡献负二项概率分布代码的 **Todd C. Parnell**），以及离开 RSA/UCSD/William & Mary 转入工业界软件工程的 **Michael Szydlo**、**Bennet S. Yee**、**Moses Liskov**。
3. **尚未触达的剩余供给侧扩容空间**（若后续继续深化）：
   - **MIT 之外的另外 10 所名校硕士/本科论文库**（Waterloo UWSpace、Stanford SearchWorks、Berkeley EECS Tech Reports、CMU SCS Tech Reports、Cambridge/Oxford 硕士项目）——本轮 Stage 1 仅打通了 MIT DSpace；
   - **Putnam 1989–1993 缺失年份**（对应生于约 1969–1973 的核心波峰，需通过 MAA 纸本期刊 *American Mathematical Monthly* 归档补齐）；
   - **US Patent 1995–2008 电子现金/时间戳/P2P 独立发明人库**（原 PatentsView API 当日无响应，改用 Google Patents / USPTO Bulk Data 可独立再开一条纯工业界闭源工程师通道）。
