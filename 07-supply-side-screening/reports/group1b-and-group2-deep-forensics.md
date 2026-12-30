# Group 1B & Group 2 全员专项深挖总报告（9 名候选人统一口径取证矩阵与一手纠偏）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/group1b-and-group2-deep-forensics.md)  
> **报告日期**：2026-12-30  
> **关联专项报告**：[`#01 Michael Szydlo 专项深挖`](szydlo-deep-osint-vs-satoshi.md) · [`#11 Michael J. Wiener 专项深挖`](wiener-deep-osint-vs-satoshi.md) · [`#12 Michael Harkavy 专项深挖`](harkavy-deep-osint-vs-satoshi.md) · [`总复盘报告`](grand-synthesis-supply-side-screening.md)  
> **一手存证清单**：[`provenance_manifest_wiener_deep.json`](../raw/profiles/michael_wiener_deep/provenance_manifest_wiener_deep.json) · [`provenance_manifest_harkavy_deep.json`](../raw/profiles/michael_harkavy_deep/provenance_manifest_harkavy_deep.json) · [`provenance_manifest_group1b2_deep.json`](../raw/profiles/group1b2_deep/provenance_manifest_group1b2_deep.json)  
> **核心方法论声明**：
> 1. **严格遵守「缺公开能力实证 ≠ 无该项能力」原则**——任何候选人若未公开发表 P2P、拜占庭容错、概率论或 C++/Windows 代码，本报告均严格标注为**「可观测性缺口（Unverified Gap）」**，绝不据此断言其不具备该项能力；
> 2. 全部证据仅采自公开合规渠道（RDAP、Wayback Machine、官方 PDF、IETF RFC、Blogger/Fediverse 公开接口、USPTO/Google Patents），不含私人住址/电话等 PII，**绝不作任何中本聪身份归因**。

---

## 一、全员统一口径横向取证总表（Group 1A + 1B + Group 2 共 10 人）

