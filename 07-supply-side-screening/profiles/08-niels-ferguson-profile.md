# 候选人全景档案 #08：Niels T. Ferguson（尼尔斯·T·弗格森）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/08-niels-ferguson-profile.md)  
> **建档日期**：2026-12-29  
> **所属分层**：供给侧 Phase 2 盲区扩容（工业界电子现金/密码核心池）+ Tier S 深审 **Group 3（高置信度强时间线负荷降权样本：2008–2010 Skein SHA-3 第一作者冲刺 + 4 篇 SHA-3 密码分析 + 出版《Cryptography Engineering》+ 微软全职四重叠加）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_ferguson.json`](../raw/provenance_manifest_profile_ferguson.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`profile_ferguson_fetch.py`](../scripts/profile_ferguson_fetch.py)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、维基百科/Wikidata、1993 Cypherpunks 原始归档邮件、IACR ePrint、Skein 官方归档页与 Crossref 学术档案构建（不含任何非公开个人隐私/住址/电话），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Niels T. Ferguson**（常用名 `Niels Ferguson`；注：公开资料未显示其持有博士学位，系荷兰出身的世界顶级密码学家与首席安全架构师） | Wikipedia REST API、Wikidata、1993 CWI/Cypherpunks 邮件署名 [已核实] |
| **精确出生日期** | **1965 年 12 月 10 日**（2008 年底恰为 **43 岁**，位于 1965–1978 核心波峰早端） | Wikipedia / 公开人物档案（生于荷兰埃因霍温 Eindhoven, Netherlands） [已核实] |
| **常驻地域与时区（1980s–2026）** | **荷兰（UTC+1）→ 美国华盛顿州 Redmond（美西 UTC-8）**：荷兰埃因霍温理工大学 → 阿姆斯特丹 CWI 与 **DigiCash** → Counterpane（与 Bruce Schneier 合作）→ 自创咨询公司 **MacFergus BV** → **Microsoft Corp.**（Redmond, WA，美西 **UTC-8**，任职逾二十年） | Wikipedia、NIST/Counterpane/Microsoft 公开履历 [已核实] |
| **历史邮箱** | `Niels.Ferguson@cwi.nl` / `niels@cwi.nl`（1993 年 CWI 时期）、DigiCash、MacFergus、Microsoft | `cyp-1993.txt:221417` 原始邮件头 [已核实] |
| **高等教育** | **Eindhoven University of Technology（荷兰埃因霍温理工大学）** — 数学专业（Mathematics）；随后在阿姆斯特丹 **CWI（荷兰国家数学与计算机科学研究中心）** 与 Stefan Brands、David Chaum 同组从事离线电子现金协议研究 | NIST/学术简介、1993 CWI 报告 `CS-R9318` [已核实] |
| **关键同名消歧（防误混）** | ① **Paul Ferguson**（`ferguson@icm1.icp.net` / `fiber.sprintlink.net`，1993–1994 Cypherpunks 邮件列表极高频发帖人，须与 `Niels Ferguson <Niels.Ferguson@cwi.nl>` 严格区分）；② 历史学家 **Niall Ferguson** | 本地 `cypherpunks-archives` 逐条 `From:` 核验清洗 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

Niels Ferguson 在密码学界声望极高（*Practical Cryptography* / *Cryptography Engineering* 合著者、Twofish / Fortuna / Skein 联合设计者、Microsoft BitLocker 架构师），但在消费级社交网络上保持高度克制：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **官方博客 / 著作官网** | ✅ 历史存在（企业博客与著作页） | ① Microsoft 任职期间在微软官方安全博客发表著名的 **2006 年 BitLocker 反后门声明**（*「Over my dead body」*）；<br>② 联合维护 [`schneier.com/academic/skein/`](https://www.schneier.com/academic/skein/) 与 `cryptographyengineering.com` |
| **LinkedIn / X / Twitter / GitHub** | ⚠️ 极低个人曝光 | 长期在 Microsoft 内部从事核心安全架构与 Windows 密码库工程，无高调消费级推特或个人开源博客 |
| **YouTube / 播客** | ⚠️ 仅会议报告与第三方引用 | 知名公开露面为 **CRYPTO 2007 Rump Session**（与 Dan Shumow 现场揭露 `Dual_EC_DRBG` NSA 后门）及 SHA-3 候选会议 |
| **早期密码学邮件列表（Cypherpunks / Usenet `sci.crypt`）** | ✅ **本仓库一手命中本人亲发 PGP 签名邮件！** | 在本仓库 `05-experiments-and-data/cypherpunks-archives/cyp-1993.txt:221417` 中完整留存其 **`1993-06-25 13:48:26 GMT`** 由 **`Niels Ferguson <Niels.Ferguson@cwi.nl>`** 亲发、经 **PGP 2.3.2** 签名的公告邮件（发布离线电子现金论文 *Single Term Off-Line Coins* `CS-R9318` 并推荐同事 Stefan Brands 论文）；1993–1997 Cypherpunks 归档另有多条讨论其离线电子现金与 DigiCash 的引用 |
| **IACR ePrint 档案** | ✅ **5 篇（其中 4 篇密集发布于 2009–2010 年！）** | `2009/113`（AURORA-512）、`2009/168`（ECOH）、`2009/378`（Edon-R）、`2010/273`（CubeHash）、`2023/1041`（Random Oracle Combiners） |
| **关于比特币的直接历史渊源** | ✅ 核心技术理念深刻影响了比特币设计，但本人非公开加密圈意见领袖 | ① 他与 Bruce Schneier 在 ***Practical Cryptography*（2003）** 中提出用 **`SHA-256(SHA-256(x))`（`SHA256d`）** 抵御 Merkle–Damgård 长度扩展攻击——这正是中本聪在比特币全栈采用的哈希构造；<br>② 2007 年揭露 NIST `Dual_EC_DRBG` 后门奠定了密码学界对 NIST 椭圆曲线的警惕情绪；但未见其公开发表关于中本聪身份归属的评论 |

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Archives）

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **~1990 – 1994** | **CWI（阿姆斯特丹）**（荷兰，**UTC+1**） | 密码协议研究员：与 David Chaum、Stefan Brands 同组，在 EUROCRYPT '93 / CRYPTO '93 发表奠基性离线电子现金论文 ***Single Term Off-Line Coins*** 与 ***Extensions of Single-Term Coins*** |
| **~1994 – 1997** | **DigiCash**（荷兰阿姆斯特丹，**UTC+1**） | **核心密码学家**：在电子现金之父 **David Chaum** 创办的 **DigiCash** 研发并部署世界上最早的商业盲签名电子现金系统 `eCash` |
| **~1998 – 2004** | **Counterpane Internet Security & MacFergus BV**（欧美） | 与 **Bruce Schneier**、Doug Whiting、John Kelsey、David Wagner 合作设计 AES 决赛算法 **Twofish**、流密码 **Helix**、以及 **Yarrow / Fortuna** 密码学安全伪随机数生成器；独立创立咨询公司 **MacFergus BV**；2003 年与 Schneier 合著经典教材 ***Practical Cryptography***（正式推广 **`SHA256d`** 双哈希构造） |
| **~2004 – 2020s（逾 20 年）** | **Microsoft Corp.**（华盛顿州 Redmond，**UTC-8**） | **Senior Cryptographer / Principal Security Architect**：<br>① **2006**：作为核心设计师打造 **Windows Vista BitLocker** 全盘加密架构（AES-CBC + Elephant diffuser），并在博客以名言 ***「Over my dead body」*** 强硬否认与政府合作植入后门；<br>② **2007-08（CRYPTO 2007）**：与 Microsoft 同事 **Dan Shumow** 在 Rump Session 震撼揭露 NIST SP 800-90 **`Dual_EC_DRBG`** 存在可被设计者掌控的椭圆曲线后门（2013 年经斯诺登文件证实确系 NSA 植入） |
| **2008 – 2010（极端高密度公开交付时间线）** | **Microsoft Corp.（Redmond UTC-8）+ NIST SHA-3 全球竞赛 + Wiley 新书出版** | ① **`2008-10-31`（与比特币白皮书发布同日！）**：**NIST SHA-3 竞赛首轮截稿日**——Niels Ferguson 作为**第一作者与核心设计者**正式提交 **Skein 哈希函数家族（Version 1.0）**与参考/优化 C 代码（合作者 Bruce Schneier、Stefan Lucks、Doug Whiting、Mihir Bellare、Tadayoshi Kohno、Jon Callas、Jesse Walker）；<br>② **`2008-11`**：紧随发布 **Skein Version 1.1** 勘误及参考/优化 C 代码修复；<br>③ **`2009-02`（比利时鲁汶）**：出席 **第一届 NIST SHA-3 候选会议**；密集在 IACR ePrint 发表对手算法密码分析 **`2009/113`**（AURORA-512）与 **`2009/168`**（ECOH）；<br>④ **`2009-04-29`**：发布 ***Skein Proofs of Security, Version 1.0***；<br>⑤ **`2009-09`**：发布 **Skein Version 1.2** 调整版，并发表 ePrint **`2009/378`**（Edon-R 相关性攻击）；<br>⑥ **`2010-03`**：与 Bruce Schneier、Tadayoshi Kohno 正式出版 350+ 页重磅教材 ***Cryptography Engineering***（Wiley）；<br>⑦ **`2010-05` 至 `2010-10`**：发表 ePrint **`2010/273`**（CubeHash 攻击）、出席 2010-08 加州圣巴巴拉 **第二届 SHA-3 候选会议**，并于 **`2010-10-01`** 发布 **Skein Version 1.3**、**`2010-10-25`** 提交 **NIST Round 3 Tweak Description** |

---

## 四、学术发表全集、经典著作与密码原语清单

### 4.1 已核实核心学术发表与著作（精选代表作）

| 年份 | 题名 | 会议 / 出版社 | 合作者 | 关联能力标签 |
|---:|---|---|---|---|
| 1993 | ***Single Term Off-Line Coins*** / ***Extensions of Single-Term Coins*** | **EUROCRYPT '93** / **CRYPTO '93** (`CWI CS-R9318`) | **独立作者** | **离线电子现金先驱（比比特币早 15 年）** |
| 1999 | *Twofish: A 128-Bit Block Cipher* / *How To Forget a Secret* | AES Candidate / STACS '99 | Bruce Schneier, Doug Whiting, John Kelsey, David Wagner 等 | 对称密码与工程实现 |
| 2000 | *Yarrow-160: Notes on the Design and Analysis of the Yarrow PRNG* | SAC 1999 / LNCS | John Kelsey, Bruce Schneier | 密码学安全随机数 |
| 2003 | ***Practical Cryptography***（提出 **`SHA256d`** 防长度扩展） | John Wiley & Sons | **Bruce Schneier** | **双 SHA-256 工程安全设计指南** |
| 2006 | *AES-CBC + Elephant Diffuser: A Disk Encryption Algorithm for Windows Vista* | Microsoft Technical Report | **独立作者** | **Windows 原生 C/C++ 密码工程（BitLocker）** |
| **2007** | ***On the Possibility of a Back Door in the NIST SP800-90 Dual Ec Prng*** | **CRYPTO 2007 Rump Session** | **Dan Shumow** (Microsoft) | **揭露 NIST 椭圆曲线 NSA 后门** |
| **2008–10** | ***The Skein Hash Function Family***（v1.0–v1.3，进入 SHA-3 五强决赛） | NIST SHA-3 Competition | **第一作者**（with Lucks, Schneier, Whiting, Bellare, Kohno, Callas, Walker） | 哈希函数设计与 C 代码实现 |
| **2009–10** | 4 篇 SHA-3 候选算法密码分析（AURORA-512 / ECOH / Edon-R / CubeHash） | IACR ePrint `2009/113`, `168`, `378`, `2010/273` | Stefan Lucks, Michael Halcrow, Peter Novotney, Kerry McKay | 高强度哈希密码分析 |
| **2010** | ***Cryptography Engineering: Design Principles and Practical Applications*** | John Wiley & Sons | Bruce Schneier, Tadayoshi Kohno | 密码工程权威教材 |
| 2023 | *Random Oracle Combiners: Breaking the Concatenation Barrier...* | IACR ePrint `2023/1041` | Yevgeniy Dodis 等 | 哈希随机预言机理论 |

---

## 五、一手文档取证：1993 Cypherpunks 原始邮件与文风实测

直接抽取本仓库本地 `cypherpunks-archives/cyp-1993.txt:221417–221485` 中 **Niels Ferguson 于 `1993-06-25 13:48:26 GMT` 亲发并经 PGP 2.3.2 签名的原始邮件** 进行实测：
1. **句末空格实测**：**`0 / 7`（0.0% 双空格，100% 稳定句末单空格）**——如 `"...electronic form. It has..."`、`"...electronic cash. The following..."`、`"...previous systems. Instead of..."`、`"...possible challenges. The withdrawal..."`、`"...Representation Problem". It can be..."`，与中本聪 93%+ 句末双空格习惯截然相反（注：按反伪装框架仅作软参考）；
2. **拼写与语言习惯**：虽为荷兰籍欧洲学者，但 1993 年邮件中自然使用美式拼写 **`organization`**（*「without contacting any central organization」*），且签名档充满典型 1990s Unix/C 极客幽默（`#include<stddisclaimer>` + 刘易斯·卡罗尔《海象与木匠》诗句）；
3. **工具链实证**：长期深耕 **Windows 核心系统与 MSVC/C/C++（Microsoft BitLocker 超过二十年）** 以及底层 C 优化代码（Skein 参考与优化实现），技术工程能力完全达到甚至超越中本聪级别。

