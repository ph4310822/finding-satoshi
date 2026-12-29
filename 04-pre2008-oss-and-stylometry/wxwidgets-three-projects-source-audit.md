# wxWidgets 应用清单三项目源码可得性核查：BitWise Chat/IM、Shinkuro、Difro

> 核查对象：上一轮（`pre2008-hypothesis-research-round.md` §3.2）从 wxWidgets 官方网站应用清单（`wxwidgets.org/apps2.htm` 的 Wayback 快照）挖出的三个「档案里从未出现」的名字：**BitWise Chat / BitWise IM**、**Shinkuro**、**Difro**。
> 核查目标：① 2008 年前是否已存在（历史存在）；② 是否开源、什么许可证；③ 能否真正取得源码（还是只有二进制）；④ 项目作者/公司是谁（身份层）。
> 方法：全部结论均由本轮 `curl`（web/Wayback/SourceForge/SWH/GitHub/Google Code/archive.org）与 `web_search` 实测，附 URL、HTTP 状态码、字节数或页面原文。原始取证文件全部保存在 `wx-three-audit/raw/`。
> **边界声明：本报告只做事实核查。不做作者归因，不把任何一位项目作者、公司或贡献者推为 Satoshi，也不评价其与画像的「相似度」。**
> **状态：本轮已收尾结案。已核实的结论见 §0–§5；仍未验证的条目集中列在 §0.1，并已逐条标注「未验证 / 部分验证」，不当作已确认事实使用。**

---

## 0. 一页结论

| 项目 | 历史存在（≤2008） | 开源许可 | 2008 年前源码可得 | 作者 / 公司 | 一句话定性 |
|---|---|---|---|---|---|
| **BitWise Chat / BitWise IM** | ✅ 2002-03-17 首次公开发布（自述）；v1.0 于 2004-03-02；wxWidgets 清单 2004-04 起收录 | ❌ **从未开源**。专有 EULA，只授予「binary code version」使用许可 | ❌ **仅二进制**（安装包/zip/dmg/「Linux tarball」均二进制） | 个人：**Kevin Hock、Jon McKenzie**；公司：**BitWise Communications, LLC**（2003 年成立，Oxford, OH） | 已停运的免费增值闭源 IM 产品，源码不可得 |
| **Shinkuro** | ✅ 公司 2002 年初成立；产品 2.0.2.1110（2004-03 页面）→ 2.0.2.1580（2006–2008）；wxWidgets 清单 2004-04 起收录 | ❌ **未见任何开源许可**。商业/预览版软件，下载需接受出口管制声明，功能靠注册码解锁 | ❌ **仅二进制**（Windows/Mac/Linux/FreeBSD 安装包） | 公司：**Shinkuro, Inc.**（Washington DC 区）；创始人 **Steve Crocker（CEO）、Jeffrey Kay（CTO）** | 有明确创始人档案的 R&D 公司产品，闭源，源码不可得 |
| **Difro** | ✅ SourceForge 注册 **2001-01-28**；0.0.1 于 2001-02-03，0.2 于 2001-06-27，wxDifro 1.0 于 2002-11-10；wxWidgets 清单 2004-10 起收录 | ✅ **是开源项目**：SourceForge 项目许可标注 **GNU GPL（现行页面写 GPLv2）** | ✅ **有源码发布包**（`Fullsource/0.0.1`、`Fullsource/0.2`、`Fullsource/1.0/wxDifro-src-1.0.zip`，24.4 KB，2002-11-10）；⚠️ **源码字节本身未验证**——本轮下载被 Cloudflare 拦截（403），见 §0.1 U1 | SourceForge 账号 **afroplex = J.R. Wessels**、**diginux = Jordan Wilberding**、**madelinegmm = Madeline Gabeline Milligan Mase** | 三个里**唯一真正开源**、唯一有 2008 年前源码的项目，且体量极小（源码包 24 KB 级） |

**三个最容易误判的点（均已排除）**
1. **Difro 的 Linux「tarball」不是源码**——`LinuxGUI/0.2/difro-linux-0.2.tar.gz` 与 `.zip` 属于 LinuxGUI（图形界面）二进制分发目录；源码单独放在 `Fullsource/` 目录，命名明确为 `*-src-*` 或 `*Fullsource*`。
2. **difro.com 与 Difro 加密项目无关**——Wayback 2005-01-31 快照显示 `difro.com` 是德国宠物食品公司「Difro Heimtiernahrung」（现挂在域名交易页）。
3. **同名噪声很多**——GitHub/Software Heritage 上的 `bitwise*`、`shinkuro*`、`Difro*` 全是无关现代仓库（详见 §2.4 / §3.4 / §4.5）。

---

## 0.1 未验证 / 部分验证项（收尾清单，勿当已确认事实）

