# 候选人全景档案 #01：Dr. Michael Gregory Szydlo（迈克尔·格雷戈里·希德洛）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/01-michael-szydlo-profile.md)  
> **建档日期**：2026-12-29（**2026-12-30 深度扩容增补**：新增 RDAP/DNS 域名取证、Wayback 2006 旧简历复原、28 份文件元数据与 23 年全语料文风实测，详见专项深挖报告 [`szydlo-deep-osint-vs-satoshi.md`](../reports/szydlo-deep-osint-vs-satoshi.md)）  
> **所属分层**：供给侧 Stage 1–4 + Tier S 深审 **Group 1A 排名第 1（唯一核心保留样本）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_szydlo.json`](../raw/provenance_manifest_profile_szydlo.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`provenance_manifest_szydlo_deep.json`](../raw/provenance_manifest_szydlo_deep.json) · [`provenance_manifest_szydlo_wayback.json`](../raw/provenance_manifest_szydlo_wayback.json)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、学术与专利档案、一手 PDF 与官网元数据构建（不含任何非公开个人隐私/住址/电话），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Michael Gregory Szydlo**（常用名 Mike Szydlo） | Wikidata [`Q102193761`](https://www.wikidata.org/wiki/Q102193761)、Harvard 博士档案、Mathematics Genealogy Project [已核实] |
| **推算出生年代与成长地** | **约 1970–1971 年**（成长于康州 Burlington；1989–1993 读 BU 本科、1993–1999 读 Harvard 博士） | `wb_20020531_home.html` + `wb_20131209_cvszydlo.pdf` [已核实精确学制] |
| **域名与基础设施** | **`szydlo.com` 注册于 `2002-02-20T15:52:11Z`**（GoDaddy IANA 146，共享主机 `107.180.58.40`，邮箱现经 Microsoft 365 路由）；2002 年曾用更早域名 `mike@szydlo.net` | Verisign RDAP + Google DoH + Wayback [已核实] |
| **关键增补履历（2006 旧简历）** | `1987–1993` 少年珍稀邮票商（自编 PC 计费库存软件）；`1989–1997` Aetna（`VB/C/C++/Java/SQL/GUI/DOS/Windows/Unix/Linux`、\$4B 按揭违约模型、CMO、蒙特卡洛拟随机抽样）；`1998` 阿姆斯特丹 **ABN-AMRO** 欧洲债券量化；**`1999–2000` 比利时鲁汶（Leuven）SmartMove** 广播协议工程师（与白皮书冷门文献 [5] 同城同年！）；`2006` Weiss Asset Management 顾问与个人专利 **`US 8,156,029`** | Wayback `mikeszydloresume5dec06.doc`（已严格脱敏地址电话）[已核实] |
| **常驻地域与时区（1989–2024）** | **美国东北部 / 美东 UTC-5**（Hartford CT / Boston / Bedford / Cambridge, MA） | `szydlo.com` 官网与一手 `Resume2025b.pdf` [已核实] |
| **常用邮箱 / 句柄** | `mike@szydlo.com`（个人）、`mszydlo@rsasecurity.com`（RSA 时期）、`mszydlo`（LinkedIn / Windows 用户名） | `szydlo.com`、`logspacetime03.pdf`、`sha1fix.pdf` 原始元数据 [已核实] |
| **本科教育** | **Boston University** — 数学专业学士（B.A.），**全校毕业代表（Valedictorian）** | `Resume2025b.pdf` 第 3 页 [已核实；具体毕业年份未公开] |
| **博士教育** | **Harvard University** — 数学 Ph.D.（**1999**），国家科学基金会（NSF）研究员；导师 **Barry Mazur**（算术几何与椭圆曲线泰斗）；论文 ***Flat Regular Models of Elliptic Schemes***（推广非完备剩余域上的 Tate 算法） | Harvard 档案、Mathematics Genealogy Project、*Journal of Number Theory* 2004 [已核实] |
| **关键同名消歧（防误混）** | ① `Marek Szydło`（波兰欧盟法教授，2008–2021 *Common Market Law Review*）；② `Richard M. Szydlo`（伦敦帝国理工医学统计学者，2001–2002 *The Lancet*）；③ GitHub 账号 `mszydlo`（波兰开发者 `Maksymilian Szydło`） | Crossref 40 条记录与 GitHub 逐条核验剔除 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

对主流社交媒体、开发者平台、技术社区、播客/视频平台及早期邮件列表进行了全网定向排查，结果呈现出**罕见的极端低曝光、近乎零社交媒体足迹**：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **个人官网** | ✅ 存在（极简静态 HTML） | [`http://www.szydlo.com/`](http://www.szydlo.com/)，手写极简静态页面，仅放个人简介、Akamai 履历、`Resume2025b.pdf` 与 2007 年以前的 18+ 篇研究论文/幻灯片（Wayback CDX 抓取当日返回 HTTP 503，待补历史快照） |
| **LinkedIn** | ✅ 存在（唯一社交账号） | `https://www.linkedin.com/in/mszydlo/`（由 `szydlo.com` 直接外链），仅作标准职业履历展示，无高频公开长文/发帖记录 |
| **X / Twitter** | ❌ 未发现 | 全网检索 `"Michael Szydlo"` / `"Mike Szydlo"` / `"mszydlo"` 均无实名或可确认关联账号 |
| **GitHub / GitLab** | ❌ 未发现个人开源库 | GitHub 上 `mszydlo` 为波兰开发者 `Maksymilian Szydło`（**已消歧，非本人**）；其他仓库仅在论文引用中提及 Michael Szydlo 的 Merkle Tree 算法 |
| **Facebook / Instagram / Quora** | ❌ 未发现公开账号 | 全网定向 `site:` 检索无匹配公开主页或公开问答 |
| **YouTube / 播客 / 媒体专访 / 个人博客** | ❌ 未发现 | 无 Medium、Substack 博客，无公开播客访谈、无 YouTube 公开演讲视频，也未见在 Akamai 官方博客发表署名的面向公众文章 |
| **Reddit / Hacker News / Slashdot** | ❌ 未发现本人发言 | 仅在第三方技术讨论中被引用其 Merkle Tree 或 RFID 破解论文 |
| **早期密码学邮件列表（Cypherpunks / Hashcash / `metzdowd` / `sci.crypt`）** | ❌ 未发现本人发帖 | 对本仓库 `01`–`06` 全部既有语料库（含 Cypherpunks 与 Hashcash 归档）全文 `grep -rni "szydlo"` 命中 **0 条**；`sci.crypt` 等仅出现他人对其 2005 RFID 破解论文的讨论 |
| **关于比特币 / 加密货币的公开表态（2008–2026）** | ❌ 零公开表态 | 尽管其 Merkle Tree 遍历与哈希签名研究被区块链文献广泛引用，但 18 年来**从未在任何公开场合评论比特币、加密货币或中本聪** |

