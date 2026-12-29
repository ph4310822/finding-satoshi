# 新假设调研：中本聪在 2008 年前是否参与过其他开源项目

> 假设（用户提出）：**中本聪在开发 Bitcoin 之前，应当参加过其他开源项目**；因此可以先看 2008 年前（尤其 P2P Foundation 这类论坛/社区）人们是用什么工具一起做开源协作的，再看能不能**通过代码库检索反查到可能作者**。
>
> 本轮做法：先测绘「那个年代用什么协作 + 那些存档今天还在不在」，再实测「代码库/存档检索这条路能不能真的反查作者」。所有数字都是本轮自跑，方法论与口径在文末列明。
>
> 关联档案：`satoshi-profile.md`（画像与筛选判据）、`candidate-scorecard.md`（候选评分卡）、`p2p-code-audit-round1.md`（P2P 代码审计第一轮）。

---

## 0. 先把假设写成可检验的形式

「他参与过别的开源项目」本身不可直接检验，能检验的是它在公开材料里会留下的**三类痕迹**，每类的检索前提不同：

| 痕迹类型 | 具体是什么 | 要检索它，必须先知道什么 | 2008 年前的载体 |
|---|---|---|---|
| **A 代码风格** | 4 空格、`if (x)`、`//` 注释、C 前缀类名、`f` 前缀布尔、`NULL`、C++98、wxWidgets/Win32 | **必须已知项目或作者**（今天没有任何公开后端支持「按风格检索」） | 各 forge 的 CVS/SVN 仓库、源码 tarball |
| **B 提交元数据** | 提交者姓名、邮箱、账号名 | **必须已知姓名/邮箱**才能倒查（否则只能正查） | forge 的 commit 日志、tarball 里的 `AUTHOR`/版权行 |
| **C 讨论区文字** | 句号后双空格、`e-mail` 带连字符、不用 em dash、短句、`I think`/`probably` | **只需已知社区/列表**，可对全存档跑统计 | 邮件列表 mbox、论坛、维基 |

**这决定了两条路的能力边界**：
- A、B 是「**有了嫌疑人 → 做验证**」的定向武器，不是「从零找人」的搜索武器。
- C 是唯一可以「**从零开始、对整个社区做扫描**」的路子 —— 本轮因此把它做成实测（§4 试点 B）。

---

## 1. 2008 年前的开源协作工具谱系（测绘）

完整实测见 `pre2008-collab-tooling-archive-map.md`（321 行，A–D 四节 + 可检索性总表 + 未测通清单）。**与本次假设直接相关的要点**：

### 1.1 那个年代「一起贡献」实际靠什么

| 层次 | 2008 年前的主流形态 | 今天能否检索 |
|---|---|---|
| **讨论/协作的主战场** | **邮件列表**（Mailman/pipermail、eZmlm、Majordomo、SourceForge 列表），不是论坛 | ✅ 多数存档还在，见 1.2 |
| 论坛/BBS | Slashdot、Kuro5hin、Advogato、Usenet、后来的 Ning 社群 | ⚠️ Slashdot 旧帖+评论可 curl（站内搜索 403）；Kuro5hin 已停放；Advogato **302 到 Wayback** |
| 维基 | **P2P Foundation Wiki**（MediaWiki，2006-06-30 首版）、Wikipedia | ✅ **`api.php` 可用、CirrusSearch 全文检索可用**（页 46,204 / 编辑 152,090 / 用户 2,292） |
| 代码托管 | **SourceForge（CVS/SVN 主线）**、Gna!、Savannah、BerliOS、Alioth、后来的 Google Code（2006） | ⚠️ 见 §2；SWH 覆盖这些老 forge 的 origin |
| 版本控制 | **CVS / SVN 为主**；git 2005 才出现 | ✅ 可核查数据点：Debian Alioth 2018 静态归档里 `svn 545 / cvs 471 / git 496 / bzr 54 / hg 25 / darcs 5` |
| 发布公告 | Freshmeat/Freecode、SourceForge 项目邮件 | ❌ Freecode 停更（2014-06-18）、活站 403 |

