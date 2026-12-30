# Dr. Michael Gregory Szydlo 全维度深度取证与中本聪对照报告

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md)  
> **取证日期**：2026-12-30  
> **关联基础档案**：[`01-michael-szydlo-profile.md`](../profiles/01-michael-szydlo-profile.md)  
> **执行脚本与 SHA-256 存证**：[`szydlo_deep_forensics_fetch.py`](../scripts/szydlo_deep_forensics_fetch.py)、[`szydlo_wayback_extra_fetch.py`](../scripts/szydlo_wayback_extra_fetch.py)、[`szydlo_deep_analyze.py`](../scripts/szydlo_deep_analyze.py)、[`provenance_manifest_szydlo_deep.json`](../raw/provenance_manifest_szydlo_deep.json)、[`provenance_manifest_szydlo_wayback.json`](../raw/provenance_manifest_szydlo_wayback.json)（合计 57 份公开一手快照）  
> **隐私与证据纪律声明**：本报告严格基于公开 DNS/RDAP、Internet Archive Wayback Machine 公开历史归档、`szydlo.com` 公开文件、公开专利与学术文献构建；已严格脱敏任何旧简历中出现过的具体街道地址与私人电话（仅保留城市/州级地理锚点），未绕过任何登录墙或反爬验证，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、域名与底层基础设施取证（`szydlo.com` 与早期 `szydlo.net`）

通过 Verisign RDAP、Google DoH DNS（A/AAAA/MX/TXT/NS/SOA）、ARIN IP 归属查询、HTTP 响应头与 Wayback Machine CDX（500 条历史抓取记录）对 `szydlo.com` 做全栈解剖：

| 基础设施维度 | 实测一手数据 | 取证含义 |
|---|---|---|
| **主域名注册精确时刻** | **`2002-02-20T15:52:11Z`**（美东时间周三上午 **`10:52:11 EST`**） | 精确落入美东 UTC-5 工作日早间；自 2002 年起连续持有 **24+ 年**（续期至 `2027-02-20`） |
| **注册商（Registrar）** | **`GoDaddy.com, LLC`（IANA ID `146`）** | 主流商业大众注册商；权威 DNS 为 `NS25/NS26.DOMAINCONTROL.COM` |
| **Web 主机商与服务器** | IP `107.180.58.40`（ARIN 归属 **`GO-DADDY-COM-LLC`** 共享主机，Apache，无 AAAA/IPv6，纯 HTTP 主页） | 高度简朴的传统静态个人网站运维方式 |
| **邮件路由演进（`mike@szydlo.com`）** | 早期为 GoDaddy Workspace POP/SMTP（`mail.szydlo.com -> pop.secureserver.net`、`v=spf1 include:secureserver.net -all`）；后随 GoDaddy 迁移至 **Microsoft 365 / Exchange Online**（`MX: szydlo-com.mail.protection.outlook.com`、`TXT: NETORGFT8245230.onmicrosoft.com`） | 典型北美主流企业/商业个人邮箱配置（未使用自建隐私邮局或加密邮件服务） |
| **隐藏更早域名发现：`szydlo.net`** | Wayback `2002-05-31` 快照显示其最早家庭邮箱实为 **`mike@szydlo.net`**；2002–2004 年间迁至 `mike@szydlo.com`（原 `szydlo.net` 后过期并于 2026-11 被波兰无关人士重注） | 揭示其 2002 年前的更早个人网络足迹 |
| **服务器文件上传 `Last-Modified` 聚类** | ① `2016-05-30 00:09:44–00:26:53 GMT`（美东阵亡将士纪念日周末周日晚 `20:09–20:26 EDT`）17 分钟内连续上传 23 份论文/PPT；② `2016-05-30 12:48 GMT`（美东周一早 `08:48 EDT`）补传最后 3 份 PDF；③ `2025-07-15 19:56:07 GMT`（`15:56 EDT`）上传新版简历；④ `2025-07-29 02:57:23 GMT`（`22:57 EDT`）更新主页 | 2016 年 5 月 30 日为站点整站迁入当前 GoDaddy 共享主机的精确日期；所有上传操作均精准落在**美东 08:48–22:57** |
| **Wayback 2002–2026 历史冻结窗** | 2002–2006 抓取极密（`2002: 16`、`2003: 50`、`2004: 59`、`2005: 21`、`2006: 47`）；随后 **`2007–2011` 几乎完全冻结**：2006-11-21 由 Microsoft Word 11 生成的 HTML 文件（`29 KB`）一直沿用到 `2010-12-19` 和 `2011-01-28`，期间仅用 IE6/Word 做了极微小头部改动（将 `RSA Security` 改为 `Akamai` / `mszydlo@akamai.com`） | 与 2007 年离职 RSA 转入闭源工程的时间线吻合；同期未在个人站发表任何新文章 |

