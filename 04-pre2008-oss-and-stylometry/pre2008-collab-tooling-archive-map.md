# 2008 年前开源 / 密码朋克 / P2P 协作平台与存档可检索性实测测绘

> 只做事实测绘：不写建议、不写下一步计划、不写任何关于 Satoshi 候选人的推断。

## 0. 本轮实测时间与验证方式

- **实测时间**：2026-12-22，UTC 11:49 – 12:14（单次会话内完成）。
- **工具**：`curl 8.7.1`（macOS / LibreSSL）、`python3` urllib、`jq`；Gmane 用原始 NNTP socket（`news.gmane.io:119`）；Wayback 用 CDX API 与 `web.archive.org/web/<ts>id_/`。
- **证据形式**：每条结论附 URL、HTTP 状态码（或 NNTP 返回行）、返回体片段、实测日期。
- **标记约定**：
  - ✅ 本轮实测通过（有捕获证据）
  - ⚠️ 实测部分可用 / 受限（说明限制）
  - ❌ 本轮实测失败或确认不存在（说明失败形式）
  - ⛔ 未验证（本环境无法连通或被拦截，未取得直接证据）
- **三种状态严格分开**：**历史上存在过** / **今天仍在运行** / **今天仍可被检索·可导出**。以下三项在每条目里分别标注。
- **本轮发现的测量学陷阱（必须先说明，否则会误判"站点已死"）**：
  1. 本环境对部分主机 TCP/TLS 握手直接失败：`savannah.gnu.org` / `savannah.nongnu.org`（解析到 209.51.188.113，`SSL_ERROR_SYSCALL`）、`tigris.org`、`java.net`、`lists.cpunks.org`。同网段 `lists.gnu.org`（209.51.188.183）返回 200、`www.gnu.org` 返回 403。→ 这些**不能**据此判定站点已死，本文一律记 ⛔。
  2. **Cloudflare 按 User-Agent 拦截**：同一 URL，浏览器 UA 得 `403` + `"Just a moment..."`，`curl/8.7.1` UA 得 `200`。本轮在 sourceforge.net、slashdot.org 上实测复现。`freelists.org` 两种 UA 都 403。
  3. `diyhpl.us` 启用了 "go-away" JS 工作量证明挑战，直接返回 **HTTP 418**。
  4. Wayback CDX API 本轮多次出现 `Empty reply from server` / `522` 瞬时错误，需重试。

---

## A. 协作平台谱系

### A1. 邮件列表存档层

| 名称（系统） | 活跃年代 | 谁在用 | 今天状态 | 可检索性 / 批量导出 | 本轮证据 |
|---|---|---|---|---|---|
| **pipermail / Mailman**（lists.gnu.org） | 至 2026 仍在 | GNU 各项目、GCC、Guile、Emacs… | ✅ 200 | 月目录 `thread.html` + `msgNNNNN.html`；**批量 mbox 通道可用**：`/archive/mbox/<list>/`（最新 311–316 个月，最早均 2000-09）；站内搜索坏 | `lists.gnu.org/archive/html/` 200；`/archive/mbox/guile-user/` 200，316 个月 `2000-09`→`2026-12`；实测下载 `.../mbox/guile-user/2008-01` = 200、85,362 B、**纯文本 mbox（非 gzip）**、22 封；`bug-guile/2024-01/` 月目录**无 .txt.gz** |
| **lists.gnu.org 站内搜索（Namazu）** | — | 同上 | ❌ 坏的 | 全局索引缺失；按列表索引被 403 | `namazu.cgi?query=hashcash` → 200 但正文 `"References: [ (can't open the index) ] No document matching your query."`；`?query=guile&idxname=bug-guile` → **403 Forbidden** |
| **metzdowd `cryptography` pipermail** | 索引覆盖 2000-11 → 2026-12（279 条月行） | 密码学 / 密码政策邮件列表 | ✅ 200，但**早期月为断链** | **无站内搜索**；**有按月 gzip mbox 批量下载**（索引含 278 个 `.txt.gz` 链接） | 索引页 200（119,502 B）；`2001-03/thread.html` 200（3,212 B）为**最早可用月**；`2000-11`/`2000-12`/`2001-01`/`2001-02` 月页与 `2000-November.txt.gz` 全部 **404**；`2008-November.txt.gz` 200、53,636 B gzip、**68 封**；`1970-January/` 200 但只有 3 封错日期邮件（"Archived on: Sun Aug 7 18:23:17 EDT 2011"，Pipermail 0.09） |
| **MARC（marc.info）** | 含 1990 年代起 | 安全 / 内核 / 密码列表镜像 | ✅ 200 | **全档正文检索可用**（`?l=<list>&s=<term>&q=b`），分页 `r=1/2/3`，单封 **raw mbox 可下载**（`&q=mbox`，`text/plain`）；无日期区间过滤参数；无 JSON API；未见整档 tarball | 月行计数：`cypherpunks` **356 行，最早 1991-02**；`cryptography` **328 行，最早 1996-12**；`linux-kernel` **373 行，最早 1994-04**；`hashcash`/`bitcoin`/`p2p-hackers` 均 **0 行（该站无此列表）**；`?l=cypherpunks&r=1&b=199802&w=2` 200，显示 1998-02 = 468 封、1998-01 = 553 封 |
| **The Mail Archive（mail-archive.com）** | 2003-06 → 至今 | 大量列表镜像（含 metzdowd cryptography、cpunks） | ✅ 200 | 检索 `search?l=<list>&q=<term>` 服务端渲染，**可 curl**；表单无日期字段；未见整档导出 | `cryptography@metzdowd.com/msg00001.html` = **2003-06-06**（Bill Frantz）；`search?l=cryptography@metzdowd.com&q=bit+gold` 200 且返回 **2004-11-06** 命中（Hal Finney 线程）；`cypherpunks@cpunks.org/msg00001.html` = **2013-07-28** |
| **Gmane** | 2002 起（站点自述） | 数千邮件列表网关 | ⚠️ 域名 `gmane.org` ❌ 断连；**`gmane.io` 200，但只开放 NNTP** | **无网页检索**；只能 NNTP 取（`GROUP`/`HEAD`/`ARTICLE`）。**可脚本批量** | `gmane.io` 正文："Mailing list archive started in 2002. It currently only allows access to the archive via NNTP on news.gmane.io."；NNTP 握手 `200 news.gmane.io InterNetNews NNRP server INN 2.7.3 ready (posting ok)`；`LIST` = **38,220 组** |
| **Google Groups（Usenet + 群组）** | 1995 前 Usenet → 至今 | comp.*、alt.* | ✅ 200（页面），但 ❌ 正文/搜索不可 curl | 页面为 JS 应用；**旧 feed 路径已不返回 feed**；搜索页只在 HTML 里给空壳 | `groups.google.com/g/comp.lang.c%2B%2B` 200（141 KB / 959 KB 均为样式与骨架，无正文）；`/g/comp.lang.c++/search?q=hashcash` 正文为 `"No conversations matched your search"` 占位；`/group/comp.lang.c++/feed/rss_v2_0_msgs.xml` 返回 `text/html` 非 feed；`/forum/?_escaped_fragment_=` 只返回 "Redirecting to Google Groups" |
| **eZmlm / Majordomo**（软件本身，非存档服务） | 1990s–2000s | qmail 系、早期大列表 | ⚠️ 站点状态差 | 这两类系统的存档是**纯文本 mbox/摘要**，无统一全文检索设施 | `ezmlm.org` 实测为**自签证书**（curl 报 `self signed certificate`），urllib 取到 200/4,668 B；`majordomo.org` 200 但正文仅 **114 B**（空页）；`greatcircle.com/majordomo/` **502** |
| **P2P Research / p2p_research 列表**（pipermail 风格） | **2007-11 → 2011-05**（42 个月，41 个 `.txt.gz`） | P2P Foundation 社群（Michel Bauwens 等） | ❌ 原址 **404**；仅 Wayback 可读 | 见 B 节：Wayback 可取索引页、月 `thread.html`、月 **`.txt.gz` mbox** | 原址 `p2pfoundation.net/backups/p2p_research-archives/` → 301 到 https 后 **404 WordPress "Page not found"**；Wayback 2013-01-23 索引快照 200，页面自述 **"This list was deleted on 2011, this pages contains all its archives."**；实测 `2008-February.txt.gz` 经 Wayback 200、**209,796 B**，解压首封 `From: Athina Karatzogianni / Date: Fri, 1 Feb 2008` |
| **P2P-Foundation 列表（Mailman3 + HyperKitty，lists.ourproject.org）** | **2011-01 → 至今** | P2P Foundation | ✅ 200 | **有 REST API**（JSON）、**有整档 mbox.gz 导出**、有月视图 | API `.../hyperkitty/api/list/p2p-foundation@lists.ourproject.org/threads/?limit=5` 200，`count: 7450`；**2008 窗口实测为空**：`.../export/...-2008.mbox.gz?start=2008-01-01&end=2009-01-01` → 200 但 gzip 仅 **20 B，解压 0 字节、0 封**；`2011-01-01..2011-02-01` → **2,275,722 B，426 封** |
| **lists.p2pfoundation.net** | 至 2015 可见 | P2P Foundation 自有列表站 | ❌ **DNS 不解析**（`Could not resolve host`） | 只能 Wayback | CDX 首现 2015-03-09（**302**），2015-04-06 抓到 `static-sympa/css/style.css` → **Sympa** 系统 |
| **P2P Foundation 的 Ning 社群** | 2008 起 | P2P Foundation 社群 | ❌ 站方已下线 | Wayback 可用 | `p2pfoundation.ning.com` 正文：**"Network Offline — This social network has been taken offline by its owner"**；CDX 首现 **20080301235016** |
| **Google Group "p2p-research"** | 2008 有 4 条 | — | ✅ 页面 200 但近乎空组 | 页面可见 4 条，均为 2008-09 垃圾帖 | `groups.google.com/g/p2p-research` 正文 `"P2P Research 1–4 of 4"`，首条 `9/9/08` 为垃圾广告 |
| **Hashcash 邮件列表** | 2004–2012（Gmane 口径） | Adam Back 主持 | ⚠️ 宿主 freelists.org **403**（两种 UA 都被 Cloudflare 挡） | **可 NGmane NNTP 取**：`gmane.mail.spam.hashcash` | `hashcash.org/list/` 200 明示托管于 **freelists.org**（`hashcash-request@freelists.org`）；`freelists.org/list/hashcash` 与 `/archives/hashcash/` 均 **403 "Just a moment... Enable JavaScript"**；NNTP `GROUP gmane.mail.spam.hashcash` → `211 1013 1 1025`，首封 **Thu, 04 Mar 2004**（"hashcash list on Gmane"），末封 **Sun, 17 Jun 2012** |
| **P2P-hackers 列表** | 2006→2020（Gmane 口径） | P2P 研究者/工程师 | ⚠️ 仅 Gmane NNTP | `gmane.network.peer-to-peer.p2p-hackers` | `211 4041 1 4044`；首封 **Thu, 09 Mar 2006**，末封 **2020-08-25** |
| **lists.riseup.net `p2presearch`** | ? | ? | ⛔ 未验证 | — | `lists.riseup.net/www/info/p2presearch` 200 但只返回 Sympa 通用登录模板（"Please activate JavaScript"），**无法确认该列表是否存在** |