### 1.2 对「扫描文字指纹」最有用的四个入口（本轮都实测过）

1. **MARC（marc.info）—— 1990 年代邮件列表唯一「可 curl + 可全档正文检索」的入口**：`cypherpunks` 最早 **1991-02**、`cryptography` 最早 **1996-12**、`linux-kernel` **1994-04**；检索 `?l=<list>&s=<term>&q=b`，单封原文 `&q=mbox` 是 `text/plain`。**不支持日期区间过滤。**
2. **Wayback 是死站唯一通道**：`p2pfoundation.net/backups/p2p_research-archives/` 原址已 404，但 Wayback 存下 **2007-11 → 2011-05 共 42 个月**（41 个 `.txt.gz` mbox），实测可取回真实邮件（本轮用它跑了 §4.7）。
3. **Gmane 退化为只剩 NNTP**（38,220 组仍可拉）：`gmane.mail.spam.hashcash` **1,013 封 / 2004-03-04 → 2012-06-17**；`gmane.network.peer-to-peer.p2p-hackers` **2006-03 → 2020-08**；但 `gmane.comp.security.cypherpunks` 只从 **2013-07** 起（1990 年代那段不在）。
4. **P2P Foundation Wiki 的 `api.php`**：全文检索 + 按标题/修订取 + 可枚举（本轮用它查了 Bitcoin 页首版，见 §4.8）。

### 1.3 顺带确认的三件「缺口」事实

- **现役 P2P-Foundation 列表（Mailman3 + HyperKitty，lists.ourproject.org）没有 2008 年数据**：2008 整年 mbox 导出实测 **0 字节**，最早 2011-01 —— 想要 2008 年前的 P2P Foundation 讨论，**只能走 Wayback 那 42 个月**。
- **p2pfoundation.ning.com 社群已被站方下线**（页面原文 "This social network has been taken offline by its owner"），只剩 Wayback。
- **`p2p-hackers`（2000–2005 P2P 研究圈核心列表）今天不是可检索资源**（原址 Cloudflare/停放，Gmane 那份只从 2006-03 起）—— 即「最该扫的 P2P 语料」缺了最关键的前半段。

### 1.4 两个必须记住的测量陷阱（测绘实测）

1. **Cloudflare 按 UA 拦**：sourceforge / slashdot 用浏览器 UA 得 **403**、换 `curl/8.7.1` 得 **200**。用错 UA 会把「能拿到的存档」误判成「已死」。
2. **本环境对 savannah.gnu.org / tigris.org / java.net / lists.cpunks.org 的 TCP/TLS 直接失败**（同网段其他站 200）——所以这四项标「未测通」，**不能据此判定站点已死**。

---

## 2. 代码检索后端可行性（审计）

完整实测见 `code-search-backend-feasibility.md`（476 行、逐服务 12 节、全部为当天真实 curl）。**以下是本报告需要引用的判定**：

### 2.1 决定性实测（直接回答「能不能靠代码库检索找到作者」）