| # | 事项 | 状态 | 已确认到哪一步 | 缺什么 / 怎么补 |
|---|---|---|---|---|
| U1 | **Difro 源码包的实际字节** | ⚠️ **未验证** | 仅确认「文件条目存在 + 日期 + 大小 + GPL 许可」——由实时项目页（200）、实时文件 RSS（200，18 条目，含 `Fullsource/1.0/wxDifro-src-1.0.zip` 2002-11-10）、Wayback 2010 文件列表（200，24.4 KB / 376 次下载）三源交叉支持 | 本机出口 IP 被 SourceForge 全站 Cloudflare 挑战（`cf-mitigated: challenge`，连阳性对照 `projects/amule/` 也 403），**zip 未下载、未校验是否真含 wx GUI 源文件与 GPL 条头**。换网络/浏览器会话重取 `https://sourceforge.net/projects/difro/files/Fullsource/1.0/wxDifro-src-1.0.zip/download` |
| U2 | **Difro 源码对「Difro 加密程序」本身的技术细节**（算法、密钥派生「one key 64-bit」含义、代码量） | ⚠️ **未验证** | 只有项目自述「one key 64-bit encryption」与文件体量（源码 zip 24.4 KB） | 依赖 U1 拿到源码；目录里 `Docs/0.2/difro-doc-0.2.zip` 亦未取 |
| U3 | **Shinkuro 是否真的用 wxWidgets** | ⚠️ **部分验证** | 唯一来源是 wxWidgets 官网应用清单（2004-04-16 起自报）；项目自身 products/about/download/faq 页面**从未提及** wxWidgets/wxWindows | 无源码、无 README、无发布说明可核。维持「单一自报来源」定性 |
| U4 | **Shinkuro 是否有过任何许可证文本 / 是否曾开源** | ⚠️ **部分验证（以否证形式）** | 判为「未见开源许可」：`license.php` 历史即 404（Wayback），下载页只有出口管制声明，激活靠注册码；SWH / GitHub / Google Code / SourceForge 均无其代码 | 未取得其最终用户许可全文（可能内嵌在安装包 EULA 里，需在归档里找到安装包二进制） |
| U5 | **Shinkuro 域名/站点的最终状态** | ⚠️ **部分验证** | 现在 curl 全为 000 / (52) Empty reply，DNS A 记录仍为 70.88.139.92；最后有效存档为 2014（DNSSEC 转向，文件共享「新版本开发中」） | 2014 之后无存档可查，公司是否注销/域名是否转手未验证 |
| U6 | **BitWise 是否在 2008 年后曾开源或有源码外泄** | ⚠️ **部分验证** | 2002 与 2008 两版许可均为专有（「binary code version」）；GitHub 0 结果、Google Code 无项目、archive.org 无相关条目；站点运营到 2016、域名 2019 过期 | 未做全网代码语料检索（如 Sourcegraph/grep.app 类），不能 100% 排除非官方副本 |
| U7 | **SourceForge/Google Code「不存在」类的否证强度** | ⚠️ **部分验证** | Google Code 归档 403 = 不存在（已用随机名做阴性对照）；`sourceforge.net/projects/{shinkuro,bitwisechat,bitwise-im,bitwiseim}` 在 Wayback CDX 无抓取记录 | Internet Archive CDX 本轮多次 503/离线页，空结果查询可能漏抓；且 SourceForge 目录搜索本身被 Cloudflare 403，无法做实时「项目名不存在」验证 |
| U8 | **DTIC_ADA437851 (DyCER, 2005) 与 Shinkuro 的关联** | ⚠️ **未验证** | 仅在 archive.org 全文检索命中层面相关；该条目 metadata 描述中未出现 Shinkuro | 需下载并逐页核验其 PDF 全文 |
| U9 | **wxWidgets 清单里三个条目的提交来源** | ⚠️ **未验证** | 只能确认页面正文逐字内容与出现时间（BitWise/Shinkuro 2004-04-16、Difro 2004-10-10 首见） | 提交者（项目自荐还是 wx 维护者代录）无法从存档判定 |

> 上述 U1–U9 **不改变 §0 的三条主结论**（BitWise 闭源仅二进制；Shinkuro 闭源仅二进制；Difro 是 GPL 开源且 2008 年前有源码发布包）；它们只标记各结论的边界与剩余取证工作。

---

## 1. 起点校正：三个条目在 wxWidgets 清单里的确切出现时间

上一轮报告写的是「Wayback 快照 `wxwidgets.org/apps2.htm`，2004 年版」。实测发现：**2004-02-23 那版还没有这三个条目**；BitWise / Shinkuro 首见于 2004-04-16 快照，Difro 首见于 2004-10-10 快照。这不改变结论，但档案里的时间点应改正。

| 快照时间戳（CDX 实测） | 抓取结果 | BitWise | Shinkuro | Difro |
|---|---|---|---|---|
| `20040223092723` | HTTP 200, 63,415 B | 0 | 0 | 0 |
| `20040416045424` | HTTP 200, 69,286 B | **9（首见）** | **5（首见）** | 0 |
| `20041010015911` | HTTP 200, 95,177 B | 9 | 5 | **2（首见）** |
| `20041119023729` / `20050204232528` / `20050702021208` / `20051102091042` / `20051223083818` / `20060111100701` | 均 HTTP 200 | 非零 | 非零 | 非零 |
| `20060406030538` | HTTP 200, 129,004 B（全文 253 个 `<dt>` 条目） | 9 | 5 | 2 |

（计数方式：`grep -o -i "<kw>" <file> | wc -l` = 字符串出现次数，不是行数。）

取证命令（示例）：
```
curl -sS -L -o apps2-20040416045424.html -w "%{http_code} %{size_download}\n" \
  "https://web.archive.org/web/20040416045424id_/http://www.wxwidgets.org/apps2.htm"
# → 200 69286
```

清单条目原文（`apps2-20040416045424.html`，逐字）：

- **BitWise Chat**：`BitWise is available from www.bitwisechat.com for Windows, Linux and Mac OS X. BitWise is an encrypted, full-featured, ad-free instant messaging network built with wxWidgets. The Professional version, with additional security and privacy, is available from www.bitwisecommunications.com.` （两个外链：`http://www.bitwisechat.com`、`http://www.bitwisecommunications.com`）
- **Shinkuro**：`Shinkuro allows secure file sharing across enterprise boundaries. Shinkuro also includes secure instant messaging and secure screen sharing, to give you a complete collaboration environment. Available for Windows, Linux and MacOS X.` （外链：`http://www.shinkuro.com/products.php`）
- **Difro**（首次出现在 `20041010015911`，此后逐字未变直至 2006 版）：`A one key 64-bit encryption program designed for Linux and Windows. There is a console version, and also a GUI version provided by wxWidgets.` （外链：**`http://sourceforge.net/projects/difro/`** ——这是关键线索：Difro 官方站点就是 SourceForge 项目页）