**A1 关键判读（事实层）**：
- 1990 年代的 `cypherpunks`、`cryptography` 邮件原文，**今天唯一有"全档正文检索 + 可 curl"的入口是 MARC**（1991-02 / 1996-12 起）。
- `metzdowd.com` 自己的 pipermail **只回溯到 2001-03**，且索引里 2000-11→2001-02 是**断链**（索引在、文件 404）。
- GNU 系列表的 mbox 批量通道**只到 2000-09**（三个抽样列表一致）。
- Gmane 从"网页+全文搜索"退化为**仅 NNTP**，但 38,220 个组仍在，`hashcash`、`cypherpunks(2013+)`、`p2p-foundation`、`p2p-hackers` 都能拉。
- P2P Foundation 这条线被**截成两段**：2007-11→2011-05 只在 Wayback；2011-01 起在 HyperKitty。中间与 2008 前的部分**整档在 Wayback 的 `.txt.gz` 里**。

---

### A2. 论坛 / BBS / 维基

| 名称 | 活跃年代 | 谁在用 | 今天状态 | 可检索性 / 批量 | 本轮证据 |
|---|---|---|---|---|---|
| **P2P Foundation Wiki** | **2006-06-30** 起（Main Page 最早修订）→ 至今 | P2P Foundation 社群 | ✅ 200，仍在跑 | **MediaWiki 1.43.11，`api.php` 可用**：全文检索（CirrusSearch）、按标题/修订取、可枚举 | `wiki.p2pfoundation.net/api.php?action=query&meta=siteinfo` 200：`"generator":"MediaWiki 1.43.11"`、`"wikiid":"p2pwiki"`；`Main Page` 最早修订 **2006-06-30T16:05:51Z（user MDilley）**；统计：`pages 46204 / articles 15524 / edits 152090 / users 2292 / activeusers 5`、含 `cirrussearch-article-words`；`list=search&srsearch=hashcash` → `totalhits 3`（Proof of Work / Bitcoin / Bitcoin - Discussion） |
| **P2P Foundation 主站 p2pfoundation.net** | 2006-02（Wayback 首现 `301`）→ 至今 | 同上 | ✅ 200，**WordPress 7.1.3** | 有 `/feed` RSS；**旧的存档目录已删** | `<meta name="generator" content="WordPress 7.1.3">`、52 处 `wp-content`；`/backups/p2p_research-archives/` → **404** |
| **P2P Foundation Wiki 的 Wayback 覆盖** | — | — | — | 域名级首现很晚 | `wiki.p2pfoundation.net` CDX **首现 2010-10-22**（2006–2008 区间 CDX 查询返回 `[]`）；CDX 总页数标记 `217`；但 **2006–2009 的维基内容以 `p2pfoundation.net/Wiki*` 路径被归档**（实测 2007-08-13 `WikiNode`、2008-08-27 `Wiki`、2008-08-29 `Wikileaks`、2008-11-19 `WikiIndex` 均 200） |
| **Slashdot** | 1997 起 → 至今 | 技术社区 | ✅ 200（curl UA），❌ 浏览器 UA 403 | **1998 年旧文章页今天仍可解析且评论为服务端渲染**（可 curl 抓）；**站内搜索被 403** | `slashdot.org/article.pl?sid=98/04/14/213641` → 200 重定向到 `news.slashdot.org/story/98/04/14/213641/jared-diamond-wins-pulitzer-prize`；`sid=98/09/14/1949212` → 200 `"Slashdot Gets Hacked"`，HTML 内含 `class="comments commentcnt-1353401"`、`commentwrap`、`commentBox`；旧式 `article.pl?sid=980724/0020236&mode=archive` → **404**（重定向到 `firehose.pl?op=view&id=` 空 id）；`slashdot.org/search.pl?query=hashcash&op=Search` → **403 nginx** |
| **Kuro5hin** | 2000–2012 前后 | 技术/政治写作者 | ❌ 死 | 仅 Wayback | 活站 200 但正文为 Gandi 停放页：`"kuro5hin.org is unavailable"`；Wayback 最近快照 **2026-12-19** 也是同一停放页 |
| **Advogato** | 1999 起 | 自由软件开发者日记 | ⚠️ 域名在，但**已把访客 302 到 Wayback** | Wayback 可用 | `https://www.advogato.org/` → **`302 Location: https://web.archive.org/web/20170715120119/http://advogato.org/`**；且 TLS 证书**已过期**（curl 报 code 60）；绕证书取回 200/17,904 B 为 Wayback 回放页 |
| **Everything2** | 1999 起 → 至今 | 写作社区 | ✅ 200 | 站内搜索（`/title/{term}` 路由，页面声明 `SearchAction`）、`/node/ticker/New+Writeups+Atom+Feed` | `everything2.com` 200/8,428 B，JSON-LD 含 `urlTemplate: https://everything2.com/title/{search_term_string}` |