> **OSINT 小结**：在当代美国顶级密码学家与大厂工程总监群体中，Michael Szydlo 的公开数字克制程度极高——除了学术论文、`szydlo.com` 静态页、专利与 LinkedIn 职业页外，在公共社交网络与开源社区几乎处于「完全静默」状态。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Resume & Archives）

全部职业节点均以一手下载的 [`Resume2025b.pdf`](../raw/provenance_manifest_tier_s.json)（创建于 `2025-07-15 19:43:36 UTC`，Google Docs / macOS 导出，3 页全文）与官方会议/专利记录交叉核实：

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **1989 – 1999** | **Aetna Life and Casualty**（康州 Hartford，**UTC-5**）<br>*（与 BU 本科及 Harvard 博士学业并行）* | 软件开发与定量金融顾问：用 **C 语言编写 10,000 行算法代码**，分析 **\$150 亿美元证券投资组合的资产负债现金流**并对商业地产持仓进行金融风险建模，其输出直接作为公司财务报告与风险模型输入 |
| **1999 – 2000** | Harvard 博士毕业过渡期（麻省，**UTC-5**） | 自述 *"After completing my degree, I learned about web technologies, but turned my interests to cryptography."* |
| **2000 – 2007** | **RSA Laboratories / RSA Security**（麻省 Bedford，**UTC-5**） | **Senior Research Scientist**：发表 18+ 篇顶会/期刊密码学论文、受邀 20 次会议演讲与程序委员会；主攻 **Merkle Tree 最优遍历**、**MD5/SHA-1 抗碰撞预处理**、**格密码与 NTRU 密码分析**、**环签名**、**密封竞价拍卖**、**对冲基金零知识风险证明**、**RFID 加密芯片逆向破解** |
| **2007 – 2009** | **Akamai Technologies**（麻省 Cambridge，**UTC-5**） | **Senior Software Developer（Mapping 部门）**：**离开密码学学术研究岗位**，架构并构建全球 CDN 限流工具（防止全球级宕机）与大客户定制反馈系统；技术栈明确标注 **`C/C++ (10K+ lines/component)`**、控制系统与分布式数据库 |
| **2008 – 2010（同期学术尾声）** | 外部学术兼职 / 出版物 | ① **2008-01**：任 **Financial Cryptography 2008（墨西哥 Cozumel）** 程序委员会委员；<br>② **2009**：任 **ACNS 2009（法国巴黎）** 程序委员会委员；合著 Springer《*Post-Quantum Cryptography*》第 3 章 *Hash-based Digital Signature Schemes*；<br>③ **2010-08-02**：在 Chapman & Hall/CRC《***Handbook of Financial Cryptography and Security***》独立署名发表第 11 章 ***Portfolio Trading***（pp. 279–297，DOI `10.1201/9781420059823-c11`）；<br>④ **2008–2011 年 IACR ePrint 新发文为 0 篇** |
| **2009 – 2011** | **Akamai Technologies**（麻省 Cambridge，**UTC-5**） | **Manager**：接管 Akamai 全球中央控制器技术所有权，**直接管理 6 名高级工程师**，并主导 25 人跨部门工程项目重构多 ISP 集群控制系统（每年节省数千万美元 CAPEX） |
| **2011 – 2016** | **Akamai Technologies**（麻省 Cambridge，**UTC-5**） | **Senior Manager**：掌管全球每 30 秒动态调度 15%–30% 全球互联网流量的核心控制算法与容错系统，多次向 3,000 名员工做全员技术演讲 |
| **2016 – 2024** | **Akamai Technologies**（麻省 Cambridge，**UTC-5**） | **Director, Global Load Balancing**：管理美国、波兰、印度近 30 人工程组织，主导 SDN 骨干网控制与云负载均衡产品（40 人协作负责人） |

