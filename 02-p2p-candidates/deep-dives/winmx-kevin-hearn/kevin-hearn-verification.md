# Kevin Hearn / WinMX 复核

## 重要更新

Kevin Hearn 的生年线索：Wikidata 项目 [Q3492567](https://www.wikidata.org/wiki/Q3492567) 当前记录 **1969-07-03**，出生地指向 **Grimsby, Ontario, Canada**。生日来源只是 Wikipedia（不是独立一手传记），所以仍标为“二手/待独立核实”；安大略属于 UTC-5。

## WinMX 资料

[WinMX 资料](https://en.m.wikipedia.org/wiki/WinMX)明确写：WinMX 是 2000 年由 Kevin Hearn（Frontcode Technologies 总裁）在 Windsor, Ontario 编写的 P2P 文件共享程序；2000-12-04 发布。WPNP（WinMX Peer Network Protocol）从 WinMX 2（2001 年 5 月）开始使用。

## 取得原始 Slyck 采访存档

此前只有 Numerama 转述；本轮取得了 Slyck 原始页面 [WinMX - Powerhouse P2P](https://web.archive.org/web/20030618192112/http://www.slyck.com/news.php?story=165)，日期 **2003-05-30**，作者 Thomas Mennecke。页面明确介绍采访对象为 Frontcode President Kevin Hearn。页面问答中的回答标为 `WinMX:`，结合标题、引言和 Frontcode president 身份，属于 Hearn/Frontcode 的直接答复存档，而不是 Numerama 的二次摘要。

Hearn/Frontcode 的直接技术表述包括：

- “Currently we are in the middle of a FULL re-write of the entire WinMX code base.”
- v4.0 将 completely redesigned；
- v3.31 后继续开发 v3.4，接近 beta testing；
- 后来决定 scrap the entire v3 core and start fresh；
- 新 source 管理使用考虑 connection speed、download speed、queue positions 等动态因素的 intelligent algorithm；
- persistent WPN entries 和 user search；
- Library 在 separate background thread 中静默更新；
- URL linking support 已“written and thoroughly tested”；
- 对 WPN 人口规模，Hearn 明确说没有足够数据给出 meaningful population estimates。

这段材料的价值在于，它直接确认 Hearn/Frontcode 对“重写整个代码库、丢弃旧 core、重新设计 source 管理、后台线程、链接支持和网络统计”的工程决策和实现状态有第一手发言。它仍不能证明 Hearn 一人写完全部代码，但比新闻转述强得多。

## 公开文字与 Satoshi 指纹

原始回答明显是短句、技术功能列表和谨慎限定：例如 “I can't speculate on a completion date yet” 和 “I don't have enough data available ...”。但采访页面可能经过编辑，且答案被统一标为 `WinMX` 而非个人姓名；样本长度也很短。因此不能可靠比较双空格、句长、拼写或 `it's`/`it is`，只能记录为“技术表达风格相容但不可量化”。

## 代码证据

WinMX 是专有软件，原始源码没有取得；语言/编译器仍不能把 C++ 当作主客户端的已证事实。

Wayback 成功取得 Frontcode 的 `QuickClose.exe`：PE32、Intel 80386、时间戳 **2000-06-14 20:03:36 UTC**，导入 `MFC42.DLL`、`MSVCRT.dll`、`__CxxFrameHandler`。这证明 Frontcode 至少有一件 2000 年工具使用 MSVC/MFC C++ 技术栈，但该工具没有作者字符串，不能直接归 Kevin Hearn，也不是 WinMX 主客户端。

另外取得 Frontcode `mcrypt10bexp.exe`（MessageCrypt v1.0 beta）自解压安装包。内部 `DATA.TAG` 写明 `Company=Frontcode Technologies`，`readme.txt` 写明 `Copyright (C) 2000 Frontcode Technologies`，并要求 `mfc42.dll`、`msvcrt.dll`。产品涉及 proprietary QuickScram、Blowfish plugin、keyset 和算法插件，说明 Frontcode 在 2000 年确实有 Windows 加密软件和 C++/MFC 产品线；但没有 Kevin Hearn 个人署名，不能把代码风格或加密实现直接归给他。详见 `frontcode-messagecrypt-followup.md`。

本轮还从 WinMX 官方域名的 Wayback 二进制快照取得 `winmx250.exe`（2001-05-17，PE32，1,672,192 bytes，PE timestamp 2001-01-09）、`winmx260.exe`（2001-10-25，PE32，1,681,408 bytes，同一 PE timestamp）和 `serverless.exe`（2001-04-16，PE32，69,632 bytes，PE timestamp 2001-04-04）。后者直接导入 `MFC42.DLL`、`MSVCRT.dll`、`WSOCK32.dll`，并含 incoming/remote connection、host cache、端口监听和 IP 过滤字符串；VERSIONINFO 还写出 `Serverless MFC Application`、`InternalName=Serverless`、`ProductName=Serverless Application`、`ProductVersion=1, 0, 0, 1` 及 `Copyright 2001 Frontcode Technologies`。二进制字符串还包括 UDP socket、transfer request、command/client/remote connection、peer cache、IP/密码过滤和 shared file list 发送等配置/状态文本。两个主客户端文件含 `AppName=WinMX`，但没有 MFC42/MSVCRT 直接导入。这确证 WinMX 产品线的 Windows x86/网络组件实物，但没有 Hearn 个人署名，不能当作个人代码指纹。详见 `winmx-early-binary-followup.md`。

WinMX 2.5/2.6 安装包内部 `DATA.TAG` 分别写明 Frontcode Technologies、WinMX、Version 2.5/2.6、Category Internet Tool。2.6 的 `license.txt` 直接说明 peer cache 不索引文件，只反映用户 IP 以促成 direct connection，并规定 Ontario 省法律适用。这是同期公司产品/法律文案，不是 Hearn 个人文字，但为 peer-cache 架构和 Ontario provenance 提供了实物证据。InstallShield CAB 内部还可见 `WinMX.exe`、MFC42/MSVCRT/MSVCIRT 文件部署引用，但当前无法可靠提取真实主客户端 PE；已查明这是 InstallShield 6 `ISc(` 专有容器，并尝试手工编译 unshield，因当前环境缺少 cmake/OpenSSL headers 且配置未完成而失败。不能把外层包装器 linker 当作 WinMX 主程序指纹。详见 `winmx-installer-license-followup.md`。

另外取得 Frontcode 的 `combine.exe`（2001 年快照、PE timestamp 2000-04-15、MFC42/MSVCRT、`CompanyName=Frontcode Technologies`、2000 copyright）。它是非 P2P 的词组合 GUI 工具，却与 Serverless 共享 MFC/版本资源模板；这说明 MFC 是 Frontcode 公司级技术栈，不能直接归为 Hearn 个人风格。详见 `frontcode-binary-crosscheck.md`。

PE 工具链交叉核查显示：`winmx250/260.exe` 是 5.10 linker 的 WinZip/InstallShield 包装器，不能当作主客户端编译器指纹；`serverless.exe` 是 6.0 linker、MFC42/MSVCRT/WSOCK32 的独立网络组件；`combine.exe` 是 5.10 linker、MFC42/MSVCRT 的非 P2P GUI。所有目标都是 Windows GUI/Windows 4.0。没有 PDB 或源码，不能从 linker 归属 Hearn。详见 `winmx-pe-toolchain-followup.md`。

补充的 [Frontcode Contact 页面](https://web.archive.org/web/20010501161711/http://www.frontcode.com/contact/)（2001-05-01）列出 WinMX Technical Support、Other Technical Support 和 `custom@frontcode.com` 的 Custom Programming Inquiries，但没有个人姓名或程序员名单。ClipGrab/MessageCrypt 产品页也没有作者署名；它们只能证明 Frontcode 的 Windows 桌面、网络通信和加密产品组合，不能直接证明 Hearn 的个人代码。

其他支持档案显示：2001 年 Frontcode 通过 `support@frontcode.com` 提供 email support，2004 年因数百万 WinMX 用户而停止 email support，转向在线帮助和新闻组。这些是公司政策，不是 Hearn 个人文字；不能据此构造个人写作样本。详见 `frontcode-support-pages.md`。

## 后续项目连续性：Tixati/Fopnu

[Tixati 资料](https://en.wikipedia.org/wiki/Tixati)记录 Tixati 于 **2009-06-27** 发布，是专有的 **C++** P2P 客户端，支持 Windows 和 Linux。官方加拿大公司记录 [Tixati Software Inc.](https://ised-isde.canada.ca/cc/lgcy/fdrlCrpDtls.html?corpId=7198051) 进一步直接列出 **Kevin Hearn 为董事和超过 75% 股份的控制人**，公司成立于 2009-06-28，注册地址为 Toronto, Ontario。这补上了 WinMX 后的项目连续性证据。

但公司董事/控股记录仍不是源代码作者证明；没有取得 Tixati 源码，不能把其 C++ 代码风格回填到 WinMX。Tixati 论坛有用户称其后来发现 Tixati 是“THE SAME GUY”编写的，但这只是社区用户陈述，未显示官方确认姓名，不能替代公司记录或源码。详见 `tixati-kevin-hearn-continuity.md`。

## 画像对照

| 轴 | 结果 |
|---|---|
| P2P 经验 | 强：WinMX/WPNP，2000 起 |
| 生年 | 1969-07-03，二手来源，待独立核实 |
| 地点/时区 | 安大略（Grimsby/Windsor），UTC-5，符合 |
| Windows 桌面 | 强，WinMX 是 Windows 客户端 |
| C++/wxWidgets/Win32 | Frontcode 工具证明 MSVC/MFC 存在；WinMX 主客户端语言仍未独立核实 |
| 低公开曝光 | **极强** |
| 文字指纹 | 有 2003 原始采访，但样本短、编辑和署名格式有限，不能量化 |
| 源码 | 闭源 |

## 当前评级

Hearn 仍是画像层面最值得优先追查的候选之一：北美东部、1969 年生、低曝光、2000 年前后完整 P2P 网络项目。原始 Slyck 采访进一步强化了其架构/重写经验和谨慎的技术表达；Frontcode 实物工具补强了 Windows C++ 环境证据。但由于无法归属 Hearn 的主客户端源码，代码轴仍不能判定。