---

### A3. 代码托管 forge

| 名称 | 活跃年代 | 谁在用 | 今天状态 | 可检索性 / 批量 | 本轮证据 |
|---|---|---|---|---|---|
| **SourceForge** | 1999 起 → 至今 | 大量 2000 年代 C++/C 项目 | ✅ 200（**需 `curl/8.7.1` UA**；浏览器 UA 403） | **REST API** `/rest/p/<proj>`（含 `creation_date`、`tools` 列表）；**旧 `group_id=` URL 仍可解析**；代码浏览、mailman 存档页、下载 CDN 均通 | `sourceforge.net/projects/mixmaster/` 200；**旧式 URL 实测**：`/project/showfiles.php?group_id=37891` → 200→`/projects/mixmaster/files/`；`/mail/?group_id=37891` → 200→`/p/mixmaster/mailman/`；`/tracker/?group_id=37891&atid=423727` → 200→`/p/mixmaster/bugs/`；REST `gnuplot` → `creation_date 2000-01-31`、`tools` 含 **`cvs`、`git`、`mailman`、`files-sf`**；`downloads.sourceforge.net/project/sevenzip/7-Zip/9.20/7z920.exe` 200（1,110,476 B） |
| **Mixmaster 的 SourceForge 项目站** | 2000 年代 | Type II remailer 社区 | ✅ 200（**仍保有 2000 年代版面**） | 页面仍指向 `sourceforge.net/mail/?group_id=37891`、`viewcvs`、`svn.debian.org/wsvn/pkg-mixmaster` | `mixmaster.sourceforge.net` 200/9,087 B，正文含 "Lists / Source (via http/svn) / Source (via viewcvs)" |
| **Gna!** | 1999?–2016? | GNU 系项目 | ❌ 域名**不再解析**；且域名已被**他用** | 无官方归档入口（未验证到） | `gna.org` → `Could not resolve host`；Wayback 最近快照 **2024-11-02** 显示的是 **Forgejo / forgefriends 实例**首页（"forgefriends instance … Forgejo is confirmed to run on libre operating systems"），**不是原 Gna!** |
| **Savannah（gnu.org / nongnu.org）** | 2000 起 → 至今 | GNU 与非 GNU 项目 | ⛔ **本环境不可直连**；Wayback 证明在运行 | 未测（本环境连不上） | `savannah.gnu.org`、`savannah.nongnu.org` DNS 解析到 209.51.188.113，但 TCP/TLS `SSL_ERROR_SYSCALL`（80/443、TLS1.2 + http1.1 均失败）；`www.gnu.org` 403；`lists.gnu.org` 200；Wayback `savannah.nongnu.org` 最近快照 **20261220**（200）；`savannah.gnu.org` 2025-02-02 快照 200，正文为正常 Savannah 页 |
| **Alioth（Debian）** | –2018 | Debian 打包与上游协作 | ❌ 域名不解析；**但有官方归档** | **`alioth-archive.debian.org` 仍逐目录开放下载**（含按 VCS 分类的 dump） | `alioth.debian.org` → `Could not resolve host`；Wayback 最近快照 **2018-05-07**（FusionForge，正文提到 "CVS and Subversion"）；归档站 200，目录 `bzr/ cvs/ darcs/ git/ hg/ releases/ svn/`，Apache 列表页时间戳 2018-05/2018-07 |
| **BerliOS** | 2000–2012/2014 | 欧洲开源项目 | ❌ forge 已停；域名被他用 | 只剩纪念页；**未验证到整档镜像** | `developer.berlios.de` Wayback 最近快照 **2026-03-11**，正文：**"BerliOS Developer was a free service to Open Source developers offering easy access to … CVS/SVN/Mercurial/GIT, mailing lists, bug tracking…"**（"this page will be updated soon"）；`berlios.de` 根域 200/19,389 B 现为不相关德语 SEO 博客（`dateModified 2026-12-17`） |
| **Tigris.org** | –2015/2020 | Subversion 等 | ❌ 本环境 TLS 失败 | Wayback 最近快照 2020-07-02；单页抓取本轮偶发 `Empty reply` | Waybest 快照正文为标准 Tigris 首页（CollabNet Enterprise Edition）；CDX `from=2016` 有快照，2020-07 后无 |
| **java.net / dev.java.net** | –2016/2017 | Java 社区 | ❌ 本环境 TLS 失败 | Wayback：`java.net` 2016 有快照、`dev.java.net` 2016 有快照；2017 起 CDX 未再查到（本轮 CDX 有瞬时故障，故标未完全验证） | `java.net` 最近 availability 快照 **2015-10-29**（正文有 2012 维护公告）；`from=2016` 返回 20160101/20160201/20160301 三行；`from=2017`~`2024` 查询本轮遇到 `Empty reply` |
| **Google Code** | 2005–2016 | 大量小项目 | ✅ archive 站点 200（**需 JS**），**对象存储层可直接 curl** | **按项目名直取**：`project.json`、`downloads-page-N.json`、`issues-page-N.json`、`downloads/v2` 原件、`source-archive.zip` | `code.google.com/archive/` 200，正文 "The Google Code Archive requires JavaScript to be enabled"；`storage.googleapis.com/google-code-archive/v2/code.google.com/google-gson/project.json` 200（2,700 B，键 `creationTime/repoType/subrepos/movedTo/license/…`）；`.../downloads-page-1.json` 200（20 条，含 `sha1Checksum`/`fileSize`/`releaseDate`）；`.../issues-page-1.json` 200；`.../google-code-archive-downloads/v2/code.google.com/google-gson/google-gson-2.2.4-release.zip` 200、**572,371 B（与 fileSize 完全一致）**；`.../google-code-archive-source/v2/.../source-archive.zip` 200、**39,624,294 B**；**桶列举 401**（`Anonymous caller does not have storage.objects.list access`）；`people-page-1.json`、`commit-page-1.json` 403 |
| **CodePlex** | 2006–2017 | .NET 项目 | ⚠️ archive 站点**加了一层自述的基本认证** | 加 `-u codeplex:microsoft` 后可检索、可取项目页 | `www.codeplexarchive.org/` → **401**，页面自述："the site now requires a basic authentication. Please use **codeplex** and **microsoft** as credentials"；带认证后首页 200（52,770 B，含搜索框与标签树）、`/project/ajaxcontroltoolkit` 200 |
| **Launchpad** | 2004 起 → 至今 | Ubuntu / bzr 项目 | ⚠️ 本环境 403（`403 Forbidden`，199 B） | 未测通 | ⛔ 未验证（被 403，未进一步取证） |
| **GitHub** | **2008-04 起** | — | ✅ 200 / API 200 | REST API 可取 `created_at` 等 | `api.github.com/repos/rails/rails` 200：`created_at 2008-04-11T02:19:47Z`；`google/gson` `created_at 2015-03-19`（为迁移后仓库） |
| **Bitbucket** | 2008 起 | — | ✅ 200（1,141,489 B） | 未细测 | `bitbucket.org` 200 |
| **Freecode / Freshmeat** | 1997（Freshmeat）→2014-06-18 停更 | 几乎所有 2000 年代项目公告 | ❌ Cloudflare 403（两域名）；Wayback 可见停更公告 | Wayback 可读；无 API 实测 | `freshmeat.net`、`freecode.com` 均 **403 "Just a moment..."**；两域名 Wayback 最近快照（**2022-10-01 / 2022-09-26**）正文相同且含横幅 **"Effective 2014-06-18 Freecode is no longer being updated (content may be stale)."** |
| **KDE cgit** | –2020 | KDE | ❌ `cgit.kde.org` **DNS 不解析** | — | `Could not resolve host`；Wayback 最近快照 **2020-05-06** |
| **GNOME gitweb** | –2021 前后 | GNOME | ⚠️ `git.gnome.org` → **406**（空体） | — | 实测 406 |
| **git.kernel.org（cgit）** | 2005 起 | 内核 | ✅ 200 | cgit 网页 | `git.kernel.org/` 200/7,404 B |

