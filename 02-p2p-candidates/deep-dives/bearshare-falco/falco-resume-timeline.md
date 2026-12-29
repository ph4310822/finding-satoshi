# Vincent Falco 简历时间线复核（补齐短名单缺口 #4：生年与地点）

上一轮把 `falco-verification.md` 的结论写成"生年未核、地点未核"。本轮真正打开了短名单 §"未解决的缺口" 4 点名的两份一手材料：**Falco 本人 2017 年简历 PDF** 与 **Wired 2001 年同期人物报道**。生年仍无官方记录，但可用一手时间线**收敛到 1970–1971 年**；地点由 2001 年同期媒体直接给出 **Miami Beach, Florida（UTC-5）**。

## 1. 简历本体（证据等级 A：本人自述文件）

- URL：<https://vinniefalco.github.io/2017_12_27%20Resume%20for%20Vinnie%20Falco.pdf>（`vinniefalco.github.io` 首页直接链接）
- 文件特征：PDF `CreationDate D:20171227173222-08'00'`、`Producer` 为 LibreOffice 5.3，与文件名日期 2017-12-27 一致 → 非事后伪造件。
- 联系地址一行写 `13428 Maxella Ave #543, Marina del Rey, CA 90292`（现居），电话 `(305)` 区号 = **迈阿密/佛州**（旧地号沿用）。
- 开篇："To offer my **35 years** of computer programming experience…"（2017 年时点）。

## 2. 简历职业时间线（逐条转录）

| 时间 | 身份/公司 | 简历原文要点 |
|---|---|---|
| **1983–1989** | Student, **Ransom Everglades**（迈阿密私立预备学校） | "Attended the private school, ranked number 1 of national college preparatory schools, **for 6 years**" |
| **1989–1990** | Student, **Georgia Institute of Technology** | "Self-taught C, UNIX, TCP/IP, and shell scripting"；给校内 Sequent/Sun 上的 MUD 加功能 |
| **1990–1994** | Programmer, **Softsync, Inc.** | 把 Macintosh 单用户会计软件改成 AppleTalk 多用户 |
| **1994–1997** | C++ Programmer, **Deneba Systems** | Canvas（Macintosh + **Windows** 桌面排版），"Wrote over one million lines"；图像算法、UI、CMYK 数学模型、Photoshop 插件宿主 |
| **1997–1998** | Owner, **Gamespring, Inc.** | 三人公司，DungeonCraft（俯视 RPG）大部分代码 |
| **1998** | C++ Programmer, **SoftwareSilo.com** | Windows 客户端 + 多线程服务端，实时股票报价，IIS/ISAPI |
| **1999–2000** | C++ Programmer, **Maxim Group** | IBM **ViaVoice** 维护；VirtualBank 前后端；VITAS Health 遗留系统 |
| **2000–2005** | Owner, **Free Peers, Inc.** | "**Wrote BearShare** and managed a team of 10 developers"；"Twenty million dollars gross revenue over product lifetime" |
| 2009–2013 | Owner, One Guy Group | DJ 演出音频软件 |
| 2013–2017 | Team Leader, **Ripple Labs** | rippled；招人、架构、重构、测试 |
| 2017– | President, **The C++ Alliance** | 非营利 C++ 推广组织 |

**学历记录只有 1989–1990 一年 Georgia Tech，没有学位行** —— 即无 CS 学位、无博士，与画像"无学术圈路径、自学型工程师"一致（Falco 简历自己写 "Self-taught"）。

## 3. 生年收敛（推断，不是出生事实）

三条互相独立的锚点：

1. **Ransom Everglades 1983–1989，共 6 年**：美国 prep school 6 年制对应 7–12 年级（约 12–18 岁）→ 1970 或 1971 年生。
2. **Georgia Tech 1989–1990**（本科第一年）→ 1989 年约 18 岁 → 1970/71 年生；1990 年第一份工作约 19–20 岁。
3. **"35 years of programming experience"（2017）** → 起始约 1982 年；结合短名单已记录的"1982 年从 Apple II+ 起步"，1982 年约 11–12 岁 → 1970/71 年生。

```text
当前口径：Vincent Falco 生年 ≈ 1970–1971（三条一手时间线互相吻合的推断值，非官方出生记录）
```

**意义**：落进画像的 **1965–1978** 硬门槛内，且是"少年期即学 C/UNIX、20 岁前后开始 Win32/Mac 桌面商业软件"的世代。原先只写"~1969–73（推）"，现在区间收窄一半且有三条独立锚点。

## 4. 地点/时区（证据等级 B：2001 年同期媒体）