> **与中本聪基础设施对照**：中本聪于 `2008-08-18` 刻意经日本匿名代理商 `anonymousspeech.com` 注册 `bitcoin.org` 并配合 `vistomail.com` / `gmx.com` 与 SourceForge，属于刻意的匿名运维；而 `szydlo.com` 是实名学者/高管的标准 GoDaddy 静态个人名片站（当然，任何追求匿名者都不可能用自己的实名 GoDaddy 账户注册匿名域名）。

---

## 二、Wayback 复原 2006 年旧版简历（`cvszydlo.pdf`）：6 段被 2025 简历隐去的惊人履历！

本轮最重大的突破，是从 Wayback Machine `2013-12-09` 归档中完整复原了现行官网早已撤下的 **2006 年 12 月 5 日旧版简历**（内部原文件名 `mikeszydloresume5dec06.doc`，801 KB）。该文件彻底解开了此前多个未知谜团，并披露了 **6 段极具冲击力的前 RSA 时代经历**（隐私提示：已严格剔除旧简历中的具体街道地址与电话）：

1. **精确出生年代与成长地锁定（`~1970–1971`）**：
   - `2002-05-31` 主页亲述成长于 **美国康涅狄格州伯灵顿（Burlington, Connecticut）**，1989 年赴波士顿读本科；
   - 旧简历明确给出精确学制：**Boston University B.A. Mathematics (`1989–1993`)**（*Summa cum laude*，**GPA 4.0**，Trustee Scholar，全校毕业代表）→ **Harvard University Ph.D. Mathematics (`1993–1999`)**（NSF Fellow）。按美制常规入学年龄推算，其出生年精确锁定在 **1970–1971 年**（2008 年约 **37–38 岁**）。
2. **`1987–1993` · MICHAEL SZYDLO PHILATELICS（少年珍稀邮票交易商）**：
   - **16–17 岁起独立经营美国珍稀收藏邮票交易商业务长达 6 年**，亲手编写 **PC 端库存管理、客户追踪与自动计费系统**，并独立负责估值、采购、广告与销售（罕见地与“收藏品货币价值直觉”及少年独立 PC 商业编程高度呼应）。
3. **`1989–1997` · Ætna Life & Casualty（完整 1990s 技术栈 + 次贷/按揭违约衍生品 + 蒙特卡洛）**：
   - 2025 简历仅笼统写“C 语言 1 万行”，而 2006 旧简历亲列其完整 1990s 技术栈：**`VB, C, C++, Java, Powerbuilder, SQL, GUI tools, Excel, DOS, Windows, Unix, Linux`**；
   - **彻底补齐此前空白的桌面 GUI 实证**：曾独立设计与对外发布用户友好型桌面报价软件 **Structured Settlement Ædge© Quote System**；
   - **金融与概率深度**：亲手构建 **\$160 亿美元资产现金流模型**、**抵押贷款支持证券（CMO）衍生品预测模型**、**\$40 亿美元按揭贷款违约损失模型（Mortgage Loan Default Model）**，并研究 **拟随机抽样（Quasi-Random Sampling / 扩展 Van der Corput 序列替代蒙特卡洛模拟）**！