| 后端 | 匿名可用？ | 内容检索 | 年代上界过滤 | 覆盖 2008 年前 |
|---|---|---|---|---|
| GitHub `/search/code` | ❌ 需 PAT（本次 403 是共享 IP 核心配额耗尽，非鉴权拒绝；"必须鉴权"来自官方文档） | ✅ | ❌ **无任何日期限定符** | ❌ `created:<2008-01-01` 全站 **1 个**仓库（Ruby），`+ language:C++` = **0** |
| GitHub 网页 code search | ❌ 登录门（`logged_in:false`） | ✅ | ❌ | ❌ |
| Sourcegraph 公共实例 | ✅ 匿名 | ✅ + 正则 | ⚠️ `repo:has.commit.before(...)` **实测恒空**（连已索引的 wxWidgets 都查不到） | ⚠️ 只有迁到 GitHub 的老项目 |
| grep.app | ❌ 本机出口 100% `429` + Vercel 挑战（连 robots.txt 都拦） | ✅（代理取得一次成功负载） | ❌ | ⚠️ 偏向高星仓库（wxWidgets/amule/audacity 在；DC++ 小镜像 0 命中） |
| searchcode.com | ❌ 旧 API `404`（两个主机都 404） | 新 API 匿名可用，但**一次只搜一个仓库** | ❌ | ❌ |
| Debian codesearch | ✅ 匿名（`/api/v1/search` 200） | ✅ + RE2 正则 | ❌ **只索引 sid**（FAQ 原文） | ❌ 当前 Debian 源码，非 2008 快照 |
| **Software Heritage** | ✅ 匿名，**硬限流 10 请求/分钟** | ❌ **无内容检索**（`content/search` 404） | ⚠️ 只能枚举 origin 后取 revision 的 `date`（实测 SF CVS 到 2003-06-15） | ✅ 覆盖最广，含 `rsync://a.cvs.sourceforge.net/…`、gna.org、berlios.de、alioth、code.google.com |
| Google Code Archive | ⚠️ 对象可取、**无全量清单**（桶 list 401、`downloads*.json` 403、`/archive/search` 只回 HTML 壳） | ❌ | ❌ | ⚠️ 单项目末态 zip（实测只含 `.svn` 工作副本，**无历史**） |
| SourceForge | ⚠️ REST 被 Cloudflare 挑战；下载区可用 | ❌ | ❌ | ✅ 实测 2001 年 `DCPlusPlus-0.02-src.zip`（76,328 字节）可下 |
| Internet Archive | ⚠️ CDX 可用但**本次 4+ 次 503 Temporarily Offline** | ❌ | ⚠️ 抓取时间 ≠ 代码年代 | 仅网页/下载链接层 |
| Open Hub / Freecode | ❌ 403 Cloudflare / 已并入 SF 后 403 | — | — | — |
| GH Archive / BigQuery | GH Archive 匿名但**起点 2011-02-12**；BQ 需 GCP 项目 | — | — | ❌ 无 2008 事件 |

### 2.2 三句结论

1. **不存在任何后端支持「内容检索 + 年代上界 + 语言」三者同时成立。** 所以「查一次就扫完 2008 年前所有 C++ 代码」在今天就做不到。
2. GitHub 这条最直觉的路**在数量上就不成立**：全站 2008 年前创建的仓库只有 1 个、C++ 0 个 —— 那批 CVS/SVN 时代的 Windows C++ 代码**根本不在 GitHub 上**，只能靠 SWH 的「枚举 origin → 取带日期 revision → 打包 → 本地 grep」离线路线。
3. **离线路线的成本是硬约束**：SWH 10 请求/分钟（同分钟第 10 次即 429，`Expected available in 48 seconds`），按每 origin 4–6 次调用约 **100–150 origin/小时**；要覆盖全网得吃 19 GB 的 annex 数据集（`revisions-until-2018-02-13.txt.gz`）→ **周级工程**。审计给出的分级：已知候选的定向取件 = 小时级；建「CVS 时代目标子集」本地语料 = 天级；全量 = 周级。

### 2.3 这条审计怎么修正本轮的判断

- 之前 §3.3 用 Debian codesearch 做的风格选择性测量是**有效但不覆盖 2008 年**的（它只有 sid）——它测的是「今天的 Debian 里还有多少代码长成这样」，不是「2008 年有多少」。
- 因此「按风格反查」的正确定位是：**验证器 + 排序器**，且只能用在「已经缩小到具体候选/项目」的时候。

---

## 3. 试点 A：用 GUI 工具链反查「2008 年前的 C++ 项目全集」能不能成立

### 3.1 思路

画像里最硬的技术特征之一是 **wxWidgets（v0.1 源码里 3,671 处引用）**。在 2000 年代，Windows 原生 C++ 开源项目默认走 MFC；走 wxWidgets 的是少数派。所以「2008 年前的 wxWidgets 项目」是一个**可从外部枚举**的小宇宙。本轮第一次把这条路走了一遍。

### 3.2 枚举结果

**(a) wxWidgets 官网的官方应用清单**（Wayback 快照 `wxwidgets.org/apps2.htm`，2004 年版，实测可取；页面是 frameset，正文在 `apps2.htm`）

