# Morpheus / StreamCast 与 iMesh 开发者线索复核

> 本轮目标：把 2001 年前后的两个美国商业闭源 P2P 客户端（Morpheus / StreamCast，iMesh Inc.）从"无开发者姓名"推进到**可署名个人**，重点走诉讼记录路线。
> 结论前置：**假设成立且已有实质突破**。Morpheus 一方在联邦法院记录里出现了 A 级具名开发团队（Darrell Smith、Paul Panetti、Rob Adamson、Kirk Headley、Steve Russell）；iMesh 一方有 B 级同期报道明确点名"开发了这款软件"的两位创始人（Uri Nadav、David Habousha），但缺 A 级文书。同时发现一个纠正性事实：中文镜像站的 `mpesrc1.zip` **不是 Morpheus 源码，而是 Gnucleus 源码**。

---

## 本轮检索路径与结果

### 1. 法院记录（主路线，命中率最高）

| 来源 | 操作 | 结果 |
|---|---|---|
| CourtListener REST API (`/api/rest/v4/search/`) | 直接调用 | **401**（需 token），不可用 |
| CourtListener 判例 HTML 搜索 | `?q=imesh&type=o`、`?q=StreamCast&type=o` | 可用，定位到 454 F. Supp. 2d 966 (C.D. Cal. 2006) 等 |
| CourtListener 判例正文页 | 加 `Accept/Accept-Language/Referer`+`--compressed` | 首个请求成功（**已打开 MGM v. Grokster, 454 F. Supp. 2d 966 全文**）；随后被 CloudFront/JS 人机校验 **202** 限流，无法再取其他意见 |
| **Supreme Court Joint Appendix（本轮最大收获）** | archive.org 微缩胶片收藏 `micro_IA40385016_0043`（= *MGM Studios Inc. v. Grokster, Ltd.*, 545 U.S. 913, No. 04-480）→ 下载 `18./19./20. Joint Appendix Vol I–III` 的 **OCR 文本**（各约 52–56 万字符）+ Vol I 完整 PDF（61.5 MB，已落 `/tmp/ja_vol1.pdf`） | **成功**。区院阶段的 declaration、宣誓陈述、Darrell Smith 笔录、StreamCast 内部邮件原件都在里面，直接点名 CTO 与开发者 |
| CourtListener RECAP docket 检索 (`?type=r`) | `q=imesh` | 命中 **MoTown Records v. iMesh.com, Inc.（S.D.N.Y. 1:03-cv-07339）** 与 **Samba Enterprises, Ltd. v. Imesh, Inc.（S.D.N.Y. 1:06-cv-07660）**；docket 正文页随后被 202 限流，文档未取 |
| Justia dockets | `dockets.justia.com/search?query=imesh` | **403** Cloudflare |
| EFF 法律档案 | `eff.org/IP/P2P/MGM_v_Grokster/` 现 **404**；Wayback 2008 快照只剩 SCOTUS 阶段 brief（2002 年区院 declaration 链接已失效）；bac-lac 镜像需 session 校验 | 未取得 2002 年 declaration 原 PDF（但其内容已由 Joint Appendix 覆盖） |

### 2. SEC EDGAR

- `efts.sec.gov` 全文检索 `"StreamCast Networks"` → **56 条**，但**全部是第三方公司**：Brilliant Digital Entertainment (CIK 1022844)、Loudeye Corp、I2 Telecom、Typhoon Tunes/Enterprises、eBay、Intelligent Living；StreamCast/MusicCity 自身从未向 SEC 报备。
- 实际下载并打开 `0001011438-02-000252:exhibit_10-43.txt`（BDE 10-KSB 附件）→ 内容为 **Secured Convertible Promissory Note（$350,000，2001-12-19）**，属融资文件，**不含任何开发者姓名**。
- `"MusicCity Networks"` 检索 → 0 条。
- 判断：SEC 路线**对本问题无效**（StreamCast 未上市、未申报）。

### 3. 时期媒体与存档网页