| 梯队 | 候选人 | 域名 / Wayback 新发现 | 实时作息（`05–10 UTC` 谷底对照） | 句末双空格 | `cannot` vs `can not` | 校对精度（双词/错拼） | 拼写语系 | 工具链 / OS 实证 | 本轮关键新发现与纠偏 |
|---|---|---|---|---:|---|---|---|---|---|
| **1A** | **Dr. Michael G. Szydlo (`#01`)** | `szydlo.com` `2002-02-20` 注册，2006–2011 冻结 | 10 点静态 `0/10` | `0%–27%` | 几乎 100% `can not` | **12/12 独著/一作均有双词与高频错拼**（含 *J. Number Theory* 编辑版） | 100% 美式 | Windows XP `PCTeX 5.0` + Word 2003 | 全量 16 篇论文证伪审计完成：仅合作者主笔论文干净，本人独著/一作 0/12 达高自检精度 |
| **1B** | **Michael J. Wiener (`#11`)** | `michaeljamesonmoney.com` `2012-12-20`（2007 Blogspot 迁移） | **187 条本人实时评论 `2/187` (`1.1%`)**（极度吻合！） | **`91.0%`**（300 篇）/ `80.4%`（745 篇） | **`19 : 0`（100% `cannot`）** | **242,578 词 `0` 处非语法双词错**（全库最高！） | **天然加拿大英美混拼** | **`Acrobat Distiller 2.1 for Windows`** + C/C++ 白盒 | 发现“终生拒绝管理岗”+ 财务独立 + 2018/2021/2026 三篇比特币长文；主要张力为 2008–2011 每月 18–27 篇不断更负载 |
| **1B** | **Michael Harkavy (`#12`)** | **`cs.berkeley.edu/~harkavy/` `2000-08-15` 为 0 字节空壳 → `2001-05-01` 永久 404** | 无公开 2001 后样本 | 不可测（PDF） | 含 `can not`（1998 p. 5） | 1998 研究生稿含 3× `the the` + 8 处拼错 | 美式为主 + 1 处英式 `totalling` | 会议组统一 Mac Distiller（非个人 OS） | **首次将离开伯克利窗口钉死在 `2000-08` 至 `2001-04`**；新发现 USENIX EC '96 *Reports on the Technical Presentations* 第一署名 |
| **1B/2** | **Jeffrey R. Burstein (`#10`)** | `web.mit.edu/jburst/` 0 抓拍；`jburst.com` `2016-02-27` 注册 | 无公开实时样本 | 不可测（扫描 PDF） | **`cannot` 一词** | 高（46 页仅极少笔误） | 100% 美式 | **Windows NT/95 首选**、`NPMM32.DLL` + 注册表 + 本地硬盘钱包 | `RFC 6287`（2011-06）核实 `Jeff Burstein` 致谢；MIT 1998 `MicroMint` 工程原型极契合，1998 后能力属**可观测性缺口**而非能力缺失 |
| **1B/2** | **Dr. Bennet S. Yee (`#02`)** | `bennetyee.org` `2003-08-28`（pair Networks）；**`2009-01-03` 创世区块当日快照存证** | **双独立源证伪相位：393 条 NaCl 提交 `10–14 UTC = 0/393` + 38 篇个人博客 `05–10 UTC = 8/38 (21.1%)`** | **`93.8%–100%`**（博客/官网/Git 全一致） | 1997 论文 7× `can not`；博客 `cannot` | 1997 论文/2003 CV 有少量笔误（`Vickery`/`Witner`）；博客 `0` 双词 | 100% 美式 | Unix/Linux（Solaris / GNU/Linux）+ Google 跨平台 C++ NaCl | **重大一手纠偏**：`US 5,768,385` 唯一发明人为 Daniel R. Simon，**非 Bennet Yee**（Yee 实持 **`US 5,781,723`** 与 UCSD `SD 99-115`）；新发现 **`2005-08-09`《Economic Disintermediation and Banks》** 批判银行利差与美联储调控 |
| **2** | **Dr. Markus A. Stadler (`#13`)** | **`inf.ethz.ch/personal/stadler/` `1999-02-24` 归档**；`cyone.ch` `2018-06-13` | 无公开实时样本（瑞士 **UTC+1** 错位 6–7h） | 1999 HTML `1/3` | 待测 | 高 | 瑞士德语母语 + 学术英语 | 闭源硬件加密芯片 + 学术 LaTeX | **新发现 1999 职业断档桥接：`Payserv AG`（瑞士苏黎世银行电子支付处理公司）**，且个人主页置顶德语原文布莱希特《伽利略传》名言 |
| **2** | **Todd C. Parnell (`#03`)** | `web.mit.edu/tparnell/` 0 抓拍；Apache JIRA 除 `MATH-120` 外零记录 | 仅 1 条（`2006-02-24 00:12 UTC`） | 不可测（扫描 PDF） | 模板继承不可计 | 61 页论文含大量拼错（`theoritical`/`verifibly`/`seperate`/`symetric`） | 100% 美式 | 1999–2006 一贯 **Java / K&R / 驼峰**（MIT Athena + Vecna SVN） | 证实 2006-02-24 后彻底静默 20 年；本人致谢原话自述 FC '99 为“唯一一次原创密码尝试” |
| **2** | **Dr. Moses D. Liskov (`#04`)** | **`cs.wm.edu/~mliskov/` 冻结于 `2004-06-24` 直至 `2009-06-23`**；抓获原始 `.tex` 讲义 | 无公开实时样本（美东 UTC-5） | 课程 `.tex` **`92.9%` (`13/14`)** | 讲义未现 | 极高（`0` 双词） | 美式 | Unix/Athena LaTeX + MITRE Haskell/CPSA | 证实其 W&M 个人页五年未改版并于 2009 转入 MITRE 服务 NSA/DHS/DoD；公开缺 C++/Win32 属缺口，但 2008–2011 持续发表 7+ 篇纯理论论文与联邦机构路径构成核心张力 |
| **2** | **Dr. Daniel R. L. Brown (`#05`)** | `secg.org` `SEC 2 v1.0` (`2000`) & `v2.0` (`2010-02-17 14:54 EST`) + 3 份 RFC | 2008–2010 **39 次 IETF 修订**（含 `2008-10-30`、`2009-01-06`） | 标准文本不适用 | RFC 内规范用语 | 极高（标准级校对） | 加拿大/美式标准英语 | `HP-UX` (2000) → `pdfeTeX-1.21a` (2010) | 彻底排除“2008-07 至 2009-12 消失”假象（期间 IETF 高频修订）；缺公开 P2P/电子现金记录属缺口，真正制约在 2008–2010 39 次 IETF 活跃与 Certicom 商业角色 |
| **2** | **Dr. Andrei A. Serjantov (`#06`)** | **`cl.cam.ac.uk/~aas23/` 80 条 Wayback 归档（2001–2005）** | 无公开实时样本（英国 **UTC+0**） | **2005 手写 HTML 仅 `17.6%` (`3/17`)** | **`cannot` 一词** | 高（20 页仅 2 处双词、1 处 `aphabet`） | **纯正英式基底偶混 `-ize`**（+ 俄语文化细节） | Cambridge Linux (`GNU Ghostscript 7.05`) + Haskell/仿真 | **新实测 2005 手写个人网页单空格占 82.4%（仅 17.6% 双空格）**；博士论文第 13 页出现 `"Meet at 10am on Red Square"`；缺 C++/Win32 属缺口，真正制约在高曝光投行高管/播客/Nym CFO 人格 |