---

## 四、学术发表全集、核心合作者网络与专利清单

### 4.1 已核实核心学术发表（去重并剔除同名者后共 19 项）

| 年份 | 题名 | 会议 / 期刊 / 丛书 | 合作者 | 关联能力标签 |
|---:|---|---|---|---|
| 1999 | *Flat Regular Models of Elliptic Schemes* | Harvard Ph.D. Thesis | 导师 Barry Mazur | 椭圆曲线算术几何 |
| 2001 | *Cryptanalysis of the NTRU Signature Scheme (NSS)* | ASIACRYPT 2001 | Craig Gentry, Jakob Jonsson, Jacques Stern | 密码分析 |
| 2002 | *A Two-Server Sealed-Bid Auction Protocol* | **Financial Cryptography 2002** | Ari Juels | 拍卖 / 博弈 / 金融密码 |
| 2002 | *Analysis of the Revised NTRU Signature Scheme R-NSS* | EUROCRYPT 2002 | Craig Gentry | 格密码分析 |
| 2002 | *Threshold Ring Signatures and Applications to Ad-hoc Groups* | **CRYPTO 2002** | Emmanuel Bresson, Jacques Stern | **环签名 / 匿名群协议** |
| 2003 | ***Fractal Merkle Tree Representation and Traversal*** | **CT-RSA 2003** | Markus Jakobsson, Tom Leighton, **Silvio Micali** | **Merkle Tree** |
| 2003 | *Hypercubic Lattice Reduction and Analysis of GGH and NTRUSign* | EUROCRYPT 2003 | 独立作者 | 格密码 |
| 2003 | *Nightingale: A New Two-Server Approach for Authentication...* | USENIX Security 2003 | John Brainard, Ari Juels, Burt Kaliski | 系统安全 |
| 2003 | *The Blocker Tag: Selective Blocking of RFID Tags* | ACM CCS 2003 | Ari Juels, **Ronald L. Rivest** | 隐私保护 |
| 2004 | *Elliptic Fibers over non-Perfect Residue Fields* | *Journal of Number Theory* | 独立作者 | 椭圆曲线数论 |
| 2004 | ***Merkle Tree Traversal in Log Space and Time*** | **EUROCRYPT 2004**（2003 预印本） | **独立作者** | **Merkle Tree 最优算法** |
| 2004 | *A Method to Solve Cyclotomic Norm Equations $f \cdot f_{\text{rev}}$* | ANTS 2004 | 独立作者 | 计算数论 |
| 2005 | *Proofs for Two-Server Password Authentication* | CT-RSA 2005 | 独立作者 | 协议证明 |
| 2005 | *Security Analysis of a Cryptographically-Enabled RFID Device* | **USENIX Security 2005** | Steve Bono, Matthew Green, Adam Stubblefield, Ari Juels, Avi Rubin | 硬件/支付令牌逆向（SpeedPass） |
| 2005 | ***Risk Assurance for Hedge Funds Using Zero Knowledge Proofs*** | **Financial Cryptography 2005** | **独立作者**（致谢 MIT **Dr. Andrew Lo**） | **量化金融 + 货币政策/抵押贷款风险 + 零知识 + C/NTL 实现** |
| 2005 | *A Chat at the Old Phishin' Hole* | **Financial Cryptography 2005** | **Richard Clayton**, Drew Dean, Markus Jakobsson, Steven Myers, **Stuart G. Stubblebine** | 安全经济学 / 金融密码圈核心人脉 |
| 2006 | ***Collision-Resistant Usage of MD5 and SHA-1 Via Message Preprocessing*** | **CT-RSA 2006**（NIST Hash Workshop 2005/06） | Yiqun Lisa Yin（王小云团队合著者） | **哈希函数抗碰撞构造** |
| 2006 | *A Note on Chosen-Basis Decisional Diffie-Hellman Assumptions* | **Financial Cryptography 2006** | 独立作者 | 密码学假设 |
| 2006 | *Fourth-Factor Authentication: Somebody You Know* | ACM CCS 2006 | John Brainard, Ari Juels, **Ronald L. Rivest**, Moti Yung | 认证安全 |
| 2009 | ***Hash-based Digital Signature Schemes*** | *Post-Quantum Cryptography* (Springer) | Johannes Buchmann, Erik Dahmen | **哈希签名与 Merkle 树** |
| **2010** | ***Portfolio Trading*** | ***Handbook of Financial Cryptography and Security*** (CRC Press, `2010-08-02`) | **独立作者** | **金融密码学与证券组合交易** |