页面自述是「a selection」，即**不完整**，全文 46,377 字符。其中与 P2P/密码/网络相关、且**现有候选档案里从未出现**的条目：

| 项目 | 官方描述 | 与画像的关系 |
|---|---|---|
| **BitWise Chat** | 「an encrypted, full-featured, ad-free instant messaging network built with wxWidgets」，含 Professional 版 | **加密 + P2P 即时通讯 + wxWidgets**，是本轮从该页挖出的唯一「三轴同时对上」的新条目；现有档案 0 次提及 |
| **Shinkuro** | 跨企业边界的「secure file sharing」「secure instant messaging」「secure screen sharing」 | 安全文件共享/IM，需查是否为开源 |
| **Difro** | 「one key 64-bit encryption program」Linux/Windows，GUI 由 wxWidgets 提供 | 密码工具 + wx |
| **aMule** | 「P2P filesharing… compatible with the eMule/eDonkey network」 | 已在档案（`edonkey-verification.md`）覆盖 |
| **ShareDaemon** | 「Linux port of the eDonkey2000 file sharing client」 | eDonkey 生态，已有覆盖 |
| **wxCheckSums** | 校验和（SFV/MD5）工具 | 密码学工具，但非 P2P |
| **BOINC** | 分布式计算客户端 | 分布式但非 P2P 协议本身 |

→ **这一页就产出了 3 个现有档案没有的名字**，说明「按 GUI 工具链枚举」确实能扩大候选宇宙，不是空转。

**(b) Debian 归档里「用 wxWidgets 的包」**（Debian Code Search 内部 API 实测可用，见 §2）

`#include <wx/wx.h>` 在 Debian 当前归档里命中 **121 个源码包**。与档案已有候选的交集：`amule`、`boinc`、`filezilla`、`poedit`、`wxmaxima` 等。也就是说：**这条枚举在开源 Unix 侧是完整可复算的，但它抓不到当年 Windows-only 的闭源/小项目** —— 而画像最像的恰恰是后者。

### 3.3 上限测试：风格标记在真实 C++ 语料里能筛多细

在 Debian Code Search（**注意：它只索引 sid，即当前 unstable，不是 2008 年快照** —— 见 §2.1）上逐个跑画像里的风格标记，并做交集：

| 检索式 | 命中包数 |
|---|---:|
| `bool f[A-Z][a-zA-Z0-9_]*`（`f` 前缀布尔） | 228 |
| `#include <wx/wx.h>`（wxWidgets） | 121 |
| `class C[A-Z][a-zA-Z0-9_]* *:`（C 前缀类） | 1,241 |
| `f` 布尔 ∩ wxWidgets | 23 |
| **`f` 布尔 ∩ wxWidgets ∩ C 前缀类** | **16** |

**怎么读这个数**：三轴叠加把 3 万级源码包压到 16 个（≈0.05%），**技术上很锐利**；但剩下的 16 个全是巨型多来源代码库（firefox、thunderbird、ceph、audacity、wxwidgets 自身…），因为**风格统计是「包级」而非「作者级」**，加上大项目会夹带第三方代码。也就是说：**这个漏斗只有在「已经锁定到寥寥几个候选项目」之后才有意义，不能拿它去全网捞人。**

---

## 4. 试点 B（最关键）：文字指纹在同期社区存档里的辨别力 —— 用中本聪做阳性对照

### 4.1 为什么要做这个对照

画像里最强的一条判据是「**句号后双空格 96%**」。但一直没人量过：**在一个真实社区里，有多高比例的活跃作者也这样写？** 如果一半人都双空格，这条判据就没有搜索价值；如果只有百分之几，那它就是一个可用的扫描器。而且这里有一个天然的**阳性对照**：中本聪本人在 2008-10/11 就在 `metzdowd.com` 的密码学邮件列表发过帖，用同一条流水线跑，**必须能把他本人顶到高位，方法才可信**。

### 4.2 语料与口径

