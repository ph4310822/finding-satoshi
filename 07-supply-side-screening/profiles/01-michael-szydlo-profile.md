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
| **个人官网** | ✅ 存在（极简静态 HTML） | [`http://www.szydlo.com/`](http://www.szydlo.com/)，**2002-02-20T15:52:11Z** 注册于 GoDaddy（IANA 146，共享主机 `107.180.58.40`）；2002 年曾用更早域名 `mike@szydlo.net`。Wayback CDX（500 条历史抓取）证实其在 **`2006-11-21` 至 `2011-01-28` 间几乎冻结**（仅微调抬头 `RSA Security` → `Akamai`），2016-05-30 整站迁入现行 GoDaddy 主机 |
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
| **1987 – 1993** | **MICHAEL SZYDLO PHILATELICS**（康州/波士顿，**UTC-5**） | **少年珍稀邮票交易商**（16–17 岁起经营 6 年）：亲手编写 PC 端库存、客户追踪与自动计费系统，独立负责珍稀美国邮票估值、采购与销售（2006 旧简历新增披露） |
| **1989 – 1997** | **Ætna Life and Casualty**（康州 Hartford，**UTC-5**）<br>*（与 BU 本科 `1989–1993` 及 Harvard 博士 `1993–1999` 并行）* | 软件开发与定量金融顾问：亲列完整 1990s 技术栈 **`VB, C, C++, Java, Powerbuilder, SQL, GUI tools, Excel, DOS, Windows, Unix, Linux`**；编写 10,000 行代码建模 **\$160 亿美元资产现金流、CMO 按揭衍生品、\$40 亿美元按揭违约模型**、**扩展 Van der Corput 拟随机抽样（替代蒙特卡洛）**，并独立开发对外发布的 Windows 桌面 GUI 报价程序 *Ædge© Quote System* |
| **1998** | **ABN-AMRO**（荷兰阿姆斯特丹）& **E-Niche** | 任 **ABN-AMRO 量化分析师**（Europa 实时欧洲债券定价，恰逢 DigiCash 阿姆斯特丹末年，懂基础法/西/荷语）；同期任 E-Niche 高级 Web 开发者（`musicfile.com`，后被亚马逊收购） |
| **1999 – 2000** | **SmartMove**（**比利时鲁汶 Leuven**）& **WebEvent**（新罕布什尔） | **整整一年直接居住并工作于比利时鲁汶（与比特币白皮书极冷门文献 [5] Massias-Avila-Quisquater 1999 同城同年！）**，设计**单向广播介质上的统计可靠数据传输协议**；2000 年重构 WebEvent 可扩展数据库（支持 10 万+ 用户） |
| **2000 – 2007** | **RSA Laboratories / RSA Security**（麻省 Bedford，**UTC-5**）& **Szydlo Consulting（2006）** | **Senior Research Scientist**：发表 18+ 篇顶会/期刊密码学论文、受邀 20 次会议演讲与程序委员会；主攻 **Merkle Tree 最优遍历**、**MD5/SHA-1 抗碰撞预处理**、**格密码与 NTRU 密码分析**、**环签名**、**密封竞价拍卖**、**对冲基金零知识风险证明**、**RFID 加密芯片逆向破解**；2006 年兼职为波士顿量化对冲基金 **Weiss Asset Management** 担任电子交易算法顾问，并以**个人名义**申请金融零知识专利 **`US 8,156,029`**（2005-02-24 申请，2012-04 获授） |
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

### 4.2 已核实美国专利（含个人名义专利 `US 8,156,029` 与 4 项 RSA/EMC 专利；Akamai 任期内未见公开署名专利）
- **US 8,156,029（个人名义申请并获授）**：*Process for verifiably communicating risk characteristics of an investment portfolio*（`2005-02-24` 申请、`US20060190378A1`、`2012-04` 授权，归属 Michael Gregory Szydlo 本人）
- **US 6,970,070**：*Method and apparatus for selective blocking of radio frequency identification devices*（与 Ari Juels、Ronald L. Rivest 合作）
- **US 7,219,368**：*Robust visual passwords*（RSA Security Inc.）
- **US 8,346,742**：*Remote verification of file protections for cloud data storage*（与 John G. Brainard、Ari Juels、Ronald L. Rivest 合作）
- **US 8,605,590**：*Systems and methods of improving performance of transport protocols*（与 Burton S. Kaliski Jr. 合作）

---

## 五、一手文档取证：操作系统、工程工具链与文风实测

直接下载并解析 `szydlo.com` 上 4 份作者亲传 PDF（`sha1fix.pdf`、`szydlo05risk.pdf`、`logspacetime03.pdf`、`szydlo2partypass.pdf`）与 `Resume2025b.pdf`、`szydlo.com` 原始 HTML，获得以下**一手硬取证证据**：

### 5.1 操作系统、文档工具链与 10 点昼夜图谱实证（全站 28 份文件深度取证）
1. **实证 2005–2006 主力桌面环境为 Windows XP SP2（两份本机路径 + Word 2003 + PowerPoint）**：
   - `sha1fix.pdf`（`2005-07-29 16:39:35 EDT`）与 Wayback 复原的 `cddhnote.pdf`（**`2005-12-24 11:50:06 EST` 平安夜编译**）均由 `PCTeX 5.0 Distiller` 生成，直接保留本机完整路径 `C:\Documents and Settings\mszydlo\My Documents\My PCTeX Files\...`；
   - `2006-11-21` 官网 HTML 由 **Windows XP SP2 + Microsoft Word 2003 (`Word 11.5703`) + IE6 (`MSHTML 6.00.2900.3059`)** 生成（`<o:Company>RSA Security</o:Company>`）；2 份 `.ppt` 实证使用 Microsoft PowerPoint + Equation 3.0；另有 20 份 PDF 由 Linux `ESP Ghostscript 7.05 / 7.07` 生成；**全程零 OpenOffice.org 痕迹**（对比中本聪 `bitcoin.pdf` 使用 Windows 版 OpenOffice.org 2.4）。
   - 2025 年上传的 `Resume2025b.pdf` 内部保留标题 **`Resume2025-no contact - Google Docs`**，印证其极高的个人隐私脱敏意识。
2. **10 点一手 UTC 时间戳昼夜图谱（2002–2025）**：涵盖 `szydlo.com` 注册（`15:52 UTC`）、Windows XP 论文编译、Word 存盘、2016 GoDaddy 批量迁移与 2025 简历更新在内，全部 10 次操作均落在 **`12:48 UTC – 02:57 UTC`**（美东 `08:48 – 22:57`），**`03:00–12:47 UTC = 0/10`（0.0%）**，与中本聪 `05:00–10:59 UTC` 睡眠谷底完全兼容（样本量 $n=10$）。
3. **实证 C / C++ / Windows GUI 密码学与金融工程全栈能力**：
   - 1989–1997 Aetna：**`VB, C, C++, Java, SQL, GUI tools, DOS, Windows, Unix, Linux`**，亲手构建 10,000 行金融模型与对外发布的 Windows 桌面 GUI 报价程序 *Ædge©*；
   - 2005 `szydlo05risk.pdf` 第 6 节自述：**使用 C 与 Victor Shoup 的 C++ 数论密码库 NTL** 亲手编写承诺与零知识区间证明原型，并明确指出 *「Elliptic curves ... may improve efficiency」*；
   - 2007–2011 Akamai：**`C/C++ (10K+ lines/component)`** 全球分布式网络控制引擎。

### 5.2 货币政策与市场价值观一手引文（`szydlo05risk.pdf`，2005 年）
在其 2005 年独立署名、使用个人邮箱 `mike@szydlo.com` 发表的 *Risk Assurance for Hedge Funds Using Zero Knowledge Proofs* 中，可见其对金融市场、货币政策与抵押贷款风险的深度内行视角：
- 第 3 页脚注 1：
  > *"Economists like to point out that there is no robust intrinsic definition of value outside a market."*（经济学家常指出，在市场之外不存在稳健的内在价值定义。）
- 第 3 页正文中明确将**「monetary policy（货币政策）」**与**「re-financing rates for securitized mortgages（证券化抵押贷款再融资利率）」「housing demand for real estate（房地产需求）」**列为核心宏观金融风险因子——时间远早于 2008 年次贷危机爆发。

### 5.3 实测 23 年跨度写作风格指纹（2002–2025 · 最锋利的反向约束维度）
| 维度 | Dr. Michael Szydlo 23 年全语料实测特征 | 与中本聪公开文本对比 |
|---|---|---|
| **英美拼写** | **100% 纯美式英语**（`behavior`、`favor`、`organization`、`amortization`、`prioritization`、`modeling`、`analyzed`；仅 2006 旧简历受阿姆斯特丹 ABN-AMRO 债市影响偶现 `$16bn` 与 `cheap-dear`） | 中本聪混用英联邦拼写（`favour`、`colour`、`organise`、`analysed`）— **强表层反差（软信号）** |
| **句后双空格** | 2025 官网 HTML **`0/20（0.0%）`**，2002–2010 历史 HTML 仅偶现 **`11%–27%`** | 中本聪邮件与论坛稳定 **`90%–100%` 双空格** — **强反差（软信号）** |
| **`can not` vs `cannot`** | `szydlo05risk.pdf` **`4/4 = 100%` 拆写为两词 `can not`** | 中本聪几乎 **100% 连写 `cannot`** — **强习惯差异** |
| **贯穿 23 年的高频粗心拼写/漏词/感叹号** | **连 2 页 2006 求职简历都留有 10+ 处低级笔误**：`patent panding`、`mortgage pass-thoughts`、`commercial mortages`、`mortage derivataves`、`serveral line`、`quantatative`、`American Mathematical Association`、`Association for Computing Machines`；`cddhnote.pdf` 2 页内 **4 次把 `than` 误写成 `that`**（`less that 1/2p`）并写 `output it's best guess`；2002 主页写 `completed by Ph.D.`；2003/2005 论文反复出现 `includes involves`、`deferred unit`、`steady steam`、`discreet`、`is is`；**2025 现行官网仍写 `one of this most stable teams`**；数学论文高频用感叹号（`so let's prove it!`）与撇号空格（`Eurocrypt' 02`） | 中本聪 ~50,000+ 词白皮书与论坛文本校对极严、几乎零漏词/错拼、白皮书 0 感叹号 — **全库最清晰、最难无意识抹除的个人书写反差** |

---

## 六、对照中本聪画像的综合客观评估（2026-12-30 深挖更新版）

| 评估维度 | 契合度 / 结论 | 核心依据 |
|---|---|---|
| **硬物理 / 时间线冲突** | ✅ **零硬冲突** | 精确锁定生于 **约 1970–1971**、35 年美东 **UTC-5**、10 点一手作息 **`0/10` 落在 `05:00–10:59 UTC`**、2006–2011 个人站冻结、2008–2011 ePrint 为 0 篇 |
| **跨学科四柱能力与地缘重合** | 🟢 **极高（深挖后进一步强化）** | 2006 旧简历**补齐了此前缺失的 Windows GUI、C++、按揭违约衍生品（CMO/\$4B 违约模型）、蒙特卡洛拟随机抽样、16 岁邮票商、个人零知识专利 `US 8,156,029`，更揭出 `1999–2000` 驻比利时鲁汶（与白皮书冷门文献 [5] 同城同年！）与 `1998` 驻阿姆斯特丹 ABN-AMRO** |
| **低曝光 / 匿名姿态** | 🟢 **极高** | 零 Twitter/X、零 GitHub、零播客/博客、零 Cypherpunks 发帖、18 年零公开评论比特币、2025 专门维护 `Resume2025-no contact` 脱敏版 |
| **反向约束与三大张力（深挖后同样显著收紧）** | 🟡 **3 项明确强反差** | ① **23 年一致性文风与校对反差**：贯穿 2002–2025 连 2 页简历都布满的低级拼写习惯（`mortage`/`quantatative`/`less that`）、100% `can not`、0%–27% 双空格、纯美式拼写与数学论文感叹号；<br>② **文档工具链差异**：2001–2006 全程使用 Microsoft Word 2003 / PowerPoint / PCTeX 5.0 / Ghostscript，零 OpenOffice.org 痕迹；<br>③ **2009–2011 Akamai 管理晋升负载**：直接管理 6 名高工并主导 25 人多 ISP 集群重构，全职管理带宽压力大 |

> **深挖总定论**：详尽分析见专项对比报告 [`szydlo-deep-osint-vs-satoshi.md`](../reports/szydlo-deep-osint-vs-satoshi.md)。本轮深挖使 Dr. Michael Szydlo 的**供给侧能力与地缘覆盖度**达到全库 5,669 人中前所未有的完整度（稳居 Group 1A 首位），但同时暴露出的 **23 年慢性拼写/文风指纹、Word/PCTeX 工具链与 2009–2011 管理负载**也构成了同等严肃的反向制约——因此严格将其定位于「**供给侧最优客观保留标杆**」，绝不构成任何中本聪身份指向。
