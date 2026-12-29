# Entropy 复核（作者身份）

**结论摘要（先读这段）**

- 短名单里那个 "Entropy" 是**真实存在、可核实到具体作者**的早期匿名 P2P 程序，不是误记，也不是与另一个同名系统混淆。
- 作者：**Juergen Buchmueller（亦写作 Jürgen Buchmüller），CVS 代号 `pullmoll`**，德国人。依据是其软件包内自带的 README「1. People: Juergen Buchmueller (pullmoll) - Creator」、源码文件头版权声明，以及 Debian 报告中「Upstream Author: Juergen Buchmueller」三处独立互证（均为 A 级）。
- 两条线索（`stop1984.com` 与 Debian bug #220301）**指向同一个程序**：bug 报告里给出的上游地址就是 `http://entropy.stop1984.com/en/home.html`。
- 但短名单的**描述有多处事实错误**（见「与短名单 Entropy 条目的一致性判断」一节）：它不是以「文件共享客户端」为主（而是 Freenet 兼容的匿名发布/检索网络节点，界面是内置 HTTP 网关 + 网页），起始年不是 2001 而是 2002，它**从未真正进入 Debian**，Windows 版是 **ANSI C + Cygwin + Inno Setup 安装器 + 浏览器界面**，不是 C++/Win32/wxWidgets 桌面程序。
- 画像判断：**不符合**。硬门 (b)(c) 明确不过，(e) 部分不过，(d) 未核。

---

## 本轮检索路径与结果

### 1. Debian BTS bug #220301（短名单线索 2）

| 尝试 | 结果 |
|---|---|
| `https://bugs.debian.org/220301`（curl -L，多种 UA） | **不可达**。302 跳转到 `/.internal/challenge.html`，页面为 JavaScript proof-of-work 人机校验（Anubis 类），提示 "This site checks that its visitors are people"。`;mbox=yes`、`?pow_referer=` 等变体同样被拦。**直接 BTS 页面未核。** |
| `https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=220301` | 同上，被校验页拦截。 |
| `https://tracker.debian.org/pkg/entropy` | **404 Not Found** → Debian 中不存在名为 entropy 的软件包（A 级负结果）。 |
| `https://www.debian.org/devel/wnpp/` | 页面可达，但 WNPP 页面只列**当前** ITP/RFP，不含 2003 年历史条目，无法回溯该 bug。 |
| **替代路径**：mail-archive.com 上 `debian-wnpp` 列表的检索镜像 | **成功**。检索到两条该 bug 的原始邮件，其中 `msg40999`（2005-09-15 的 "marked as done"）**完整内嵌了 2003-11-12 的原始 ITP/RFP 报告正文与邮件头**。本轮对 bug 内容的一切结论都来自这份逐字镜像文本（A 级）。 |

**bug #220301 的确切内容（逐字核对自 [debian-wnpp msg40999](https://www.mail-archive.com/debian-wnpp@lists.debian.org/msg40999.html)）**

- 标题：`RFP: entropy -- Emerging Network To Reduce Orwellian Potency Yield`（原始投稿主题为 `ITP:`，最终以 RFP 记录）。
- 提交人：**Michael Beattie**，日期 `Wed, 12 Nov 2003 11:59:05 +1300`；邮件经由 `mailhub1.otago.ac.nz` / `galadriel.otago.ac.nz` / `bofh.otago.ac.nz` 发出，本地账户名 `mjb`（邮箱本地部分在镜像中被 `[EMAIL PROTECTED]` 遮蔽）。→ **提交人是新西兰奥塔哥大学的 Debian 开发者，不是程序作者。**
- 关键字段（原文）：
  - `* Package name : entropy`
  - `  Version : 0.6.1-362`
  - `  Upstream Author : Juergen Buchmueller`
  - `* URL : http://entropy.stop1984.com/en/home.html`
  - `* License : GPL`
  - `  Description : Emerging Network To Reduce Orwellian Potency Yield`
- 描述正文：明确说明这是"针对互联网审查与监控"的软件，网络与 WWW/FTP/邮件/ICQ 并行，每个节点同时是服务器、路由、缓存代理和客户端，文件分布式存储、无法查出发布者。
- 关单：2005-09-15 由 **David Moreno Garza**（Debian 的 wnpp 600 天无人跟进自动清理）批量关闭，理由是"older than 600 days / no recent activity"，**与作者身份无关**。

