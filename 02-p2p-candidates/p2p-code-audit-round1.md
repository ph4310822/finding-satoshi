# P2P 代码/档案审计第一轮

## 方法和限制

本轮统一记录个人身份、P2P 项目/协议经验、源码 provenance、语言/平台、时区和 Bitcoin v0.1 代码风格匹配。现代 successor code 不能自动代表早期作者；团队代码不能归因个人；闭源项目只记录项目级技术栈，不能伪造个人代码统计。

## 候选和关键结论

1. **Kevin Hearn / WinMX**：年龄、Ontario/UTC-5、低曝光、WPNP/supernode/host-cache、2003 原始采访、Frontcode C++/MFC 和 MessageCrypt 密码工具证据最完整。WinMX/Tixati 主源码缺失。
2. **Jed McCaleb / eDonkey**：1975、美国；LA Times 同期称 MetaMachine lead programmer；Apple Macintosh shareware→eDonkey 个人路径清楚。原始 C++/Windows 源码闭源。
3. **Vincent Falco / BearShare**：作者身份强；2001 BearShare Windows/Gnutella 产品记录；原始源码/PE 缺失。
4. **Tom Pepper / Gnutella**：CNET、Washington Post、Wired 同期确认共同作者/Nullsoft项目负责人；源码缺失，NINJAM 不能归个人。
5. **John Marshall / Gnucleus**：Boston、低曝光，历史 GnucDNA 署名源码取得；版权直接写 `John Marshall Group` 和 `swabby@c0re.net`。162 文件/约 46,260 行：tab 86.8%、`if(x)` 81.8%、Allman 52.3%、类型侧指针 64.6%、C 前缀类 61、`NULL` 582、`bool fFoo` 0；与 Bitcoin v0.1 的 4 空格/`if (x)`/f-prefix 冲突。
6. **Jordan Ritter / Napster**：后端、中心化服务、数据库和负载均衡核心；非 Windows GUI 作者画像。
7. **Nir Arbel / Soulseek**：Slyck 原始采访确认 lead programmer；Linux server/中心化架构，源码缺失。
8. **Gene Kan / Gnutella clone**：Unix 版开发者，Berkeley/北加州；平台冲突且源码缺失。
9. **Bryan Mayland**：2000 Gnutella v0.48 Delphi clone，源码直接署名；Pascal 冲突。

## 本轮后续补充