- 来源：`https://www.metzdowd.com/pipermail/cryptography/`，**2004-01 → 2008-12 共 60 个月度 mbox**（`.txt.gz`，实测可直接下载，共 6.1 MB）
- 规模：**8,418 封邮件**，**595 个不同的 `From` 身份**；其中**74 位作者累计 ≥100 个句界**（进入统计的门槛）
- 口径：只取正文；剔除 `>` 引用行与签名；句界 = `[.!?]`（可带一个引号/括号）后跟 ≥1 个空格且空格后非空白；**双空格 = 该句界后有 ≥2 个空格**；小数（如 `1.5`）不计

### 4.3 结果

| 双空格率阈值 | 通过作者数（基数 74） | 占比 |
|---|---:|---:|
| ≥90% | 5 | **6.8%** |
| ≥85% | 9 | 12.2% |
| ≥80% | 12 | 16.2% |
| ≥75% | 22 | 29.7% |
| ≥60% | 33 | 44.6% |

**阳性对照通过**：**Satoshi Nakamoto = 94.7%（132 个句界、4,275 词、15 封邮件），在 74 位作者里排第 3。** 排在他前面的是 David Wagner（97.9%）与 John Kelsey（97.3%）。

### 4.4 这次实测得到的四条可复算结论

1. **判据有效但不够锐**：最强的文字判据单独用，在这类社区里会留下 **6.8%** 的作者（≥90% 档）。放到 P2P Foundation 那种上千人的社区，仍会剩几十人 —— 它只能当**排序器**，不能当**筛子**。
2. **判据是「语域相关」的**：同一批人在这份邮件列表里的**中位帖长是 130–300 词**，而画像里中本聪在 bitcointalk 的中位帖长是 **52 词**（他自己在这里是 263 词）。→ **「短帖、35% 帖子 ≤25 词」这类长度类判据一旦跨语域就完全失效**，不能拿论坛数据去卡邮件列表，反之亦然。这是本轮发现的方法论陷阱。
3. **有些轴在这份语料里根本没信号**：全 5 年 8,418 封邮件里 **U+2014（em dash）出现 0 次**。1990s–2000s 的技术邮件列表普遍是纯 ASCII 写作，`--` 代替 `——`。所以「不用 em dash」这类判据在邮件语料里 **零辨别力**（画像里它是从论坛帖/白皮书统计出来的）。
4. **语料本身有工程坑**：pipermail 的 mbox **会把邮箱地址用 ` at ` 混淆、会丢 `Content-Transfer-Encoding` 头、正文里仍残留少量 quoted-printable 转义**。做这份统计前必须先固定一套清洗口径，否则「非 ASCII 字符统计」会悄悄读成 0（本轮实测：非 ASCII 字符全语料仅 10 个，且来自个别消息的残留转义）。

---

### 4.5 补充验证：同一封信在两个独立存档里都能测到双空格

同一封 2008-10-31 公告信，在两个互相独立的存档里都保留了这个特征：

| 存档 | 原始形态 | 该信句界 | 双空格 | 词数 |
|---|---|---:|---:|---:|
| `metzdowd.com` pipermail 月度 mbox | 纯文本 mbox | 7 | **7（100%）** | 277 |
| `marc.info/?l=cryptography&m=122558139832010&b=2` | HTML `<pre>` 内的原始信件 | 7 | **7（100%）** | 288 |

→ **结论：这个指纹不是某个存档的渲染产物，跨存档可复算。** 附带两个坑：① MARC 的 `b=2` 原始页把 `List:/Subject:/From:/Date:/Message-ID:` **混在正文前面**并带一行 `[Download RAW message or body]`，不剥掉会把头部当正文算（同一封信会算成 8 个句界、318 词）；② 剥头后两存档仍有 11 词差（277 vs 288），说明「词数」这类轴跨存档不稳，**只有双空格这种结构性特征才跨存档稳**。

### 4.6 另一处缺口：P2P 研究圈核心列表 `p2p-hackers` 的前半段取不到

（注：P2P Foundation 自己的 `p2p_research` 列表**不是**这个情况 —— 它在 Wayback 里救回来了，见 §4.7。这里说的是另一份列表。）

`p2p-hackers`（2000–2005 年 P2P 研究圈的核心邮件列表）实测：