**关于"是否同名误指"的明确回答**：该 bug **确实就是指这个 P2P 程序**，不是同名无关软件。依据：bug 描述正文与 Entropy 自带文档逐句同源（见下），且给出的上游 URL 就是 Entropy 官网。

### 2. Wayback Machine 对 `stop1984.com` / `entropy.stop1984.com`（短名单线索 1）

CDX API（`matchType=domain`）枚举 + 逐页抓取 `id_` 原始快照：

- `stop1984.com` 主站（2001–2006 段）：**早期是德语反监控门户**——首页标题 `STOP! ohne uns!`，含 `Strategiepapier_Filtering`、`bilder/ueberwachung1.png`、`Banner_Zensur.jpg`、`No-TCPA.png`，多语种首页（de/en/es/fi/fr/nl/pl/it）。即短名单所说"anti-surveillance stance"属实，但那是**门户**的立场。
- `stop1984.com/cgi-bin/cvsweb.cgi/`：**完整的 CVSWeb 服务器**，仓库内含 `entropy/`、`entropy_bin/`、`d7810/`、`archive/`、`bn/`、`fesc/`（Mac AppleScript 启动器）、`contrib/` 等。这是本轮最重要的发现之一：**Entropy 的全部源码与构建产物都在这里，带提交者与时间戳**。
- `entropy.stop1984.com` 才是 Entropy 的**产品站**（2002-08-05 起有归档）：`/en/home.html`、`/en/entropy.html`（长篇介绍+历史）、`/en/downloads.html`、`/en/compilewin32.html`、`/en/cvs.html`、`/en/clients.html`（Freenet 客户端介绍）、`/en/p2p.html`、`/en/mceliece.html`、`/en/shop_funding.html`，德语镜像 `/de/`。
- 直接下载并**实际打开**了 Wayback 上的正式发布件：`entropy-0.8.2-416-win32.exe`（1,460,215 字节，2004-06-21）与 **`entropy_rsa-0.9.1-439.tgz` 源码包**（880,745 字节，2006-03-14 归档；包内文件时间 2005-10）。

### 3. 源码包内部（最硬的一级证据）

解包 `entropy_rsa-0.9.1-439.tgz` 后逐文件核对：`README`、`ENTROPY.html`、`CODINGRULES`、`TODO`、`LICENSE`、`configure.ac`、`include/*.h`、`src/*.c`、`node/gateway.{en,de}.html`、`chat/`。

- `README` 第 1 节「People」与第 2 节「Copyright」直接给出作者与协作者（见事实表）。
- 源码文件头统一为 `Copyright (C) 2002/2003 Juergen Buchmueller <pullmoll@stop1984.com>`，`$Id: ... pullmoll Exp $`；`include/bignum.h` 为 `Copyright (C) 2005 Juergen Buchmueller <pullmoll@t-online.de>`。
- `ENTROPY.html` 含第一人称长篇自述 **"A little history by PullMoll"**（约 2000 字），是本轮最重要的自传性一手材料：说明创意起于 **2001 年春**（复活节前戒酒期间），当时他"决定彻底不用 Windows、甚至不用 Linux，改用 FreeBSD"，此前已用 GPG 与 Freenet；他想验证一整套密码学构想，因不愿依赖 Freenet 的算法，**决定自己重新实现 Freenet 的前端接口 FCP**，以便现有客户端直接可用；技术要点为 FEC 纠删码（12 块中取 8 可重建并回填冗余）、`CHK@/SSK@/KSK@` 三种键、把小文件内联进 XML 以省流量；并解释设计动机之一是"硬盘上没有完整的 '违法数据位'"。
- 语言与工具链：**67 个 `.c` + 67 个 `.h`，零 `.cpp`**，autoconf/gcc/Zlib/Expat；Windows 用 Cygwin 编译（`/en/compilewin32.html` 逐条列出需装的 cygwin 包）。全树仅 `osd.h` 与 zlib 头文件出现 `windows.h`；**未出现 wxWidgets、MFC/AfxWin、`WinMain` 任何痕迹**。
- 用户界面：`node/gateway.en.html` 是**内置 HTTP 网关页面**（"This is the HTTP gateway to the %program% network"），带取/放文件、节点状态、节点负载图、内置留言板与聊天——即"用浏览器当界面"，不是原生 Win32 GUI。
- 品牌与分工（`ENTROPY.html` Credits）：`Entropy by Juergen Buchmueller (pullmoll)`；`Stop1984 content by Bettina Jodda (Twister)`；`Document by Joey Stanford (Rescue)`。