> **关键国际演讲锚点**：2001 年 10 月 18 日曾受邀赴比利时**鲁汶大学（UCL, Louvain）**密码与安全研讨会演讲——该机构正是比特币白皮书参考文献中极冷门论文 *Massias, Avila & Quisquater (1999)* 的发源地；此外还于 2001/2004 两度赴 USPTO 演讲、2001 赴巴黎 ENS、2002 赴德国 Dagstuhl、2004 赴法国 CIRM 演讲。

### 4.2 已核实美国专利（均归属 RSA Security / EMC；Akamai 任期内未见公开署名专利）
- **US 6,970,070**：*Method and apparatus for selective blocking of radio frequency identification devices*（与 Ari Juels、Ronald L. Rivest 合作）
- **US 7,219,368**：*Robust visual passwords*（RSA Security Inc.）
- **US 8,346,742**：*Remote verification of file protections for cloud data storage*（与 John G. Brainard、Ari Juels、Ronald L. Rivest 合作）
- **US 8,605,590**：*Systems and methods of improving performance of transport protocols*（与 Burton S. Kaliski Jr. 合作）

---

## 五、一手文档取证：操作系统、工程工具链与文风实测

直接下载并解析 `szydlo.com` 上 4 份作者亲传 PDF（`sha1fix.pdf`、`szydlo05risk.pdf`、`logspacetime03.pdf`、`szydlo2partypass.pdf`）与 `Resume2025b.pdf`、`szydlo.com` 原始 HTML，获得以下**一手硬取证证据**：

### 5.1 操作系统与编程工具链实证
1. **实证 2005 年主力桌面环境为 Windows XP**：
   - `sha1fix.pdf` 原始 PDF 元数据直接保留了其本机完整 Windows 路径：
     ```text
     /Title: C:\Documents and Settings\mszydlo\My Documents\My PCTeX Files\sha1pad\shapp-yinszydlojuly29.DVI
     /Producer: PCTeX 5.0 Distiller
     /CreationDate: 7/29/2005 4:39:35 PM
     ```
   - 同时其另三份 2003–2005 PDF 由 `ESP Ghostscript 7.07` 生成（Linux/Unix 环境），2025 简历由 macOS Chrome/Google Docs 生成，证明其长期跨 **Windows XP + Linux** 工作。
2. **实证 C / C++ 密码学与金融工程原型能力**：
   - 1989–1999 Aetna：**10,000 行 C 语言**金融现金流与风险模拟代码；
   - 2005 `szydlo05risk.pdf` 第 6 节自述：**使用 C 与 Victor Shoup 的 C++ 数论密码库 NTL（Number Theory Library）**亲手编写了完整的承诺与零知识区间证明原型，并明确指出 *「Elliptic curves ... may improve efficiency」*；
   - 2007–2011 Akamai：**`C/C++ (10K+ lines/component)`** 全球分布式网络控制引擎。