- `lists.zooko.com/pipermail/p2p-hackers/` → 被 Cloudflare 挡（无法直接 curl）
- `zooko.com/pipermail/p2p-hackers/` → 域名已停放（跳转到 lander 页）
- `metzdowd.com` / `mailman.stanford.edu` → 404

即：**2000–2005 年那段 P2P 研究圈语料今天不是可检索资源**（Gmane 那份只从 2006-03 起）。这直接削弱了「对 P2P 研究圈做文字指纹扫描」的可行性 —— 也正是为什么 §4.7 只能扫 P2P Foundation 那 42 个月。

### 4.7 补跑目标社区：P2P Research 邮件列表（用户点名的那个社群）

测绘（§1）发现：P2P Foundation 的 `p2p_research` 列表原存档路径今天 404，但 **Wayback 存下了 2007-11 → 2011-05 共 42 个月**。本轮据此下载了 **2007-11 → 2009-12 共 26 个月度 mbox**（`pilot-mailfilter/p2presearch/`，14 MB），跑同一条流水线（门槛降到 ≥60 句界，因为该列表量小）。

| 指标 | 数值 |
|---|---:|
| `From` 身份数 | **106** |
| 达到 ≥60 句界者 | **41** |
| 双空格率 ≥90% | **1 人**（2.4%） |
| ≥80% | 3 人 |
| ≥75% | 5 人 |

排行头部（完整表在 `analyze2.py` 输出 / `author_multiaxis.json`）：

| 双空格率 | 句界 | 词数 | 作者 |
|---:|---:|---:|---|
| 97.1% | 69 | 2,769 | Matt Cooperrider（**样本很小**） |
| 88.1% | 1,031 | 30,545 | Stan Rhodes |
| 85.0% | 5,762 | 153,025 | Ryan Lanham |
| 76.7% | 1,328 | 51,611 | Andy Robinson |
| 63.4% | 93 | 4,315 | Alex Rollin |
| … | | | |
| 4.6% | 22,849 | 931,829 | Michel Bauwens（P2P Foundation 创始人） |
| 1.7% | 18,024 | 587,435 | Paul D. Fernhout |

**三条结论：**

1. **在这个社群，双空格是稀有特征（1/41 ≈ 2.4%）** —— 比密码学列表的 6.8% 更锐。原因很实在：P2P Foundation 圈是 2007 年后的 Gmail/Web 邮件客户端用户，而 metzdowd 那批人是打字机训练出来的老工程师。→ **同一条判据在不同社区的选择性差 3 倍，扫描前必须先量基线。**
2. **榜上 5 人全是公开身份、可查证的实名社区成员**，没有「匿名但风格像」的隐藏作者。也就是说：**对这个社群做全档文字指纹扫描，本轮没有产出新候选** —— 这本身是一个可交代的阶段性结论（且是用户假设的起点社群）。
3. **语料只有 2007-11 起**：再往前的那段被删了。所以「2008 年前 P2P Foundation 论坛里的协作史」在邮件层**根本无法回溯**，只能靠 wiki（2006-06-30 起）与 Wayback 的 `p2pfoundation.net/Wiki*` 路径。

### 4.8 P2P Foundation Wiki 侧的两个可核查事实（本轮直接查 `api.php`）

| 页面 | 首次修订 | 作者 | 说明 |
|---|---|---|---|
| `Bitcoin` | **2009-02-12T02:19:41Z** | **Mbauwens**（Michel Bauwens） | 比中本聪 P2P Foundation 注册日（2009-02-11）**晚一天**；不是中本聪写的 |
| `Nakamoto Satoshi` | **2023-12-04T15:07:09Z** | Choiyongkwan | 现代创建，非史料 |
| `Satoshi` 全站检索 | — | — | `totalhits = 77`，为现代条目引用 |

→ 结论：**P2P Foundation 的 wiki 里没有 2008–2010 年间由中本聪本人留下的编辑痕迹**；wiki 上关于 Bitcoin 的最早动作是 Bauwens 在 2009-02-12 建页。

---

## 5. 综合判断：这条路能走多远

### 5.1 三类痕迹的可检索性，实测结论不一样