### 4. Windows 二进制（PE 分析）

`entropy-0.8.2-416-win32.exe`：`PE32 executable (GUI) Intel 80386`，**InnoSetup self-extracting archive**（CVS 中对应 `entropy.iss.template`，更早为 `entropy.wse.template`/Wise）。字符串中只有 `kernel32/user32/comctl32/advapi32/oleaut32` 等系统 DLL，**无 wxWidgets、无 MFC 符号** → 与"cygwin 构建的控制台/节点程序 + Inno 安装器 + 浏览器界面"一致。

### 5. CVS 提交者（`pullmoll` 身份旁证）

同仓库 `d7810/`（NEC uPD7810 反汇编/CPU 仿真器，2002-10-07 由 `pullmoll` 首次入库）与 MAME 现存源码对应：

- MAME `src/devices/cpu/upd7810/upd7810.cpp` 第 2 行：`// copyright-holders:Juergen Buchmueller`。
- MAMEDEV Wiki「MAME 0.37b13」（**发布于 2001-03-10**）贡献者名单含 Juergen Buchmueller，具体贡献为"added NEC UPD7810 CPU emulation"。

→ `pullmoll` = Juergen Buchmueller = MAME uPD7810 核心作者，与 Entropy 作者为同一人（三处来源互证，拼写一致）。

### 6. 同期报刊/目录