- Frontcode MessageCrypt：两条 2000 年 Wayback 快照取得同一 1,001,472-byte 安装包；内部文件日期 2000-06-14，`DATA.TAG` 为 Frontcode Technologies，依赖 MFC42/MSVCRT，含 QuickScram/MessageCrypt 安装内容。独立 Blowfish/QuickScram 文件未取得。没有 Hearn 个人署名。
- Frontcode contact/产品页：2001 Contact 页面列出 WinMX Technical Support、Other Technical Support 和 `custom@frontcode.com` 的 Custom Programming Inquiries；ClipGrab/MessageCrypt 页确认 Windows 95/98 桌面工具、clipboard/IP/point-to-point 使用和 Blowfish/keyset/插件。没有个人姓名，不能归 Hearn。
- Frontcode 支持页：2001 年 `support@frontcode.com` 提供 email support，2004 年因数百万用户停止 email support，转向在线帮助和新闻组；页面是公司政策，没有 Hearn 个人签名，不能作为文字指纹。
- WinMX 早期 PE：从官方域名 Wayback 快照取得 `winmx250.exe`（2001-05-17，PE32，1,672,192 bytes）、`winmx260.exe`（2001-10-25，PE32，1,681,408 bytes）和 `serverless.exe`（2001-04-16，PE32，69,632 bytes）。两个主客户端含 `AppName=WinMX`，`serverless.exe` 直接导入 MFC42/MSVCRT/WSOCK32，并含 UDP socket、transfer request、incoming/remote/command/client connection、host cache、端口监听、IP/密码过滤和 shared file list 字符串；VERSIONINFO 写出 `Serverless MFC Application`、`InternalName=Serverless`、`ProductName=Serverless Application`、`ProductVersion=1, 0, 0, 1` 和 Frontcode 2001 copyright。这是产品级 Windows/网络实物，未提供 Hearn 个人 provenance 或代码指纹。
- Frontcode 二进制交叉样本：取得 `combine.exe`（2001-08-07 快照，PE timestamp 2000-04-15，14,848 bytes）；直接导入 MFC42/MSVCRT/KERNEL32/USER32/SHELL32，资源写 `CompanyName=Frontcode Technologies`、`Combine Application` 和 2000 copyright。Combine 是非 P2P 的词组合 GUI 工具，与 Serverless 共享 MFC/版本资源模板，说明 MFC 是公司级共性，不能直接归 Hearn 个人。
- WinMX 许可证/安装元数据：2.5/2.6 `DATA.TAG` 直接写 Frontcode Technologies、WinMX、版本号和 Internet Tool；2.6 `license.txt` 说明 peer cache 不索引文件，仅反映用户 IP 促成 direct connection，并适用 Ontario 法律。这是同期公司级架构文案，不是 Hearn 个人文字或源码。
- WinMX PE 工具链交叉核查：`winmx250/260.exe` 是 5.10 linker 的 WinZip/InstallShield 包装器；`serverless.exe` 是 6.0 linker、MFC42/MSVCRT/WSOCK32 的独立网络组件；`combine.exe` 是 5.10 linker、MFC42/MSVCRT 的非 P2P GUI。所有目标是 Windows GUI/Windows 4.0；无 PDB/源码，不能把 linker 或导入表归为 Hearn 个人指纹。
- WinMX CAB 提取：外层包内部是 InstallShield `ISc(` 容器，非标准 Microsoft CAB；可见 `WinMX.exe`、Mfc42.dll、MSVCRT.DLL、MSVCIRT.DLL 部署元数据，但未能提取真实主客户端 PE。尝试手工编译 `unshield`，因当前环境没有 cmake、OpenSSL headers 且配置宏未完成而失败；未把失败尝试当作提取证据。故包装器 linker 不得当作 WinMX 主程序指纹。
- BearShare/Falco 二次检索：再次核对 `BEAR222.EXE` 历史记录和多条下载路径；记录确认 2001-04-16、约 1.2 MB、Windows 95/98/NT/2000、Free Peers/Gnutella，但所有当前路径返回 404 或无文件，仍没有 PE/源码。
- Tixati 连续性：加拿大官方公司记录列出 Kevin Hearn 为 Tixati Software Inc. 董事和超过 75% 股份控制人，公司成立于 2009-06-28、注册地址 Toronto。Tixati 公开为 Windows/Linux C++ P2P 客户端。早期 Tixati PE 本轮未取得，不能用它做 Hearn 个人代码指纹。论坛用户称 Tixati 是 WinMX“同一个人”写的，但只是社区旁证，未有官方姓名确认。
- Tom Pepper 背景审计：Wikipedia wikitext 显示 1975-08-24/Des Moines 的唯一参考是 Andrew Oram 2001 年 O’Reilly P2P 书籍；职业细节部分 citation needed。生日/UTC-6 不应列为高置信度。
- Gnutella provenance：Wired 2000-03-15 报道 AOL 将 Gnutella 定性为 unauthorized freelance project、撤下下载站，Slashdot 传播导致 beta 关闭；计划中的 closed beta 和 1.0 release 没有公开源码跟进。Slashdot 2000-03-14 的 Arquivo.pt 快照进一步写明当时是 version 0.48、Windows-only，source “not currently available”，计划 v1 才发布源码和其他 OS 客户端；原始代码仍不可得。

## 代码指标摘要

- Satoshi v0.1：4-space、`if (x)`、K&R、`//`、C-prefixed classes、`bool fFoo`、`NULL`、wxWidgets/Win32。
- GnucDNA/John Marshall：tab 86.8%、`if(x)` 81.8%、Allman 52.3%、类型侧指针 64.6%、C 前缀类 61、`bool fFoo` 0。
- Falco Boost.Beast：4-space 100%、`if(x)` 67.5%、Allman 58.8%、类型侧指针 46.5%、C 前缀类 0。
- Falco NuDB：4-space 100%、`if(x)` 87%、Allman 59%、类型侧指针 95.1%、C 前缀类 0。
- Tom Pepper/Frankel NINJAM/WDL proxy：格式局部接近，但非同期且无法归因 Pepper。

## 阶段判断

Hearn 的画像连续性最强，但没有个人源码；McCaleb 的同期 lead-programmer 证据最强，但源码闭源；Falco 的作者身份明确但原始源码缺失；Pepper 的共同作者身份明确但个人代码未知。没有候选达到“身份、同期个人源码、平台、时区、代码指纹”五项同时满足。