---

### A4. 版本控制习惯（可核查来源）

**最强的一组可核查数据点：Debian Alioth 官方归档站按 VCS 分类的 dump 目录（今日仍开放，目录列表时间戳 2018 年）**

| VCS 目录 | 条目数（本轮实测计数） | 形态 |
|---|---|---|
| `svn/` | **545** | 545 个 `.tar.xz` |
| `cvs/` | **471** | 471 个 `.tar.xz` |
| `git/` | **496** | 496 个目录 |
| `bzr/` | **54** | 54 个 `.tar.xz` |
| `hg/` | **25** | 25 个 `.tar.xz`（另有 1 个目录） |
| `darcs/` | **5** | 5 个 `.tar.xz` |
| `releases/` | — | 独立目录 |

> 口径说明：这是 **2018 年 Debian Alioth 的静态归档计数**，不是 2008 年快照，也不是全行业比例；`git/` 为目录、其余多为 `.tar.xz`，两种 entry 语义不同，只能作量级对比。证据：`alioth-archive.debian.org/{svn,cvs,git,bzr,hg,darcs}/` 均返回 200 的 Apache 目录页。

**SourceForge 侧**：REST API 显示项目同时挂有 `cvs` 与 `git` 工具（gnuplot，`creation_date 2000-01-31`）→ 说明该平台在 2000 年代确实以 CVS/SVN 为主线、后加 git。

**各 VCS 工具"公开网络出现时间"（以 Wayback 首次抓取为代理指标，⛔ 非严格发布日）**

| 工具 | Wayback 首次抓取 | 实测 |
|---|---|---|
| BitKeeper | 1999-04-27 | `bitkeeper.com` |
| Arch | 2003-09-02 | `gnuarch.org` |
| darcs | 2004-11-12 | `darcs.net` |
| **Mercurial** | **2005-04-28** | `selenic.com/mercurial` |
| **git** | **2005-08-11** | `git.or.cz` |
| Bazaar | 2006-02-25 | `bazaar-vcs.org` |
| Monotone | 2007-02-19 | `monotone.ca` |
| git-scm.com | 2008-08-21 | `git-scm.com` |

> 说明：以"域名首次被抓取时间"为代理，能佐证 2005 年前后分布式 VCS 兴起、2008 年时 CVS/SVN 与 git 并存；**不能**当作发布日。Alioth 也是 2005 年才上线的服务。

---

### A5. 发布 / 公告 / Usenet / 会议

| 渠道 | 今天状态 | 可检索性 | 本轮证据 |
|---|---|---|---|
| **Freshmeat / Freecode 项目公告** | 停更（2014-06-18） | 线上 403；Wayback 可读 | 见 A3 行 |
| **SourceForge 项目邮件/列表存档页** | ✅ 200 | `sourceforge.net/p/<proj>/mailman/` 200（例：gnuplot 54,154 B、mixmaster 53,549 B）；旧 `mail/?group_id=` 会 301→该路径 | 实测同上 |
| **Usenet（Internet Archive，giganews 采集）** | ✅ 200 | **可批量下 `.mbox.gz` + `.mbox.csv.gz`**；collection `usenet` **79,449 项**；`comp.*` 前缀 **164 项**；`usenet-comp.arch` 含 22 个 mbox | `advancedsearch q=collection:usenet` → `numFound 79449`；`usenet-comp.arch` metadata 200（49 文件 / 22 mbox，如 `comp.arch.20140608.mbox.gz` 166 MB）；**单文件覆盖不一致**：`comp.arch.20141008.mbox.gz` = 200、1,007,154 B、579 封、日期 **2014-09-07→2014-10-07**；而 `comp.dcom.cabling.20140307.mbox.gz` = 200、14,659,611 B、**8,306 封**，年份分布 **1995:12, 1996:8, 2000:1, 2003:1227, 2004:1795, 2005:1400, 2006:1039, 2007:497, 2008:209, 2009:1303, 2010:658, 2011:79, 2012:22, 2013:33, 2014:9** |
| **Usenet（Google Groups 侧）** | ✅ 页面 200 | ❌ 正文与检索均需 JS | 见 A1 行 |
| **会议/论文：IACR Cryptology ePrint Archive** | ✅ 200 | **服务端渲染检索可用**；按年浏览 | `eprint.iacr.org/1996/` 200（"All papers in 1996"）；`/search?q=bitcoin` 200 且返回 `/2025/107` 等 10+ 条；**`/search?q=hashcash` → 页面显示 "No results"**（原样记录） |
| **IACR / FC 会议站 ifca.ai** | ✅ 200 | — | `ifca.ai/` 200/9,060 B |
| **USENIX** | ✅ 200 | — | `usenix.org` 200/27,441 B |
| **MARC `linux-kernel`** | ✅ 200 | 全档正文检索，最早 **1994-04**（373 个月） | 见 A1 行 |