[Wired 2001-10 "People / Bear Marketing"](https://www.wired.com/2001/10/people-27/) 原文（本轮实际打开页面转录）：

- "Vinnie Falco is **author** of the world's most popular Gnutella-based file-swapping program, BearShare"；
- BearShare 当时 "boasts more than **5 million users**"；
- "BearShare's **five-person** parent company, **Free Peers, in Miami Beach, Florida**"。

加上简历 `(305)` 电话区号，结论：**2000–2005 年在佛罗里达州迈阿密海滩 → 美国东部时间 UTC-5**。这是短名单硬门槛 3 里"**UTC-5 最贴合**"的那一档，且比原来的"美国（美东）"更具体。

同篇报道还给出 Falco 本人的同期原话（可作文字样本，非代码指纹）：

> "Of all the file-swapping companies out there, we're the only one that's self-sufficient."
> "Look, the basic premise is that we're developing this free software, but we'd like you to look at a few words from our sponsors."

（2001 年他谈的是商业模式与 pop-under 广告，不是密码学/匿名性——**低密码朋克色彩**，与 Rohrer 的匿名加密路线相反。）

## 4b. 首发公告原件（2000-12-04，证据等级 B：同期 Usenet 一手帖）

[alt.gnutella 帖 "BearShare Gnutella Client for Windows"](https://groups.google.com/g/alt.gnutella/c/7SmZ6woM7iY/m/Ry8Pd1HmywoJ)，发帖时间 **2000-12-04**（与短名单"2000-12-04 首发"对得上），署名邮箱为当时已匿名化的 FreePeers 地址。要点：

- "FIRST official BearShare version release by **FreePeers.com**"；
- "**In development for over three months**" → 项目起点约 **2000 年 9 月**；
- Falco 的第一人称原话：**"I created BearShare for users looking for the Gnutella client of their dreams"**；"Everyone has been silently waiting for a program like this. This is server-room quality code delivered directly to your desktop at no cost. Other clients may give you freedom, but only BearShare gives you the POWER to share."
  - 公告称他为 **"founder and sole developer for FreePeers"**（2000 年时点是**单人**开发，后来才扩到简历所说的 10 人团队）；
- **技术栈第一方表述**（这份材料目前最接近"Falco 自己讲他写了什么"）："The **network subsystem, written in pure C++** and encapsulated in a separate **.DLL** file called the **FreePeers Agent**, uses **multiple efficient threads of execution without the need for blocking or waiting** as is typical in other programs or languages (like Java)."
- 功能清单（BBS 风格、无加密）：search re-routing、multiple active searches、resume、**bandwidth barrier detection**、Clip2 DSS host list、filters、progress display 等 —— 全是吞吐/可靠性工程，**没有一处提到加密、匿名或密码学**。

**净收获**：① 首发日期与"三个月开发期"有同期一手帖支撑；② "纯 C++ 网络子系统 + 独立 DLL + 多线程非阻塞" 是 **Falco 一方的技术陈述**（但仍未说明 GUI 用什么库，**"不用 MFC" 依然没有原话**）；③ 多一条 2000 年的 Falco 文字样本（与 2001 Wired、2017 简历语气一致：自信、营销化、爱用"质量/性能/POWER"这类词）。

## 4c. freepeers.com 官网存档（补充佐证，证据等级 B）

[Wayback 2002 快照的 Free Peers, Inc. 首页](https://web.archive.org/web/20020523013811/http://www.freepeers.com/) 第一方写：

- "**Incorporated in the State of Florida**" → 与 Wired 的 Miami Beach 一致，**公司注册州也证实佛罗里达（UTC-5）**；
- "The first product, **BearShare**, creates a file sharing network built on **Gnutella**. It uses the **FreePeers Agent** to eliminate dependencies on authoritative servers." → 与首发公告的 "FreePeers Agent" DLL 互证；
- 使命陈述全是商业/社会愿景（"will forever change human interaction, revenue models for digital media, and copyright law"），**依旧零加密/零匿名**。

## 5. 仍未补上的两项

### 5.1 "不用 MFC / 不用异常"仍无一手原话

短名单 Tier A 第 3 行把 `Win32 C++，刻意不用 MFC、不用异常` 标为 **[U 待取原话]**。本轮做了以下尝试，**都没拿到 Falco 自述这句话的原文**：

- 直接检索 Falco + BearShare + "no MFC""no exceptions""no RTTI""Win32 API"：只回到他的简历 PDF、Slyck 2006 结算贴、CppCast 86 页与 Boost 邮件列表；
- `lists.preview.boost.org` 那条 `Re: [boost] A question for folks here` TLS 握手失败，未取得正文；
- 2006 Slyck 结算报道只确认身份（`Vincent Falco (CEO and developer)` 与 `Louis Tatta (developer)`），不涉及 GUI 工具链。

**结论：BearShare 的 GUI 工具链（Win32-only / WTL / 自绘 / MFC）仍是未核**，不能把"刻意不用 MFC"当作已核实事实——而这一条恰好是 Falco 与画像（wxWidgets 路线、非 MFC）能否"逐字对上"的关键分歧点。

### 5.2 BearShare 二进制仍未取得（本轮新增三处失败路径）

1. **Wayback CDX（`bearshare.com` 域名，`*.exe`）**：目录里存在条目（`bs225.exe`、`BS226.exe`、`BSPRO260promo.exe`、`BSLITE460b10.exe`、`BearShareInstall.exe` 等），但**加 `statuscode:200` 过滤后为空** → 这些 `.exe` 的抓取没有可下载内容。按 timestamp 直取 `.../id_/` 全部返回 404 HTML。
2. **archive.org 搜 "bearshare"**：唯一独立软件条目 `BearShare_3KlM5D`（"BearShare 5.2"）的文件是 `bearshare_2025_049.zip`，内含 `bearshare_2025_049.msi`。解出后（olefile 读 OLE 流 → 找 `MSCF` → cabarchive 解包）得到 4 个成员：`main_service_exe`(9.35 MB)、`action1_remote_exe`(1.60 MB)、`a1_7z_dll_file`、`a1_sas_dll_file`，`strings` 里出现 `MSI file '{}' does not contain the required ProductName property.` 等捆绑安装器痕迹 → **这是 2010 年代的广告捆绑包，不是 Free Peers 时期的 BearShare 本体**，不能用作 Falco 代码或工具链证据。**这是本轮识别出的一个 provenance 陷阱**，须写进记录以免后续轮次误用。
3. `download.bearshare.com`、`freepeers.com` 的 CDX 查询本轮未返回（Internet Archive 当时报 "Temporarily Offline"），留待后续重试。

早期 BearShare PE 若将来取得，可一次性回答两个问题：导入表是否含 `MFC42.dll`（验"不用 MFC"），以及 linker 版本（MSVC 6 / .NET 时代定位）。**在此之前，BearShare 与 Falco 只能停在"产品级 provenance + 作者身份"，不能做个人代码指纹。**

## 6. 对画像的净影响

| 硬门槛 | 原状态 | 本轮后 |
|---|---|---|
| 1 时间（2008-01 前成型 P2P） | ✓ BearShare 2000-12/2001 | ✓ 不变（简历自述 2000–2005 写 BearShare） |
| 2 Windows 桌面 C++ | ✓ 产品级；GUI 工具链 [U] | 不变；"不用 MFC"**仍未取到原话** |
| 3 时区 | "美国（美东）" | **✓✓ Miami Beach, Florida = UTC-5（与画像最贴合档位逐字对上）** |
| 4 生年 1965–1978 | "~1969–73（推）" | **✓ ~1970–1971（三条一手时间线收敛）** |
| 5 密码朋克素养 | 低（未核） | 低（2001 同期原话谈广告与自给自足，非加密/匿名） |
| 6 低公开曝光 | ✗ 后期极高 | 不变（2001 已有 Wired 人物报道；2017 后 C++ 圈高度公开） |

**一句话**：Falco 的"人"这一侧（世代、时区、Windows 商用 C++ 单人主导、无学位自学）现在比名单上除 Rohrer 外的任何人都更贴画像；卡住他的仍然是"**没有一行同期代码**"，而这一项在本轮之后几乎没有新的可得路径（源码随 2006 年和解转给 iMesh，从未开源）。

## 7. 本轮引用

- <https://vinniefalco.github.io/2017_12_27%20Resume%20for%20Vinnie%20Falco.pdf>（简历，A）
- <https://www.wired.com/2001/10/people-27/>（Wired 2001-10 人物报道，B，地点+身份+同期原话）
- <https://web.archive.org/web/20120121172308/http://www.slyck.com/news.php?story=1176>（2006-05 和解，developer 身份，B）
- <https://web.archive.org/web/20120212062738/http://www.slyck.com/forums/viewtopic.php?t=22181>（Slyck 论坛 2006-05-05 贴，B：点名 Falco / Louis Tatta；**BearShare 源码等 IP 作为和解一部分转出，从未开源**）
- <https://archive.org/details/BearShare_3KlM5D>（现代捆绑包，**排除**）
