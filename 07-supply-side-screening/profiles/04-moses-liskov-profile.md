# 候选人全景档案 #04：Dr. Moses D. Liskov（摩西·D·利斯科夫）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/04-moses-liskov-profile.md)  
> **建档日期**：2026-12-29  
> **所属分层**：供给侧 Stage 1–4 + Tier S 深审 **Group 2（次级观察样本：强密码/电子现金/BFT 谱系，但工程栈与 2008–2011 学术轨迹存在显著张力）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_liskov.json`](../raw/provenance_manifest_profile_liskov.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`profile_liskov_fetch.py`](../scripts/profile_liskov_fetch.py)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、MIT 图书馆 DSpace 官方编目、Crossref/DBLP/DTIC 学术记录与公开会议演讲简介构建（不含任何非公开个人隐私/住址/电话），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Moses D. Liskov**（学术发表常用 `Moses Liskov`，DTIC/MITRE 报告署 `Moses D. Liskov`） | MIT DSpace `1721.1/86589`、DTIC `10.21236/ada562264`、Crossref 30 条记录 [已核实] |
| **精确出生年份** | **1975 年**（2008 年恰为 **33 岁**） | MIT 图书馆官方权威编目 `dc.contributor.author: Liskov, Moses, 1975-` [一手官方编目已核实，正中 1965–1978 核心波峰] |
| **常驻地域与时区（1993–2026）** | **美国东海岸 / 美东 UTC-5**（麻省剑桥 Harvard/MIT 1993–2004 → 弗吉尼亚州 Williamsburg College of William & Mary 2004–2009 → 麻省 Bedford MITRE Corporation 2009–至今） | MIT 档案、William & Mary 历史教职记录、ICM / Cryptologic Foundation 官方简介 [已核实] |
| **本科教育** | **Harvard University（哈佛大学）** — **数学专业文学士（A.B. in Mathematics），1997 年** | Brandeis/学术履历公开档案 [已核实] |
| **硕博教育** | **Massachusetts Institute of Technology（MIT EECS）**：<br>① **S.M.（2001）**：论文 ***Amortized E-cash***（35 页，导师图灵奖得主 **Silvio Micali**，`hdl.handle.net/1721.1/86589`）；<br>② **Ph.D.（2004）**：论文 ***New Tools in Cryptography: Mutually Independent Commitments, Tweakable Block Ciphers, and Plaintext Awareness via Key Registration***（导师 **Silvio Micali**） | MIT DSpace、Crossref、Mathematics Genealogy [已核实] |
| **公开学术家族背景** | 图灵奖得主、PBFT（实用拜占庭容错）合著者、MIT 教授 **Barbara Liskov** 之子（两人曾于 2008–2012 年合著移动主动秘密共享 *MPSS* 与拜占庭容错自动重构存储论文） | *Encyclopaedia Britannica*、Wikipedia、PODC 2008 / IEEE TDSC 2012 论文署名 [公开权威资料已核实] |
| **关键同名消歧（防误混）** | 检索 `"Liskov"` 时需严格区分其母 **Barbara Liskov**（如 MIT DSpace `1721.1/72134` 首页元数据仅列出第一作者 Rodrigo Rodrigues，经 Crossref 核实 Moses Liskov 为该 BFT 存储论文第四作者） | Crossref 与 DSpace 交叉核验 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

Dr. Moses Liskov 在公共消费级社交网络与开源开发者社区几乎完全隐身，其全部可见足迹均集中于**学术密码学发表**与**美国政府/国防安全顾问会议（MITRE、ICM、National Cryptologic Foundation）**：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **个人官网 / 个人博客** | ❌ 未发现现存个人站 | 离开 William & Mary 教职（2009 年）进入 MITRE 后无公开个人主页或技术博客 |
| **LinkedIn** | ❌ 未见高曝光公开页 | 无公开可索引的长文或活跃社交记录 |
| **X / Twitter** | ❌ 未发现 | 无实名或公开关联账号 |
| **GitHub / GitLab** | ❌ 未发现个人开源代码库 | 无公开可核实的个人软件开发仓库（MITRE CPSA 形式化协议分析工具由 MITRE 官方组织发布，主语言为 Haskell/Scheme） |
| **Facebook / Instagram / Quora / Reddit / HN / YouTube** | ❌ 未发现个人活跃账号 | 仅在国际密码模块大会（ICM）与国家密码基金会（Cryptologic Foundation）等后量子密码（PQC）官方议程中留有演讲者简介 |
| **早期密码学邮件列表（Cypherpunks / Hashcash / `metzdowd`）** | ❌ 0 条记录 | 对本仓库 `01`–`06` 全部既有语料库（含 Cypherpunks 与 Hashcash 归档）全文 `grep -rni "moses liskov\|mliskov"` 命中 **0 条** |
| **IACR ePrint 档案** | ⚠️ 仅 3 篇（2008–2011 为 0 篇） | `2005/452`（PIOA 不经意传输）、`2007/350`（Luby-Rackoff 分组密码）、`2017/917`（独立署名：*A practical, perfectly secure password scheme in the bounded retrieval model*） |
| **关于比特币 / 加密货币的公开表态（2008–2026）** | ❌ 未见公开长篇表态 | 2009 年至今在 MITRE 专注 NSA / DHS / DoD 后量子密码迁移与形式化协议验证，未见对中本聪或比特币身份问题的公开评论 |

> **OSINT 小结**：Moses Liskov 属于典型的「低调体制内顶级理论密码学家」——离开大学教职进入联邦研发中心（FFRDC）MITRE 后完全脱离消费级社媒，但其专业足迹在学术会议、期刊与政府后量子密码议程中连续不断。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Archives）

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **1993 – 1997** | **Harvard University**（麻省剑桥，**UTC-5**） | 数学本科（A.B., 1997） |
| **1997 – 2004** | **MIT（EECS / Theory of Computation）**（麻省剑桥，**UTC-5**） | **硕士与博士研究生（导师 Silvio Micali）**：<br>① **1999**：与 RSA Security 首席科学家 **Burton S. Kaliski Jr.** 合著有限域对偶基高效转换论文；<br>② **2001–2002**：发表 ***Amortized E-Cash***（MIT 硕士论文 + **Financial Cryptography 2002**），提出摊销高效电子现金方案；<br>③ **2002**：与 **Ronald L. Rivest、David Wagner** 在 **CRYPTO 2002** 提出奠基性概念 ***Tweakable Block Ciphers（LRW 模式）***（后成为 IEEE 1619 / XTS-AES 磁盘加密标准基石）；<br>④ **2003**：与本批次 **Profile #09 Dr. Jonathan Herzog** 及 Silvio Micali 在 **CRYPTO 2003** 合著 *Plaintext Awareness via Key Registration* |
| **2004 – 2009** | **College of William & Mary**（弗吉尼亚州 Williamsburg，**UTC-5**） | **计算机科学系助理教授**：发表 *Updatable Zero-Knowledge Databases*（ASIACRYPT 2005）、*Constructing an Ideal Hash Function from Weak Ideal Compression Functions*（SAC 2006）、*On Tweaking Luby-Rackoff Blockciphers*（TCC 2007）、*Online-Untransferable Signatures*（CT-RSA 2008）及 4 篇《密码与安全百科全书》素性检验/数论词条 |
| **2008 – 2011（关键重叠核查）** | **William & Mary → The MITRE Corporation**（均位于美东 **UTC-5**） | ① **2008 年初**：与 Silvio Micali 在 **CT-RSA 2008** 发表 *Online-Untransferable Signatures*；<br>② **2008-08（PODC 2008，多伦多）**：与 David A. Schultz、Barbara Liskov 发表 ***Mobile Proactive Secret Sharing***；<br>③ **2009 年**：**辞去 William & Mary 教职，正式入职 The MITRE Corporation**（麻省 Bedford，美东 UTC-5），开启面向美国联邦政府（NSA / DHS / Air Force / Navy）的密码与可信系统研发；<br>④ **2010 年（3 篇同行评审发表集中落地）**：**TCC 2010**（*On Related-Secret Pseudorandomness*，with David Goldenberg）、**ACM TISSEC 2010**（*MPSS*）、***Journal of Cryptology* 2010**（*Tweakable Block Ciphers* 期刊终稿），另于 2010 年录用 **IEEE TDSC** 论文 *Automatic Reconfiguration for Large-Scale Reliable Storage Systems*（拜占庭容错存储动态重构）；<br>⑤ **2011 年**：与 MITRE 同事 Paul D. Rowe、F. Javier Thayer 发布 DTIC 报告 *Completeness of CPSA*（`ADA562264`）并更新 4 篇 Springer 百科词条 |
| **2009 – 至今** | **The MITRE Corporation**（麻省 Bedford，**UTC-5**） | **Capability Area Lead for Cryptography and Trust**：持续发表 CPSA 形式化协议验证研究（IEEE CSF 2014、IJIS 2016），并领导面向 NSA/DHS/DoD 的后量子密码（PQC）迁移与安全标准咨询 |

---

## 四、学术发表全集、核心合作者网络与专利记录

### 4.1 已核实核心学术发表（Crossref 30 条去重精选 18 项）

| 年份 | 题名 | 会议 / 期刊 | 合作者 | 关联能力标签 |
|---:|---|---|---|---|
| 1999 | *Efficient Finite Field Basis Conversion Involving Dual Bases* | SAC / LNCS | **Burton S. Kaliski Jr.** (RSA Labs) | **有限域/椭圆曲线底层算术** |
| 2001 | *Mutually Independent Commitments* | ASIACRYPT 2001 | Anna Lysyanskaya, **Silvio Micali**, Leonid Reyzin, Adam Smith | 理论密码承诺协议 |
| 2001/02 | ***Amortized E-Cash*** | MIT S.M. Thesis / **Financial Cryptography 2002** | **Silvio Micali** | **电子现金协议** |
| 2002/10 | ***Tweakable Block Ciphers*** | **CRYPTO 2002** / *Journal of Cryptology* (2010) | **Ronald L. Rivest**, **David Wagner** | 对称密码奠基工作（LRW/IEEE 1619） |
| 2003 | *Plaintext Awareness via Key Registration* | **CRYPTO 2003** | **Jonathan Herzog（Profile #09）**, **Silvio Micali** | 公钥密码理论（与 #09 同门合著） |
| 2005 | *Updatable Zero-Knowledge Databases* | ASIACRYPT 2005 | **独立作者** | 零知识数据结构 |
| 2005 | *Using Probabilistic I/O Automata to Analyze an Oblivious Transfer Protocol* | IACR ePrint `2005/452` | **Ran Canetti**, **Nancy Lynch**, Olivier Pereira 等 | **概率 I/O 自动机 + 分布式形式化证明** |
| 2006 | ***Constructing an Ideal Hash Function from Weak Ideal Compression Functions*** | **SAC 2006** (LNCS) | **独立作者** | **抗碰撞哈希函数构造理论** |
| 2007 | *On Tweaking Luby-Rackoff Blockciphers* | TCC 2007 | David Goldenberg, Susan Hohenberger 等 | 分组密码理论 |
| 2008 | *Online-Untransferable Signatures* | CT-RSA 2008 | **Silvio Micali** | 数字签名 |
| 2008/10 | ***Mobile Proactive Secret Sharing (MPSS)*** | **PODC 2008** / ACM TISSEC 2010 | David A. Schultz, **Barbara Liskov** | **分布式容错与秘密共享** |
| 2010 | *On Related-Secret Pseudorandomness* | **TCC 2010** | David Goldenberg | 理论伪随机性 |
| 2010/12 | ***Automatic Reconfiguration for Large-Scale Reliable Storage Systems*** | **IEEE TDSC** (`10.1109/tdsc.2010.52`) | Rodrigo Rodrigues, **Barbara Liskov**, Kathryn Chen, David Schultz | **拜占庭容错（BFT）分布式存储重构** |
| 2011 | *Completeness of CPSA* | MITRE / DTIC (`ADA562264`) | Paul D. Rowe, F. J. Thayer | 形式化协议分析（CPSA） |
| 2011/25 | *Fermat Primality Test / Fermat's Little Theorem / Maurer's Method / Miller–Rabin* | *Encyclopedia of Cryptography and Security* | **独立作者** | 计算数论与概率素性检验 |
| 2014/16 | *Modeling Diffie-Hellman Derivability* / *Measuring Protocol Strength* | IEEE CSF 2014 / IJIS 2016 | Joshua D. Guttman, Paul D. Rowe, F. J. Thayer | 形式化密码协议验证 |
| 2017 | *A practical, perfectly secure password scheme in the bounded retrieval model* | IACR ePrint `2017/917` | **独立作者** | 有界检索模型理论 |

### 4.2 专利与标准影响力
- 其 2002 年 *Tweakable Block Ciphers*（LRW 模式）奠定了 **IEEE 1619 / XTS-AES** 磁盘加密标准基础，但本人并非高产商业专利发明人（主要成果以学术论文与政府标准报告形式发布）。

---

## 五、一手文档、工具链与工程栈取证

1. **学术方法论与代码栈画像**：
   - Crossref 30 篇发表全集与 MIT DSpace / DTIC 记录清晰勾勒出其高度一致的职业定位：**纯理论密码学家 + 形式化方法专家**。
   - 在 MIT（Silvio Micali / Nancy Lynch 体系）与 MITRE（Joshua Guttman / F. Javier Thayer 的 **CPSA — Cryptographic Protocol Shapes Analyzer** 体系，使用 **Haskell / S-expression**）期间，其核心产出为**定理证明、概率自动机建模与协议完备性证明**，**无任何公开一手证据显示其从事大规模 C/C++、Win32/MSVC、GUI（wxWidgets）或点对点网络套接字软件工程**。
2. **与本批次其他候选人的交集网络**：
   - 曾与 **Profile #09 Dr. Jonathan Herzog** 同为 MIT 博士同学（2003 CRYPTO 合著者），且两人后续均长期效力于 **MITRE（麻省 Bedford）** 的形式化密码安全团队。
3. **一手 PDF 原文取证限制标注**：
   - 本次脚本抓取 `eprint.iacr.org/2017/917.pdf` 时服务端返回 `HTTP 403 Forbidden`（遵守合规边界，未绕过访问限制），故本档案暂缺其自然散文句末双空格率与 PDF 元数据实测，已记录于开放缺口。

---

## 六、与中本聪画像的平衡评估（不作身份指认）

### 6.1 硬冲突核查（Hard Conflicts）
- **无绝对单日硬时间线否决**，但存在显著的**职业角色与产出结构连续性**：
  - **精确出生年 1975 年**（2008 年 33 岁），完全符合年龄窗；
  - **全程常驻美东 UTC-5**，符合西方时区窗；
  - **2009 年确有「离开大学教职」转折**，但并非进入自由/闭源民用软件业，而是直接入职面向 **NSA / DHS / DoD** 的联邦研发中心 **MITRE**，且 2008–2011 连续发表 PODC 2008、CT-RSA 2008、TCC 2010、ACM TISSEC 2010、*Journal of Cryptology* 2010、IEEE TDSC 及 DTIC CPSA 报告。

### 6.2 显著高契合点（Convergences）
1. **罕见的「电子现金 + 哈希函数构造 + 拜占庭容错（BFT）+ 计算数论/概率」四重理论交集**：亲手写过 *Amortized E-Cash*（2001/02）、理想哈希函数构造（2006）、有限域运算（1999）、概率素性检验与概率 I/O 自动机（2005），并且身处其母 Barbara Liskov 领衔的 **PBFT / 拜占庭容错分布式存储动态重构**核心圈（2008–2012 合著）。
2. **极低社交媒体曝光**：无个人博客、无 X/Twitter、无 GitHub、无消费级社交足迹，且在 2009 年离开高校教职。

### 6.3 显著软张力与反面证据（Soft Tensions — 决定其留在 Group 2）
1. **工程栈与思维范式严重错位（最强张力）**：Moses Liskov 是典型的**纯理论可证明安全（UC / PIOA / 形式化完备性证明）学家**，其作品全部聚焦严格数学归约与形式化验证；而中本聪的白皮书与 Bitcoin 0.1 代码呈现的是**高度实用主义、非形式化归约（未做任何 UC/游戏跳跃证明，仅用简洁概率论与工程直觉）、重度 Win32/C++/wxWidgets/OpenSSL 手工实现**的风格。
2. **2009 年入职 MITRE（NSA / DHS / DoD 联邦安全机构）的制度与心理张力**：2009 年比特币刚上线并迅速引发敏感货币/匿名争议的同一年，Moses Liskov 正式入职承担涉密与联邦政府（含 NSA）密码咨询任务的 MITRE Corporation，至今深耕官方后量子标准，与中本聪强烈的反中心化金融与密码朋克自由主义基调存在显著反差。
3. **2008–2011 持续保持学术与联邦发表节奏**：并非真正的「2008–2011 学术消失节点」（4 年内持续产出 7+ 篇期刊/顶会/DTIC 论文）。

### 6.4 待补缺口（Open Gaps）
- 合法公开渠道获取其 MIT 2001 硕士论文（`48132986-MIT.pdf`）或已公开期刊抽印本，补测自然散文双空格率与拼写习惯；
- 核查其在 William & Mary 任教期间（2004–2009）是否教授过 C++ 系统编程或主持过开源软件项目。

> **综合定位**：Dr. Moses D. Liskov 拥有几乎无与伦比的**理论密码 + 电子现金 + 哈希构造 + 拜占庭容错（BFT）学术血统**，但其**纯理论/形式化方法定位、缺乏 C++/Windows 底层软件工程实证、2008–2011 持续学术发表以及 2009 年入职 MITRE 服务 NSA/DHS/DoD 的职业路径**构成多维度强张力。维持 **Group 2 次级观察档案** 评级，**不作任何身份归属结论**。