| 痕迹 | 能不能「从零开始」检索 | 本轮实测到的硬约束 |
|---|---|---|
| A 代码风格 | **不能** | 没有任何公开后端支持「按代码风格查询」；风格只能在**已知候选文件**上做度量。三轴叠加（wx + `f` 布尔 + C 前缀类）在 Debian 3 万级包里能压到 16 个包，但**全是巨型多来源项目**，且统计是包级不是作者级 —— 只能验证、不能搜人 |
| B 提交元数据 | **不能**（倒查方向不对） | 只知道「有个风格像的人」而无姓名/邮箱，commit 日志帮不上；反过来只要能给出候选姓名，forge 与 SWH 能查出其 2008 年前的提交 |
| C 讨论区文字 | **能，但只当排序器** | 在最适合的语料（metzdowd 密码学列表 2004–2008，8,418 封 / 595 个身份 / 74 人达标）上，最强单项判据「双空格 ≥90%」仍留下 **6.8%** 的作者；阳性对照（中本聪本人 94.7%，排第 3）证明流水线有效，但也说明**它给出的是名次，不是答案**。换到目标社群（P2P Research 2007-11→2009-12，106 身份 / 41 人达标）同一判据只剩 **2.4%**（1 人），**且那 1 人样本量只有 69 个句界、是实名公开成员** |

### 5.2 「2008 年前 C++ 项目全集」能不能枚举得出来

**开源 Unix 侧：能。** Debian 归档可枚举、可复算（`#include <wx/wx.h>` → 121 个源码包）。

**Windows-only 闭源/小项目侧：不能完整枚举，只能靠一次性清单。** 本轮从 wxWidgets 官网应用清单（2004 与 2006 两版快照，页面自述为「a selection」）只捞到 **3 个档案里从没有过的新名字**：**BitWise Chat**（加密 IM + wxWidgets）、**Shinkuro**（安全文件共享/IM/桌面共享，2003–2005 有下载页）、**Difro**（64 位加密工具）；另加 `wxCheckSums`。这一页的 P2P/加密内容在 2004→2006 两版之间 **没有新增**，说明该清单已经饱和、**再挖也挖不出量**。

### 5.3 对假设本身能说到什么程度

- 假设**不能被证实也不能被否证**：公开材料里没有「中本聪在 2008 年前某个开源项目里的署名痕迹」这种直接证据，本轮也没有找到。
- 但假设**被本轮的技术测绘限定得很死**：这类痕迹一旦存在，只可能落在「邮件列表/论坛文字」或「某个具体项目的仓库」上；**不存在一种「扫一遍代码库就浮现出候选人」的通用办法**。
- **目标社群那一侧本轮已经实际扫过**（P2P Research 邮件列表 26 个月 + P2P wiki 首版）：**没有出现匿名但风格匹配的作者**，wiki 上 Bitcoin 首版是 Bauwens 于 2009-02-12 写的、不是中本聪。也就是说用户假设的起点社群，在本轮可得的语料范围内**是空的**。
- 实务含义：**下一轮不应该去「扫代码库」，而应该去「锁社区 + 锁名单 + 用文字指纹排序 + 用代码度量验证」**；而「锁社区」这一步的语料可行性已被本轮测绘（§1）逐项量过。

---

## 6. 下一轮建议（按性价比排序）