> 注意：这三个条目在 wxWidgets 官网属于「自报/推荐清单」，页面自述为 *a selection*，即**项目方或维护者提交**，本身不是独立技术证据。Difro 的 wxWindows 用法另有项目自身的描述与新闻条目佐证（见 §4.1）；BitWise 的 wx 用法另有其许可证页把 *wxWindows license* 列为随附第三方许可佐证（见 §2.2）；Shinkuro 的 wx 用法**只有这一条自报证据**（见 §3.5）。

---

## 2. BitWise Chat / BitWise IM

### 2.1 历史存在（时间线，全部来自存档原文）

| 时间 | 事实 | 证据 |
|---|---|---|
| 2002-02-17 | 项目构思（"conceived on February 17, 2002 in a car trip back to school over President's Day weekend"） | Wayback `bitwisechat.com/about.php` 2003 快照（`raw/bitwisechat-about-2003.html`，HTTP 200） |
| 2002-02-24 | 第一个 client-to-client 消息（Perl 原型） | Wayback `bitwiseim.com/history.php` 2008 快照（`raw/bwim-history-2008.html`，HTTP 200） |
| 2002-03-17 | 首次公开发布（当时名为 BitWise Chat） | 同上；2008 `about.php` 亦写 "the first public release of [what was then called] BitWise Chat was on March 17th, 2002" |
| 2002-12-08 | 0.2.0 全面重写，引入全程自动加密 | `bwim-history-2008.html`："on December 8th, 2002, a completely revamped service was released, offering security and privacy through automatic encryption of all messages and file transfers" |
| 2003 | BitWise Communications, LLC 成立 | `raw/bwim-about-2008.html`："BitWise Communications, LLC was founded in 2003, but BitWise IM began in 2002" |
| 2004-03-02 | 版本 1.0 发布（Windows/Linux/Mac OS X） | 同上 |
| 2008-07-03 | 站点仍在运营，产品分档 Personal（原 BitWise Chat）/ Plus / Professional（原 BitWise Communications） | Wayback `bitwisechat.com/` 2008 快照（`raw/bitwisechat-2008.html`，HTTP 200，15,901 B） |
| 2008 年下载页 | 版本 1.7.3：Windows installer 3.32 MB / Windows zip 2.82 MB / Mac disk image 8.34 MB / Linux **tarball 3.20 MB** / Routing Server 363 KB | Wayback `bitwiseim.com/download.php?directlinks` 2008 快照（`raw/bwim-directlinks-2008.html`，HTTP 200） |
| 2012-02-20 | 官网仍在（新闻为服务器维护） | Wayback `bitwiseim.com/` 2012 快照（`raw/bwim-root-2012.html`，HTTP 200，16,878 B） |
| 2016 | 官网仍在线（页面结构同前） | Wayback `bitwiseim.com/` 2016 快照（`raw/bwim-root-2016.html`，HTTP 200，17,993 B） |
| 2019 | **域名过期**，返回 Hover 的 "bitwiseim.com is expired" 页 | Wayback `bitwiseim.com/` 2019 快照（`raw/bwim-root-2019.html`，HTTP 200，6,081 B） |

实时探测：
- `http://www.bitwisechat.com/` → **HTTP 403**，重定向到 `https://www.hugedomains.com/domain_profile.cfm?d=bitwisechat.com`（域名已被 HugeDomains 收购挂售）
- `http://www.bitwisecommunications.com/` → **HTTP 200**，217,869 B，标题 `BitwiseCommunications.com is for sale - Premium  Domain`（DomainMarket 挂售页，标价 **$500**）——原公司站已不存在
- `http://www.bitwiseim.com/` → **HTTP 403**（153 B，拦截页）；Wayback 2019 已过期

### 2.2 开源与否：**从未开源**（决定性原文）

**2002 年客户端许可证**（Wayback `bitwisechat.com/cgi-bin/download.cgi` 2002-04-14 快照，`raw/bitwisechat-download-2002.html`，HTTP 200，12,292 B）：

> "BitWise CLIENT LICENSE AGREEMENT … This product is experimental, and is provided to you free of charge… **Jon McKenzie and Kevin Hock ("Authors")** don't owe anything to you… even though the software is free, **you may not give it to anybody else**… if we find that you are distributing your copy of the program, you will be excluded from the service in the future."

**2008 年许可证页**（Wayback `bitwiseim.com/license.php` 2008 快照，`raw/bwim-license-2008.html`，HTTP 200，29,841 B；页面自述 "License Agreement last updated November 16th, 2005"）：

> "BitWise Communications, LLC ("Authors") grants Licensee a non-exclusive and non-transferable license to reproduce and use for personal or internal business purposes **the binary code version of the Software** for use with the Service, provided any copy must contain all of the original proprietary notices."
> 短版："The Software may not be used for commercial or business purposes without also purchasing BitWise IM Professional… Even though the Software is free, **it may not be redistributed without written permission of the authors**."

同一页明确列出随附第三方许可：**The wxWindows license**、JPEG、TIFF、PortAudio、Speex、Vovida Software License —— 这是 BitWise 客户端确实构建在 wxWidgets 之上的**独立佐证**（与 wxWidgets 官网清单互相印证）。

**源码可得性判定：仅二进制。** 下载页给出的全部产物是安装器 / zip / dmg / tarball（均为二进制分发包，且受上面「binary code version」条款约束）。另外，`bitwisechat.com/cgi-bin/license.html` 的存档记录（CDX `20020805103950`）状态为 **404**，无法作为补充来源。

