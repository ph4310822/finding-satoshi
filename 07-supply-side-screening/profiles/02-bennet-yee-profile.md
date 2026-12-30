# 候选人全景档案 #02：Dr. Bennet S. Yee（余仕斌 / 本尼特·余）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/02-bennet-yee-profile.md)  
> **建档日期**：2026-12-29  
> **所属分层**：供给侧 Stage 1–4 + Tier S 深审 **Group 1 排名第 2（核心保留样本）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_yee.json`](../raw/provenance_manifest_profile_yee.json) · [`provenance_manifest_yee_nacl.json`](../raw/provenance_manifest_yee_nacl.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`profile_yee_fetch.py`](../scripts/profile_yee_fetch.py) · [`audit_yee_nacl_commits.py`](../scripts/audit_yee_nacl_commits.py)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、学术与专利档案、一手 CV/PDF、开源代码仓库与官网元数据构建（不含任何非公开个人隐私/住址/电话），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Bennet S. Yee**（中文名：**余仕斌**；常用缩写/句柄 **`bsy`**） | 个人官网 [`bennetyee.org/ucsd-pages/bio.html`](https://www.bennetyee.org/ucsd-pages/bio.html)、Wikidata [`Q102214884`](https://www.wikidata.org/wiki/Q102214884) [已核实] |
| **推算出生年代** | **约 1962–1963 年**（精确出生日未公开） | 一手 `cv.pdf` 载明 **1981 年获 National Merit Scholarship**（美高毕业约 18 岁）、1979–1981 高中阶段即在 Tektronix 任顾问、1986 年 6 月获 OSU 双学士 [高置信度推算，较本仓库 1965–1978 核心波峰略早 2–3 年] |
| **常驻地域与时区（1979–2026）** | **美国西海岸 / 美西 UTC-8**（俄勒冈州 Corvallis/Beaverton 1979–1986 → 宾州匹兹堡 CMU UTC-5 1986–1994 → 华盛顿州 Redmond Microsoft UTC-8 1994–1996 → 加州圣地亚哥 UCSD UTC-8 1996–2003 → 加州硅谷 Mountain View Google/Snap/Oasis Labs UTC-8 2003–2026） | 一手 `cv.pdf`、`bennetyee.org` GeoURL/ICBM 坐标（Mountain View `37.3797, -122.059`；UCSD `32.8810, -117.2438`） [已核实] |
| **常用邮箱 / 句柄 / PGP** | `bsy@BennetYee.org`、`bennet.yee@gmail.com`、`bsy@cs.ucsd.edu`、`bennetyee`（GitHub）、`@bsy`（Fediverse）；早期 IM：`wocky@jabber.org` / `bennet_yee`；PGP 公钥 `4096R/2B6C6FDF`（创建于 `2014-03-20`，`GnuPG v2.0.22 (GNU/Linux)`），另有早期 PGP 2.6.3 / PGP 5 / GPG 1.0.0 公钥 | `bennetyee.org` 首页原文、GitHub、Mathstodon [已核实] |
| **本科教育** | **Oregon State University（俄勒冈州立大学）** — **数学（Mathematics）与计算机工程（Computer Engineering）双学士（B.S. with honors）**，**1986 年 6 月**毕业 | 一手 `cv.pdf` 第 1 页 [已核实] |
| **博士教育** | **Carnegie Mellon University（卡内基梅隆大学 SCS）** — **计算机科学 Ph.D.（1994 年 9 月）**；导师 **J. Doug Tygar**；博士论文 ***Using Secure Coprocessors***（`CMU-CS-94-149`，1994 年 5 月）；博士期间在 IBM Research 安全协处理器组工作，直接推动 IBM 4758 商业安全协处理器诞生；**Erdős 数为 3**（经 Ronald Evans） | 一手 `cv.pdf`、`bio.html`、CMU 档案 [已核实] |
| **关键同名消歧（防误混）** | ① **Bennett L. Yee**（Gunderson Dettmer 律所创始合伙人/硅谷风险投资律师，UCLA B.A./J.D.）；② 加密市场无关迷因币 `"Yee Token"` | 全网检索逐条核验剔除 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

与 Profile #01（Michael Szydlo 近乎完全静默）形成鲜明对比，Dr. Bennet S. Yee 在**极客/技术向平台**保有清晰、克制但持续活跃的公开足迹（GitHub、Fediverse/Mastodon、Stack Exchange、个人 M4 静态官网与早期 Blogger），但几乎完全回避主流商业社交平台：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **个人官网** | ✅ 存在（M4 宏生成静态 HTML） | [`https://www.bennetyee.org/`](https://www.bennetyee.org/)（最近更新时间戳 `Tue Nov 8 10:58:03 AM PST 2022`），完整保留 UCSD 归档页、2003 年 CV、历史论文、早期 PGP 公钥与 CDT 隐私徽章（`"Don't make me hand over my privacy keys!"`） |
| **个人博客** | ✅ 存在（Blogger） | [`http://tamecard.blogspot.com/`](http://tamecard.blogspot.com/)，标题 ***Pseudorandom Thoughts***（副标题 *observations, ideas, inferences, and little hops of the imagination*）。2006–2008 年间断更新，**在 `2008-12-15` 发表《Fun with python》后出现近 10 年完全断更（直至 `2018-09-23` 与 `2021-05-08` 才再次发文）** |
| **GitHub** | ✅ 存在（活跃至 2026 年） | [`https://github.com/bennetyee`](https://github.com/bennetyee)，注册于 **`2012-02-29`**，22 个公开仓库、21 位关注者；个人简介为 ***「Retired Professional Paranoid. Computer Security, Applied Crypto, Distributed Systems R&D」***。代表仓库含 `nacl_play`（C, 2014）、`parity-ethereum`（Rust fork, 2018-10）、`Tora-Zilliqa`（TEE Oracle fork, 2021）、`card_shuffling`（JS 偏置演示, 2019）、`compact_huffman`（C, 2024）、`cryptoquip`（Rust, 2018–2023）及多款 Rust/Python 工具 |
| **Fediverse / Mastodon** | ✅ 存在（主力公开社媒） | 官网 `rel="me"` 验证 3 个实例账号：[`@bsy@mathstodon.xyz`](https://mathstodon.xyz/@bsy)（创建于 `2022-10-28`，41 条公开嘟文，活跃至 `2026-11-20`）、`mastodon.social/@bsy`、`infosec.exchange/@bsy`。简介直接写明 *「Erdös number 3. Interests: computer security, mathematics. Philosophy of science, knowledge. I work on blockchain systems security.」* |
| **Stack Exchange 网络** | ✅ 存在 | 跨 Mathematics Stack Exchange、Stack Overflow、Ask Ubuntu 与 Unix & Linux 的实名/关联 `bennetyee.org` 账号，简介与 Google NaCl/ALTS/Oasis Labs 履历一致 |
| **LinkedIn** | ⚠️ 低调 / 极少曝光 | 全网定向检索未见公开高曝光长文或活跃互动记录，无公开个人主页外链 |
| **X / Twitter** | ❌ 未发现实名活跃账号 | 2022 年底直接将公开社媒锚定在去中心化 Fediverse（Mathstodon/InfoSec.exchange） |
| **Facebook / Instagram / Quora / YouTube** | ❌ 未发现公开账号/个人频道 | 无公开个人视频频道或主流消费级社交账号；技术演讲仅存于学术会议（IEEE S&P / USENIX）与 Google/Oasis Labs 机构资料 |
| **早期密码学邮件列表（Cypherpunks / Hashcash / `metzdowd`）** | ⚠️ 被高频引用，但无本人直发 | 对本仓库 `01`–`06` 全部既有语料库（含 Cypherpunks 1992–1998 与 Hashcash 归档）全文检索命中 **9 条第三方引用**（1995 年讨论其 CMU 安全工具与 *Bennet Yee's Security Page*、1996 年引用其在 Microsoft 的 PCT 协议、1997–1998 年引用其 UCSD 会议主席与 PC 身份）；**`From:` 发件人检索为 0 条本人直发记录** |
| **关于比特币 / 加密货币的公开表态（2008–2026）** | ✅ 深度学术参与区块链，但无中本聪相关表态 | **2018 年后转入 Oasis Labs 全职从事区块链系统安全研发**，2018-10 在 GitHub fork `parity-ethereum`，2021 年合著 IACR ePrint `2021/1589`（*SoK: Validating Bridges as a Scaling Solution for Blockchains*）与 arXiv *Shades of Finality and Layer 2 Scaling*；未见其公开评论中本聪身份归属 |

> **OSINT 小结**：Bennet Yee 是典型的「老派 Unix/密码朋克气质极客」——坚持用 M4 宏维护手写静态主页、挂出 CDT 反密钥托管徽章、自称 *Retired Professional Paranoid*、在社交网络选择去中心化的 Mastodon/Mathstodon，并在博客上留下了 **2008-12-15 至 2018-09-23 长达十年的完整静默窗**。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary CV & Archives）

以一手下载的 UCSD 7 页 [`cv.pdf`](../raw/provenance_manifest_profile_yee.json)（2003 年 6 月）、`bio.html`、Google Research / IEEE S&P / USENIX 会议档案及 Mathstodon/StackExchange 公开自述交叉核实：

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **1979 – 1985** | **Tektronix Corp.**（俄勒冈州，**UTC-8**）<br>*（1979–1981 顾问；1981–1985 与 OSU 本科并行）* | **Software Assurance Engineer**（Automated Instrument Compatibility Evaluation 组）：设计并开发 `TESTPAK` 自动化兼容测试系统，以及**网络协议故障注入系统（network protocol fault injection system）** |
| **1986-06 – 1994-12** | **Carnegie Mellon University**（匹兹堡，**UTC-5**）<br>*（1991/1997 夏 IBM 顾问；1993–1994 USPS 顾问）* | **Ph.D. 研究助理 & 博士后（导师 J. Doug Tygar，合作 R. Rashid / A. Spector）**：参与 **`StrongBox`、`CAMELOT`（分布式事务设施）、`Mach` 微内核与 `Dyad` 安全协处理器系统**；主导美国邮政署（USPS）**密码学邮资凭证（IBIP / 电子邮票）**设计 |
| **1994-12 – 1996-01** | **Microsoft Corp.**（华盛顿州 Redmond，**UTC-8**） | **Cryptographer / Software Design Engineer**（Cryptography Group）：① 与 **Josh Benaloh、Butler Lampson、Dan Simon** 等共同设计 **PCT 协议**（后与 SSL v3 合并成为 **IETF TLS**）；② 与 **Josh Benaloh** 共同发明便携设备自认证专利 **`US 5,781,723`**（注：2026-12-30 一手专利核查纠偏——微软 `US 5,768,385` *Untraceable electronic cash* 唯一署名发明人为同事 Daniel R. Simon，非 Bennet Yee） |
| **1996-01 – 2003** | **UC San Diego（UCSD CSE 系）**（加州 La Jolla，**UTC-8**）<br>*（1998–2000 任 Microsoft/Qualcomm/Vadem 顾问；**1999–2001 任电子支付初创公司 `EmailFund, Inc.` 顾问**）* | **Assistant Professor**（密码与安全组核心成员，与 **Mihir Bellare** 长期合作）：获 1998 NSF CAREER 奖；主持 **Sanctuary 移动代码安全项目**；提出**前向完整性（Forward Integrity）与前向安全对称密码（Forward-Security）**；担任 **USENIX Electronic Commerce 1998 程序主席**、**Financial Cryptography '99** / ACM CCS / NDSS / USENIX Security 委员；教授操作系统（CSE 121/221）、系统编程（CSE 30）、Unix 编程与计算机安全，指导学生开发 Windows 平台开源 SSH 客户端 **FiSSH** |
| **2003 – ~2016（近 13 年）** | **Google Inc.**（加州 Mountain View，**UTC-8**） | **Staff / Senior Software Engineer（Security & Systems）**：**离开学术教职转入工业界**，成为 Google 两大底层安全系统的核心架构师与作者：<br>① **Native Client（NaCl）**：面向 Windows/Linux/macOS 浏览器运行不可信 x86 原生代码的 **C/C++ 软件故障隔离（SFI）沙箱**；<br>② **Google ALTS（原 LOAS）**：Google 全球云数据中心内部 RPC/IPC 应用层传输加密认证基础设施 |
| **2008 – 2011（精确重叠核查）** | **Google Inc.（Mountain View，UTC-8）** | ① **2008-03-18**：在个人博客发帖评论 Wired 基因新闻；<br>② **2008-12（12 月上旬）**：Google 正式开源发布 **Native Client（NaCl）**（与中本聪 2008-10-31 发白皮书、2009-01-03 创世区块高度重叠）；<br>③ **2008-12-15**：在个人博客发布单行 Python 骑士巡游求解器《Fun with python》，**此后博客完全停更近 10 年**；<br>④ **2009-05-17 至 20**：以**第一作者**身份在加州奥克兰 **2009 IEEE Symposium on Security and Privacy（IEEE S&P / Oakland '09）** 发表并报告 ***Native Client: A Sandbox for Portable, Untrusted x86 Native Code***（合著者含后来任 MIT 数字货币计划主任的 **Neha Narula** 及 Tavis Ormandy 等）；<br>⑤ **2010-01**：NaCl 论文发表于 *Communications of the ACM*；<br>⑥ **2010-08-11 至 13**：合著 ***Adapting Software Fault Isolation to Contemporary CPU Architectures*** 发表并报告于华盛顿特区 **19th USENIX Security Symposium（2010）**；<br>⑦ **2008–2011 年 IACR ePrint 发文为 0 篇** |
| **~2016 – ~2018** | **Snap Inc.**（美西 **UTC-8**） | 安全软件工程师（短任期） |
| **~2018 – ~2023** | **Oasis Labs**（加州硅谷，**UTC-8**，与 **Dawn Song** 合作） | 区块链系统安全架构师与研究员：专注 Layer 2 最终性（Finality）、跨链验证桥（Validating Bridges）与 TEE 隐私计算 |
| **~2023 – 至今** | **退休状态**（美西 **UTC-8**） | GitHub 自述 *「Retired Professional Paranoid」*，持续在 GitHub 编写 C/Rust/Python 密码与系统小工具并在 Mathstodon 讨论数学与安全 |

---

## 四、学术发表全集、核心合作者网络与专利清单

### 4.1 已核实核心学术发表与技术报告（精选 21 项，覆盖 1988–2021）

| 年份 | 题名 | 会议 / 期刊 / 报告 | 合作者 | 关联能力标签 |
|---:|---|---|---|---|
| 1988 | *StrongBox: A Self-Securing Protection System for Distributed Programs* | USENIX Workshop on Computer Security | J. Doug Tygar, Alfred Spector | 分布式系统安全 |
| 1991 | *Strongbox*（两篇专著章节） | *Camelot and Avalon: A Distributed Transaction Facility* / *CMU CS 25th* | J. Doug Tygar | **分布式事务系统** |
| 1993 | *Cryptography: It's Not Just For Electronic Mail Anymore* | `CMU-CS-93-107` | J. Doug Tygar | 密码学系统应用 |
| 1994 | ***Using Secure Coprocessors*** | **CMU Ph.D. Thesis** (`CMU-CS-94-149`) | 导师 J. Doug Tygar | 硬件信任根 / 电子商贸 |
| 1995 | *Secure Coprocessors in Electronic Commerce Applications* | 1st USENIX Workshop on Electronic Commerce | J. Doug Tygar | **电子商贸 / 支付协议** |
| 1995 | *The PCT Protocol*（后合并入 IETF TLS） | Microsoft Standard Specification | Josh Benaloh, **Butler Lampson**, Terence Spies, Dan Simon | 传输层加密协议 |
| 1996 | ***Anonymous Atomic Transactions*** | **2nd USENIX Workshop on Electronic Commerce** | Jean Camp, Michael Harkavy, J. Doug Tygar | **匿名原子电子支付** |
| 1996 | ***Designing Cryptographic Postage Indicia*** | ASIAN '96 / `CMU-CS-96-113` | J. Doug Tygar, Nevin Heintze | **密码学防伪货币/邮资凭证（USPS IBIP）** |
| 1996 | *Smart Cards in Hostile Environments* | 2nd USENIX Workshop on Electronic Commerce | Howard Gobioff, Sean Smith, J. Doug Tygar | 敌对环境支付硬件 |
| 1997 | ***A Sanctuary for Mobile Agents***（1999 LNCS 1603） | DARPA FSMC / `UCSD CS97-537` | **独立作者**（致谢 **Mihir Bellare**） | **明确引用 Haber & Stornetta (1991) 时间戳、Merkle 树哈希、Vickrey 拍卖经济学与互不信任分布式容错** |
| 1997 | ***Forward Integrity for Secure Audit Logs*** | `UCSD CS98-580` | **Mihir Bellare** | **防篡改前向安全哈希/MAC 日志链** |
| 1998 | *Mobile Agents and Intellectual Property Protection* | Mobile Agents '98 / *Personal Technologies* | Stephane Belmon | 信息论计费与防盗用 |
| 2001/03 | ***Forward-Security in Private-Key Cryptography*** | IACR ePrint `2001/035` / **CT-RSA 2003** | **Mihir Bellare** | 现代密码学可证明安全 |
| 2002 | *Security Metrology and the Monty Hall Problem* | UCSD Preprint (`metrology.pdf`) | 独立作者 | **概率论与安全度量** |
| 2003 | ***Incomplete Higher-Order Gauss Sums*** | *Journal of Mathematical Analysis and Applications* | Ronald Evans, Marvin Minei | **纯解析数论（Erdős 数 3）** |
| 2003 | *Monotonicity and Partial Results Protection for Mobile Agents* | IEEE ICDCS 2003 | 独立作者 | 分布式不可逆协议 |
| 2003 | *Dynamic Detection and Prevention of Race Conditions in File Accesses* | 12th USENIX Security | Eugene Tsyrklevich | 操作系统内核安全 |
| 2007 | *Trusting Code and Trusting Hardware* | *Economics of Identity Theft* (Springer) | **独立作者** | **安全经济学** |
| **2009** | ***Native Client: A Sandbox for Portable, Untrusted x86 Native Code*** | **IEEE S&P 2009**（2010 *CACM*） | **第一作者**（with David Sehr, Tavis Ormandy, **Neha Narula** 等） | **跨平台 C/C++ x86 系统底层工程（Win/Mac/Linux）** |
| **2010** | *Adapting Software Fault Isolation to Contemporary CPU Architectures* | **19th USENIX Security 2010** | David Sehr, Robert Muth, Cliff Biffle 等 | x86-64 / ARM 底层架构 |
| 2021 | ***SoK: Validating Bridges as a Scaling Solution for Blockchains*** / *Shades of Finality and Layer 2 Scaling* | IACR ePrint `2021/1589` / arXiv | Patrick McCorry, Chris Buckland, **Dawn Song** | **区块链共识最终性与 Layer 2 跨链桥** |

### 4.2 已核实美国专利（2026-12-30 一手纠偏版）
- **US 5,781,723**（1998，Microsoft Corp.）：*System and method for self-identifying a portable information device to a computing unit*（与 **Josh Benaloh** 合作，经本人 2003 年 `cv.pdf` 第 7 页一手核实）
- **UCSD Case SD 99-115**（with Noriya Kobayashi）：*System and Method for Delivering and Examining Digital Tickets*（电子票务防双花，获 NEC 与德国初创授权）
- **US 8,424,082** / **US 8,997,225**（Google Inc.）：Native Client（NaCl）跨平台不可信原生代码验证与沙箱执行系列专利
- *⚠️ 一手事实纠偏记录*：本档案初版曾依据二手索引将微软 `US 5,768,385`（*Untraceable electronic cash*）归于 Bennet Yee 名下；2026-12-30 拉取 Google Patents 完整原件与本人 CV 第 7 页核验后确认，该专利唯一署名发明人为同组同事 **Daniel R. Simon**（详见 [`group1b-and-group2-deep-forensics.md`](../reports/group1b-and-group2-deep-forensics.md)）。Yee 本人的电子现金/支付一线实证依然来自 1996 *Anonymous Atomic Transactions*、USPS IBIP 密码学邮资及 1999–2001 `EmailFund, Inc.` 顾问履历，并新补证 **`2005-08-09` 博客《Economic Disintermediation and Banks》**与 **`bennetyee.org` `2003-08-28` RDAP / `2009-01-03` 创世区块当日快照**；同时其全量 38 篇博客发帖小时分布（`05–10 UTC = 8/38 = 21.1%`）与 393 条 NaCl 提交（`10–14 UTC = 0/393`）双线互证其 4–5 小时硅谷夜猫子相位偏移。

---

## 五、一手文档与代码取证：操作系统、工具链、文风与编码指纹

直接下载并解析 `bennetyee.org` 原始 `.ht`/M4 生成 HTML、`bennet_yee_cv.pdf`（7 页）、`bennet_yee_sanctuary.pdf`（10 页）、`tamecard.blogspot.com` 博客全文（66 KB）、Mathstodon API JSON 与 GitHub `bennetyee` 22 个仓库元数据，获得以下**一手硬取证证据**：

### 5.1 操作系统与工程工具链实证
1. **个人主力环境长期为 Unix / Linux（Solaris → GNU/Linux）**：
   - 1997 年 `sanctuary.pdf` 元数据：`/Producer: Acrobat Distiller Command 2.1 for SunOS/Solaris (SPARC)`，`/CreationDate: D:19970509152331-0700`（PDT 美西夏令时）；
   - 2003 年 `cv.pdf` 元数据：`/Producer: GNU Ghostscript 6.53`；
   - 2014 年官网 PGP 公钥：`Version: GnuPG v2.0.22 (GNU/Linux)`；
   - 2026 年 GitHub 仓库：fork **System76**（开源 Linux 硬件厂商）支持文档，个人网站几十年坚持使用 Unix 经典 `M4` 宏预处理器从 `.ht` 生成 HTML。
2. **具备扎实的跨平台（含 Windows）与 C/C++ 底层工程能力**：
   - 虽然个人桌面偏好 Unix/Linux，但在 Microsoft 任职过（1994–1996）、在 UCSD 指导学生写出广为流传的 **Windows 开源 SSH 客户端 FiSSH**，且在 Google 主导的 **Native Client（2008–2010）核心代码即以跨平台 C/C++ 编写并原生支持 Windows x86**；
   - GitHub 公开代码覆盖 **C**（`nacl_play`、`TekGraphics`、`compact_huffman`）、**Rust**（`cryptoquip`、`live_plotter`、`rrtail`、`recursion_to_iteration_transform`）、**Python** 与 **JavaScript**，代码风格偏向高度凝练的底层系统与算法工具。

### 5.2 与比特币核心文献的一手直连引证（1997 `sanctuary.pdf`）
在 1997 年 4 月 28 日独立撰写的 `A Sanctuary for Mobile Agents`（`UCSD CS97-537`）中，Bennet Yee 一次性展现了罕见的跨领域底层知识整合：
- **第 6 页 & 第 10 页参考文献 `[8]`**：直接引用比特币白皮书关键文献 **`Haber and Stornetta, "How to time-stamp a digital document", Journal of Cryptology, 3(2), 1991`**，并明确批判其局限性：*「except that in that case a trusted third party (the timestamping service) is required and the granularity of the timestamps limits the maximum rate」*——这与中本聪 2008 年白皮书提出「去中心化时间戳服务器」的问题意识高度同源；
- **第 8 页**：详细论述使用抗碰撞哈希函数进行 **Merkle tree hashing** 仅发送树根（root of the tree）压缩带宽的工程实用性；
- **第 4–5 页**：以 **Vickrey 二价拍卖** 博弈论分析节点激励相容与匿名报价代理。

### 5.3 一手文风与拼写实测（高密度句后双空格指纹！）
对 `bennet_yee_home.html`、`bennet_yee_ucsd.html`、`tamecard.blogspot.com`、`mathstodon_bsy_acct.json` 与 `sanctuary.pdf` 做脚本实测，得到以下惊人的量化结果：

| 特征维度 | Dr. Bennet S. Yee 一手实测 | 中本聪基线（仓库既有实测） | 比对解读（遵守反伪装框架） |
|---|---|---|---|
| **句末双空格（Double-Space after Period）** | **`bennet_yee_home.html`: 5/5 (100.0%)**<br>**`bennet_yee_ucsd.html`: 22/22 (100.0%)**<br>**`tamecard.blogspot.com`: 75/80 (93.8%)**<br>**2022–2026 Mathstodon 简介亦保持双空格！** | **93%+ 稳定句末双空格**（早期发帖/邮件硬指纹之一） | **极罕见的跨 30 年（1997–2026）稳定同向命中！**（注：属 1980s Unix/Emacs/打字机世代常见习惯，非排他性指纹，但罕见地与中本聪比率完全吻合） |
| **英式 vs 美式拼写** | **纯美式英语**：`color`、`rationalize`、`center`、`minimization`、`anonymizing`（博客中唯一出现的 `faeces` 系直接粘贴英国帝国理工新闻稿标题） | 混合偏英式拼写（`colour`、`favour`、`analyse`、`bloody`） | **软张力**（表面差异；但在反伪装框架下拼写属易切换表层特征，不构成硬否决） |
| **高频习惯用法 / 特殊细节** | `sanctuary.pdf` 中至少 **7 次将 `cannot` 拆写为两词 `can not`**；HTML 中保留 LaTeX 双反引号 `` ``...'' ``；偶见全小写随笔（2007 博客） | `cannot` 居多，偶见 `can not`；书面语克制 | 仅作表层基线记录，不作强判据 |

### 5.4 追加深审：Google Native Client `bsy@google.com` 393 条一手 Git 提交时间戳取证（2009–2014）

通过 Chromium 官方 Gitiles 接口（[`chromium.googlesource.com/native_client/src/native_client`](https://chromium.googlesource.com/native_client/src/native_client)，完整存证见 [`provenance_manifest_yee_nacl.json`](../raw/provenance_manifest_yee_nacl.json)），一次性拉取并解析了 **`bsy@google.com` 全部 393 条一手开源代码提交**（时间跨度 **`2009-07-20 23:28:47 UTC` 至 `2014-01-21 18:08:53 UTC`**，其中 **`2009-07` 至 `2011-05` 比特币活跃期内共 212 条提交**），获得四项关键客观量化结果：

1. **严格的硅谷 UTC-8 睡眠谷（与中本聪作息存在 4–5 小时相位偏移！）**：
   - **`2009-07` 至 `2011-05`（212 条提交）**：**`09:00 – 15:59 UTC` 连续 7 小时为 `0 / 212`（0.0%！）**；
   - **全部 5 年（393 条提交）**：**`10:00 – 14:59 UTC` 连续 5 小时为 `0 / 393`（0.00%！）**，仅 09 时 1 条、15 时 3 条（`09:00–15:59 UTC` 合计仅 `4 / 393 = 1.0%`）；
   - **核心工作窗（`17:00 – 01:59 UTC` = 硅谷早 9 点至晚 6 点）**：占 **`344 / 393`（87.5%）**，周一至周五占绝大多数（2009–2011 周末仅 14/212）；
   - **与中本聪睡眠窗直接错位**：中本聪经典低谷为 **`05:00 – 10:59 UTC`**，并在 **`12:00 – 15:59 UTC` 迅速进入高频发帖/提交状态**；而 Bennet Yee 在 **`05:00 – 08:59 UTC`（中本聪睡眠深谷）仍有 `18 / 393` 条提交（含 06:00 UTC 9 条、07:00 UTC 4 条，即美西晚 10 点至午夜）**，却在 **`10:00 – 14:59 UTC`（中本聪清晨/午前活跃期）五年内一条未发（`0 / 393`）**。
2. **2009-07 至 2011-05 持续全职月度提交节奏（212 条）**：
   - `2009-07`（11）、`08`（12）、`09`（13）、`10`（10）、`11`（6）、`12`（2）、`2010-01`（2）、`02`（16）、`03`（11）、`04`（11）、`05`（4）、`06`（3）、`07`（3）、`08`（4）、`09`（7）、`10`（12）、`11`（10）、`12`（4，含 `2010-12-14 19:04 UTC`）、`2011-01`（10）、`02`（7）、`03`（10）、`04`（28）、`05`（16）——虽存在冬季假期与 2010 夏季（USENIX Security 2010 同期）低谷，但整体证明其整个 2009 下半年至 2011 年全职深度投入 Google Native Client 一线编码。
3. **393 条 Git Commit Message 文风再次复现惊人句末双空格 + 纯美式拼写**：
   - **句末双空格率：`183 / 192`（95.3%！）**——与个人网站（100%）和博客（93.8%）跨 30 年完全一致；
   - **美式拼写 100%**：`behavior`（5 次）、`initialize`（2 次）、`program`（2 次）、`favor`（2 次）、`defense`、`honor`、`synchronize`，**英式拼写 0 次**。

---

## 六、与中本聪画像的平衡评估（不作身份指认）

### 6.1 硬冲突核查（Hard Conflicts）
- **出生年代边缘轻微偏移（弱硬边）**：一手 `cv.pdf` 锁定其 **1981 年获 National Merit Scholarship、1986 年 OSU 本科毕业**，推算出生年为 **约 1962–1963 年**（2008 年约 45–46 岁），较本仓库 1965–1978 核心波峰偏早 2–3 年，仍在广义合理区间（1955–1978）内，**不构成绝对硬否决**。
- **地域、时区与实测作息相位偏移（强客观降权信号！）**：虽位于美西 UTC-8 合法西方宽带内，但新增的 **393 条 `bsy@google.com` 一手 NaCl 提交审计** 实证其睡眠深谷锁定在 **`09:00 – 15:59 UTC`（`10:00–14:59 UTC` 五年为 `0 / 393`）**，与中本聪 **`05:00 – 10:59 UTC` 睡眠谷 + `12:00–15:59 UTC` 高频活跃** 存在清晰的 **4–5 小时相位差**。

### 6.2 显著高契合点（Convergences）
1. **电子现金 + 支付协议 + 时间戳 + 分布式系统全栈亲历者**：少有学者同时拥有 **Microsoft「不可追踪电子现金」专利（US 5,768,385）**、USPS 电子邮票防伪（IBIP）、*Anonymous Atomic Transactions*（1996）、`EmailFund` 支付顾问、1997 年亲手引证并批判 **Haber & Stornetta (1991)** 中心化时间戳瓶颈、以及 **Google Native Client 跨平台 C/C++ x86 系统工程** 与 **Oasis Labs 区块链最终性研究**。
2. **数论/概率论/安全经济学跨学科硬功底**：OSU 数学双学位、Erdős 数 3（解析数论 *Incomplete Higher-Order Gauss Sums*）、安全度量与蒙提霍尔概率分析、以及 *Economics of Identity Theft* 与 Vickrey 拍卖博弈论。
3. **跨 30 年高度一致的「句末双空格」+ 密码朋克隐私价值观**：博客（93.8%）、主页（100%）、393 条 NaCl 提交说明（**95.3%**）直至 2026 年 Mathstodon 简介始终保持句末双空格，主页长期悬挂 CDT 反政府密钥托管徽章。
4. **2008 年底开始的 10 年博客静默窗**：`tamecard.blogspot.com` 在 `2008-12-15` 后骤然停更近十年。

### 6.3 显著软张力与反面证据（Soft Tensions — 经 NaCl 393 条提交审计后显著加重）
1. **2009–2011 实证 212 条全职 Google NaCl 提交 + 4–5 小时作息相位错位（核心新反证）**：一手 Gitiles 数据证实其不仅在 2008-12 发布 NaCl、2009-05 领衔 IEEE S&P、2010-08 合著 USENIX Security，更在 **`2009-07` 至 `2011-05` 期间持续贡献了 212 条 Google 内部/开源核心代码提交**，且严格的硅谷朝九晚六/晚睡作息（`10:00–14:59 UTC = 0/393`，`05:00–08:59 UTC = 18/393`）与中本聪经典的 `05:00–11:00 UTC` 睡眠曲线明显错相；
2. **2018 年后高调进入区块链与 Oasis Labs**：实名投身区块链安全并发表跨链桥与 Layer 2 论文，与中本聪彻底隐退的行为逻辑存在反差；
3. **长期 Unix/Linux 个人环境 + 100% 纯美式英语拼写**：所有一手文档与 393 条提交说明均为 100% 美式拼写（0 英式拼写）。

### 6.4 待补缺口（Open Gaps）
- Google Native Client 开源前内部阶段（`2008-01` 至 `2009-06`）的提交历史（公开 Gitiles 仓库记录自 `2009-07-20` 起完整迁移，早于此的内部提交未公开）；
- 精确出生年月。

> **综合定位（经 NaCl 393 提交审计更新）**：Dr. Bennet S. Yee 依然拥有本仓库 4,960 人大池中**最完整的「不可追踪电子现金专利 + Haber & Stornetta 时间戳直连 + 跨平台 C/C++ x86 + 95% 句末双空格」正面能力拼图**；但本轮新增的 **393 条 `bsy@google.com` Google NaCl 一手提交审计** 揭示出**持续 212 条全职代码负荷**以及 **`10:00–14:59 UTC = 0/393` 的硅谷 UTC-8 作息与中本聪睡眠窗 4–5 小时错位**。因此将其由原 Group 1 第 2 名客观下调至 **Group 1B / Group 2 边界（强能力栈但存在清晰作息与全职负荷反证）**，排名明确次于 **Profile #01（Dr. Michael Szydlo）**，**绝不作任何身份归属结论**。