- **ynet（2003-09-20，记者 Gal Mor）**《תעשיית המוזיקה תבעה את iMesh》：RIAA 在曼哈顿联邦法院起诉 iMesh；点名前 Mamram 出身的创始人 **דוד חבושה（David Habousha）与 אורי נדב（Uri Nadav）**；引述 CEO **אילן אורן（Ilan Oren，45 岁）**；称 iMesh"依托 FastTrack 文件共享网络"；下载量 5700 万。
- **Globes（2000-03-28，记者 Anat Cohen）**《אחד בעד כולם, כולם בעד אחד》：**"两名 Mamram 应届毕业生，Uri Nadav 与 David Habousha，开发了一款…软件"**；首任 CEO **גיל קורדובה（Gil Cordova）** 受访；1999-08 成立、11 月上线、开发周期 3 个月、15 名员工、初始投资 45 万美元。
- **Globes（2006-12-18，记者 Noam Sharvit）**：Uri Nadav（"软件研发专家"）起诉 **גלעד שבתאי（Gilad Shabtai）/ עופר שבתאי（Ofer Shabtai）**，称将"**自己与同人开发的理念、以及软件各开发阶段的成果**"注入合资公司换 13.5% 股份，后"**停止开发该软件**"降至 2.8%；iMesh-Israel 位于 **אור יהודה（Or Yehuda）**；另点名誉被告 **עו"ד רפאל רב-חן（Rafael Rav-Hen）**。
- **Wayback**：Internet Archive 本轮一度全站 503，后恢复（CDX 时断时续）。取到 iMesh 自家站点存档：`about.html`(2000-02-29，署名仅"The Founders of iMesh.com"，**未列姓名**，引 Douglas Adams)、`company.html`(2000-10-19，称"iMesh.Com, with its R&D subsidiary, iMesh-Israel"、"patent pending technology")、`about_us.shtml`(2003)、`contact_us.shtml`(2003)。`morpheus.com` / `musiccity.com` 的 CDX 查询超时未成。
- **Slyck / CNET / Wired / BetaNews 2001–2005**：本轮未能检索到点名 Morpheus 或 iMesh 客户端编码者的报道；搜索命中集中在商业与诉讼新闻（如 CNET《StreamCast CEO Griffin resigns》）。

### 4. 源码 provenance 检索

- 打开 `https://www.ymcn.net/269.html`（"Morpheus Source Code - mpesrc1.zip"，792.38 KB，Windows/Visual C 分类）：**压缩包内文件列表全部为 `gnucleus1/…`**（`Gnucleus.dsp/.dsw/.clw/.aps`、`Evolve.cpp`、`GnuEvolve.cpp`、`frameshop.cpp`、`viewshop.cpp`、`GPL.txt`、`ReadMe.txt` 等）——即 **Gnucleus（作者"Swabby"）的 GPL Gnutella 客户端源码**，无任何 Morpheus 专有文件。
- 尝试下载端点 `https://www.ymcn.net/download.php?id=269&aid=269`：返回 HTTP 200 但内容为**"用户登录"页面**（`<title>用户登录</title>`）→ **ZIP 本体仍不可得**（与上一轮结论一致，本轮亲自复验）。
- SourceForge `gnucleus` 项目页 **403**；未取得可对比的 Gnucleus 归档。

---

## 可署名个人

### A. StreamCast / MusicCity — Morpheus 客户端（美国）