付费/许可政策变更的一次旁证（作者本人博客）：Wayback `kevinhock.com/blog/archives/2004/07/releases_licens.html`（2005-04-11 快照，HTTP 200）——2004-07-06《Releases, Licenses, and Reality》："One very important change… is the new license agreement with 1.0.2 (retroactive after 30 days to previous versions). Until now, the free BitWise could be used for any purpose, but we can no longer offer such generous usage. Now, non-personal usage of BitWise will require purchasing a Professional Group."

### 2.3 作者 / 公司（身份层，仅陈述可核查事实）

- **两位个人作者**：`Jon McKenzie`、`Kevin Hock`。出现在 2002 官网首页（"BitWise Chat is a pioneer effort by Kevin Hock and Jon McKenzie"）与 2002 客户端许可证正文（"Jon McKenzie and Kevin Hock (\"Authors\")"）。
- **公司**：`BitWise Communications, LLC`，2003 年成立，通信地址 **P.O. Box 331, Oxford, OH 45056, USA**，免费电话 1-800-647-6573；页面自述 © 2007。
- **重要防混淆声明（原站自己写明）**：`raw/bwim-contact-2008.html`（Wayback 2008，HTTP 200）："**We are not associated with the BitWise Communications based in Peoria, Illinois.**"
- 作者个人站：`kevinhock.com/blog/`（"the finger-keyboard synapse"），2004–2006 有存档（例：`/blog/archives/2004/07/the_first_bitwi.html` 2004-07-24 记录用 PortAudio + Speex 做语音聊天原型）；**该域名现在已无法解析**（`curl: (6) Could not resolve host: www.kevinhock.com`）。

### 2.4 其他可投递渠道的检索结果

| 渠道 | 查询 | 结果 |
|---|---|---|
| GitHub API | `search/repositories?q=bitwisechat` | HTTP 200，`total_count: 0` |
| Software Heritage | `origin/search/bitwise/`（limit 50） | HTTP 200，50 条全为无关现代仓库（`BitWiseAshu`、`bitwisesingh`…），**无 BitWise IM** |
| Google Code 归档 | `…/v2/code.google.com/bitwisechat/project.json`、`bitwiseim` | 均 HTTP 403（该归档对不存在项目返回 403；已用随机名做阴性对照），**无 Google Code 项目** |
| SourceForge | 存档 CDX 查 `sourceforge.net/projects/bitwisechat`、`bitwise-im`、`bitwiseim` | 无任何抓取记录（对比 Difro 有 2001–2022 多条抓取），**无 SF 项目** |
| archive.org 条目检索 | `q=bitwise im` | 4 条命中全为无关（机械计算器、3D 打印件、Macintosh Mania、罗马尼亚 CHIP DVD-ROM 2006-04；逐字检查该 DVD 的目录页 `CHIP DVD 04-2006.html`，**无 BitWise 字样**） |
| Wikipedia | `en.wikipedia.org/wiki/BitWise_IM` | HTTP 404（无条目） |

---

## 3. Shinkuro

### 3.1 历史存在（时间线）

| 时间 | 事实 | 证据 |
|---|---|---|
| 2002 年初 | 公司成立（"Shinkuro was founded in early 2002 by Internet veterans Steve Crocker and Jeffrey Kay"，位于 Washington, DC 区，私人出资） | Wayback `shinkuro.com/about.php` 2004 快照（`raw/shinkuro-about-2004.html`，HTTP 200） |
| 2002-07-23 | 域名首见存档 | CDX `shinkuro.com` → `20020723010257 … /  200` |
| 2003-02 | 站点已有 about/contact/discuss 论坛 | CDX：`20030203205210 /about.htm 200`、`20030215100318 /contact.php 200` |
| 2004-03-24 | 产品页：**Latest version 2.0.2.1110**；安全文件共享 + 安全 IM + 安全屏幕共享；"runs on Windows 2000 and XP and Mac OS X Panther"；"Linux coming soon!" | `raw/shinkuro-products-2004.html`（HTTP 200，4,859 B） |
| 2006-06-20 | 产品页：**2.0.2.1580**；"runs on Windows 2000 and XP, Mac OS X, Linux, and FreeBSD" | `raw/shinkuro-products-2006.html`（HTTP 200，5,326 B） |
| 2007 | 下载页需勾选同意**出口管制声明**；FAQ 说明 2048-bit RSA 密钥对 + 256-bit AES、消息级加密（不走 SSL）、relay 服务器、局域网自动发现 | `raw/shinkuro-download-2007.html`（HTTP 200，5,522 B）、`raw/shinkuro-faq-2007.html`（HTTP 200，14,835 B） |
| 2008-02-10 | about 页仍称 founded in early 2002 by Crocker & Kay；最新版 2.0.2.1580；© 2003-2008 | `raw/shinkuro-about-2008.html`（HTTP 200，6,116 B） |
| 2014 | 站点仅剩 About/Contact；重心转向 **DNSSEC 部署（DHS 资助项目）**；文件共享软件「新版本开发中」；© 2003-2014 | `raw/shinkuro-root-2014.html`（HTTP 200，4,866 B） |
| 现在 | `http://shinkuro.com/`、`https://shinkuro.com/`、`https://www.shinkuro.com/` 全部 **curl (52) Empty reply / HTTP 000**；DNS A 记录仍在 `70.88.139.92`（NS 为 domaincontrol.com） | 本轮实测 |

### 3.2 开源与否：**未见任何开源许可**（商业/预览版二进制分发）

- 产品页/下载页/注册页**没有**源码下载、没有许可证全文链接、没有 code/browse 入口；下载机制是「勾选同意出口管制 → Continue」，激活机制是**注册码**：
  > "There are several advanced features of Shinkuro that are not enabled in the unregistered version… Sharing of subdirectories / Unlimited relay users (limited to 5 in unregistered version) / Screen broadcasting… **Registration during the open beta period is free.**" — `raw/shinkuro-register-2007.html`（HTTP 200，4,691 B）