4. **`1998` · ABN-AMRO（荷兰阿姆斯特丹，欧洲债券实时定价量化分析师）**：
   - 1998 年（恰逢 DigiCash 在阿姆斯特丹的最后一年）在**阿姆斯特丹 ABN-AMRO** 参与 `Europa` 项目组，基于实时成交数据计算欧洲债券价差；简历中自然使用 **英伦/欧洲债市黑话 `cheap-dear`（低估-高估定价差）** 与 **英式金融缩写 `$16bn` / `$4bn`**（而非美式 `$16B`），并自述懂**基础法语、西班牙语与荷兰语**！
5. **`1999–2000` · SmartMove（比利时鲁汶 Leuven，设计统计可靠广播协议！）**：
   - **全网首次发掘的重磅地缘巧合**：比特币白皮书参考文献 `[5]` 引用了极为冷门的比利时鲁汶大学（UCL Louvain）1999 年时间戳论文 *Massias, Avila & Quisquater (1999)*。此前仅知 Szydlo 2001 年曾去鲁汶演讲，而 2006 旧简历赫然披露：**Michael Szydlo 于 `1999–2000` 年整整一年直接居住并工作在比利时鲁汶（Leuven, Belgium）的 SmartMove 公司**，用英/荷/法三语工作，负责**设计单向广播介质上的统计可靠数据传输协议（statistically reliable data transmission protocol over a unidirectional broadcast medium）**！
6. **`2006` · Szydlo Consulting（与 RSA 并行）· Weiss Asset Management & 个人名义专利 `US 8,156,029`**：
   - 2006 年在 RSA 任职同期兼职为波士顿量化对冲基金 **Weiss Asset Management** 担任电子交易算法与下一代交易架构顾问，并亲手撰写《对冲基金零知识风险证明》论文、原型代码与**以个人名义申请并获授的美国专利 `US 8,156,029`**（申请日 `2005-02-24`，授权日 `2012-04`）。

---

## 三、全站 26 份文档二进制元数据、工具链与 10 点昼夜作息图谱

对 `szydlo.com` 与 Wayback 下载的全部 **28 份原始文件**（24 份 PDF、2 份 `.ppt`、2 份 `.ps`）做底层元数据与二进制字符串取证：

### 1. 文档工具链演进实证（与中本聪 `OpenOffice.org 2.4` 对比）
- **2001–2005（RSA 时期）**：
  - 20 份论文 PDF 由 Linux `dvips(k) 5.86/5.86f` + `ESP Ghostscript 7.05 / 7.07` 生成（`.ps` 默认 `a4`）；
  - **2 份 Windows XP 本机 `PCTeX 5.0 Distiller` 编译 PDF** 直接泄露本机完整路径与用户名 `mszydlo`：
    - `sha1fix.pdf`（`2005-07-29 16:39:35 EDT`）：`C:\Documents and Settings\mszydlo\My Documents\My PCTeX Files\sha1pad\shapp-yinszydlojuly29.DVI`
    - `cddhnote.pdf`（**`2005-12-24 11:50:06 EST` — 圣诞平安夜仍在 Windows XP 编译论文！**）：`C:\Documents and Settings\mszydlo\My Documents\My PCTeX Files\cddh\cddhnote.DVI`
  - 2 份 `.ppt`（`mergenss.ppt`、`nss5.ppt`）实证使用 **Windows Microsoft PowerPoint + Microsoft Equation 3.0**（内嵌 `C:\Program Files\Microsoft Office\Templates\labs-new-template.pot`）；
  - `2006-11-21` 官网 HTML 实证使用 **Windows XP SP2 + Microsoft Word 2003 (`Word 11.5703`) + Internet Explorer 6 (`MSHTML 6.00.2900.3059`)**，内嵌公司字段 `<o:Company>RSA Security</o:Company>`。