---

## 二、逐人深挖核心发现与一手纠偏详述（#10、#02 及 Group 2 五人）

*(注：`#11 Michael J. Wiener` 与 `#12 Michael Harkavy` 已建独立专项深挖报告，此处详述其余 7 人本轮一手新证。)*

### 1. Group 1B / 2：`#10` Jeffrey Robert Burstein
- **一手新查核**：
  - 拉取 [`burstein_rfc6287.txt`](../raw/profiles/group1b2_deep/burstein_rfc6287.txt)（IETF RFC 6287，2011 年 6 月 *OCRA: OATH Challenge-Response Algorithm*），第 29 页明确致谢 **`Jeff Burstein`**（VeriSign Identity Protection 产品经理）；结合公开 MIT 课程归档（`jburst` / `jburst@media.mit.edu`）与 VeriSign / Symantec / Proofpoint 公开履历，两者指向同一人的可能性进一步上升（但因尚未见单页同时印出 `MicroMint` 与 `Proofpoint` 的官方履历，仍保持审慎区分）；
  - 查核 `web.mit.edu/jburst/`（Wayback 0 条抓拍）与 `jburst.com` RDAP（`2016-02-27` 才注册，晚于比特币多年）；
  - 复核 46 页 MIT 硕士论文 [`burstein_41436316_MIT.pdf`](../raw/tier_a/burstein_41436316_MIT.pdf)：全本规范使用一词 **`cannot`**、100% 美式拼写，行文清晰、极少低级笔误；在 1998 年即以 **Windows NT/95 首选 + 原生 32 位 DLL `NPMM32.DLL` + Windows 注册表 + 本地硬盘钱包 + 哈希前缀匹配铸币机 `CoinMint` + `distributed.net` 联想 + “作恶中介遭政府监管”警觉** 跑通全栈原型。
- **按「缺实证 ≠ 无能力」原则校准**：其 1998 年后未见 P2P/概率论/ECC 论文，**不代表他在 1998–2008 十年工业界未掌握相关能力**；真正的软张力在于如果其即 VeriSign VIP / Proofpoint 产品管理 VP（商业 PM 路径 + 100% 美式英语）。维持 **Group 1B / 2 临界**。

### 2. Group 1B / 2：`#02` Dr. Bennet S. Yee（余仕斌）——【含一项重要一手事实纠偏】
- **⚠️ 重大一手纠偏（修正此前检索误归属）**：
  - 本轮直接下载 Google Patents 完整原件 [`yee_us5768385_google.html`](../raw/profiles/group1b2_deep/yee_us5768385_google.html)（484 KB）并逐页重读 Bennet Yee 本人 7 页 [`bennet_yee_cv.pdf`](../raw/profiles/bennet_yee/bennet_yee_cv.pdf) 第 7 页专利栏后发现：**`US 5,768,385`（*Untraceable electronic cash*）的唯一署名发明人是微软同事 `Daniel R. Simon`，Bennet Yee 并未署名于该专利**（此前二手检索因二人在微软同组合作 PCT 协议而误将 Simon 的专利归到 Yee 名下）。
  - **Bennet Yee 本人真实的微软与 UCSD 专利**为：**`US 5,781,723`**（with Josh Benaloh，便携信息设备自认证）、UCSD 电子票务防双花专利 **`SD 99-115`**，以及后续 Google NaCl 系列专利（`US 8,424,082` / `US 8,997,225`）；而其真实的电子现金与支付一线经历依然极其硬核（1996 与 Michael Harkavy / Doug Tygar 合著 *Anonymous Atomic Transactions*、USPS IBIP 密码学电子邮资、1999–2001 任 `EmailFund, Inc.` 电子支付顾问）。
