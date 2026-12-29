# 候选人全景档案 #03：Todd C. Parnell（托德·C·帕内尔）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/03-todd-parnell-profile.md)  
> **建档日期**：2026-12-29  
> **所属分层**：供给侧 Stage 1–4 + Tier S 深审 **Group 1 排名第 3（核心保留样本 / 非 PhD 工程硕本盲区代表）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_parnell.json`](../raw/provenance_manifest_profile_parnell.json) · [`provenance_manifest_parnell_thesis.json`](../raw/provenance_manifest_parnell_thesis.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`profile_parnell_fetch.py`](../scripts/profile_parnell_fetch.py) · [`audit_parnell_thesis.py`](../scripts/audit_parnell_thesis.py)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、MIT 图书馆 DSpace 官方编目、专利与开源社区（Apache JIRA/GitHub）一手记录构建（不含任何非公开个人隐私/住址/电话），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Todd C. Parnell** | MIT DSpace 学位论文官方编目 [`hdl.handle.net/1721.1/80196`](http://hdl.handle.net/1721.1/80196)、US Patent `6,629,153`、Apache Commons Math [已核实] |
| **精确出生年份** | **1977 年**（2008 年恰为 **31 岁**） | MIT 图书馆官方编目 `dc.contributor.author: Parnell, Todd C., 1977-`（OCLC `44021696`） [一手官方编目已核实，正中本仓库 1965–1978 核心波峰] |
| **常驻地域与时区（1995–2006）** | **美东 UTC-5 / 美中 UTC-6**（麻省剑桥 MIT 1995–1999 **UTC-5** → 德州奥斯汀 Trilogy Development Group ~1999–2003 **UTC-6** → 麻省剑桥/马里兰 Vecna Technologies 2006 **UTC-5**；2006 年后无公开行踪） | MIT 档案、US 6,629,153 专利受让人 Trilogy（Austin, TX）、Apache JIRA `MATH-120` 一手账号 `tparnell@vecna.com` [已核实；2006 年后缺口] |
| **常用邮箱 / 句柄** | `tparnell@vecna.com`（2006 年 Apache JIRA 实名提交）、`tparnell`（Apache JIRA 显示名）、早期 MIT AI Lab 账号 | `todd_parnell_jira_math120.json` 一手原始 JSON [已核实] |
| **高等教育** | **Massachusetts Institute of Technology（MIT EECS 系）** — **S.B. & M.Eng. 连读工程硕本（1999 年）**；导师 **Prof. Lynn Andrea Stein**（MIT AI Laboratory）；论文 ***Anonymous Authentication of Membership in Dynamic Groups***（61 页，1999 年）；未攻读博士学位 | MIT DSpace `1721.1/80196` 官方元数据 [已核实 — 典型的「非 PhD 顶尖名校工程硕本盲区」样本] |
| **关键同名消歧（防误混）** | ① **Ben "Todd" Parnell III**（密苏里州 Drury University 前校长、银行 CEO、Ozark 地区小说三部曲作家，Wikidata `Q7812555`）；② **Todd "Parney" Parnell**（美国小联盟棒球高管/Richmond Flying Squirrels）；③ 某云计算初创（Massdriver）工程 VP 同名者（无公开证据显示与 MIT 1999/Trilogy 同一人） | 全网检索与 Wikidata 逐条核验剔除 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

对全网主流社交网络、开发者社区、博客与早期密码学邮件列表进行定向排查后，Todd C. Parnell 呈现出本批次 9 人中**最彻底的「2006 年后全网蒸发」模式**（甚至比 Profile #01 Michael Szydlo 的公开曝光度更低，连 LinkedIn 与个人官网均未见踪影）：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **个人官网 / 个人博客** | ❌ 未发现 | 全网无任何现存个人主页、技术博客或公开简历 PDF；早期 MIT AI Lab 页面仅存于历史课程归档（*Rethinking CS101* 与 Ron Rivest 1997 密码课笔记） |
| **LinkedIn** | ❌ 未发现可确认匹配主页 | `site:linkedin.com/in "Todd Parnell"` 结合 MIT / Trilogy / Vecna / Apache 均无公开索引匹配 |
| **X / Twitter** | ❌ 未发现 | 无实名或 `tparnell` 关联账号 |
| **GitHub / GitLab** | ❌ 未发现个人活跃账号 | 仅在第三方开源仓库 `apache/commons-math`（2006-03-02 commit `Added Todd Parnell as contributor`）及其衍生库 `Hipparchus` 贡献者名单中留名 |
| **Facebook / Instagram / Quora / Reddit / HN / YouTube** | ❌ 未发现可确认本人公开账号或发言 | 检索结果几乎全被同名大学校长与棒球高管覆盖 |
| **Apache JIRA / 开源邮件列表** | ✅ 仅留 1 次孤立记录（`2006-02-24`） | 在 Apache Commons Math JIRA 提交单条工单 **`MATH-120`**（`[math][patch] Pascal / Negative Binomial Distribution`），时间 **`2006-02-24 00:12:20 UTC`**，发件账号 **`tparnell@vecna.com`**；此后 **20 年再无任何公开提交或评论** |
| **早期密码学邮件列表（Cypherpunks / Hashcash / `metzdowd`）** | ⚠️ 1 条第三方论文目录引用；0 条本人直发 | 对本仓库 `01`–`06` 全部既有语料库全文 `grep` 命中 **1 条**（`cyp-1998.txt:797734`：Financial Cryptography '99 录用论文清单出现 `Stuart Schecter (Harvard), Todd Parnell, Alexander Hartemink (MIT, U.S.A.)`）；无本人直发记录 |
| **IACR ePrint 档案** | ❌ 0 篇 | 全站检索 `"Todd Parnell"` 返回 `No results`（0 篇） |
| **关于比特币 / 加密货币的公开表态（2008–2026）** | ❌ 零公开表态 | 自 2006 年 2 月提交负二项分布补丁后，整个比特币诞生至今 20 年间未见任何公开只言片语 |

> **OSINT 小结**：若非本仓库直接抓取 Apache JIRA 原始 JSON 接口，甚至连其在 **2006 年就职于 MIT 校友创办的波士顿/马里兰软件公司 Vecna Technologies（`tparnell@vecna.com`）** 这一关键线索都完全无法通过常规搜索引擎查到。自 `2006-02-24` 之后，其在开放互联网上的可确认数字足迹彻底归零。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Archives）

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **~1995 – 1999** | **MIT（EECS 系 / AI Laboratory）**（麻省剑桥，**UTC-5**） | **S.B. & M.Eng. 连读生**：① 在 **Prof. Lynn Andrea Stein** 指导下参与 MIT AI Lab ***Rethinking CS101*** 课程与交互式并发程序设计项目（6.096 / 6.75s）；② **1997 年**：担任 **Ron Rivest** 经典密码与网络安全课（**6.857 / 6.875 Computer and Network Security**）课堂记录员与助教/讲者（覆盖用户认证、口令、令牌与密码协议）；③ **1999 年 2 月**：与 Harvard **Stuart Schechter**、MIT **Alexander Hartemink** 在 **Financial Cryptography '99（英属安圭拉）** 发表 ***Anonymous Authentication of Membership in Dynamic Groups***（LNCS 1648），并以此完成 MIT EECS S.B./M.Eng. 论文（61 页） |
| **~1999 – ~2003** | **Trilogy Development Group, Inc.**（德州奥斯汀，**UTC-6**） | **企业软件工程师（毕业即离校进入闭源工业界）**：与 Michael G. Uzquiano、Scott C. Royston 共同发明 **US Patent `6,629,153`**（***Method and apparatus for providing peer ownership of shared objects*** —— 分布式共享对象的「对等所有权（peer ownership）」架构专利！） |
| **~2004 – 2006+** | **Vecna Technologies**（马里兰 College Park / 麻省 Cambridge，**UTC-5**；MIT 校友 Daniel Theobald 等创办） | **软件工程师（一手 Apache JIRA JSON 首次揭示）**：**2006-02-24 00:12:20 UTC** 使用企业邮箱 **`tparnell@vecna.com`** 向 **Apache Commons Math** 提交 `MATH-120` 补丁，亲手从零实现了 **Pascal / 负二项分布（Negative Binomial Distribution）** 的数学类、正则化不完全 Beta 函数累积分布求值与完整单元测试；**2006-03-02** 获项目维护者 Phil Steitz 写入官方贡献者名单（后随 Apache Commons Math 1.2 于 `2008-02-24` 正式发布，并被继承至 Hipparchus 数学库） |
| **2007 – 2011（关键窗口）** | **公开行踪完全空白（闭源工业界静默期）** | ① **2007–2011 年间**：无任何学术论文、无 IACR ePrint、无新专利公开发明人记录、无 Apache/GitHub 开源提交、无会议演讲与社媒发言；<br>② 唯一被动的外部时间戳仅是 2007-04-05 Brent Worden 关闭 `MATH-120`、2008-02-24 Apache Commons Math 1.2 发版及 2009–2011 社区重构其 2006 年所写代码（均由他人操作，非 Parnell 本人活跃） |
| **2012 – 2026** | **未公开（无公开可核实索引）** | 全网公开来源未见后续可确认归属同一 MIT 1999 毕业生的职业与社交记录 |

---

## 四、学术发表、合作者网络与专利清单

### 4.1 已核实学术与课程文献（完整清单）

| 年份 | 题名 | 会议 / 机构 | 合作者 / 导师 | 关联能力标签 |
|---:|---|---|---|---|
| 1997 | MIT **6.857 / 6.875 Computer and Network Security** 课程讲义记录（Authentication, Passwords, Tokens） | MIT Theory of Computation / CSAIL | **Prof. Ronald L. Rivest** | 密码与网络安全核心训练 |
| 1997–1999 | *Rethinking CS101*（并发、交互与对象系统教学工程） | MIT AI Laboratory | **Prof. Lynn Andrea Stein** | 并发/分布式软件工程 |
| 1999-02 | ***Anonymous Authentication of Membership in Dynamic Groups*** | **Financial Cryptography '99**（LNCS Vol. 1648, pp. 184–195；并在 1998 Cypherpunks 邮件列表目录出现） | Stuart Schechter (Harvard), Alexander Hartemink (MIT) | **金融密码学 + 动态匿名群认证（verifiably common secret encoding）** |
| 1999 | ***Anonymous Authentication of Membership in Dynamic Groups***（61 页硕士/学士论文） | MIT EECS（`hdl.handle.net/1721.1/80196`） | 导师 Lynn Andrea Stein | 非 PhD 顶尖名校密码工程硕士 |

### 4.2 已核实美国专利
- **US 6,629,153 B1**（受让人：**Trilogy Development Group, Inc.**）：***Method and apparatus for providing peer ownership of shared objects***（发明人：**Todd C. Parnell**、Michael G. Uzquiano、Scott C. Royston）—— 聚焦分布式/协同环境下共享对象的**对等所有权（peer ownership）**与状态一致性。

---

## 五、一手代码与文档取证：Apache `MATH-120` 原始补丁深审

本档案直接抓取并逐行审计了 Todd C. Parnell 于 `2006-02-24 00:13:50 UTC` 亲手上传至 Apache JIRA 的 **15,809 字节未经修改原始补丁**（[`jira_math120_pascal.diff`](../raw/provenance_manifest_profile_parnell.json)），获得以下**一手工程与数学取证结论**：

### 5.1 工程环境与版本控制线索
1. **企业内部 SVN 工作流**：原始 diff 头部保留 `revision 17114 → revision 17115`（当时 Apache 公开 SVN 修订号远高于此），说明其是在 **Vecna Technologies 内部 Subversion 仓库** 中开发并测试后，使用标准 `svn diff` 导出补丁回馈开源社区。
2. **明确掌握概率论数值计算（负二项/Pascal 分布）**：
   - 在比特币白皮书第 11 节（*Calculations*）中，中本聪精确引用 **William Feller (1957)** 的赌徒破产模型，并结合泊松分布与**负二项分布（Pascal 分布）**推导出攻击者追赶概率的解析与数值 C 代码；
   - Todd Parnell 在 2006 年自发向 Apache Commons Math 贡献的唯一开源代码，恰恰是 **`PascalDistributionImpl.java`（Pascal / Negative Binomial Distribution）**——使用正则化不完全 Beta 函数 `Beta.regularizedBeta(p, r, x + 1)` 实现精确累积分布函数（CDF），使用 `MathUtils.binomialCoefficientDouble` 实现概率质量函数（PMF），并手写了退化边界条件（`p = 0`、`p = 1`、`Integer.MAX_VALUE - 1` 防死循环）的完整 JUnit 单元测试集！
3. **代码语言与风格实测（严格区分原创与模板继承）**：
   - 该补丁为 **Java**（符合 Apache Commons Math 项目与 Trilogy/Vecna 企业开发栈）；
   - **方法论审慎标注**：逐行比对发现，补丁中 `PascalDistributionImpl.java` 的部分 JavaDoc 模板（如 `can not be computed due to convergence`、甚至构造器注释中残留的 `"Create a binomial distribution with the given number of trials"`）系直接复制 Apache 原有 `BinomialDistributionImpl.java` 改造而来，**不能误将其当作 Parnell 个人自然散文文风指纹**；真正属于其手写的部分体现为极简务实风格（如 `// use MAX - 1 because MAX causes loop`、`// handle extreme values explicitly`、`// use default bisection impl`，以及 JIRA 极简说明 `"Implementation of the pascal distribution."`）。