| 姓名 | 角色（是否编码） | 时间 | 证据等级 | 链接 |
|---|---|---|---|---|
| **Darrell Smith** | CTO，宣誓自称 **"chief software developer at StreamCast for the software program called 'Morpheus'"**；2000-04 加入 StreamCast，**2000-11 起"lead the technical development of the Morpheus software program"**；住 **Scottsdale, Arizona**；此前任 Motion Pixel / Sirius Publishing 研发副总裁（视频压缩与播放软件）。**是编码** | 2000–2006 | **A** | Joint Appendix Vol I 第 7–14 页（2002-01-24 declaration）、第 78–79 页（2002-09-09 declaration，JER282-293）：<https://archive.org/download/micro_IA40385016_0043/micro_IA40385016_0043%2018.%20Joint%20Appendix%20Vol%20I_djvu.txt> |
| **Paul Panetti** | 判决书原文点名 **"software engineer Paul Panetti"**（在采信 StreamCast 代理人邮件的一节中，与 Weiss/Smith/Griffin/Kallman/Bowles/Anderson 并列）；公司邮箱 `paul@streamcast.ws`；2001 年与 Smith/Kasesalu 往来 **"Root Supernodes"** 邮件，为 Morpheus 截图、测试人员。**是编码** | 2001–2006 | **A** | 454 F. Supp. 2d 966（C.D. Cal. 2006）全文：<https://www.courtlistener.com/opinion/2317065/metro-goldwyn-mayer-studios-inc-v-grokster-ltd/>；Joint Appendix Vol II 第 687–688 页（笔录 Exhibit 205/206）、Vol III 第 889 页 |
| **Rob Adamson** | **Morpheus 2.0（Gnutella 版）开发者**：2002-02-12 致 Smith 邮件"We are making good progress on the **Media Section** and I found and fixed a problem that was causing the project hang… We could probably post another beta tomorrow"，并讨论"re-using the web browse section control for media previews of things like .doc files to avoid yet another ie control instance"。**是编码**（内部员工或外部承包：未核） | 2002 | **A** | Joint Appendix Vol III 第 925–927 页（ItemID 1530835） |
| **Kirk Headley** | 同一 Morpheus Beta 邮件链收件人（与 Smith、Panetti、Russell 并列）；无其他公开身份资料。**推定为同组开发者（未核）** | 2002 | **A**（仅名单，角色未定性） | Joint Appendix Vol III 第 926 页 |
| **Steve Russell** | 同上邮件链收件人。**推定为同组开发者（未核）** | 2002 | **A**（仅名单） | Joint Appendix Vol III 第 926 页 |
| Derek Anderson | "network operations manager"（运维/网络，非客户端编码） | 2001–2006 | **A** | 454 F. Supp. 2d 966；Vol II 第 687 页（"Derrick Anderson"） |
| Margaux Schaffer | 美术指导/图形设计（独立承包）；未编码 | 2001–2002 | **A** | 同上（判决书明确其为 independent contractor） |
| Michael Weiss（CEO）、Steven Griffin（董事长/前 CEO）、Bill Kallman（董事，Timberline VC）、Trey Bowles（市场副总裁）、Jody Pace、Dana McElwee、Jason Geraci、S. Donnelly | 管理/市场/商务；**均未编码** | 2000–2006 | **A** | 454 F. Supp. 2d 966；Vol III 第 923–924 页 |

### B. FastTrack 内核一侧 — Morpheus 1.2/1.3 的实际协议作者（**非 StreamCast 员工**）

| 姓名 | 角色（是否编码） | 时间 | 证据等级 | 链接 |
|---|---|---|---|---|
| **Ahti Heinla** | Smith 笔录原话：**"He's the inventor and the writer of the FastTrack application"**、**"He created the FastTrack protocol and wrote the software that then became the KaZaA application, as far as the kazaalib application"**；邮箱 `ahti@ahti.bluemoon.ee`。**是编码** | 2000–2002 | **A** | Joint Appendix Vol II 第 134–135 页（笔录）、Vol III 第 921 页 |
| **Priit Kasesalu** | `priit@bluemoon.ee`；记录中作 **"Priit at Blue Moon"**，与 Smith 就 root supernodes、MediaEnforcer 反制往来；笔录中作 "Mr. Kasesalu"。**是编码** | 2001–2002 | **A** | Vol II 第 687–688、651 页；Vol III 第 921 页 |
| **Jaan Tallinn** | 邮件 CC 名单 `jaan@bluemoon.ee`（记录未单独定性其职责）。**编码（据同组事实，未在文书中被定性）** | 2001 | **A**（名单） | Joint Appendix Vol III 第 921 页 |
| Niklas Zennström (`niklas@fasttrack.nu`)、Janus Friis (`janus@fasttrack.nu`)、Edwin Metselaar (`edwin@fasttrack.nu`) | 商务/管理侧（KaZaA/Consumer Empowerment）；未在记录中称其编码 | 2001 | **A**（邮件头） | Joint Appendix Vol III 第 921 页 |

### C. iMesh — 以色列/美国