---

### A6. 加密与匿名通信社区的特殊渠道 + 电子现金讨论落点

| 对象 | 活跃年代 | 今天状态 | 可检索性 / 批量 | 本轮证据 |
|---|---|---|---|---|
| **cypherpunks 列表（1990s 原列表）** | **1991-02 起**（MARC 最老月） | ✅ 通过 MARC 可达 | **MARC 全档正文检索**（最早命中回到 1998/2001 等） | `marc.info/?l=cypherpunks` 356 月行，最老 `1991-02`（3 封）、`1992-09`（19）、`1992-10`（256）、`1992-11`（411）、`1993-01`（340）；`s=b-money&q=b` 返回 2023→2001 的命中列表；`?l=cypherpunks&r=1&b=199802&w=2` 200：1998-02 = **468 封** |
| **cypherpunks 年度合并纯文本（GitHub 镜像）** | 1992–1998 各 1 文件 | ✅ GitHub API 200 | **可直接 raw 下载，体量最大** | `api.github.com/repos/Famicoman/cypherpunks-mailing-list-archives`：`created_at 2016-10-18`、`pushed_at 2026-11-11`、`size 264373`（≈264 MB）；目录 `cryptome.org/` 实测含 `cyp-1992.txt` 2,254,089 B、`cyp-1993.txt` 21,564,267、`cyp-1994.txt` 34,176,952、`cyp-1995.txt` 29,133,386、`cyp-1996.txt` 61,664,183、`cyp-1997.txt` 59,523,642、`cyp-1998.txt` 31,488,001；另有目录 `cypherpunks.venona.com/`（含 `date/`、`robots.txt`） |
| **cypherpunks.venona.com** | 存档自述 "1992-2000"（页面写于 2003-03） | ❌ 活站 **522**（Cloudflare "Connection timed out"） | Wayback 有 200 快照（最早 2000-03-03） | 活站 200/522 = 7,274 B `venona.com \| 522: Connection timed out`；Wayback `2016id_/http://cypherpunks.venona.com/` 200/1,544 B，正文：**"Welcome to the Cypherpunks Archives hosted at VENONA Secure Solutions … the archive is currently out of date (it is 1992-2000); … (as of March 2003)"**；CDX `filter=statuscode:200` 存在大量快照 |
| **现代 cypherpunks（cpunks）** | 2013-07 起 | ❌ `lists.cpunks.org` 本环境 TLS 失败 | 有 3 条替代通道：**MARC `l=cypherpunks`（持续到 2026-12）**、**Gmane NNTP `gmane.comp.security.cypherpunks`（73,958 封，2013-07-28→2026-12-22）**、**The Mail Archive `cypherpunks@cpunks.org`（2013-07-28 起）** | NNTP `211 73958 1 75981`，首封 `Sun, 28 Jul 2013 17:16:29 -0400`（"Stronghold, revisited"），末封 `Tue, 22 Dec 2026` |
| **cryptography@metzdowd.com** | 1996-12（MARC）→ 至今 | ✅ 三处都在 | MARC（全档正文检索）/ mail-archive（2003-06 起检索）/ 自家 pipermail（2001-03 起，按月 mbox.gz） | 见 A1 各行 |
| **b-money（Wei Dai）** | 1998 文本 | ✅ 200 | 纯文本直取 | `www.weidai.com/bmoney.txt` 200、8,312 B、`text/plain; charset=UTF-8` |
| **bit gold（Nick Szabo）** | 博文 | ✅ 200 | 单页 | `unenumerated.blogspot.com/2005/12/bit-gold.html` 200/108,949 B；**页面显示日期为 `Saturday, December 27, 2008`（与 URL 的 `2005/12` 不一致，此处按页面原样记录）** |
| **Hashcash** | 1997 论文/2000s 系统 | ✅ 200 | 站点 + Gmane 列表 | `hashcash.org` 200/7,054 B（导航含 `list/`、`papers/`、`mail/`）；`hashcash.org/papers/hashcash.pdf` 在导航中出现；列表在 freelists（403），Gmane 有 2004–2012 |
| **Mixminion（Type III remailer）** | 2002–2010s | ✅ 200，但**页面自述已停更** | 单页/文档 | `mixminion.net` 200/25,677 B，正文：**"Note: Mixminion is not under active development, and probably will not work if you try to use it."** |
| **Mixmaster（Type II remailer）** | 1990s–2000s | ✅ 站点 200（SF 托管） | 见 A3 | `mixmaster.sourceforge.net` 200；`sourceforge.net/projects/mixmaster/` 200 |
| **nym.alias.net** | 1990s–2000s | ❌ 本环境连不上（`EOF`） | 未在 Wayback 侧进一步取证 | ⛔ 未验证（仅记录连接失败形式） |

---

## B. 今天仍可检索的存档：可执行检索入口

> 每条：入口 URL / 参数 / 是否需鉴权 / 速率限制 / 全文或正则 / 日期过滤 / 批量导出。速率限制凡未触发的一律写"未触发/未测"，不臆测。

### B1. MARC（marc.info）——1990s `cypherpunks` / `cryptography` / `linux-kernel` 唯一可 curl 全档检索入口

- **列表首页**：`https://marc.info/?l=<list>`（实测 `cypherpunks`、`cryptography`、`linux-kernel` 均 200；`hashcash`、`bitcoin`、`p2p-hackers` 无此列表）
- **按月浏览**：`https://marc.info/?l=<list>&r=1&b=<YYYYMM>&w=2`（实测 `b=199802` → 1998-02 窗口，468 封）
- **正文检索**：`https://marc.info/?l=<list>&w=2&r=1&s=<term>&q=b`（`q` 取值：`l`=list、`t`=?、`a`=author、`b`=body；表单在 `/` 首页 HTML 中实测到 `name="q" value="l|t|a"`，列表页还有 `b`）
  - **全文**：是（正文子串匹配）。**正则**：未见。**日期区间过滤**：**不支持**（实测传 `&b=1996&a=2000` 无效果，仍返回全档命中）
  - **分页**：`&r=1`、`&r=2`、`&r=3`…（从结果页 HTML 的链接实测得出）
- **单封原文（类 mbox）**：`https://marc.info/?l=<list>&m=<message-id>&q=mbox` → 实测 200、`text/plain`、1,732 B，含 `X-MARC-Message:` 头，正文为 base64 块
- **鉴权**：无需。**速率限制**：本轮未触发（几十次请求均 200）。**整档 tarball**：**未发现**。

### B2. Wayback Machine（死站的唯一通道）