### 5.2 追加深审：61 页 MIT 1999 硕士论文原件（`44021696-MIT.pdf`）与 23 页一手源码实测

本轮通过 MIT DSpace REST 接口直接下载并精读了 Todd C. Parnell 于 **1999 年 5 月 20 日**提交的 61 页原始学位论文 [`44021696-MIT.pdf`](../raw/provenance_manifest_parnell_thesis.json)（2,597,791 字节，含第 38–61 页全部 11 个完整 `.java` 源文件），获得四项彻底消除“盲区黑箱”的一手发现：

1. **本人致谢原话明确界定其密码学定位（第 3 页 *Acknowledgments*）**：
   - *「Working with them in **my first and only foray into original crypto research** was enlightening, challenging, and ultimately a whole lot of fun. ... Thanks to Ron Rivest for encouraging us to turn a **half-baked class project** into publishable material.」*
   - 这句话直接证实：Financial Cryptography '99 论文并非其长期深耕密码学研究的起点，而是他在 Ron Rivest 课堂上的一次课程项目延伸与**自述的“唯一一次原创密码研究尝试”**。
2. **完整一手代码栈与编码指纹（第 38–61 页，11 个 Java 源文件）**：
   - 所有源文件均署名 **`@author Todd C. Parnell, tparnell@ai.mit.edu`**，CVS 时间戳覆盖 `1999/03/31` 至 `1999/04/21`，运行于 MIT Unix/Athena AFS 环境（`/mit/tparnell/thesis/keys/`，`fop.mit.edu`）；
   - 技术栈 **100% 为 Java + JCE + RSA BSAFE Crypto-J**（文中虽测试调用了 Crypto-J 的 C 原生库，但仅作 Java 包装层性能对比），采用 **K&R 同行大括号**（`public void encode(...) {`）与**纯驼峰命名**（`secretHash`、`pubKey`、`testKey`），**零匈牙利命名法、零 C++ / Win32 痕迹**——与其 7 年后在 Vecna 提交的 2006 Apache Commons Math Java 补丁高度一致。