- **新增两项极强一手证据**：
  1. **惊人的 2005 年货币/反银行随笔**：解析 [`yee_blog_feed.json`](../raw/profiles/group1b2_deep/yee_blog_feed.json) 全量 **38 篇** `tamecard.blogspot.com` 博文（2004–2021）发现：他在 **`2005-08-09`** 专门撰写 ***Economic Disintermediation and Banks***（剖析商业银行“借短贷长”利差脆弱性，并质疑美联储是否正在丧失宏观经济调控能力），`2005-03-26` 撰写 ***dilution***（直言 `"inflation gone wild"`），`2005-11-08` 撰写 ***National Security Letters***（探讨宪法隐私权）；并于 **`2008-12-15`** 发完《Fun with python》后断更近 10 年；
  2. **域名与创世区块当日快照**：`bennetyee.org` 于 **`2003-08-28`** 通过老牌 Unix 服务商 `pair Networks` 注册，Wayback 甚至保留了 **`2009-01-03 08:13 UTC`**（比特币创世区块同一天！）的首页快照（[`yee_wb_20090103_home.html`](../raw/profiles/group1b2_deep/yee_wb_20090103_home.html)），实测 `100%` 双空格 + `GnuPG v1.2.3 (GNU/Linux)`；
  3. **第二条独立作息证据确认 4–5 小时相位偏移**：全量 38 篇个人博客发帖小时分布显示，**`05:00–10:59 UTC`（中本聪睡眠深谷）反而占 `8 / 38`（`21.1%`！）**，而 `11:00–15:59 UTC` 仅 `2 / 38`（`5.3%`）——与此前 **393 条 Google NaCl 提交（`10:00–14:59 UTC = 0 / 393`）** 完全互证，从工作与私人生活两条独立线坐实其为**比中本聪晚睡晚起 4–5 小时的硅谷夜猫子**。
- **定级**：同步纠偏全部档案中 `US 5,768,385` 表述，维持 **Group 1B / 2 临界**。

### 3. Group 2：`#13` Dr. Markus A. Stadler（瑞士标杆）
- **一手 Wayback 考古新发现**：拉取 `1999-02-24` ETH Zurich 个人归档页 [`stadler_wb_19990224_home.html`](../raw/profiles/group1b2_deep/stadler_wb_19990224_home.html)，首次补齐其 1997 UBS UBILAB 与 1999 Crypto AG 之间的**隐藏职业节点——`Payserv AG`（瑞士苏黎世银行电子支付与清算处理公司）**，并记录其主页置顶的**德语原文布莱希特《伽利略传》名言**（强确认瑞士德语母语文化锚定）；`cyone.ch` RDAP 核实注册于 `2018-06-13`。
- **客观评估**：电子现金/公平盲签名/PVSS 学术深度与支付/硬件加密工程底蕴均属世界顶级；按「缺实证 ≠ 无能力」原则，其未见公开 P2P/C++ 代码仅列缺口，真正核心制约仍是**瑞士 UTC+1/+2 时区错位（6–7 小时）+ 德语母语 + Crypto AG 硬件研发高管角色**。维持 **Group 2**。

### 4. Group 2：`#03` Todd C. Parnell
- **一手复核**：`web.mit.edu/tparnell/` Wayback 抓拍为 0，Apache JIRA 全站除 `MATH-120`（`2006-02-24 00:12 UTC`）外零记录，确认其 2006 年后彻底消失 20 年；但结合 61 页论文原件本人亲口致谢（*"my first and only foray into original crypto research"*）、1999–2006 一贯 Java/K&R/驼峰工程画像及密集音译拼错（`theoritical`/`verifibly`/`seperate`/`symetric`），维持 **Group 2**。

### 5. Group 2：`#04` Dr. Moses D. Liskov
- **一手 Wayback 与 `.tex` 源码新发现**：拉取 [`liskov_wb_20090623_home.html`](../raw/profiles/group1b2_deep/liskov_wb_20090623_home.html) 证实其 William & Mary 主页自 `2004-06-24` 冻结五年直至 2009 年离校赴 MITRE；同时提取到其托管于 `~mliskov/6.875/handouts/` 的原始 `.tex` 课程源码（`ps1.tex` / `ps2.tex`，实测 `92.9%` 双空格、零双词错，沿用 MIT Athena 模板）。
- **按「缺实证 ≠ 无能力」校准**：公开未见 C++/Win32 代码仅记作**可观测性缺口**；其核心制约是 **2008–2011 连续密集发表 7+ 篇纯理论密码论文** 及 **2009 年正式入职 MITRE 服务 NSA/DHS/DoD** 的制度/时间线张力。维持 **Group 2**。