| 姓名 | 角色（是否编码） | 时间 | 证据等级 | 链接 |
|---|---|---|---|---|
| **Uri Nadav（אורי נדב）** | 联合创始人，Globes 2000 明写他与 Habousha **"פיתחו תוכנה"（开发了一款软件）**；2006 年诉讼中被称为"软件研发专家"，并称将"自己与同人开发的理念、软件各开发阶段的成果"注入合资公司；后"停止开发该软件"。**是编码（1999 年原客户端）** | 1999–2001 | **B** | <https://www.globes.co.il/news/article.aspx?did=195256>；<https://www.globes.co.il/news/article.aspx?did=1000163735> |
| **David Habousha（דוד חבושה）** | 联合创始人，Mamram 出身，与 Nadav 共同开发；此后退出。**是编码** | 1999 | **B** | 同上；<https://www.ynet.co.il/articles/0,7340,L-2762799,00.html> |
| Gil Cordova（גיל קורדובה） | 创始人聘请的首任 CEO；管理，非编码 | 1999–2000 | **B** | Globes 2000-03-28 |
| Ilan Oren（אילן אורן） | 2001 年起 CEO（原 Chayon 集团副总裁），2003 年 45 岁；任内裁员至 3 人、大量业务外包；管理，非编码 | 2001–2006+ | **B** | ynet 2003-09-20；he.wikipedia |
| Talmon Marco | 1998 年共同创办 iMesh、任总裁至 2010 年；后 Viber 创始人/CEO。**技术型高管，是否直接写客户端未核** | 1998–2010 | **C** | <https://en.wikipedia.org/wiki/Talmon_Marco> |
| Igor Magazinnik（איגור מגזיניק） | 程序员出身，与 Marco 一起创办 iMesh（后 Viber CTO）。**技术型，具体职责未核** | 1998– | **C** | <https://en.wikipedia.org/wiki/Igor_Magazinnik> |
| Gilad / Ofer / Beni Shabtai、Yossi Tolpan、Rafael Rav-Hen、Arit Holdings | 后期投资方、董事、法务；**非编码** | 2000–2006 | **B**（Shabtai 家族）/ **C** | Globes 2006-12-18；he.wikipedia |

> iMesh 自家 2000 年官网的 About 页只署名 **"The Founders of iMesh.com"**，**没有公布任何姓名**——这本身是一条可记录的观察（见 <https://web.archive.org/web/20000229074611/http://www.imesh.com/about.html>）。

---

## 源码 provenance

### Morpheus：三段式，核心协议不是 StreamCast 写的

1. **2000–2001-01｜没有自己的客户端**：MusicCity 只是跑 **OpenNap** 服务器（2001-01-03 上线），用户用现成的 Napster/OpenNap 客户端连入。判决书原文：*"Stream-Cast did not have to develop new client software programs"*。
2. **2001｜Morpheus 1.x = 授权 FastTrack**：CTO Darrell Smith 于 2001 年初接触荷兰 **Consumer Empowerment BV**（FastTrack 权利方），为其自研外壳取得 FastTrack 授权。判决书原文：*"the filters were implemented by Consumer Empowerment and came packaged with FastTrack"*、*"StreamCast did not have the ability to directly modify the FastTrack source code, which the licensor controlled"*。→ **协议/加密/超节点层由 Consumer Empowerment–BlueMoon 一侧实现**，StreamCast 做客户端外壳、界面、广告与运维。
3. **2002-02｜授权被切断 → 被迫重写**：Smith 声明脚注原文：*"In February 2002, Defendant Consumer Empowerment breached its licensing agreement with StreamCast… StreamCast was forced to re-engineer its software product to incorporate other peer-to-peer technology"*（转为 **Gnutella**）。同一段声明明确 *"No version of Morpheus shipped after March 1, 2002 has been designed to utilize the FastTrack protocol or Kazaa source code"*，且 Morpheus 1.2/1.3 **不含开源软件**。
4. **2003｜NeoNet**：判决书：*"That year, Stream-Cast left the Gnutella platform and adopted a new file-sharing platform known as NeoNet"*；2004 年推出付费版 Morpheus Ultra。
5. **是否外包**：**未发现任何将 Morpheus 客户端外包给第三方公司的证据**。Joint Appendix 里唯一的"承包商"是美术（Margaux Schaffer），技术侧由 Darrell Smith 领导的内部团队承担（Smith 自称 chief software developer、led the technical development）。记录中出现过一家名为 **Swaptor** 的公司，但那是 FastTrack 的另一被许可方（同样的授权协议文本），**不是** Morpheus 的代工厂。
6. **技术栈（部分可核）**：Rob Adamson 2002-02-12 邮件显示客户端内嵌 **Internet Explorer WebBrowser 控件**（"…to avoid yet another ie control instance"）→ Windows 桌面原生客户端、C++ 系。但**是否 MFC 未核**（无编译工程文件、无源码可查）。