---

## 六、与中本聪画像的平衡评估（不作身份指认）

### 6.1 决定性的 2008–2010 四重负荷冲突（决定其归入 Group 3）
尽管 Niels Ferguson 在「离线电子现金（DigiCash）+ `SHA256d` + 揭露 NIST `Dual_EC_DRBG` 后门 + Windows C/C++ 底层工程（BitLocker）+ 强硬反政府后门立场（*Over my dead body*）」五个维度上几乎像**为中本聪量身定制的能力模板**，但一手时间线审计揭示了**几乎不可能并行的 2008–2010 公开工作量**：
1. **精准撞车 `2008-10-31`（同日截稿！）**：比特币白皮书发布于 `2008-10-31`，而 **NIST SHA-3 竞赛首轮截稿日同样是 `2008-10-31`**——Niels Ferguson 是决赛算法 **Skein 的第一作者与核心代码作者**，随后在 2008 年 11 月立刻发布 v1.1 勘误与代码修复；
2. **2009–2010 全程高密度公开学术与工程交付**：在 **Microsoft 全职任职**的前提下，2009–2010 两年间他同时交付了 **Skein v1.2 / v1.3 / 安全性证明 / NIST Round 3 调整**、**4 篇 IACR ePrint 哈希密码分析论文（`2009/113`, `168`, `378`, `2010/273`）**、赴鲁汶与圣巴巴拉出席 **两届 SHA-3 国际会议**，并完成 **350+ 页专著 *Cryptography Engineering*（2010 年 3 月出版）** 的撰写与校稿；
3. **公开高知名度大厂首席架构师身份**：作为微软全职核心密码架构师，受严格公司 IP 协议约束，且其在 1993 原始 Cypherpunks 邮件中呈 100% 句末单空格与美式拼写。

### 6.2 客观历史定位
- 更合理的历史解释是：**中本聪深度研读并吸收了 Niels Ferguson（与 Bruce Schneier）的著作与研究成果**——直接采用了 *Practical Cryptography*（2003）推荐的 **`SHA256d`** 双哈希防长度扩展模式，并受到 Ferguson & Shumow（CRYPTO 2007）揭露 **`Dual_EC_DRBG` NSA 后门** 的警示而避开 NIST 随机曲线 `secp256r1` 改选 Koblitz 曲线 `secp256k1`！

> **综合定位**：Niels T. Ferguson 很可能是**对中本聪技术选型影响最深远的在世密码学思想来源之一**（`SHA256d` + 警惕 `Dual_EC_DRBG` + DigiCash 离线电子现金传统），但其 **2008-10-31 同日领衔 Skein SHA-3 提交 + 2009–2010 4 篇密码分析 + 出版《Cryptography Engineering》+ 微软全职** 的四重公开负荷构成极强的时间线降权依据。维持 **Group 3（已降权归档）** 评级，**不作任何身份归属结论**。