### 6. Group 2：`#05` Dr. Daniel R. L. Brown
- **一手文档新核验**：拉取 [`brown_sec2_v1.pdf`](../raw/profiles/group1b2_deep/brown_sec2_v1.pdf)（`2000-09-20`，`HP-UX` 编译）与 `SEC 2 v2.0`（`2010-02-17 14:54 EST`，`pdfeTeX-1.21a`）及 3 份 IETF RFC 原文（`5480`、`5753`、`5915`）。按「缺实证 ≠ 无能力」原则，其未见公开电子现金/P2P/C++ 代码记作缺口，真正核心制约是 **2008–2010 年留存 39 次 IETF 高频修订（彻底打破“消失窗”假象）+ Certicom/BlackBerry 商业专利研究员身份 + 公开表示对 `secp256k1` 被比特币采用事前不知情**。维持 **Group 2**。

### 7. Group 2：`#06` Dr. Andrei Alekseevich Serjantov
- **一手 Wayback 个人主页新发现**：拉取 `2005-03-07` 剑桥个人主页 [`serjantov_wb_20050307_home.html`](../raw/profiles/group1b2_deep/serjantov_wb_20050307_home.html)（80 条 CDX 归档），**首次在其本人手写 HTML 上实测句末双空格率仅 `17.6%`（`3 / 17`，82.4% 为单空格！）**，与中本聪 90%–100% 双空格习惯明显背离；同时博士论文 `UCAM-CL-TR-604.pdf` 证实其既具纯正剑桥英式拼写（`organisations`/`travelling`/`criticises`/`telephone box`）混入 `-ize`（`anonymize`），又带有细微俄语文化彩蛋（第 13 页示例 `"Meet at 10am on Red Square"`）。
- **按「缺实证 ≠ 无能力」校准**：公开未见 C++/Win32 代码记作缺口（投行信贷量化常用 C++，绝不能断定其不会写 C++）；真正核心制约在于**仅 17.6% 双空格 + 2008–2011 伦敦投行信贷量化高压全职 + 高度外向的投行高管/播客嘉宾/Nym CFO 公众人格**。维持 **Group 2**。

---

## 三、全轮深挖总复盘：为什么没有任何单一候选人“完美闭合”？

把 **Group 1A（Szydlo）+ Group 1B（Wiener / Harkavy / Burstein / Yee）+ Group 2（Stadler / Parnell / Liskov / Brown / Serjantov）** 全部放到同一张统一口径深挖显微镜下，呈现出一个极富洞察力的结构图景：

1. **所有「高可观测性」强样本都在深挖后暴露了清晰的反面硬/软张力**：
   - **Szydlo (`#01`)**：年龄、时区、四域履历与静默窗最接近，但 16 篇论文全量核查坐实 **27 年慢性错拼/双词重复（12/12 独著/一作无一例外）+ `can not` + 低双空格 + 纯美式**；
   - **Wiener (`#11`)**：**实时作息（1.1% 落谷底）、91% 双空格、24 万词零双词、100% `cannot`、天然加拿大英美混拼、Windows PDF 与终生拒绝管理岗全线拉满**，但 2008–2011 每月 18–27 篇不断更 + 1963–1964 年龄上沿 + 一贯比特币怀疑论；
   - **Yee (`#02`)**：94%–100% 双空格 + 2005 反银行随笔 + 电子支付/NaCl C++，但 **NaCl 393 次提交 + 38 篇个人博客双源坐实 4–5 小时硅谷夜猫子相位偏移**（且修正了 `US 5,768,385` 误归属）；
   - **Serjantov (`#06`) / Brown (`#05`) / Liskov (`#04`) / Stadler (`#13`)**：各自受限于 17.6% 双空格与高管人格、39 次 IETF 修订、MITRE 联邦路径或瑞士 UTC+1 时区。
2. **唯有「彻底不可观测的消失节点」（如 Harkavy `#12`、Burstein `#10` 情景 1，以及此前 4,237 人初筛池中单篇即隐身者）没有出现硬矛盾——而这恰恰是因为他们几乎没有留下 2001–2011 年可检验的公开痕迹。**
3. 这从正反两面印证了本仓库的底层方法论原则：**所有公开线索只用于刻画概率分布与排除伪命题，绝不跳跃到任何无实证的身份指认。**