### iMesh：自研 → 快速外包化

- 1999 年 11 月上线时是**自研**的 Windows 客户端与自有协议（Globes 2000：两名创始人三个月完成开发；2000 年官网自称 "patent pending technology"）。英文维基称其网络为 **IM2Net**（80/443/1863 端口，集中式 P2P）（**C 级**）。
- 2003 年 ynet 报道却写 iMesh"依托 **FastTrack** 网络"——与"自有 IM2Net"说法存在张力，**未核**（可能是 iMesh 早期自研、中期又接入/兼容 FastTrack）。
- 2001 年 Ilan Oren 接手后"**裁员至仅剩三名员工，相当大一部分业务转为外包**"（he.wikipedia，**C 级**，该条目**无任何脚注引用**）——若成立，则 iMesh 后期客户端的实际编码者**可能永不可追溯**。
- 英文维基称母公司 iMesh, Inc.（美国）"在全球维持多个开发中心"（**C 级**）。

### `mpesrc1.zip` 的真相（重要纠正）

中文源码站标记为 **"Morpheus Source Code"** 的 `mpesrc1.zip`（792 KB，Windows/Visual C），其包内清单**全部是 `gnucleus1/*`**，即 **Gnucleus**（Gnutella 客户端，作者 "Swabby"，MFC/Visual C++ AppWizard 工程）的 GPL 源码，**不含任何 Morpheus 专有文件**。

- 依据：打开的 ymcn 页面（A 级——页面与清单确实如此；ZIP 本体未取到）。
- 推论：这解释了上一轮"存在 Morpheus 源码条目"的印象；**Morpheus 从未公开发布源码**，网上流传的"morpheus source"标错了名字（可能与 Morpheus 2.0 转向 Gnutella 有关，但清单里是未改动的 Gnucleus 1.x 文件，**不能**据此说 Morpheus 2.0 = Gnucleus，此事仍未核）。
- 下载端点本轮复验：`download.php?id=269&aid=269` → **登录页**，仍未取得 ZIP。
- 与既有结论一致：Gnucleus 是 **MFC** 工程，与"非 MFC"画像硬冲突（见 `gnucleus-verification.md`）。

---

## 未解决

**未打开（需另找通道）**

- CourtListener 后续请求被 202 人机校验拦截：区院 **259 F. Supp. 2d 1029 (2003)**、第九巡回 **380 F.3d 1154 (2004)**、**StreamCast Networks v. Skype Technologies (C.D. Cal. 2006)** 意见与起诉状（StreamCast 曾主张 FastTrack 技术归属，可能点出更多开发者/权属细节）。
- **MoTown Records v. iMesh.com, Inc.（S.D.N.Y. 1:03-cv-07339，2003-09-18）** 与 **Samba Enterprises v. iMesh, Inc.（S.D.N.Y. 1:06-cv-07660）** 的 docket 文档正文（结论：iMesh 案以和解结束，未进入笔录阶段，点名开发者的概率低）。
- EFF 2002 年区院 declaration 原 PDF（内容已由 Joint Appendix 覆盖，非阻塞）。
- MusicCity / StreamCast 破产与财务卷；`morpheus.com` / `musiccity.com` 的 Wayback 目录。
- **`mpesrc1.zip` 本体**。

**人物信息缺口（硬门槛相关）**

- **Paul Panetti / Rob Adamson / Kirk Headley / Steve Russell**：出生年、居住地、时区、教育、后续职业**全部未核**；除法院文书与内部邮件外无公开信息（这既是"低曝光"的有利面，也是无法核验生年与时区的根本障碍）。Adamson 与 Headley 究竟属 StreamCast 内部员工还是外部承包，记录中未定性。
- **Darrell Smith**：生年未核；住 Scottsdale, Arizona（A 级）。其 2000–2006 年间在 4 份以上联邦法院文书中**反复具名**，曝光性质与"隐身者"不符。
- **Morpheus 客户端是否 MFC**：未核（仅有 Win32 + IE 控件嵌入的证据）。
- **iMesh 客户端语言/框架**：未核；iMesh 6.0（2005 重建、Audible Magic 声纹）的开发者姓名**无任何 A 级文书点名**。
- **任务前提中的 "A&M Records v. iMesh / MusicCity（2000–2001）"**：本轮**未能证实存在**。可核的只有 2003-09-18 RIAA 起诉、2004-07-20 和解（$410 万，iMesh 6.0 付费版）——见 ynet 2003-09-20、CourtListener docket 1:03-cv-07339 题名、en.wikipedia（C 级）。**标记为未核/可能不存在。**