- **2025（离职/后 Akamai 时期）**：
  - `Resume2025b.pdf` 由 **macOS Chrome 138 / Google Docs** 导出，内部标题意外保留 **`Resume2025-no contact - Google Docs`**（印证其极高的个人隐私脱敏自律——专门维护一份删光联系方式的公开版简历）。
- **与中本聪对比**：中本聪 `bitcoin.pdf` 使用 **Windows 版 OpenOffice.org 2.4** 生成；Szydlo 2001–2006 全部记录均使用 **Microsoft Office（Word 2003 / PowerPoint）+ PCTeX 5.0 + Linux Ghostscript**，未见 OpenOffice.org 痕迹。

### 2. 全部 10 个一手 UTC 时间戳昼夜图谱（2002–2025）
| # | 事件 | 精确 UTC 时间 | 换算美东时间（EST/EDT） | 落入中本聪睡眠谷底（`05:00–10:59 UTC`）？ |
|---:|---|---|---|---|
| 1 | GoDaddy 注册 `szydlo.com` | `2002-02-20 15:52 UTC` | `10:52 EST` | 否 |
| 2 | Windows XP 编译 `sha1fix.pdf` | `2005-07-29 20:39 UTC` | `16:39 EDT` | 否 |
| 3 | Windows XP 编译 `cddhnote.pdf`（平安夜） | `2005-12-24 16:50 UTC` | `11:50 EST` | 否 |
| 4 | 导出 `cvszydlo.pdf` (`TX_PDF`) | `2006-01-04 22:47 UTC` | `17:47 EST` | 否 |
| 5 | Word 11 保存 `szydlo.com` 主页 | `2006-11-21 16:28 UTC` | `11:28 EST` | 否 |
| 6 | GoDaddy 批量上传 23 份文件 | `2016-05-30 00:09–00:26 UTC` | `20:09–20:26 EDT` | 否 |
| 7 | GoDaddy 补传 3 份 PDF | `2016-05-30 12:48 UTC` | `08:48 EDT` | 否 |
| 8 | 更新 `szydlo.com` RDAP/SOA | `2025-02-28 14:03 UTC` | `09:03 EST` | 否 |
| 9 | 导出并上传 `Resume2025b.pdf` | `2025-07-15 19:43–19:56 UTC` | `15:43–15:56 EDT` | 否 |
| 10 | 上传新版 `szydlo_home.html` | `2025-07-29 02:57 UTC` | `22:57 EDT` | 否 |

> **作息结论**：全部 10 次独立操作均落在 **`12:48 UTC – 02:57 UTC`**（美东早 08:48 至晚 22:57），在 **`03:00–12:47 UTC` 期间为 `0 / 10`（0.0%）**，与中本聪 `05:00–10:59 UTC` 睡眠谷底 **100% 兼容**（注：样本量仅 $n=10$，仅说明符合典型美东作息，不具备排他唯一性）。

---

## 四、LinkedIn 公开足迹与 23 年跨度全语料文风深度实测（最强反证维度！）

### 1. LinkedIn 公开足迹核查（严守零绕过登录墙原则）
- LinkedIn 个人页（`linkedin.com/in/mszydlo`）帖子、评论与同事推荐均位于 LinkedIn 登录墙内，本审计不作任何违规抓取；公开可索引层（Google 索引 + `szydlo.com` 同步自述 + `Resume2025b.pdf`）显示其在 2010 年后长期以典型大型美企技术总监语境写作（高频管理词汇：`SAFe-inspired planning cycles`、`stakeholder management`、`level-of-effort assessments`、`CAPEX/COGS reduction`、`cross-organizational technical orchestration`）。