- 出口管制条款（下载页原文）：
  > "Shinkuro file sharing software contains cryptography and is subject to export control… you cannot export or reexport the software to any other user without receiving a license or other authorization… Prohibited entities include any end-user in a restricted country (Cuba, Iran, Iraq, Libya, North Korea, Sudan, and Syria)…"
- 我猜测式探测的许可页 `http://www.shinkuro.com/license.php` → Wayback **HTTP 404**（即不存在独立 license 页）。
- 因此判定：**闭源商业软件（open beta 期免费注册），源码不可得**。需要说明的是：未见其许可证全文，只能确认「未公开任何开源许可、未提供源码」。

### 3.3 作者 / 公司（身份层）

- **公司**：`Shinkuro, Inc.`（美国，Washington DC 区，"privately funded"）。公司名来自日语「同步」：`Shinkuro is from the Japanese word for synchronize`（`shinkuro-about-2008.html`）。
- **创始人**：**Steve Crocker**（CEO，`steve!shinkuro.com`）与 **Jeffrey Kay**（CTO，`jeff!shinkuro.com`）。2004 版 about 页附有两人履历（Crocker：UCLA 研究生时期参与 ARPANET 协议、2002 IEEE Internet Award、ARPA 项目经理、USC/ISI、Aerospace、TIS、CyberCash 联合创始人兼 CTO、Executive DSL、Longitude Systems；Kay：Engenia Software 创始人兼 CTO、IBM NewsTicker 与 Cryptolope 架构师、W3C 顾问委员会代表）。
- 2008 版另称 Crocker 任 ICANN 安全与稳定咨询委员会（SSAC）主席。
- 2014 版站点转向 DNSSEC 部署工作（DHS 资助，公开了最终报告、季度报告与论文），并列出 Crocker 参与 PROTECT IP 相关技术意见书。

### 3.4 其他渠道检索结果

| 渠道 | 查询 | 结果 |
|---|---|---|
| Software Heritage | `origin/search/shinkuro/` | HTTP 200，20 条全为无关现代仓库（`shinkurohoshi`、`shinkurosawa`、npm 包 `shinkuro` 等）；**无 Shinkuro, Inc. 代码** |
| GitHub API | `search/repositories?q=shinkuro` | HTTP 200，13 条，全为 2022–2026 年的无关仓库/个人名 |
| Google Code 归档 | `…/code.google.com/shinkuro/project.json` | HTTP 403（不存在） |
| SourceForge | 存档 CDX 查 `sourceforge.net/projects/shinkuro` | 无抓取记录 |
| archive.org 条目检索 | `q=shinkuro` | 13 条命中，最相关的是 Steve Crocker 相关访谈与 2005 年 DTIC 报告 `DTIC_ADA437851`（*Distributed Collaboration Environment for Research (DYCER)*，2005-08-01）；该 DTIC 条目 metadata 描述中**未出现 Shinkuro 字样**，本轮未逐页核验其 PDF 全文（列为局限） |
| Wikipedia | `en.wikipedia.org/wiki/Shinkuro` | HTTP 404（无条目） |

### 3.5 关于「Shinkuro 用 wxWidgets」的证据强度

只有 **wxWidgets 官网应用清单这一条自报**（`apps2.htm` 2004-04-16 起）。项目自身页面（products/about/download/faq）**从未提及 wxWidgets/wxWindows**；FAQ 只谈协议与加密，不谈 GUI 工具链。→ 该条应标为「单一自报来源，未独立证实」。

---

## 4. Difro（三个里唯一真正开源、唯一有 2008 年前源码）

### 4.1 历史存在与项目属性（SourceForge 官方字段）

实时源（本轮唯一一次成功直接抓取，随后被 Cloudflare 全站拦截）：
`https://sourceforge.net/projects/difro/` → **HTTP 200，96,864 B**，`<title>Difro Encryption download | SourceForge.net`（存档 `raw/sf-difro.html`）。页面自述：

- **项目名**：Difro Encryption（UNIX name `difro`）
- **Summary**：`A one key 64-bit encryption program designed for Linux and Windows. There is a console version, and also a GUI version provided by wxWindows.`
- **Categories**：Cryptography / Desktop Environment / Scientific/Engineering / Encryption
- **License**：**`GNU General Public License version 2.0 (GPLv2)`**
- **Registered**：**2001-01-28**
- **Brought to you by**：**afroplex, diginux, madelinegmm**
- **Operating Systems**：BSD, Linux, Mac, Windows；**Language**：C++；**User Interface**：Win32, X11
- **Last Update**：2013-04-02；本周下载 3 次

存档里的历史字段（每版都标 GPL，可确认 2008 年前的许可状态）：
- `raw/sf-difro-20010801011648.html`（HTTP 200，32,046 B）：`License: GNU General Public License (GPL)`；`Project Admins: afroplex diginux`；`Developers: 2`；`Registered: 2001-01-28 12:29`；`Latest File Releases: Win32 0.2 / LinuxGUI 0.2 / Linux-Console 0.0.1 / Docs 0.2 / Fullsource 0.2 / DOS 0.0.1`（均 June 26, 2001 或 February 3, 2001）
- `raw/sf-difro-20050122022347.html`（HTTP 200，43,366 B）：摘要已改为「…both console and GUI… a GUI version provided by **wxWindows**」
- `raw/sf-difro-20080121164454.html`（HTTP 200，32,136 B，**2008 年 1 月**）：`License: GNU General Public License (GPL)`；`Project UNIX name: difro`；`Registered: 2001-01-28 12:29`；`Project Admins: afroplex, diginux, madelinegmm`；`Developers: 4`；**`CVS Repository: 0 commits, 2 reads`**；新闻条目 **`Difro Encryption uses wxWindows! 2001-06-26`**
- `raw/sf-difro-20091018113252.html`（HTTP 200，32,513 B）：`by afroplex, diginux, madelinegmm`；`Download Now! wxDifro-1.0.zip (360.9 KiB)`；项目网址 `http://difro.sourceforge.net`