---

## 画像判断

| 硬门槛 | Morpheus（StreamCast） | iMesh |
|---|---|---|
| (a) 2008-01 前可运行的 P2P 系统 | ✓ **A**（OpenNap 2001-01-03；Morpheus 1.x 2001；2.0 2002-03） | ✓ **B**（1999-11 上线；2003 年 R IAA 诉、5700–6000 万下载） |
| (b) Windows 桌面 C++、非 MFC | **部分 ✓**：Windows 原生客户端、内嵌 IE 控件（A）；**MFC 与否未核** | Windows 客户端（B）；**语言/框架未核** |
| (c) 北美时区 | ✓ **A**（Smith：Scottsdale, Arizona；StreamCast Networks, Inc. 主要营业地 **Woodland Hills, CA 91364**，见 Joint Appendix Vol I 首页及第 1768 行） | ✗ **B**（创始团队在以色列，iMesh-Israel 在 Or Yehuda，UTC+2/+3） |
| (d) 生于约 1965–1978 | 未核（Smith 2000 年已是 VP/CTO 级，推算约 1960 年代后期–1970 年代初，**仅推测**） | Nadav/Habousha 1999 年为"Mamram 应届毕业生"，推算约生于 1974–1977（**推测，未核**） |
| (e) 低公众曝光 | Smith：**中高**（联邦法院记录、名见判决书）；**Panetti / Adamson / Headley / Russell：极低** | Nadav/Habousha：低（仅以色列商业媒体）；Talmon Marco / Magazinnik：**高**（Viber，$900M 收购） |

**判断**

1. **假设被证实**：Morpheus 的闭源客户端**确实可署名**，且从诉讼记录中挖出了 4 个此前从未在二手文献里出现的技术姓名（Panetti、Adamson、Headley、Russell）。这是本轮相对上一轮的实质增量。
2. **真正值得列入"待补档候选"的是 Panetti / Adamson / Headley / Russell**：他们在 2002 年 2 月正在写 Morpheus 2.0（Gnutella、Windows、嵌 IE 控件）、名字淹没在 5 万页法院 OCR 文本里、没有任何百科条目或公开履历 → 曝光度极低。但**(d)(e) 之外的每一条个人信息都未核**，所以只能作为候选形状，不能作为结论。
3. **Darrell Smith 不宜作为 Satoshi 候选**：他是产品主创且在 2001–2006 年多份联邦法院文书里反复具名（含最高法院联合附录），与"低曝光"硬门槛相冲突。**CTO ≠ Code Author 的区分在这里反过来用**：他既是 CTO 又自认 chief software developer，但曝光度直接否掉。
4. **FastTrack 一侧（Heinla / Kasesalu / Tallinn）虽为 A 级点名的协议作者，但不合门槛**：爱沙尼亚（非北美时区）；Tallinn 与 Heinla 后续极高曝光（Skype/Wise/Starship）。
5. **iMesh 一侧结构不利**：原客户端作者（Nadav、Habousha）有 B 级署名但处于**以色列时区**，硬门槛 (c) 直接失败；而 2001 年后公司"裁员至 3 人 + 大量外包"，意味着后期客户端代码作者**可能已不可追溯**（C 级线索）。
6. **一条元结论**：本轮说明"闭源 + 无源码 ≠ 无作者"。Morpheus 的作者存在于**最高法院联合附录的 OCR 文本**里，任何二手文献都没有收录——建议后续同类项目（Kazaa/Grokster/BearShare 之外的 Windows 闭源 P2P）**优先扫 archive.org 的 `micro_IA…` 最高法院联合附录收藏与区院 declaration 汇编**，而不是继续找源码镜像。