| 来源 | 结果 |
|---|---|
| **seclists Interesting-People（Farber 列表）2003-11-12** | **命中**。[msg](https://seclists.org/interesting-people/2003/Nov/68) 转载新西兰 NZLUG 的 David McNab 帖（2003-11-11）：称 Entropy 是"整套软件"、"100% freenet 兼容（FCP）"、"有内置 HTTP 网关"，并强调 **"written in ANSI C (as opposed to Freenet being in Java)"**，是 Freenet 的更快替代；作者还提到自己写了基于 Entropy 的邮件服务器 FreeMail。→ B 级，且**发布者不是作者**。 |
| **Slashdot 2004-07-10** | **命中**（经 Wayback 打开原始页）：[Entropy Project Closes Up Shop](https://web.archive.org/web/20121008183807/http://yro.slashdot.org/story/04/07/10/1458202/entropy-project-closes-up-shop)，146 条评论。投稿人 `k0fcc`，内容为"创作者发布声明项目关停……若有新主人接手可能延续"。→ B 级。 |
| Wikipedia「Anonymous P2P」 | 列出 `Entropy (2003–2005) – Freenet compatible`。→ C 级（且年份范围与一手证据不符，见下）。 |
| Wikipedia「Comparison of file-sharing applications」 | 正文字串中 **0 次** Entropy。 |
| 英文维基 `Entropy (network)` / `Entropy (anonymous data store)` | 均**无此条目**（API 返回 missing）。 |
| 乌克维基「Ентропія (мережа)」 | 有条目，内容与 Entropy 官网/RFP 描述逐句同源；"2004 年 7 月宣布关闭"一句引 Slashdot（C 级）。 |
| Slyck / p2pnet.net / BetaNews / Wired | **未检到**关于本 Entropy 的条目（Slyck 站内检索 404；p2pnet.net、slyck.com 域名下 CDX 按 `entropy` 过滤无结果）→ **未核**。 |
| heise.de（德语） | 搜索到论坛帖「Vorbildlich: entropy」，挂在新闻《P2P-Software Freenet 0.5.2 belegt weniger Ressourcen》下；但 heise 站点现由 bot-guard 拦截，**未能打开原文 → 未核**（仅有搜索摘要，不足以引用）。 |
| infoanarchy wiki（归档） | CDX 前缀查询返回的是无关的搜索结果页面，未能取到该 wiki 条目 → **未核**。 |

### 7. 同名/混淆排查

- "Entropy (anonymous data store)"（liquisearch / techno-science / IPFS 缓存的维基文本）**就是本项目的别名**，不是另一个系统。
- 未发现 2000 年代另有某个以 "Entropy" 命名的、被充分记录的"匿名系统"（如匿名邮件转发器之类）与本项目构成实质混淆；乌克维基的消歧义只针对普通词义 "ентропія"。
- 现代同名项目（如各类名为 entropy 的随机性库、加密/Web3 品牌等）与本项目**无任何关联**；本轮**未逐一清理**现代同名项目 → 该部分**未核**，但不影响本项目结论。

---

## 可核事实

| 事实 | 证据等级 | 链接 |
|---|---|---|
| 程序全称 ENTROPY = **E**merging **N**etwork **T**o **R**educe **O**rwellian **P**otency **Y**ield | A | [源码包 README](https://web.archive.org/web/20060314203324/http://entropy.stop1984.com:80/files/entropy_rsa-0.9.1-439.tgz) |
| 作者/创建者：**Juergen Buchmueller（`pullmoll`）= Creator**；`(c) Copyright Juergen Buchmueller` | A | 同上 README「1. People / 2. Copyright」；[ENTROPY.html Credits](https://web.archive.org/web/20020909023416/http://entropy.stop1984.com/en/entropy.html) |
| 源码文件头版权行：`Copyright (C) 2002/2003 Juergen Buchmueller <pullmoll@stop1984.com>`（82 处），`<pullmoll@t-online.de>`（2005，bignum.h） | A | 源码包 `include/*.h`、`src/*.c` |
| 许可证：GNU GPL v2 | A | 源码包 `LICENSE`、RFP 报告 |
| Debian bug **#220301 = RFP（原 ITP）**，包名 entropy，版本 0.6.1-362，`Upstream Author: Juergen Buchmueller`，URL `http://entropy.stop1984.com/en/home.html` | A（bugs.debian.org 本体被 JS 校验拦截，本轮读的是 BTS 邮件的逐字镜像） | [mail-archive msg40999](https://www.mail-archive.com/debian-wnpp@lists.debian.org/msg40999.html) |
| 报告提交人 **Michael Beattie**，`Wed, 12 Nov 2003 11:59:05 +1300`，经由 `*.otago.ac.nz`（新西兰）；**非作者** | A | 同上 |
| 该 bug 于 2005-09-15 被 **David Moreno Garza** 的 wnpp 600 天自动清理关单，与作者无关 | A | 同上 |
| Entropy **从未成为 Debian 软件包**（tracker 无该包） | A（负结果） | <https://tracker.debian.org/pkg/entropy> |
| 官网 `entropy.stop1984.com`；首个归档快照 2002-08-05 已上线 | A | [2002-08-05 首页](https://web.archive.org/web/20020805173850/http://entropy.stop1984.com/) |
| 实际发布件：`entropy-0.1.7-117-win32.exe`(2002-08-05)、`0.1.8-152/160`、`0.3.0-185`、`0.3.1-209`、`0.5.3-319`、`0.7.1-385`、`0.8.2-415/416`(2004-06，win32+tgz)、`0.8.3-421`、`entropy_rsa-0.9.1-439`(2005-12) | A | [下载目录 CDX 归档](https://web.archive.org/web/2006/http://entropy.stop1984.com/files/) |
| CVS 标签史可回溯至 `last_0_1_7` / `build-115`；提交者含 `pullmoll`、`vagabund`、`rescue`、`tv`、`night`、`joey` | A | [cvsweb 目录](https://web.archive.org/web/20040718125910/http://stop1984.com/cgi-bin/cvsweb.cgi/entropy/) |
| 平台：*nix / Windows / Mac OS X / Darwin / Yellow Dog Linux / Interix；有 Mac AppleScript 启动器（`fesc/`） | A | 源码包 README「System requirements」、[compilewin32](https://web.archive.org/web/20021119164154/http://entropy.stop1984.com/en/compilewin32.html) |
| 语言：**ANSI C**（67 `.c` + 67 `.h`，无 C++），autoconf/gcc；Win32 用 **Cygwin** 编译 | A | 源码包全树；[同期第三方描述](https://seclists.org/interesting-people/2003/Nov/68) |
| **无 MFC、无 wxWidgets、无原生 Win32 GUI**；界面是内置 HTTP 网关 + 网页（取放文件、留言板、聊天、节点状态） | A | 源码包 `node/gateway.en.html`；PE 字符串 |
| Windows 可执行文件是 **Inno Setup 自解压安装器**（PE32，GUI 子系统），内含 cygwin 构建 | A | `entropy-0.8.2-416-win32.exe`（PE 分析）；`entropy.iss.template` |
| Freenet 兼容：实现 **FCP** 协议（默认端口 8482，Freenet 为 8481），支持 `CHK@/SSK@/KSK@`；有 FEC 纠删码（12 取 8）；另有 McEliece 相关页 | A/B | [clients.html](https://web.archive.org/web/20030423050659/http://entropy.stop1984.com/en/clients.html)、源码包 |
| 分工：`Mr. IKG`(加密支持)、`Joey Stanford (Rescue)`(文档)、`NightBlade`(MySQL)、`TV`(autoconf)，以及"various others who wish to remain anonymous"；stop1984 内容由 **Bettina Jodda (Twister)** 负责 | A | 源码包 README「People」/ ENTROPY.html Credits |
| 作者自述：创意起于 **2001 年春**；此后弃用 Windows 与 Linux 改用 FreeBSD；已用 GPG 与 Freenet；主动重实现 FCP 以便 Freenet 客户端可用 | A | 源码包 `ENTROPY.html`「A little history by PullMoll」 |
| CVS 服务器：`baffled.dyndns.org`（匿名 pserver），另在 `stop1984.com/cgi-bin/cvsweb.cgi` 提供 CVSWeb | A | [compilewin32.html](https://web.archive.org/web/20021119164154/http://entropy.stop1984.com/en/compilewin32.html)、cvsweb 页脚 |
| `stop1984.com` 主站是德语反监控门户（`STOP! ohne uns!`），**不是** Entropy 专属站点 | A | [2002-01-18 首页](https://web.archive.org/web/20020118195223/http://stop1984.com/) |
| 同期第三方介绍（新西兰 NZLUG / Farber IP 列表），2003-11-12 | B | <https://seclists.org/interesting-people/2003/Nov/68> |
| Slashdot「Entropy Project Closes Up Shop」2004-07-10（作者发声明关停，暗示可能易主续办） | B | [Wayback 存档](https://web.archive.org/web/20121008183807/http://yro.slashdot.org/story/04/07/10/1458202/entropy-project-closes-up-shop) |
| Wikipedia「Anonymous P2P」列为 `Entropy (2003–2005) – Freenet compatible`（年份与一手证据不符） | C | <https://en.wikipedia.org/wiki/Anonymous_P2P> |
| 作者 MAME 身份：`upd7810.cpp` 版权持有人 Juergen Buchmueller；MAME 0.37b13（2001-03-10）贡献 NEC uPD7810 仿真 | B（MAME 仓库 + MAMEDEV wiki；与 CVS `d7810/` 互证） | <https://raw.githubusercontent.com/mamedev/mame/master/src/devices/cpu/upd7810/upd7810.cpp>、<https://wiki.mamedev.org/index.php/MAME_0.37b13> |
| 作者出生年份 | **未核** | 一手材料中无任何年龄/出生信息；仅知其 2001-03 已在 MAME 贡献者名单中 |
| 作者 PGP 公钥 | **未核** | 已归档页面与源码包中未发现 PGP key |
| 确切居住城市、时区自证 | **未核** | 无直接陈述；只有国籍/语言类间接证据（见下节） |
| Slyck / p2pnet / BetaNews / Wired、heise 正文、infoanarchy 条目 | **未核** | 站点拦截或未检到（详见「检索路径」第 6 节） |

---

## 作者身份

**Juergen Buchmueller（German 写法 Jürgen Buchmüller），代号 `pullmoll`，德国。** 身份链条完全闭合，全部为 A 级或可交叉验证：

1. 源码包 `README`「1. People」第一行：`Juergen Buchmueller (pullmoll) - Creator`；「2. Copyright」：`(c) Copyright Juergen Buchmueller`。
2. 随包文档 `ENTROPY.html` Credits：`Entropy by Juergen Buchmueller (pullmoll)`。
3. 源码文件头 82 处：`Copyright (C) 2002/2003 Juergen Buchmueller <pullmoll@stop1984.com>`，且 CVS `$Id$` 中的提交者恰为 `pullmoll`。
4. Debian RFP：`Upstream Author : Juergen Buchmueller`。
5. 同一 CVS 仓库内的 `d7810/` 由 `pullmoll` 入库；MAME 的 `upd7810.cpp` 版权持有人为 `Juergen Buchmueller`，MAME 0.37b13（2001-03-10）记载其贡献 NEC uPD7810 仿真。

**国别/时区证据（间接但一致）**：`stop1984.com` 是其自有德语域；主站与产品站首页均有德语原生版本，德语首页署名为「Viel Spass, Jürgen」；2005 年源码使用 `pullmoll@t-online.de`（德国电信 Deutsche Telekom 的个人邮箱域名）。**未见任何北美线索。**

**其他具名者（勿混淆）**

- **Michael Beattie**（新西兰奥塔哥大学）：Debian RFP 的**提交人**，非作者。
- **David McNab**（新西兰，NZLUG/freenet.org.nz）：第三方**宣传者**与 FreeMail 作者，非 Entropy 作者。
- **Joey Stanford（`rescue`）**：文档/QA 协作者，有真实姓名，但 README 明确其角色为 Documentation Support。
- **Bettina Jodda（`Twister`）**：stop1984 门户内容的作者，非 Entropy 程序作者。
- 仅以代号出现、真实身份未知者：`Mr. IKG`（加密支持）、`NightBlade`（MySQL 支持）、`TV`（autoconf 支持）、`vagabund`（Windows 打包/安装器）、`night`、`joey`。README 另有 "various others who wish to remain anonymous"。

**关于"低公开度"的量化**：作者以真名出现在 MAME 贡献者名单（2001 起）、Debian 官方 RFP（2003）、Slashdot 首页报道（2004）、维基条目（当代）中。公开度不高但**确实存在且绑定真名**。

---

## 与短名单 Entropy 条目的一致性判断

**结论：短名单该条目指向的程序真实存在、作者可定，不需要删除；但条目的描述需要大幅修正。**

**是同一程序（不是混淆）**：两条线索都归结到同一对象——`stop1984.com` 是它的托管域，`entropy.stop1984.com` 是它的官网，Debian #220301 报告里写的上游 URL 就是该官网，报告描述正文与程序自带 README 逐句同源。名称 "Entropy" 确为 Orwell 主题的缩写（Emerging Network To Reduce Orwellian Potency Yield），与短名单猜测的"anti-surveillance 立场"一致，但**不是**"crypto 项目"意义上的加密货币领域项目。

**需要修正的 5 点**

1. **性质**：它不是以"文件共享客户端"为主。它是 **Freenet 兼容的匿名分布式发布/检索网络节点**（自称 "a net inside the net"，实现 FCP 协议、`CHK@/SSK@/KSK@` 键、FEC 纠删码），用户界面是节点内置的 HTTP 网关 + 浏览器页面（含留言板、聊天）。"取/放文件"只是其中功能。把 `Freenet/FCP` 这个关键词补进短名单会更准确。
2. **时间范围**：不是 2001–2004。创意自述起于 **2001 年春**，但公开发布从 **2002-08** 起，构建一直延续到 **2005–2006**（`entropy_rsa-0.9.1-439`）。维基写的 "2003–2005" 也不准确。Slashdot 报道的 2004-07"关停"**并未终止开发**（之后仍有 0.8.3、0.9.x 与 CVS 提交）。
3. **"是否进入 Debian"**：**没有**。#220301 是 RFP（且长期无人接手），2005 年因 600 天无活动被自动关闭；`tracker.debian.org/pkg/entropy` 为 404。短名单若把该 bug 当作"曾被 Debian 收录"的证据，那是误读。
4. **平台/语言**：Windows 版确实存在且有安装器，但技术栈是 **ANSI C + autoconf + Cygwin + Inno Setup + 浏览器界面**，另有 Linux/Mac OS X/Interix 构建。**不是 C++，不是 Win32 原生 GUI，不是 wxWidgets，也没有 MFC**。短名单"Windows desktop C++（Win32/wxWidgets，NOT MFC）"的假设对它不成立。
5. **`stop1984.com` 的归属**：该域是德语反监控门户（`STOP! ohne uns!`，内容负责人 Bettina Jodda），Entropy 只是其托管/镜像的项目之一（同站还托管 Frost、Samizdat、FreeMail 等）。Entropy 的独立官网是其子域 `entropy.stop1984.com`。短名单把 "stop1984.com" 直接当作 Entropy 的"original home"，原则上对但**容易误导**——该域名本身携带德语地区信息，这是判定作者国别的关键线索，而不是中立线索。

**建议的条目改写**

> **Entropy** — Emerging Network To Reduce Orwellian Potency Yield。作者 **Juergen Buchmueller（`pullmoll`，德国）**。GPL v2。2002-08 首个公开构建（0.1.7-117），至 2005–2006 仍有 0.9.x 构建。**ANSI C**，autoconf/gcc，Windows 版经 **Cygwin** 编译并由 **Inno Setup** 打包，界面为节点内置 HTTP 网关（浏览器访问），另支持 Linux/macOS/Interix。功能上是 **Freenet 兼容的匿名发布/检索网络**（实现 FCP，默认端口 8482；`CHK@/SSK@/KSK@`；FEC 纠删码），非 Gnutella 类文件共享客户端。协作者：Mr. IKG（加密）、Joey Stanford/`rescue`（文档）、NightBlade（MySQL）、`TV`（autoconf）。官网 `entropy.stop1984.com`，源码 CVSWeb 在 `stop1984.com/cgi-bin/cvsweb.cgi/entropy/`，CVS 服务器 `baffled.dyndns.org`。Debian RFP #220301（2003-11-12，Michael Beattie 提交）**从未完成打包**。2004-07-10 Slashdot 报道作者宣布关停。

---

## 画像判断

针对「Bitcoin / Satoshi-like」五道硬门（对象 = 作者 Juergen Buchmueller）：

| 硬门 | 判定 | 依据 |
|---|---|---|
| (a) 2008-01 前有可运行的 P2P 系统 | **通过** | 2002-08 起发布 win32 与 i386 二进制（0.1.7-117 → 0.8.2-416），源码可编译，公开 CVS；2003-11 时第三方报告其已比 Freenet 更快更稳（B 级） |
| (b) Windows 桌面 C++（Win32/wxWidgets，非 MFC） | **不通过** | ANSI C（非 C++）；Win32 靠 Cygwin 编译；无 wxWidgets/MFC/原生 Win32 GUI；界面是浏览器访问的内置 HTTP 网关；Windows 侧交付物是 Inno Setup 安装器 |
| (c) 北美时区 | **不通过** | 德国：德语原生站点与德语署名、`.de` 域、`pullmoll@t-online.de`（德国电信）。材料中**零北美线索** |
| (d) 约 1965–1978 年出生 | **未核** | 一手材料无出生/年龄信息。唯一可作下限的间接事实：2001-03 已在 MAME 贡献者名单中 |
| (e) 低公开度 | **部分不通过** | 真名绑定于 MAME 贡献者名单、Debian RFP（作为 Upstream Author）、Slashdot 首页报道、维基条目。绝对曝光度不高，但**不是匿名/低痕迹作者** |

**总评：作为 Satoshi 候选应判为不符合，建议降权或移出候选名单。** 理由：(b)(c) 两道结构性硬门明确不过；(e) 亦不利。仅 (a) 通过。

**同时须记录一个"气氛相符但不构成证据"的观察**（C 级，勿当依据）：作者自述的阅读与技术史与 cipherpunk 圈有重叠——Freenet 使用者、GPG 使用者、弃用 Windows/Linux 转 FreeBSD、对一次性密码本与流密码的偏好、对 "大数/素数/椭圆曲线" 的自称不适、代码型密码（McEliece）页面、反监控政治立场、Belief in "leaving no complete illegal data bits on disk"。这些只能说明该候选与目标画像处于同一文化圈层，**不能**替代 (b)(c) 两项硬门的失败。

**本轮最重要的方法学副产品**（供后续轮次使用）：`stop1984.com` 的 **CVSWeb 归档是一个未被此前轮次利用的高价值一手源**——它同时保存了 Entropy 的源码树、构建产物与每个文件的提交者/时间戳，并意外地把作者的另一个身份（MAME `d7810`/uPD7810 作者）暴露在同一仓库里。同一归档也提示 `baffled.dyndns.org` 可能是继续追查该作者其他项目的入口（本轮未展开，**未核**）。