- **可用性探测**：`http://archive.org/wayback/available?url=<host>&timestamp=20261222` → 返回 `closest.timestamp`
- **列快照（CDX）**：
  ```bash
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>&output=json&limit=5&collapse=timestamp:6"
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>*&output=json&filter=statuscode:200&limit=5"
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>&output=json&from=2006&to=2008"
  curl -s "http://web.archive.org/cdx/search/cdx?url=<host>*&output=json&showNumPages=true"
  ```
  - 实测结果：`p2pfoundation.ning.com` 首现 `20080301235016`；`wiki.p2pfoundation.net` 首现 `20101022133606`（`from=2006&to=2008` → `[]`）；`p2pfoundation.net/backups/p2p_research-archives/` 有 `20130123130726`（200）与 `2007-December.txt.gz`（`20140822022336`）；`wiki.p2pfoundation.net*` → `showNumPages=true` 返回 `217`（这是 CDX 的结果页数，不是条目数）；`cypherpunks.venona.com` 最早 200 快照 `20000303033120`；`gna.org` 首现 `20241102000637`
- **取原文**：`http://web.archive.org/web/<ts>id_/<原始URL>`（`id_` 表示不注入 Wayback 工具栏，返回原始字节）
  - 实测：`.../2014id_/http://p2pfoundation.net/backups/p2p_research-archives/2008-February.txt.gz` → 200、`application/x-gzip`、**209,796 B**，解压得到真实 2008-02 邮件；`.../2008-February/thread.html` 200/29,707 B
- **鉴权**：无需。**速率/稳定性**：本轮**多次**出现 `Empty reply from server` 与 `http=522`，需重试；未见 429。
- **注意**：Wayback 可能只存到错误页。实测 `web/2026id_/https://cypherpunks.venona.com/` 返回的是 16 字节 `error code: 522`（存档时该站已 522）；换 2016 年份（`200` 状态快照）才拿到真实首页。

### B3. 邮件列表 / 邮件存档

| 入口 | 可执行形式 | 全文 | 日期过滤 | 批量 | 实测 |
|---|---|---|---|---|---|
| **lists.gnu.org 索引 + mbox** | `GET https://lists.gnu.org/archive/mbox/<list>/` → 列 `YYYY-MM`；再 `GET .../mbox/<list>/<YYYY-MM>` | ❌（namazu 坏） | 靠目录名 | ✅ 逐月 mbox（**纯文本，非 gz**） | `.../mbox/guile-user/` 200，316 个月，`2000-09`→`2026-12`；`.../mbox/guile-user/2008-01` 200、85,362 B、22 封 |
| **lists.gnu.org 站内搜索** | `GET /archive/cgi-bin/namazu.cgi?query=<term>` | ❌ | — | — | 全局：`can't open the index`；按列表：**403** |
| **metzdowd pipermail** | `GET https://www.metzdowd.com/pipermail/cryptography/`（索引）→ 月 `thread.html` / `YYYY-Month.txt.gz` | ❌ 无站内搜索 | 按月 | ✅ 月 gzip mbox | `2008-November.txt.gz` 200、53,636 B gzip、**68 封**；最早可用 `2001-March` |
| **The Mail Archive 检索** | `GET https://www.mail-archive.com/search?l=<list>&q=<term>` | ✅ 服务端 | ❌ 表单无日期字段 | ❌ 未见整档导出 | `l=cryptography@metzdowd.com&q=bit+gold` 200，返回 2004-11 命中；列表最早 `msg00001.html` = 2003-06-06 |
| **The Mail Archive 单封** | `GET https://www.mail-archive.com/<list>/msg<NNNNN>.html` | — | `msg` 序号递增=时间递增 | — | 实测 `msg00001.html` 200 |
| **Gmane（仅 NNTP）** | `nc news.gmane.io 119` → `LIST`（38,220 组）、`GROUP gmane.mail.spam.hashcash`（`211 1013 1 1025`）、`HEAD <n>` / `ARTICLE <n>` | ❌（无网页搜索） | ❌ 无区间检索；需按 `high/low` 逐条/范围抓 | ✅ 可用 `XOVER`/`OVER` 或逐条 `ARTICLE` 脚本化 | 见 A1/A6；首末封日期用 `HEAD` 实测 |
| **P2P-Foundation（HyperKitty REST）** | `GET .../hyperkitty/api/list/p2p-foundation@lists.ourproject.org/threads/?limit=5` | ⚠️ API 未见 `query` 参数（本轮未测出可用检索） | ❌ 实测 `date_from`/`date_to`/`since` 全部被忽略（`count` 恒为 7450） | ✅ mbox.gz：`.../export/<list>.mbox.gz?start=<ISO>&end=<ISO>` 与整档 `.../export/<list>.mbox.gz` | 200；`count 7450`；2008 窗口导出 **0 字节**；2011-01 窗口 426 封、2,275,722 B |
| **Hashcash 列表** | 只能 Gmane NNTP（`gmane.mail.spam.hashcash`）；freelists.org **403** | — | — | — | 见 A1 |
| **cypherpunks 年度文本** | `raw.githubusercontent.com/Famicoman/cypherpunks-mailing-list-archives/master/cryptome.org/cyp-<YYYY>.txt`（经 GitHub API 确认存在与大小）；`git clone` 亦可 | ✅ 本地 grep/正则最强 | ❌ | ✅ 197MB 级 | GitHub API 200，见 A6 文件大小清单 |
| **SourceForge 列表存档** | `GET https://sourceforge.net/p/<proj>/mailman/` | 站内未测出搜索 | — | 未测 | 200（gnuplot 54,154 B、mixmaster 53,549 B） |

### B4. Google Code Archive（2016 关站，但对象存储仍可取）

- **元数据**：`https://storage.googleapis.com/google-code-archive/v2/code.google.com/<project>/project.json` → 200（实测 `google-gson`，2,700 B）
- **下载清单**：`.../v2/code.google.com/<project>/downloads-page-<N>.json` → 200（第一页 20 条，含 `filename/summary/fileSize/sha1Checksum/uploadDate/releaseDate/stars`；`pageNumber/totalPages` 可翻页）
- **issue 清单**：`.../v2/code.google.com/<project>/issues-page-1.json` → 200（16 KB 级）
- **原件下载**：`https://storage.googleapis.com/google-code-archive-downloads/v2/code.google.com/<project>/<filename>` → 200，**字节数与 `fileSize` 一致**（实测 572,371 B）
- **源码包**：`https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/<project>/source-archive.zip` → 200、**39,624,294 B**
- **不可用**：桶列举 `storage/v1/b/google-code-archive-downloads/o` → **401**（`storage.objects.list` 被拒）→ **只能按已知项目名直取，无法枚举**；`people-page-1.json`、`commit-page-1.json` → 403；网页 `/archive/` 需 JS
- **鉴权**：无需；速率未触发。

### B5. Debian Alioth 归档（死 forge 但内容完整可下载）

- `GET https://alioth-archive.debian.org/<vcs>/` → 200 目录列表（`bzr cvs darcs git hg releases svn`）
- 逐文件 `GET https://alioth-archive.debian.org/<vcs>/<repo>.tar.xz`（或 `git/<repo>/`）
- 全文检索：无；日期过滤：无；批量：可用 wget 镜像式抓取。实测计数见 A4。