### 4.2 源码可得性：**发布包里明确有源码**（本轮载荷被拦，需他人复取）

实时 `https://sourceforge.net/projects/difro/rss?files=1` → **HTTP 200，18,546 B**（`raw/sf-difro-files-rss.xml`），共 18 个文件条目，含 **4 个源码包**：

| 文件 | 日期（RSS pubDate） |
|---|---|
| `Fullsource/0.0.1/Difro-Fullsource-0.0.1.zip` / `.tar.gz` | 2001-02-03 |
| `Fullsource/0.2/difro-src-0.2.zip` / `.tar.gz` | 2001-06-27 |
| `Fullsource/1.0/wxDifro-src-1.0.zip` | **2002-11-10** |

Wayback 的 SourceForge 文件列表快照把大小与下载量也记下来了（`raw/sf-difro-files-2010.html`，HTTP 200，57,908 B）：

```
Newest Files
  wxDifro-src-1.0.zip   24.4 KB   2002-11-10   376 downloads
  wxDifro-1.0.zip      369.6 KB   2002-11-10   632 downloads
Fullsource 1.0: wxDifro-src-1.0.zip  24.4 KB  2002-11-10
Fullsource 0.2: difro-src-0.2.zip 11.6 KB / difro-src-0.2.tar.gz 8.4 KB  2001-06-27
Fullsource 0.0.1: Difro-Fullsource-0.0.1.zip 213.0 KB / .tar.gz 192.0 KB  2001-02-03
Win32 1.0: wxDifro-1.0.zip 369.6 KB (2002-11-10) | Win32 0.2 (2001-06-27) | Win32 0.0.1 (2001-02-03)
LinuxGUI 0.2: difro-linux-0.2.zip 51.8 KB (2001-06-27)
```
`raw/sf-difro-files-2022.html`（HTTP 200，163,848 B）显示 2022 年目录结构未变：`Fullsource / Win32 / LinuxGUI / Docs / Linux-Console / DOS` 共 6 项。

**载荷获取失败（必须如实记录）**：本轮在**同一台机器**尝试了 11 个 SourceForge 下载入口，全部 403：
```
https://downloads.sourceforge.net/project/difro/Fullsource/1.0/wxDifro-src-1.0.zip        → 403
  headers: cf-mitigated: challenge / server: cloudflare / 页面标题 "Just a moment..."
https://sourceforge.net/projects/difro/files/                                              → 403
https://sourceforge.net/rest/p/difro, /rest/p/difro/basic                                 → 403
https://phoenixnap.dl / cfhcable.dl / gigenet.dl / excellmedia.dl / pilotfiber.dl .sourceforge.net/...  → 403
https://sourceforge.net/projects/amule/   （阳性对照，已知存在的项目）                     → 403
https://sourceforge.net/projects/difro/   （同一 URL 早前一次请求）                        → 200
https://difro.sourceforge.net/                                                            → 403
```
→ 结论：**SourceForge 全站对本次出口 IP 触发 Cloudflare 挑战**，因此无法本地校验 zip 内容；但「源码包存在、GPL、日期在 2002-11-10」由**三个互相独立的实测来源**支持（实时 RSS 200、实时项目页 200、Wayback 2010 文件列表 200）。要拿到实际字节需换网络环境或浏览器会话。

补充：`prdownloads.sourceforge.net/difro*` 与 `downloads.sourceforge.net/project/difro*` 在 Wayback 中**无任何抓取记录**（CDX 空），`difro.sourceforge.net` 项目主页在存档里只有 2001-10-19 / 2001-12-04 的 **404** 记录 —— 即历史上没有独立项目网页，SourceForge 项目页就是全部官方站点（与 wxWidgets 清单里那条外链一致）。

### 4.3 作者 / 公司（身份层，来自 SourceForge 开发者档案存档）

| 账号 | 档案显示姓名 | SF 注册 | User ID | 其他 |
|---|---|---|---|---|
| `afroplex` | **J.R. Wessels** | **1999-12-02 22:13** | 1310（极早期用户） | 共同参与：Rogue Process Terminator、Difro Encryption、Logcorr、Wars of Destiny |
| `diginux` | **Jordan Wilberding** | 2000-02-19 21:49 | 14921 | 共同参与：Tilda、Wars of Destiny、Madeline: A Mathematica Clone、GNAHB、jGo、Secure Back Door、Aztec 3D Modeller、Difro Encryption 等 |
| `madelinegmm` | **Madeline Gabeline Milligan Mase** | 2003-03-06 07:16 | 727830 | 共同参与：Difro Encryption、Madeline: A Mathematica Clone、Wars of Destiny、Secure Back Door |

存档文件：`raw/sfuser-afroplex.html`、`raw/sfuser-diginux.html`、`raw/sfuser-madelinegmm.html`（均 Wayback 2006 快照，HTTP 200，~29–31 KB）。邮箱在档案里是 `… at users.sourceforge.net` 形式的 SourceForge 转发地址。

注意：`madelinegmm` 注册时间（2003-03）晚于 Difro 注册时间（2001-01），且 `sfuser-madelinegmm.html` 的「Project Info」只把它列进 4 个项目 —— 与 2001/2002 存档只列 `afroplex diginux` 两名管理员一致，说明第三个管理员是后来加入的。这是**账号加入时间线**，不涉及真实身份推断。

### 4.4 difro.com 的排除（避免误合并）