### 2. 横跨 23 年（2002–2025）的个人语言指纹实测 vs. 中本聪（最锋利的反向实证）
逐页精读其 3 篇独立署名论文（`logspacetime03.pdf` 17 页、`szydlo05risk.pdf` 15 页、`cddhnote.pdf` 4 页）+ 2 份个人简历（2006 / 2025）+ 5 个年代官网快照（2002 / 2004 / 2007 / 2010 / 2025），提炼出 **6 项跨越 23 年高度稳定的个人语言习惯**，几乎全部与中本聪公开文本形成尖锐反差：

| 语言/文风指纹维度 | Dr. Michael Gregory Szydlo 23 年一手实测 | 中本聪公开语料（白皮书 + 论坛/邮件） | 差异性质 |
|---|---|---|---|
| **1. `can not` vs `cannot`** | **`szydlo05risk.pdf` 4 / 4 = 100% 拆写为两词 `can not`**（`can not be de-committed`、`can not guarantee` 等），0 次 `cannot` | 白皮书与邮件几乎 **100% 连写为 `cannot`** | **强差异（习惯性语法指纹）** |
| **2. 跨 23 年高频粗心拼写/漏词/叠词** | **贯穿每一个年代，连 2 页求职简历都布满 10+ 处低级笔误**：<br>• `2002 主页`：`completed by Ph.D.`（`by` 误写 `my`）<br>• `2003 论文`：`space and less than O(log(N)) space`、`includes involves`、`a better was is`、`deferred unit`、`is must be therefore be`<br>• `2005 论文`：`quantative` / `quantatively`、`between and investor`、`steady steam`、`computatationally`、`One the proof`、`discreet`（误拼 `discrete`）、`is is novel technique`<br>• `2005-12 论文`：2 页内 **4 次把 `than` 误写成 `that`**（`less that 1/2p`、`greater that 3/4`）、`output it's best guess`、`Financial Cryptology'05`<br>• `2006 2 页求职简历`：**`patent panding`、`mortgage pass-thoughts`、`commercial mortages`、`mortage derivataves`、`serveral line`、`quantatative`、`American Mathematical Association`、`Association for Computing Machines`**<br>• `2025 现行官网`：**`one of this most stable teams`** | 白皮书与 ~50,000+ 词论坛/邮件校对极严，极少出现漏词、叠词或 `mortage`/`serveral`/`quantatative` 式基础拼写错误 | **极强差异（最难靠无意识消除的长期书写特质）** |
| **3. 句末双空格率** | 2025 现行官网 HTML：**`0 / 20`（0.0%）**；2002–2010 历史 HTML 仅偶现 `11%–27%`（`3/11`、`1/3`、`1/5`、`1/8`） | 邮件与 Bitcointalk 长期稳定 **`90%–100%` 双空格** | **强差异（软信号）** |
| **4. 英美拼写** | **100% 纯美式拼写**（`behavior`、`favor`、`organization`、`prioritization`、`analyzed`、`centralized`、`modeling`；**唯一耐人寻味的欧洲痕迹是 2006 旧简历受阿姆斯特丹 ABN-AMRO 债市影响使用了 `$16bn` 与 `cheap-dear`**） | 自然英联邦/英美混拼（`colour`、`favour`、`organise`、`analysed`、`grey`、`bloody`） | **强差异（软信号；欧洲金融微痕属有趣对照）** |
| **5. 学术正文感叹号与引号/撇号习惯** | 极爱在正式数学/密码论文中用感叹号（`so let's prove it!`、`ready on time!`、`beyond logarithmic!`、`advantage of approximately 1!`、`in case of disaster!`），且反复在年份撇号后加空格（`Eurocrypt' 02`、`Financial Cryptography’ 05`） | 比特币白皮书 **0 个感叹号**，行文极度冷静克制 | **显著风格差异** |
| **6. 限定性 `which` 与单横线 ` - `** | 高频使用限定性 `which`（`statements which are meaningful`、`algorithm which consumes`），频繁用空格单横线 ` - ` | 中本聪偶亦使用限定性 `which` 与破折号，属少数弱相似点 | 弱相似 |