### B6. CodePlex Archive

- `GET http://www.codeplexarchive.org/` → **401**（页面自述需 basic auth）
- `GET -u codeplex:microsoft http://www.codeplexarchive.org/` → 200；项目页 `.../project/<name>` → 200
- 全文检索：站点自带搜索框（需 auth）；未有 API 实测。

### B7. Slashdot（旧文章 + 评论可 curl，搜索不行）

- **旧文章**：用 Wayback CDX 找到真实旧 URL，再直接 `GET` 活站。实测：`https://news.slashdot.org/story/98/04/14/213641/jared-diamond-wins-pulitzer-prize` 200；`https://slashdot.org/story/98/09/14/1949212/slashdot-gets-hacked` 200 且评论为服务端 HTML
- **旧式 `article.pl?sid=YY/MM/DD/…` 部分仍会 301 到新路径；`mode=archive` 变体 404**
- **站内搜索**：`slashdot.org/search.pl?...` → **403**（nginx）→ 只能靠外部搜索引擎或 Wayback
- **UA 注意**：必须用非浏览器 UA（本轮 `curl/8.7.1` 通过）。

### B8. 其他并存的检索入口（本轮均 200）

- P2P Foundation Wiki：`https://wiki.p2pfoundation.net/api.php`
  - 全文检索：`?action=query&list=search&srsearch=<term>&srlimit=5&format=json`（实测 `hashcash` → 3 命中）
  - 站点信息：`?action=query&meta=siteinfo&siprop=statistics&format=json`
  - 修订：`?action=query&prop=revisions&titles=<Page>&rvlimit=1&rvdir=newer`（实测得 2006-06-30 首版）
  - 无鉴权、无速率问题、支持按时间戳取修订。
- IACR ePrint：`https://eprint.iacr.org/search?q=<term>`（实测 `bitcoin` 有结果、`hashcash` 返回 "No results"）；按年：`https://eprint.iacr.org/<YYYY>/`（1996 页 200）。
- Internet Archive：`https://archive.org/advancedsearch.php?q=collection%3Ausenet&output=json&rows=N` + `https://archive.org/metadata/<identifier>` + `https://archive.org/download/<identifier>/<file>.mbox.gz`（实测 200/206 可取）。

---

## C. 已经死掉、且今天无法检索（或只剩局部）的存档清单

| 对象 | 死法（实测证据） | 今天的可检索性 / 缺口 |
|---|---|---|
| **Kuro5hin（kuro5hin.org）** | 域名被 Gandi 停放：活站正文 `kuro5hin.org is unavailable`；Wayback 最近快照 2026-12-19 同为停放页 | 只能 Wayback 逐页回放；**无官方整档、无 API** |
| **Gna!（gna.org）** | DNS 不再解析；Wayback 2024-11-02 显示该域名已被换成 Forgejo/forgefriends 实例首页 | 原 Gna! 站点内容**不在该域名下**；本轮**未找到**其官方归档/镜像（缺口） |
| **Alioth（alioth.debian.org）** | DNS 不再解析；Wayback 最近 2018-05-07 | **部分可检索**：`alioth-archive.debian.org` 仍开放按 VCS 的 dump。缺口：无全文检索，需知道仓库名 |
| **BerliOS** | `developer.berlios.de` 只剩一行纪念文字（Wayback 2026-03-11）；根域 `berlios.de` 被不相干的德语 SEO 博客占用 | **未验证到官方整档镜像**（缺口）；只能 Wayback 逐页 |
| **Tigris.org** | 本环境 TCP/TLS 失败；Wayback 最近 2020-07-02 | 只能 Wayback；本轮抓单页时遇 `Empty reply`，取用不稳定。**无官方整档实测到**（缺口） |
| **java.net / dev.java.net** | 本环境 TCP/TLS 失败；Wayback 2016 有快照，2017+ CDX 未查到（且本轮 CDX 有瞬时错误） | 只能 Wayback；**缺口：旧 forge 项目页/版本库是否完整归档未验证** |
| **Freecode / Freshmeat** | 两域名均 Cloudflare 403；Wayback 2022-09/10 快照显示停更公告（2014-06-18） | **只能 Wayback**；作为"2000 年代项目发布公告"的总索引，今天无法在线检索 |
| **lists.p2pfoundation.net** | DNS 不解析 | 只能 Wayback（2015 起 captured，Sympa） |
| **p2pfoundation.ning.com** | 站方 "Network Offline… taken offline by its owner" | 只能 Wayback（2008-03-01 起） |
| **p2p_research 列表原存档路径** | `p2pfoundation.net/backups/p2p_research-archives/` → 404 | **只能 Wayback**；好在月 `.txt.gz` 与月 HTML 都被存下（实测可取） |
| **cypherpunks.venona.com** | 活站 522（Cloudflare 源站超时） | Wayback 有 200 快照（2000-03-03 起）**但部分快照存的是 522 错误页**；另有 GitHub 年度合并文本 |
| **lists.cpunks.org** | 本环境 TLS 握手失败 | 存档另有三条活跃通道（MARC / Gmane NNTP / The Mail Archive，均 2013-07 起） |
| **ezmlm.org / majordomo.org / greatcircle.com** | 自签证书（curl 60）/ 空页 114 B / 502 | 这两个是**软件站而非存档库**；同类存档按定义是分散的纯文本 mbox，无统一检索 |
| **nym.alias.net** | 本环境 `EOF` | ⛔ 未进一步取证 |
| **Google Groups 的 Usenet 检索层** | 页面 200 但纯 JS；旧 feed 失效；搜索页只给空壳 HTML | **可编程检索/批量导出不可行**（内容层在，但只有浏览器可用） |
| **Gmane 的网页检索层** | `gmane.org` 断连；`gmane.io` 自述"只开放 NNTP" | 数据在（38,220 组），但**必须写 NNTP 客户端**；无 HTTP 检索 |

---

## D. 可检索性总表