3. **34 篇参考文献图谱（第 34–36 页）**：
   - 直接引证了 **Chaum (1981, 1985, 1991)**、**Chaum-Fiat-Naor (1988, *Untraceable electronic cash*) `[8]`**、**Onion Routing `[25]`**、**Crowds `[26]`**、**Bruce Schneier (*Applied Cryptography*) `[31]`** 以及 **Syverson-Stubblebine-Goldschlag (FC '97) `[32]`**；
   - **未引用** Haber & Stornetta 时间戳、Hashcash、Feller 概率论、椭圆曲线（ECC）或 Merkle 树文献。
4. **一手散文拼写与语言习惯实测**：
   - **纯美式英语**：`favorite`、`behaviors`、`initialize`；
   - **高频拼写/音译笔误特征**：原文正文与亲手代码注释中反复出现独特拼写误差（如 `theoritical`、`verifibly`、`manupulated`、`refered`、`explicitely`、`programatic`、`symetric`、`assymetric`、`seperate`、`prinicpal`、`initilizing`）——与中本聪极度严谨、几无低级拼写失误的英式倾向书面语存在明显质感差异（注：因 MIT 论文 PDF 系扫描+OCR 归档件，故不对其句末双空格做无效机器计数）。

---

## 六、与中本聪画像的平衡评估（不作身份指认）

### 6.1 硬冲突核查（Hard Conflicts）
- **无绝对物理/时间线硬冲突**：
  - **精确出生年 1977 年**（2008 年 31 岁），正中本仓库 1965–1978 核心年龄波峰；
  - **常驻美东/美中（UTC-5 / UTC-6）**，落入合法西方时区；
  - **2006-02-24 之后公开时间线完全空白**。

### 6.2 显著高契合点（Convergences）
1. **「1977 年生 + MIT 工程硕本 + 闭源工业界完全消失」结构形态**：1999 年拿完 `S.B./M.Eng.` 即入工业界（Trilogy → Vecna），2006 年后从公共互联网彻底蒸发；
2. **「FC '99 匿名群认证 + 2006 Pascal 负二项分布实现 + 对等所有权专利」跨界交集**。

### 6.3 显著软张力与反面证据（经 61 页论文原件审计后大幅增强）
1. **本人亲口定位为“唯一一次原创密码研究”+ 全栈 Java 工程师画像**：1999 年 MIT 论文（23 页 Java 源码）与 2006 年 Apache 补丁（Java）跨越 7 年均呈现一致的 **Java/K&R/驼峰**工程画像，完全缺乏 C++ / Win32 / wxWidgets / OpenSSL 与深层椭圆曲线密码学实证；
2. **显著的拼写习惯与文风质感差异**：论文与注释中密集出现纯美式拼写与高频拼写笔误（`theoritical` / `verifibly` / `seperate` / `symetric`），与中本聪高度克制、拼写严谨的文本质感反差鲜明；
3. **缺乏电子现金防双花、时间戳与货币经济学深度积累**。

### 6.4 待补缺口（Open Gaps）
- 2006 年 2 月之后的雇主变更、常驻城市与技术栈演进（公开网络暂无索引）。

> **综合定位（经 61 页 MIT 论文原件审计更新）**：本轮全文取证彻底打开了 Todd C. Parnell 的“黑箱盲区”——其 1999 年自述 *「first and only foray into original crypto research」*、跨 1999–2006 高度一致的 **Java/K&R 工程栈**、以及明显不同的美式拼写与笔误特征，大幅降低了其作为密码/C++ 全栈核心候选人的相对权重。客观由原 Group 1 调整为 **Group 2（已核明之盲区观察样本）**，**绝不作任何身份归属结论**。