`http://www.difro.com/` 在 2000-12 至 2016 年均有存档；2005-01-31 快照（`raw/difro-com-2005.html`，HTTP 200，8,542 B）内容是德语宠物食品公司：
> "Difro Heimtiernahrung … Guten Tag, und Willkommen auf der neuen Internetpräsenz von DIFRO, dem Tiernahrungsspezialisten von der Oder."（狗/猫/啮齿/鸟/鱼产品目录，参加 IAW Hannover 与 Posten-Center 展会）

现存：`difro.com` → HTTP 403 跳 `www.GrandName.com/name/Difro.com`（域名出售）；`difro.org` 不解析；`difro.net` → 403。→ **与加密工具 Difro 无关**。

### 4.5 其他渠道检索结果

| 渠道 | 查询 | 结果 |
|---|---|---|
| Software Heritage | `origin/search/difro/`（limit 30） | HTTP 200，全为无关仓库（`Difroz`、`DiFronzo`…） |
| Software Heritage | `origin/https://sourceforge.net/projects/difro/visit/latest/` | **HTTP 404**（`{"exception":"NotFoundExc","reason":"Origin with url https://sourceforge.net/projects/difro not found!"}`） |
| Software Heritage | `origin/https://difro.sourceforge.net/visit/latest/` | **HTTP 404** |
| Software Heritage | `origin/search/sourceforge.net%2Fprojects%2Fdifro/` | HTTP 200，`[]` |
| GitHub API | `search/repositories?q=wxDifro` / `q=difro+encryption` | 均 HTTP 200，`total_count: 0` |
| Google Code 归档 | `difro/project.json` | HTTP 403（不存在） |
| 第三方 SF 镜像 | `ftp.heanet.ie/mirrors/sourceforge/d/difro/`、`ftp.nluug.nl/.../sourceforge/d/difro/` | 均 HTTP 404 |
| freecode.com（原 freshmeat） | 存档 CDX 查 `freecode.com/projects/difro` | 无记录 |

---

## 5. 四层判定的分离结论（用户要求区分的四个问题）

### 5.1 历史存在（≤2008）
- **BitWise**：成立，且证据链最完整（官网 about/history/contact/license/download 多页存档互相对齐 + wxWidgets 官方清单 + 作者本人博客）。**2002–2008 全程有活动**。注：本轮未独立核验第三方媒体（官网自链的一篇 ComputerWorld 报道与一个 Ars Technica 论坛帖出现在检索结果里，未作为判定依据）。
- **Shinkuro**：成立，有公司注记、产品版本号（2.0.2.1110→2.0.2.1580）、下载/注册/FAQ 页面存档，2002–2014 连续。
- **Difro**：成立，SourceForge 侧有注册日（2001-01-28）、6 个发布目录、3 批源码与 5 批二进制；但**项目活跃期极短**：0.0.1（2001-02）→ 0.2（2001-06）→ 1.0（2002-11）→ 之后 CVS 0 commits，最新页面活动日期为 2013-04-02（属于页面/自动记录，不代表代码更新）。

### 5.2 开源许可证
- **Difro：是**——SourceForge 项目许可字段为 GNU GPL（2001、2005、2008 三个快照皆为 GPL；实时页写 GPLv2）。这是三个里**唯一**有明确开源许可的项目。
- **BitWise：否**——专有 EULA，明示只授予**二进制**使用权，禁止再分发，商用需购买 Professional。
- **Shinkuro：未见**——无任何开源许可文本；分发受出口管制声明与注册码约束。

### 5.3 源码可得性
- **Difro：设计上可得（pre-2008 源码包明确存在）**，但本轮从本网络**无法下载字节**（Cloudflare 403，见 §4.2）。三个源码包合计体量说明这是一个**极小**的代码库（1.0 源码 zip 仅 24.4 KB）。
- **BitWise：不可得**（从未发布源码；官网已死、域名过期）。
- **Shinkuro：不可得**（从未发布源码；站点自 2014 年后无响应）。

### 5.4 作者身份
- BitWise：**Kevin Hock / Jon McKenzie** 两位个人作者 + 其公司 BitWise Communications, LLC（Oxford, OH）。
- Shinkuro：**Shinkuro, Inc.**，创始人 **Steve Crocker**（CEO）、**Jeffrey Kay**（CTO）——两人在 2004 版 about 页都有完整公开履历与公司邮箱（`steve!shinkuro.com` / `jeff!shinkuro.com`），公司身份明确、非匿名项目。
- Difro：SourceForge 账号 **afroplex / diginux / madelinegmm**，分别对应档案中的 **J.R. Wessels / Jordan Wilberding / Madeline Gabeline Milligan Mase**；三人共享多个小型业余开源项目，属一个彼此熟识的账号群。

---

## 6. 局限与未完成事项（如实记录）

1. **SourceForge 下载链路不可达**：本次出口 IP 触发 Cloudflare 挑战（`cf-mitigated: challenge`），`projects/difro/files/`、`rest/p/difro`、`dl.sourceforge.net` 全部 403；连阳性对照 `projects/amule/` 也 403，故**不能用 403 推断项目不存在**。Difro 源码包的存在性由 3 个成功来源交叉支持，但**字节未校验**（未确认 zip 内是否确实含 wxWidgets GUI 源文件与 GPL 文本）。
2. **Internet Archive 间歇性 503/「Temporarily Offline」**：本轮 CDX API 多次失败（返回 HTTP 503 + 离线页），部分枚举改用「已知时间戳直取」完成。`sourceforge.net/projects/shinkuro|bitwisechat|bitwise-im|bitwiseim` 的「无记录」结论基于成功的空结果查询，但 AI 当时不稳定，**理论上存在漏抓**。
3. **Shinkuro 的 wxWidgets 用法只有自报**：未找到项目自身的第三方证据（如源码、README、招聘、发布说明）。同时未取得 Shinkuro 的许可证全文（`license.php` 历史即 404），只能确认「未公开源码/未公开开源许可」。
4. **DTIC_ADA437851 (DyCER, 2005)** 与 Shinkuro 的关联仅在 archive.org 全文检索命中层面，未逐页核验 PDF。
5. **Wikipedia 无条目**：`BitWise_IM` 与 `Shinkuro` 均 404；因此没有百科层二手来源可交叉引用（这也说明这三个项目在公共知识体系里存在感很低）。
6. **未做的事**：未对 BitWise/Shinkuro/Difro 二进制做逆向或哈希比对；未检索 1990s BBS/Usenet 存档；未检查 Google Code 之外的历史托管（如 BerliOS、Alioth、tigris）——不过三者的官方站点已写明各自唯一的发布渠道（两家公司官网 + 一个 SourceForge 项目）。