### 5.2 货币政策与市场价值观一手引文（`szydlo05risk.pdf`，2005 年）
在其 2005 年独立署名、使用个人邮箱 `mike@szydlo.com` 发表的 *Risk Assurance for Hedge Funds Using Zero Knowledge Proofs* 中，可见其对金融市场、货币政策与抵押贷款风险的深度内行视角：
- 第 3 页脚注 1：
  > *"Economists like to point out that there is no robust intrinsic definition of value outside a market."*（经济学家常指出，在市场之外不存在稳健的内在价值定义。）
- 第 3 页正文中明确将**「monetary policy（货币政策）」**与**「re-financing rates for securitized mortgages（证券化抵押贷款再融资利率）」「housing demand for real estate（房地产需求）」**列为核心宏观金融风险因子——时间远早于 2008 年次贷危机爆发。

### 5.3 实测写作风格指纹（客观记录，遵循「软信号、非硬否决」原则）
| 维度 | Dr. Michael Szydlo 实测特征 | 与中本聪公开文本对比 |
|---|---|---|
| **英美拼写** | 纯**美式英语**（`organization`、`organized`、`amortization`、`prioritization`、`modeling`、`quantative`） | 中本聪混用英式拼写（`favour`、`colour`、`organise`、`analysed`）— **表层差异（可伪装，软信号）** |
| **句后双空格** | `szydlo.com` 原始 HTML 正文 **0/15（0.0%）**，全部单空格（仅演讲列表中偶现 2 处逗号后双空格） | 中本聪邮件与论坛高频双空格 — **表层差异（软信号）** |
| **语法与细节习惯** | ① 高频在限定性从句中用 `which`（`a technique ... which requires`、`statements which are meaningful`）；<br>② 在 `szydlo05risk.pdf` 中反复将 `cannot` 拆写为两词 **`can not`**（至少 4 处）；<br>③ 预印本中存在不少随手拼写错误（`quantative`、`between and investor`、`a better was is`、`is is novel technique`、`June 30-31`） | ① 限定性 `which` 偶有相似；<br>② 中本聪白皮书与论坛文本错别字极少、校对极严，与 Szydlo 自校预印本的随意错别字形成**显著表层反差（软信号）** |

---

## 六、对照中本聪画像的综合客观评估

| 评估维度 | 契合度 / 结论 | 核心依据 |
|---|---|---|
| **硬物理 / 时间线冲突** | ✅ **零硬冲突** | 1989–2024 长期在世、居于美东 **UTC-5**、2007 退出 RSA 学术发表、2008–2011 ePrint 为 0 篇 |
| **跨学科四柱能力（密码 × 数学/椭圆曲线 × 金融/货币 × C/C++ 系统）** | 🟢 **极高（全库 4,960 人中唯一全四柱实证闭环）** | 10K 行 C 金融风险建模 + Barry Mazur 门下椭圆曲线博士 + Merkle Tree/哈希/环签名/拍卖/FC 核心学者 + Akamai C/C++ 全球分布式控制 + Windows XP 桌面实证 |
| **低曝光 / 匿名姿态** | 🟢 **极高** | 零 Twitter/X、零 GitHub、零播客/专访、零博客、零 Cypherpunks/Hashcash 发帖、18 年零公开评论比特币 |
| **软约束与待解张力** | 🟡 **3 项明确软张力** | ① **2009–2011 Akamai 晋升 Manager**：直接带 6 名高工并主导 25 人跨部门项目，全职管理带宽压力大；<br>② **未见 P2P 文件共享与 Windows `wxWidgets`/Win32 GUI 工程记录**；<br>③ **表层文风差异**（纯美式拼写、0% 句后双空格、自校预印本多随手错别字；按反伪装纪律不作硬排除，但须如实记录） |
| **当前未核实信息缺口** | ⚠️ **待进一步核查** | ① 精确出生年份（目前推算 ~1968–1971）与 Boston University 精确毕业年份；② `szydlo.com` 在 Wayback Machine 2000–2012 年间的历史变更记录（本次抓取当日 Wayback 返回 503）；③ 2007–2011 年间在 FC 2008 / ACNS 2009 参会或审稿期间的精确日期 |

---

> **模板复用说明**：本档案确立了后续其余 8 名 Tier S 核心样本（Bennet S. Yee、Todd C. Parnell、Moses Liskov、Daniel R. L. Brown、Andrei Serjantov、Sean Rhea、Niels Ferguson、Jonathan Herzog）的统一 6 段式建档标准——覆盖全网社媒 OSINT、同名消歧、完整履历时间线、发表与专利全集、一手 PDF/代码工具链与文风实测，以及客观无归因对照评估。