---

## 五、全维度「Szydlo vs. 中本聪」双向总对照与最终客观评估

本轮深挖呈现出极为精彩、完全对称的**双向收紧效应**——既挖出了全库任何其他候选人都没有的**惊人履历与地缘重合**，同时也锁定了全库最清晰的**23 年个人文风/校对与管理负载反差**：

| 维度 | 新增支持/高度契合信号（向上拉升） | 新增反向/制约信号（向下校准） |
|---|---|---|
| **年代与硬时区** | 精确锁定生于 **~1970–1971**（BU `1989–1993`）；35 年美东 UTC-5；10 个一手 UTC 时间戳 **`0/10` 落在 `05:00–10:59 UTC`** | — |
| **冷门文献地缘谱系** | **`1999–2000` 直接居住并工作于比利时鲁汶（Leuven）**——与比特币白皮书冷门文献 `[5]` *Massias-Avila-Quisquater (1999)* 同城同年！且 1998 驻荷兰阿姆斯特丹 ABN-AMRO | 未见任何直接引用 Massias-Avila-Quisquater 或 Haber & Stornetta 1991 的公开记录（2003 论文引的是 Lipmaa 2002 时间戳与 Rivest-Shamir MicroMint） |
| **金融/货币/工程栈** | 2006 旧简历**彻底补齐了此前缺失的 Windows GUI、C++、SQL、按揭违约衍生品（CMO/\$4bn 违约模型）、蒙特卡洛拟随机抽样、单向广播可靠协议与 16 岁珍稀邮票收藏交易商**经历！并个人持有零知识金融专利 `US 8,156,029` | 未见公开 P2P 开源网络或 `wxWidgets` / Berkeley DB / OpenSSL `secp256k1` 代码实证；文档工具链为 **Microsoft Word 2003 + PCTeX 5.0 + Ghostscript**，无 OpenOffice.org 痕迹 |
| **2007–2011 窗口与隐私姿态** | `szydlo.com` 在 `2006-11` 至 `2011-01` 几乎冻结；2025 仍专门保留 `Resume2025-no contact` 脱敏版；零社媒、零公开评论比特币 | **2009–2011 Akamai 晋升 Manager**，直接带 6 名高工并主导 25 人跨部门多 ISP 集群重构，全职管理负载高 |
| **23 年一手文风指纹** | 2006 旧简历在阿姆斯特丹经历后出现极少量欧洲债市用语（`$16bn`、`cheap-dear`）与限定性 `which` | **极强的 23 年一致性反差**：100% `can not` 拆写、**连 2 页求职简历都出现 10+ 处基础拼写错误（`mortage`/`derivataves`/`panding`/`quantatative`）**、100% 美式拼写、0%–27% 低双空格、数学论文高频感叹号 |

### 最终客观结论
- **供给侧结构定位不变（仍稳居本库 5,669 人池 Group 1A 首位）**：在 2006 旧简历复原后，Michael Szydlo 的**跨学科能力覆盖度**（椭圆曲线哈佛博士 + Merkle 树/哈希/环签名/拍卖 + 按揭违约/债券/对冲基金量化 + 少年邮票收藏商 + 鲁汶 1999–2000 广播协议 + Windows GUI/C/C++ + 2007–2011 网站静默 + 零社媒）已达到本库前所未有的完整度。
- **但文风与运营证据同样构成严肃的反向约束**：除非存在极高强度的**主动文风伪装与逐字精校（或他人协助润色）**，否则其跨越 2002–2025 长达 23 年、甚至在 2 页求职简历中都反复出现的粗心拼写习惯（`mortage`、`quantatative`、`less that`、`can not`、`one of this`）、纯美式单空格写作及 2009–2011 Akamai 管理晋升负载，都意味着**绝不可仅凭履历重合轻率下结论，仍应严格停留在“客观高契合供给侧保留样本”而非任何身份指向**。