| # | 动作 | 为什么值得 | 预期产出 |
|---|---|---|---|
| 1 | 把文字指纹流水线打到**已被验证可取的其余 2008 年前列表存档**：MARC 的 `cypherpunks`（1991-02 起）/`cryptography`（1996-12 起）、Gmane NNTP 的 `hashcash`（1,013 封，2004-03→2012-06）、Wayback 里 `p2p_research` 剩下的 2010–2011 月份、cypherpunks 1992–1998 年度纯文本（GitHub `Famicoman/cypherpunks-mailing-list-archives` 实测 264 MB 可下） | 这是唯一「从零扫描」的路；本节已证明流水线能跑、阳性对照有效、判据可用 | 「双空格率 ≥90% + 低曝光 + 术语命中（hashcash/b-money/timestamp）」的作者短名单，**且每个社区必须先量一遍基线**（本轮实测两条基线：密码学列表 6.8%、P2P 社群 2.4%） |
| 2 | 对 #1 产出短名单，逐个去 forge/SWH 找 **2008 年前提交**与代码，跑第一轮同款度量 | A/B 类痕迹是验证武器，只在短名单上有效 | 短名单收敛到个位数，可比对画像 |
| 3 | 核实本轮新挖到的 3 个 wx 名单（BitWise / Shinkuro / Difro）开源与否、能否取到 2008 年前代码 | 现有档案 0 次覆盖，是本轮唯一的新候选来源 | 要么新增可度量候选，要么以「闭源不可取码」归档结案 |
| 4 | P2P Foundation 存档侧：wiki 侧本轮已确认可查（`api.php` 可用、2006-06-30 起）；下一步可做的是**按用户维度统计 wiki 2006–2008 年的活跃贡献者**，把「无署名/少编辑但风格独特」的账号列出来 | 这是本报告里唯一还没有量过的、2008 年前 P2P 社群语料 | wiki 贡献者短名单 |
| 5 | 只有需要「更大覆盖的代码侧」时才申请 GitHub fine-grained token | `code-search-backend-feasibility.md`：匿名不可用；但即便有 token，2008 年前 Windows C++ 代码也基本不在 GitHub（`created:<2008-01-01` + C++ = **0**） | 边际收益低，不建议优先 |

---

## 7. 方法与限制（本轮）

1. **所有数字都是本轮自跑**：脚本在 `pilot-mailfilter/analyze.py`、`pilot-mailfilter/analyze2.py`；语料在 `pilot-mailfilter/*.txt.gz`（metzdowd 2004–2008，60 个月度 mbox，6.1 MB）与 `pilot-mailfilter/p2presearch/*.txt.gz`（P2P Research 2007-11→2009-12，26 个月，14 MB）；结果 JSON：`pilot-mailfilter/funnel_5y.json`（metzdowd 2004–2008 漏斗）、`pilot-mailfilter/author_doublespace.json`（2008 单年）、`pilot-mailfilter/author_multiaxis.json`（metzdowd 多轴）、`pilot-mailfilter/p2presearch/author_multiaxis.json`（P2P Research 多轴）。
2. **双空格口径与本项目画像文件独立实现**：画像口径来自 bitcointalk 帖子；本轮口径来自邮件 mbox。两者在**跨语域比较时不可直接互换**（见 §4.4 第 2 点）。
3. **不把「作者身份字符串」做归并**：`From` 里同一人有多种写法（如 Leichter 在语料里有 4 种），本轮统计按原始 `From` 计，所以身份数偏高、达标者偏保守（同一人可能被拆成两三条）。
4. **后续已补做的项目核查**：BitWise/Shinkuro/Difro 的开源状态与源码可得性已在 `wxwidgets-three-projects-source-audit.md` 单独核查；本报告原始试点章节仍保留当时的范围。尚未做的是按用户维度统计 P2P wiki 的 2006–2008 贡献者，以及未改变 §2 对其它 forge 的历史代码可取性结论。
5. **Wayback 稳定性**：本轮多次调用 Wayback，两次返回 **「Internet Archive: Temporarily Offline」**、另有 503/522/空响应，重试后恢复。凡依赖 Wayback 的结论都应视为**间歇可用**；下载 P2P Research 那 26 个月度 mbox 时带了 3 次重试，最终 26/26 成功。
6. **UA 陷阱**：Cloudflare 按 UA 拦（sourceforge/slashdot 用浏览器 UA 403、curl UA 200）；本环境对部分站点 TCP/TLS 直接失败。凡「某站已死」的判断都已回核，未测通的一律标为未测通而不是死亡。
7. **引用两份并行测绘文件**：`pre2008-collab-tooling-archive-map.md`（工具/存档面）与 `code-search-backend-feasibility.md`（检索后端可行性），两者均为当天真实 curl 实测，原始抓取证据在 `probe/`。
8. **本报告不做候选人推断**：本轮没有产出新的具名候选，因此不更新 `candidate-scorecard.md`。