| 服务 / 存档 | 是否可 curl 探测 | 有无 API | 有无全文检索 | 是否覆盖 2008 年前 | 本轮实测程度 |
|---|---|---|---|---|---|
| MARC（cypherpunks/cryptography/linux-kernel） | ✅ 200 | ❌ 无（HTML 参数式） | ✅ 全档正文（子串，无正则） | ✅ cypherpunks 1991-02 / cryptography 1996-12 / linux-kernel 1994-04 | **实测通过** |
| The Mail Archive | ✅ 200 | ❌ | ✅（`search?l=&q=`） | ✅ cryptography@metzdowd 2003-06 起；❌ cpunks 仅 2013+ | **实测通过** |
| metzdowd pipermail | ✅ 200 | ❌ | ❌ 无站内搜索 | ⚠️ 仅 2001-03 起；2000-11~2001-02 **断链 404** | **实测通过（含断链证据）** |
| lists.gnu.org pipermail | ✅ 200 | ❌ | ❌ namazu 坏 / 按列表 403 | ✅ mbox 自 2000-09 起 | **实测通过** |
| lists.gnu.org mbox 批量 | ✅ 200 | ❌ | — | ✅ 2000-09 起（测试 2008-01 可取） | **实测通过** |
| Gmane | ⚠️ 域名 200，数据仅 NNTP | ❌ | ❌ | ⚠️ 视列表：hashcash 2004-03 起✅、cpunks 2013 起❌、p2p-hackers 2006 起✅、p2p-foundation 2012 起❌ | **实测通过（NNTP）** |
| Google Groups / Usenet(Google) | ⚠️ 页面 200，正文不可取 | ❌ | ⛔ 未测通（页面空壳） | 页面存在但不可抓 | **实测受限** |
| Internet Archive `usenet`（giganews） | ✅ 200 | ✅ advancedsearch/metadata/download | ❌（只有文件级） | ✅ 部分文件含 1995–2007（cabling 文件 1995–2014）；⚠️ 覆盖按文件不同（comp.arch 文件仅 2014-09~10） | **实测通过（含覆盖差异证据）** |
| P2P-Foundation HyperKitty（ourproject） | ✅ 200 | ✅ REST（JSON） | ⚠️ 未见可用 query 参数 | ❌ 2008 窗口 **0 字节**；2011-01 起才有 | **实测通过（含空窗口证据）** |
| p2p_research 2007–2011（pipermail） | ❌ 活站 404 | ❌ | ❌ | ✅ 2007-11→2011-05 | **实测通过（仅 Wayback 可取）** |
| P2P Wiki（MediaWiki） | ✅ 200 | ✅ `api.php`（含 search/revisions） | ✅ CirrusSearch | ✅ 首版 2006-06-30 | **实测通过** |
| p2pfoundation.net（WordPress） | ✅ 200 | ❌ | ⛔ 未测 | 站 2006 起 | **实测通过** |
| p2pfoundation.ning.com | ❌ 站方下线 | — | — | 2008-03 起有快照 | **实测（离线页 200）** |
| lists.p2pfoundation.net | ❌ DNS 无解析 | — | — | 2015 起快照 | **实测** |
| Slashdot | ✅ 200（curl UA） | ❌ | ❌ `search.pl` 403 | ✅ 1998 文章页 200 + 评论服务端渲染 | **实测通过** |
| Kuro5hin | ❌ 停放页 | — | — | Wayback 2026-12 快照 | **实测** |
| Advogato | ⚠️ 302→Wayback；TLS 过期 | — | — | Wayback 2017 快照 | **实测** |
| Everything2 | ✅ 200 | ❌ | ✅（`/title/<term>`） | 站 1999 起（本轮未逐一验证旧帖） | **实测（站点层）** |
| SourceForge | ✅ 200（curl UA） | ✅ `/rest/p/<proj>` | ❌ 站内搜索 403 | ✅ 旧 `group_id=` URL 仍 200；REST `creation_date` 可回溯（如 2000-01-31） | **实测通过** |
| Savannah | ⛔ 本环境不可达 | 未测 | 未测 | Wayback 证明在运行（2026-12-20 nongnu 快照） | **未测通** |
| Alioth 归档 | ✅ 200 | ❌ | ❌ | ⚠️ 2018 静态 dump（含 CVS/SVN 时代产物） | **实测通过** |
| Gna! | ❌ DNS 无解析（域名被他用） | — | — | Wayback 仅 2024 快照 | **实测（不可达）** |
| BerliOS | ⚠️ 纪念页 | — | — | Wayback 2026-03 快照 | **实测（不可达）** |
| Tigris.org | ❌ 本环境 TLS 失败 | — | — | Wayback 2020-07 | **未测通** |
| java.net / dev.java.net | ❌ 本环境 TLS 失败 | — | — | Wayback 2016 快照 | **未测通** |
| Google Code Archive | ✅ 对象存储 200 | ✅ 项目/下载/issue JSON | ❌ 桶不可列举（401） | 视项目而定（Google Code 生于 2005） | **实测通过** |
| CodePlex Archive | ⚠️ 需 basic auth `codeplex:microsoft` | ⛔ 未测 | ⚠️ 站点搜索需 auth | 视项目（2006–2017） | **实测（带认证）** |
| Launchpad | ❌ 403 | ⛔ 未测 | ⛔ 未测 | ⛔ 未测 | **未测通** |
| GitHub | ✅ 200 / API 200 | ✅ REST | ❌ 站内搜索未测 | ❌ 2008-04 才存在（`rails` 2008-04-11） | **实测通过** |
| Bitbucket | ✅ 200 | ⛔ 未测 | ⛔ 未测 | 2008 起 | **部分实测** |
| Freecode / Freshmeat | ❌ 403 Cloudflare | — | — | 停更公告 2014-06-18 | **实测（不可达）** |
| cgit.kde.org | ❌ DNS 无解析 | — | — | Wayback 2020-05 | **实测** |
| git.gnome.org | ⚠️ 406 | ⛔ | ⛔ | ⛔ | **未测通** |
| git.kernel.org | ✅ 200 | ❌ | ❌ | ✅（kernel 历史自 2005 git 起） | **实测（站点层）** |
| IACR ePrint | ✅ 200 | ❌（HTML 检索） | ✅ 服务端检索（实测 `bitcoin` 有结果、`hashcash` "No results"） | ✅ 1996 年目录页 200 | **实测通过** |
| b-money（weidai.com） | ✅ 200 | — | — | 1998 文本 | **实测通过** |
| bit gold（unenumerated） | ✅ 200 | — | — | 页面显示 2008-12-27 | **实测通过** |
| hashcash.org | ✅ 200 | — | ❌ | ✅（论文/文档在） | **实测通过** |
| Hashcash 邮件列表 | ❌ freelists 403 | — | — | ✅ Gmane 2004-03→2012-06（NNTP） | **部分实测** |
| cypherpunks GitHub 合并文本 | ✅ API 200 | ✅ GitHub API | ✅（本地 grep） | ✅ 1992–1998 | **实测通过** |
| cypherpunks.venona.com | ❌ 522 | — | — | ✅ Wayback 2000-03 起（部分快照为错误页） | **实测通过** |
| Mixminion | ✅ 200（自述停更） | — | — | 站 2002 起 | **实测通过** |
| Mixmaster（SF） | ✅ 200 | — | — | 2000 年代版面仍存 | **实测通过** |
| nym.alias.net | ❌ 连接失败 | — | — | ⛔ | **未验证** |
| Wayback CDX / availability | ✅ 200 | ✅ CDX API | ❌（只列快照） | ✅ 可列任意年份快照 | **实测通过（本轮有瞬时 522/空响应）** |

**没测通 / 未验证汇总**：Savannah（含 gnu.org 系）、Launchpad、git.gnome.org（406）、java.net 与 dev.java.net（TLS 不可达）、Tigris.org（TLS 不可达）、lists.cpunks.org（TLS 不可达）、Google Groups 正文与检索、nym.alias.net、lists.riseup.net `p2presearch` 是否存在、ezmlm.org 正常页面（自签证书）、freelists.org 归档（403）、Google Code 桶列举（401）、CodePlex 是否有 API、java.net 2017 年后 Wayback 覆盖（CDX 期间瞬时故障）。