---

## 7. 证据文件清单（全部在 `wx-three-audit/raw/`）

**wxWidgets 清单快照**：`apps2-20040223092723.html`、`apps2-20040416045424.html`、`apps2-20041010015911.html`、`apps2-20041119023729.html`、`apps2-20050204232528.html`、`apps2-20050702021208.html`、`apps2-20051102091042.html`、`apps2-20051223083818.html`、`apps2-20060111100701.html`、`apps2-20060406030538.html`
**BitWise**：`bitwisechat-2002.html`、`bitwisechat-about-2003.html`、`bitwisechat-download-2002.html`（含 2002 客户端许可原文）、`bitwisechat-2008.html`、`bitwisechat-2018.html`、`bwim-about-2008.html`、`bwim-contact-2008.html`、`bwim-license-2008.html`、`bwim-history-2008.html`、`bwim-download-2008.html`、`bwim-directlinks-2008.html`、`bwim-docs-2008.html`、`bwim-press-2008.html`、`bwim-privacy-2008.html`、`bwim-versions-2008.html`、`bwim-root-2012.html`、`bwim-root-2016.html`、`bwim-root-2019.html`、`bitwisecomm-live.html`、`bitwiseim-live.html`、`kh-releases-licenses.html`、`kh-first-bitwise.html`、`kh-next-release.html`、`cdx-bitwisechat-all.txt`
**Shinkuro**：`shinkuro-products-2004.html`、`shinkuro-products-2006.html`、`shinkuro-about-2004.html`、`shinkuro-about-2008.html`、`shinkuro-download-2007.html`、`shinkuro-faq-2007.html`、`shinkuro-register-2007.html`、`shinkuro-root-2014.html`
**Difro**：`sf-difro.html`（实时项目页 200）、`sf-difro-files-rss.xml`（实时文件 RSS 200）、`sf-difro-20010801011648.html`、`sf-difro-20020322020220.html`、`sf-difro-20050122022347.html`、`sf-difro-20060528185033.html`、`sf-difro-20080121164454.html`、`sf-difro-20091018113252.html`、`sf-difro-files-2010.html`、`sf-difro-files-2022.html`、`dl-difro-403.html`、`dl-difro-403.headers`（Cloudflare 挑战头）、`sfuser-afroplex.html`、`sfuser-diginux.html`、`sfuser-madelinegmm.html`、`difro-com-2005.html`、`difro-sfnet.html`
**跨渠道否定证据**：`swh-difro.json`、`swh-bitwise.json`、`swh-shinkuro.json`、`swh-difro-sf.json`、`swh-difro-sfvisit.json`、`swh-difro-origin.json`、`gh-wxDifro.json`、`gh-difro+encryption.json`、`gh-shinkuro.json`、`gh-bitwisechat.json`、`gc-bitwise.json`、`wiki-bitwise.html`、`ia-*.json`、`chip-dvd-0406.html`
**辅助脚本**：`wx-three-audit/cdx.sh`（带重试与离线页识别的 CDX 封装）、`wx-three-audit/wbget.sh`（带重试的 `id_` 快照抓取）

**取证目录实况**：`wx-three-audit/raw/` 共 102 个文件，含上述清单，也含**失败产物**（`dl-*.bin`、`sf-difro-rest.json`、`sf-difro-code.html`、`sfsearch-*.html` 等 403/2 字节响应；`shinkuro-license-2007.html`、`shinkuro-exe.html`、`shinkuro-datasheet.pdf` 为 404；`shinkuro-products-2014.html`、`bwim-root-2021.html` 为 0 字节）。另注意 `apps2-20061201000000.html` 是一次**错抓**：该时间戳请求被重定向到 `wxcommunity.com`，内容不是 apps2.htm（因此它的「0 命中」不可用，已从 §1 表格剔除）。

---

## 8. 一句话结案（供档案接续）

**Difro** 是三个名字里唯一「真开源 + 有 2008 年前源码发布包」的项目（SourceForge `difro`，GPL，源码包 2001/2002，1.0 源码 24.4 KB，已停更），作者为可实名的 SourceForge 三人组；**BitWise IM** 与 **Shinkuro** 都是**闭源专有产品**（前者个人/小公司免费增值、后者 Steve Crocker 与 Jeffrey Kay 的 R&D 公司产品），**从未公开源码**，且两家官网现已失效。就「能否拿到 2008 年前代码」而言，三个项目里只有一条可走的路（Difro 的 SourceForge 源码包），本轮受 Cloudflare 拦截未能落地成文件。**上述任何一条都不构成对 Satoshi 身份的指向性证据，本报告也不做此类推断。**

**本轮收尾状态**：报告已定稿保存。所有尚未验证的事项统一列在 **§0.1 U1–U9** 并逐条标注「未验证 / 部分验证」；除此之外的陈述均有本轮 curl/web_search 实测的 URL + 状态码 + 页面原文或存档文件支撑（取证文件见 §7）。
