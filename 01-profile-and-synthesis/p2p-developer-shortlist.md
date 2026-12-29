# 候选人搜索：比特币之前做过 P2P 的程序员（长名单 v2）

条件全部由 `satoshi-profile.md` 的画像推导。**只圈人、不下结论。**
标记：**[V]** = 本轮已取到来源核实；**[U]** = 通行说法，待核实。

## 0. 筛选门槛

**硬门槛**
1. **时间**：2008-01 之前已有成型 P2P 系统（协议或客户端）
2. **平台/语言**：Windows 桌面 C++（1995–2005 年代 Win32 / **wxWidgets** 路线）；排除 Unix C、Java、Python、Delphi 主力
3. **时区**：北美（UTC-5 最贴合；UTC-8 可行；欧洲/亚太排除）
4. **世代**：生于约 1965–1978

**加权项**
5. 密码学/密码朋克文献阅读史（b-money、Hashcash、Merkle、Haber–Stornetta）
6. 低公开曝光、独立开发者

---

## Tier A — 硬门槛都基本满足（按契合度排序）

| # | 姓名 | 系统（年） | 生年 | 地点/时区 | 平台 | 加密素养 | 曝光度 | 源码 |
|---|---|---|---|---|---|---|---|---|
| 1 | **Jason Rohrer** | **MUTE**(2003)、Konspire2b(2003) | **1977-11-14** [V] | 美东 Potsdam NY(2004) → 新墨西哥(2008) [V] | **C++ + wxWidgets**，自写路由与加密；自述用 CodeWarrior→MinGW [V] | 高（自写匿名 P2P 加密层） | 2008 前几乎无人知；2007 后才因独立游戏知名 | **全部公有领域开放** |
| 2 | **Kevin Hearn** | **WinMX**(2000)、Tixati(2009) | **未核** ✗（原 1969-07-03 系**同名撞人**：那是 Barenaked Ladies 的吉他手，见 `birth-record-audit.md`） | **加拿大安大略 Windsor（UTC-5）**[V：维基 WinMX 条目 + WinMX 2.6 license 适用安省法律 + Tixati Inc. 加拿大公司登记]（"Grimsby" 同属撞人项，已撤） | Windows 原生；Frontcode 公司级 MSVC/MFC 实物已证；Hearn 个人语言待核实 | 未核实 | **极低** | 闭源 |
| 3 | **Vincent "Vinnie" Falco** | **BearShare**(2000-12-04, Free Peers) | **≈1970–1971**（本人 2017 简历三条时间线收敛；非出生记录）[V—`falco-resume-timeline.md`] | **Miami Beach, Florida（UTC-5）**[V—Wired 2001-10 报道 + 简历 305 区号] | **Win32 C++**；"刻意不用 MFC、不用异常"仍是 **[U 待取原话]**；GUI 工具链未核 | 低（2001 同期原话谈广告与自给自足，非加密/匿名） | 2001 已有 Wired 人物报道；2017 后很高 | 闭源（源码 2006 随和解转出，从未开源） |
| 4 | **Tom Pepper** | **Gnutella**(2000, Nullsoft) 共同作者 | **1975-08-24**（**维基单源、References 段为空**，丙级） | 美国 爱荷华 Des Moines（UTC-6，同为维基单源） | Win32 C/C++（Winamp/SHOUTcast 出身）[V] | 低 | 低 | 原始 Gnutella 源码未发布 |
| 5 | **John Marshall**（"Swabby"） | **Gnucleus / GnucDNA**(2000–2003) | ? | **美国 Boston**[V—`john-marshall-gnucleus-verification.md`] | Windows C++，**已确认 MFC**（不是 WTL）→ 与画像相反 | 低 | 低 | Gnucleus 开源（162 文件/≈46,260 行：tab 86.8%、`if(x)` 81.8%） |
| 6 | **Nir Arbel**（可能还有 Sean Delaney） | **Soulseek**(2000–2008) | ? | 未知（母语英语） | **C++ / Windows** [V]；新版 Qt | 低 | 极低（几乎无采访） | 闭源；2–3 人团队 |
| 7 | **Jed McCaleb** | **eDonkey2000**(2000-09-06)、**Overnet**(2003) | 约 1975 [U] | 美国（阿肯色→加州） | C++，**当年即跨平台** | 低 | 后期极高（Mt.Gox/Ripple/Stellar） | 闭源 |
| 8 | **Justin Frankel** | **Gnutella**(2000)、**WASTE**(2003) | **1978** [V] | 美国 亚利桑那→旧金山 | Win32 C++；WASTE 跨平台 [V] | 中（WASTE 含 RSA 身份层） | **很高** | WASTE 源码公开（GPL）[V] |
| 9 | **Zooko Wilcox-O'Hearn** | Mojo Nation(2000)、Tahoe-LAFS(2006+) | **1974-05-13** [V] | 美国 科罗拉多 | C/Python（**非 Windows**） | 很高（自称 cypherpunk） | 很高 | 开源 |

**Tier A 的新变化（相对 v1）**
- **Rohrer 升到第 1**：新核实到他 MUTE 就是 **C++ + wxWidgets** —— 这是全名单里唯一在"GUI 工具链"上与画像（wxWidgets 而非 MFC）**逐字对上**的人。
- **Falco 升级**：BearShare 是**刻意不用 MFC 的 Win32 C++**，与画像吻合度比原先想的高；但后来极其公开、现代 C++ 风格（模板/Boost）与 v0.1 相差很远。
- **新增 Tom Pepper（1975，爱荷华 UTC-6）/ Nir Arbel / John Marshall 的核实信息**。
- Stokes（Shareaza）掉出 Tier A：**MFC + Boost** 栈与画像相反，且已确认 1981–82 生、珀斯时区。

---

## Tier B — 差一两项

| 姓名 | 系统（年） | 缺口 |
|---|---|---|
| **Spencer Kimball** | Gnut/gnubile(2000)、GIMP(1995) | 生年 **1974** [V] ✓ 美国 ✓，但 **C + Unix**（非 Windows）+ 后来极公开（Cockroach Labs） |
| **Jeremie Miller** | Jabber/XMPP(1998) | 约 1975 ✓ 美国爱荷华 UTC-6 ✓，但 **写 C**，非 Windows |
| **Bram Cohen** | BitTorrent(2001)、Mojo Nation | **1975-10-12** ✓ 美国 ✓，但 **Python/Unix** + 曝光极高 |
| **Jordan Ritter** | Napster 服务端(1999) | 美国美东（波士顿）✓，但平台待核实、Napster 是中心化不是 P2P 协议 |
| **Jon Hess（Neo Modus）** | Direct Connect(1999) | 加拿大人 [U]（时区 ✓），但资料极少、协议与客户端关系需核实 |
| **David Mazières** | Kademlia(2002)、SFS(1997–2000) | 美国、C 系统程序员、生年约 1968–69 [U]，但**学术圈 + 非 Windows**；Kademlia 是比特币 peer discovery 的直接祖先 |
| **Sean Delaney** | Soulseek 创办/运营 [U] | 与 Nir Arbel 的分工需核实（谁写代码） |
| **Jim McCoy** | Mojo Nation 创始人 | 加密素养高，但 Python 圈 + 资料少 |
| **"Drscholl"** | OpenNap(1999, C 服务端) | 化名、身份不明 |
| **Ian Clarke** | Freenet(2000) | **1977-02-16** [V] 但 **Java + 爱尔兰** |
| **Ludvig Strigeus** | µTorrent(2005) | Windows C++ 单人=完美画像，但 **1981-01-15** [V] + **瑞典** → 生年与时区双否 |
| **eMule（Merkur 等）**、**Jacek Sieka（DC++）**、**Alberto Treves（Ares, Delphi）**、**Pablo Soto（Blubster/Piolet, 1979）**、**Kaneko Isamu（Winny, 1971, 日本）**、**Kaichō（Perfect Dark）**、**ファイル倉庫（Share）**、**FastTrack/Kazaa 作者：Ahti Heinla、Priit Kasesalu、Jaan Tallinn（爱沙尼亚）**、**Christian Grothoff（GNUnet, 德国）**、**Cyril Soler（RetroShare, 法国）** | — | **时区不符**（欧洲/亚太），或平台不符 |

> 本轮把 FastTrack 三人从"传说中的三人组"升级为**具名 A 级**：Morpheus CTO 笔录原话称 Ahti Heinla "**is the inventor and the writer of the FastTrack application**"、"created the FastTrack protocol and wrote the software that then became the KaZaA application"；`priit@bluemoon.ee`、`jaan@bluemoon.ee` 见同一批法院附件邮件头。见 `morpheus-imesh-developers-followup.md`。

## Tier B+ — 本轮从诉讼记录新挖出的闭源开发者（Morpheus / iMesh）

上一轮这些名字是"从未公开、无法署名"。本轮从 ***MGM v. Grokster* 最高法院联合附录（No. 04-480，Vol I–III）** 与 **454 F. Supp. 2d 966** 里挖出，全部 A 级。

| 姓名 | 系统（年） | 是否编码 | 地点/时区 | 生年 | 曝光度 | 画像判断 |
|---|---|---|---|---|---|---|
| **Rob Adamson** | **Morpheus 2.0**（Gnutella 版，2002） | **是**：2002-02-12 向 Smith 报告 "good progress on the **Media Section**… could probably post another beta tomorrow"，并复用 IE WebBrowser 控件做媒体预览 | 未核 | **未核** | **极低**（只见于法院附件，二手文献从未出现） | **最值得补档的新候选**：Windows 原生 C++ 客户端开发、单手可见、低曝光；卡在生年/时区/全名 |
| **Paul Panetti** | Morpheus（2001–2006） | **是**：判决书原文 "**software engineer** Paul Panetti"，`paul@streamcast.ws` | 未核 | **未核** | 低（法庭文书具名） | 低曝光 Windows C++ 工程师形状；生年/时区未核 |
| **Kirk Headley** | Morpheus Beta（2002） | 推定同组（仅邮件名单） | 未核 | 未核 | 极低 | 只有名字，无角色定性 |
| **Steve Russell** | Morpheus Beta（2002） | 推定同组（仅邮件名单） | 未核 | 未核 | 极低 | 同上 |
| **Darrell Smith** | Morpheus 1.x/2.0（2000–2006） | **是**：宣誓自称 "chief software developer at StreamCast for … 'Morpheus'"，2000-11 起 lead 技术开发；前 Motion Pixel/Sirius Publishing 研发副总裁 | **Scottsdale, Arizona（UTC-7，无夏令时）** | 未核 | **高**（联邦法院两次宣誓陈述反复具名） | 平台/年代极合（Windows 原生 C++ 桌面 P2P），但**曝光度硬否** + UTC-7 非最贴合档（画像最贴合 UTC-5、可行 UTC-8） |
| **Uri Nadav / David Habousha** | **iMesh**（1999 年原客户端） | **是**（Globes 2000-03-28 明写二人 "开发了这款软件"；B 级） | **以色列**（iMesh-Israel，Or Yehuda） | 未核 | 低–中 | **时区直接否**（中东）；且 2001 年后 iMesh 大幅外包 |

**Morpheus 源码 provenance 的重要纠正**（写进下一轮）：Morpheus 1.2/1.3 的协议与超节点内核**不是 StreamCast 写的** —— 授权自荷兰 Consumer Empowerment BV 的 FastTrack，判决书明写 "StreamCast did not have the ability to directly modify the FastTrack source code"。StreamCast 做的是客户端外壳/界面/广告/运维。所以"Morpheus 开发者"的代码样本只覆盖外壳层。

**学术线（背景记录，与"独立 Windows 开发者"画像不符）**：Tapestry/Chimera（Ben Zhao, Berkeley, C++）、Bamboo/OpenDHT（Rhea/Godfrey/Karp）、Tarzan/Free Haven（Michael Freedman，MIT/Princeton）、Herbivore（Emin Gün Sirer, Cornell）、Pastry（MSR Cambridge，英国）。

---

## Tier C — 化名/身份不可核（行为上最像画像，但无法验证）

| 代号 | 系统（年） | 备注 |
|---|---|---|
| **"jrandom" / "zzz"** | I2P(2003) | 当年最高产的化名 P2P 协议作者；身份至今未确认；Java |
| **"Morlock"** | The Circle(1997–2000) | 匿名 P2P 文件系统；作者从未公开 |
| **"Merkur"** | eMule(2002) | 只用马甲 |
| **"Drscholl"** | OpenNap(1999) | 逆向了 Napster 协议 |
| **"Kaichō"（会長）** | Perfect Dark(2006, 日本, C++/Windows) | 匿名 |
| **ファイル倉庫** | Share(2004, 日本) | 匿名 |
| **"Josh" & "Mike"** | giFT(2001)、giFT-FastTrack | 小团队 |
| **Kazaa Lite / K-Lite 作者**、**Nodezilla**、**EarthStation 5**、**Blizzard Downloader 团队** | — | 个人姓名从未公开 |
| ~~**Entropy**~~ | 2002–2006 | **本轮已定作者 → 移入"已排除"**（Juergen Buchmueller，德国，ANSI C/Cygwin），见 `entropy-verification.md` |
| ~~**Morpheus/StreamCast 开发者**~~、~~**iMesh 早期作者**~~ | 2001– | 本轮见 `morpheus-imesh-developers-followup.md`（结果见"缺口 6"） |

---

## 已排除

| 姓名 | 原因 |
|---|---|
| **Gene Kan**（Gnut/gnubile 2000） | 生于 **1976-09-06，卒于 2002-06-29** [V] —— 2008 年已不在 |
| **Hal Finney**（RPOW 2004） | 生年 **1956** [V]，超出窗口；且无 P2P 系统 |
| **Wei Dai**（b-money/Crypto++） | **无 2009 年前 P2P 系统**；生年未公开确认（通行 ~1976） |
| **Shawn Fanning**（Napster） | 1980 年生；中心化 |
| **Adam Back**（Hashcash） | 1970 英国，时区 + 代码风格双重不符 |
| **Michael Stokes**（Shareaza/Gnutella2） | 1981–82 生、珀斯时区、MFC 栈 |
| **Ray Ozzie**（Groove）、**Mark Gorton**（LimeWire 创始人，非编码） | 1955 / 1966，非本人之画像 |
| **Entropy / Juergen Buchmueller**（`pullmoll`） | **本轮定名**：德国、2002–2006、**ANSI C（67 `.c`/67 `.h`，零 `.cpp`）+ Cygwin + 浏览器界面**（实为 Freenet FCP 兼容匿名发布节点，非文件共享客户端）；时区与平台双否。见 `entropy-verification.md` |
| **LimeWire 团队**（Greg Bildson、Christopher Rohrs、Adam Fisk、Sam Berlin 等 18 人具名） | **本轮定名**：Java/Swing 多人团队（3.4.5 有 819 个 `.java`，仅 34 个 Win32/ATL JNI 桥接 `.cpp` 且无署名）；多数人有宣誓证词/论坛曝光 → 平台与低曝光双否。见 `limewire-developers-followup.md` |
| **iMesh 创始团队**（Uri Nadav、David Habousha） | 以色列（iMesh-Israel, Or Yehuda）→ **时区直接否**；1999 年原客户端开发者（B 级，Globes/ynet）。见 `morpheus-imesh-developers-followup.md` |
| **Darrell Smith**（StreamCast CTO） | 平台/年代与画像极合（Windows 原生 C++ 桌面 P2P，2000–2006），但**联邦法院两次宣誓陈述反复具名 → 曝光度硬否**；Scottsdale AZ = UTC-7 亦非最贴合档 |

---

## 未解决的缺口（下一步该挖的）

1. **Soulseek 的作者分工与国籍**（Nir Arbel vs Sean Delaney）——**分工已结（Arbel = lead programmer，Delaney 无法确认）**；Arbel 的**生年/地点/时区仍是缺口**（2003 Slyck 采访全文未给，`soulseek.com` 现为停放域名，whois 无历史线索）。
2. **Kevin Hearn 的语言/编译器与独立出生资料**——**编译器已结（Frontcode 公司栈 = MSVC/MFC，4 份 PE 跟进）**；**生年条目本轮被推翻**：Wikidata 的 1969-07-03 属**同名音乐人**，Hearn 本人**无维基条目、无任何已核出生资料**（`birth-record-audit.md`）。剩余路径：安省/联邦公司档案只有董事与地址、无 DOB；2003 Slyck 采访无年龄线索 → 目前**无可得路径**。
3. **"Swabby"（Gnucleus）的姓名、地点、是否 WTL（非 MFC）** —— **已结**：John Marshall、Boston、低曝光；GUI 是 **MFC**（非 WTL），故并未"高于 Shareaza"。见 `john-marshall-gnucleus-verification.md`。
4. **Falco 的生年与 BearShare 具体技术栈**——**生年/地点已结**：≈1970–1971、Miami Beach FL（UTC-5）；**技术栈半结**：2000-12-04 首发公告自述"网络子系统用纯 C++、独立 FreePeers Agent DLL、多线程非阻塞"，但 **GUI 工具链与"不用 MFC"仍无原话**。见 `falco-resume-timeline.md`。
5. **LimeWire 的 Java 开发者名单**——**已结**：18 人具名、34 个 CVS 账号、法庭 Doc 178 ¶39 逐人职务与起止时间；结论是**Java 团队，全员排除**。见 `limewire-developers-followup.md`。
6. **Morpheus/StreamCast、iMesh 的开发者**——**本轮已委派深挖**，结论见 `morpheus-imesh-developers-followup.md`。
7. **Entropy 作者**——**已结**：Juergen Buchmueller（`pullmoll`），德国，ANSI C + Cygwin + 浏览器界面，2002–2006，Freenet FCP 兼容节点；平台与时区双否，**移出候选**。见 `entropy-verification.md`。

> 注：v1 里我列过的研究系统 "Rat" 无法证实存在——本轮检索未找到 2009 年前名为 Rat 的 P2P 研究系统（相近的是 Ants/Mantis、RShare/StealthNet）。已从名单中移除。

---

## 下一步（建议顺序）— 执行状态（本轮核对）

| # | 原定下一步 | 状态 | 落点 |
|---|---|---|---|
| 1 | 跑 Rohrer MUTE 的 12 项代码指纹 + 文字检验 | **已完成** | `rohrer-verification.md`、`p2p-code-audit-round1.md`、`rohrer-p2p-followup.md` |
| 2a | 取 Falco 简历 PDF 定生年 | **已完成（本轮）** | `falco-resume-timeline.md`（生年收敛 ≈1970–1971；地点 Miami Beach = UTC-5） |
| 2b | 取 Gnucleus 源码验 WTL、跑指纹 | **已完成** | `gnucleus-verification.md`、`john-marshall-gnucleus-verification.md`（结论：**明确 MFC**，非 WTL） |
| 3 | Hearn / Soulseek / Morpheus 档案考古 | **大部分完成**（Morpheus 见缺口 6） | Hearn：`kevin-hearn-verification.md` + 4 份 frontcode/winmx/PE 跟进；Soulseek：`nir-arbel-verification.md`、`sean-delaney-verification.md` |
| 4 | 按 §"未解决的缺口" 1–7 逐条补档 | **进行中** | 见下方缺口对账表 |

### 缺口 1–7 对账

| 缺口 | 状态 | 落点 / 剩余 |
|---|---|---|
| 1 Soulseek 作者分工与国籍 | **分工已有结论；国籍/时区仍缺口** | Slyck 2003 原始采访只认 **Nir Arbel = lead programmer**；Delaney 无法独立确认（`sean-delaney-verification.md`）。Arbel 生年/地点本轮检索仍无结果 → 保持未核 |
| 2 Hearn 语言/编译器 + 出生资料 | **编译器/公司栈已完成；出生资料本轮出问题** | PE 工具链 4 份跟进已把 Frontcode 定在 MSVC/MFC 公司栈（`winmx-pe-toolchain-followup.md` 等）。**生年原记录 1969-07-03 本轮被证明是同名撞人 → 撤回为未核**（`birth-record-audit.md`） |
| 3 Swabby 姓名/地点/是否 WTL | **已完成** | `john-marshall-gnucleus-verification.md`：Boston、低曝光、Gnucleus developer 身份确认；GUI 为 **MFC**（非 WTL） |
| 4 Falco 生年与 BearShare 技术栈 | **生年+时区已完成；技术栈仍未核** | `falco-resume-timeline.md`。GUI 工具链（是否真不用 MFC）仍缺一手原话；早期 BearShare PE 三条路径全失败，且 archive.org 那份 "BearShare 5.2" 是**现代广告捆绑包**（已记入陷阱清单） |
| 5 LimeWire Java 开发者名单 | **本轮已完成** | `limewire-developers-followup.md`：34 个 CVS 账号 / 18 人具名（Bildson、Rohrs、Fisk、Berlin、Thadani、Daswani、Singla、Soule、Vogl、Kapoor、Nicponski、Schmidt、Naito、Faaborg、Kapsi、Berger、Magdsick、Kornfilt、Leon、Olsen），三代官方 about 名单可定年；**Java/Swing + 高曝光 → 全部排除** |
| 6 Morpheus/StreamCast、iMesh 开发者 | **本轮已完成，假设成立** | `morpheus-imesh-developers-followup.md`：*MGM v. Grokster* 最高法院联合附录 Vol I–III + 454 F. Supp. 2d 966 挖出 **Darrell Smith（CTO/"chief software developer"）、Paul Panetti（"software engineer"）、Rob Adamson（写了 Morpheus 2.0 Media 段）、Kirk Headley、Steve Russell**；FastTrack 内核实为爱沙尼亚 **Ahti Heinla/Priit Kasesalu/Jaan Tallinn**；iMesh 创始人为以色列 **Uri Nadav/David Habousha** |
| 7 Entropy 作者 | **本轮已完成** | `entropy-verification.md`：**Juergen Buchmueller（`pullmoll`），德国**；ANSI C + Cygwin + 浏览器界面、Freenet FCP 兼容节点、2002–2006；**移出候选**。短名单原条目 5 处事实错误已修正 |

### 本轮（续做"下一步"）小结

1. **"下一步（建议顺序）"1–4 全部执行完毕**；"未解决的缺口"1–7 中 **5 项结案**，剩下 2 项（Soulseek/Nir Arbel 的生年-时区、Hearn 的生年）经本轮核实属**当前无可得路径**，不是没做。
2. **两处必须更正的事实**：
   - **Kevin Hearn 的 1969-07-03 / Grimsby 是同名撞人**（Barenaked Ladies 吉他手）→ 生年撤回为未核（`birth-record-audit.md`）。
   - **Entropy 条目 5 处描述错误**（不是文件共享客户端、起始年 2002 不是 2001、从未进 Debian、Windows 版是 ANSI C/Cygwin/浏览器界面、作者德国）→ 移出候选（`entropy-verification.md`）；另 **`mpesrc1.zip` 是 Gnucleus 源码不是 Morpheus 源码**（`morpheus-imesh-developers-followup.md`）。
3. **新增候选（Tier B+）**：**Rob Adamson**（Morpheus 2.0，Win32 原生 C++，极低曝光）与 **Paul Panetti**（"software engineer"）—— 两人都是本轮从诉讼记录里首次具名，**生年/时区全未核**，是名单里唯一还有补档价值的新增项。
4. **排序净变化**：Rohrer 仍居第一（唯一 wxWidgets 逐字对上）；**Falco 补上生年（≈1970–1971）与时区（Miami Beach UTC-5）**，四项硬门槛现在都在"人"这一侧成立，卡点只剩"无同期代码"；**Hearn 的世代门槛空缺**；Tom Pepper 的生年/时区都降为维基单源。
5. **下一轮建议**：① 给 Adamson/Panetti 补生年与地点（诉讼附件、律师函、职业社交档案）；② 继续找 Falco 讲 GUI 工具链的一手原话（CppCast 86 转录、Boost 邮件列表归档、旧论坛）；③ 若 Morpheus 2.0（Gnutella 版）客户端二进制或源码流出，可第一次给 Adamson 做代码指纹；④ 方法论沉淀：**闭源 P2P 作者藏在 archive.org 的 `micro_IA…` 最高法院联合附录史料里**，比追源码镜像有效得多。

## 已完成代码/源码复核索引

| 候选/项目 | 结果文件 | 核心结论 |
|---|---|---|
| Jason Rohrer / MUTE | `rohrer-verification.md` | 画像极合，代码指纹严重不合；wxWidgets 命中但 `if(x)`/tab/指针/命名冲突 |
| Gnucleus / John Marshall? | `gnucleus-verification.md` | Windows C++ 但明确 MFC；身份未核 |
| Justin Frankel / WASTE | `waste-verification.md` | P2P/加密强；原始源码本轮未取得，不判代码 |
| eMule | `emule-verification.md` | C++ 局部风格接近；tab/MFC/欧洲时区冲突 |
| DC++ | `dcplusplus-verification.md` | C++ 局部风格中等接近；tab/`if(x)`/波兰时区冲突 |
| Bram Cohen / BitTorrent | `bittorrent-verification.md` | P2P 极强；Python/Unix 硬冲突 |
| OpenNap / Drscholl | `opennap-verification.md` | `if(x)`/Allman 接近；纯 C、tab、块注释冲突 |
| Jed McCaleb / eDonkey | `edonkey-verification.md` | P2P 强；无可归属原始源码 |
| Zooko / Tahoe-LAFS | `zooko-verification.md` | 密码朋克/P2P 强；Python/C/Unix 冲突 |
| RetroShare | `retroshare-verification.md` | C++/加密强；Qt、tab、法国时区冲突 |
| GNUnet | `gnunet-verification.md` | 4 空格/`if (x)`/Allman 很接近；纯 C/德国冲突 |
| giFT | `gift-verification.md` | 源码受限；C/Unix 方向 |
| Ares Galaxy | `ares-verification.md` | Delphi/Pascal，直接排除 |
| LimeWire | `limewire-verification.md` | Java 团队工程，不能归给单一候选 |
| I2P | `i2p-verification.md` | 匿名行为像；Java，代码排除 |
| Kevin Hearn / WinMX | `kevin-hearn-verification.md` | 1969-07-03 二手记录、安大略 UTC-5、低曝光、WPNP；闭源是关键缺口 |
| Jordan Ritter / Napster | `jordan-ritter-verification.md` | 1978-02-01、美国、Napster 后端核心；闭源且非桌面 GUI |
| Vincent Falco / BearShare | `falco-verification.md` | 2001 作者归属与 2006 法律文件 developer 身份确认；C++ 强，但生年/地点/源码未知 |
| Justin Frankel / Gnutella | `justin-frankel-verification.md` | 1978、Arizona、Gnutella 主要作者、Windows 软件背景强；原始源码缺失，公开度较高 |
| Ian Clarke / Freenet | `ian-clarke-verification.md` | 1977、Freenet 原始设计者；协议/匿名方向强，但 Java/爱尔兰背景与 C++画像冲突 |
| Spencer Kimball / gnubile | `spencer-kimball-verification.md` | 1974、Berkeley、Gnutella Unix/Linux 客户端共同作者；平台与 Windows C++冲突 |
| Bryan Mayland / Gnutella clone | `bryan-mayland-verification.md` | 2000 年首个 clone、Tampa、Win32/Delphi 主力、约 1973–74 间接年龄；原始源码已取得，Delphi 硬冲突 |
| Ian Hall-Beyer / Gnutella | `ian-hall-beyer-verification.md` | 2000 年早期 Gnutella networking geek/站点维护者；生年、地点、语言、源码未知 |
| Sebastien Lambla / Gnutella | `sebastien-lambla-verification.md` | 2000 年 18 岁、Monaco、早期 clone 开发者；年龄/欧洲/.NET 路线冲突 |
| Nathan Moinvaziri / Gnutella | `nathan-moinvaziri-verification.md` | 2000 年 16 岁、Phoenix、Windows/C/Visual Studio；年龄明显偏年轻，源码未知 |
| Sean Delaney / Soulseek | `sean-delaney-verification.md` | 核心开发者归属未证；Slyck 只确认 Nir Arbel 为 lead programmer |
| John Marshall / Swabby / Gnucleus | `john-marshall-gnucleus-verification.md` | Boston、低曝光、论坛签名确认身份和 Gnucleus developer；MFC 与 wxWidgets 冲突，生年/完整源码未知 |
| Jacek Sieka / DC++ | `jacek-sieka-verification.md` | DC++主要 C++ 开发者；4 空格接近但代码家族样本括号/指针/现代化冲突，时区与生年未核实 |
| Jed McCaleb / eDonkey | `jed-mccaleb-verification.md` | 1975、美国、2000 创办 MetaMachine；LA Times 同期称其为 lead programmer，确认个人编程路径与 eDonkey 技术职责；原始 C++/Windows 源码仍闭源 |
| Sam Yagan / eDonkey | `sam-yagan-verification.md` | 1977、Chicago、MetaMachine CEO/公共代表；非明确代码作者，公开度高 |
| Shawn Fanning / Napster | `shawn-fanning-verification.md` | 1999 客户端 lead engineer、美国东北部；高曝光、中心化架构、源码和生年未核 |
| Sean Parker / Napster | `sean-parker-verification.md` | 1979、Virginia、联合创始人/融资角色；非核心代码作者，公开度高 |
| Jordan Mendelson / Napster | `jordan-mendelson-verification.md` | Napster chief architect；生年、地点、语言和源码均未核实 |
| Nir Arbel / Soulseek | `nir-arbel-verification.md` | Slyck 原始采访直接确认 lead programmer；Linux server/中心化架构与 Bitcoin Windows/wxWidgets 冲突，生年/地点/源码未知 |
| Tom Pepper / NINJAM 代理 | `tom-pepper-verification.md` | 代理样本在格式骨架上接近；无法归因 Gnutella 原始代码 |
| Gene Kan / gnubile | `gene-kan-verification.md` | CNET 同期确认 Unix 版 Gnutella 开发者；约 1976–77、Berkeley/北加州；P2P 强但 Unix 平台与 Windows/wxWidgets 冲突，2002 年去世 |
| Perfect Dark / Kaichō | `perfect-dark-verification.md` | 匿名 Windows C++ 形态；源码不可得、日本时区 |
| Winny / Isamu Kaneko | `winny-verification.md` | 单人 Windows C++；tab/K&R/日本时区冲突 |
| Jabberd / Jeremie Miller | `jabberd-verification.md` | 北美网络协议邻接；C/Unix，非严格 P2P |
| David Mazières / SFS | `mazieres-verification.md` | Kademlia/SFS 协议相关；源码受限、Unix/学术 |
| Freenet / Ian Clarke | `freenet-verification.md` | 匿名 P2P 强；Java/欧洲冲突 |
| µTorrent / Ludvig Strigeus | `utorrent-verification.md` | 单人 Windows C++ 形态强；1981/瑞典/闭源 |
| Gnut / gnubile | `gnut-verification.md` | 早期 P2P 记录；源码不可得 |
| Mojo Nation / Mnet | `mojonation-verification.md` | Python/密码通信；平台冲突 |
| PeerProject | `peerproject-verification.md` | Windows P2P 生态对照；tab/MFC 传统明显 |
| gtk-gnutella | `gtk-gnutella-verification.md` | `if (x)` 接近；典型 Unix C |
| libtorrent | `libtorrent-verification.md` | `if`/Allman/指针接近；现代 C++/tab/瑞典冲突 |
| Vincent Falco / 简历时间线 | `falco-resume-timeline.md` | 生年收敛 **≈1970–1971**（简历三条锚点）；**Miami Beach, FL = UTC-5**（Wired 2001-10）；"不用 MFC"仍 [U]；早期 BearShare PE 三路全败，且 archive.org "BearShare 5.2" 是**现代捆绑包**（陷阱） |
| 生年来源审计 | `birth-record-audit.md` | **Kevin Hearn 的 1969-07-03 / Grimsby 系同名撞人（Barenaked Ladies 吉他手）** → 撤回为未核；Tom Pepper/Strigeus/Zooko/Clarke/Frankel 生年只是**维基单源** |
| LimeWire 开发者名单 | `limewire-developers-followup.md` | 34 CVS 账号 / 18 人具名；*Arista v. Lime Wire* Doc 178 ¶39 逐人职务与起止；**Java/Swing + 高曝光 → 全员排除** |
| Entropy / Juergen Buchmueller | `entropy-verification.md` | 作者定名：德国 `pullmoll`；实为 Freenet FCP 匿名发布节点（2002–2006）；ANSI C + Cygwin + 浏览器界面；**平台/时区双否** |
| **候选评分卡（本轮新增）** | `candidate-scorecard.md` | 按画像 10 轴加权（代码 18 + 文字 9 为最重两轴）量化：**Rohrer 76 / Falco 66 / Frankel 63 / Marshall 58 / Hearn 53 / Pepper 52 / McCaleb 52 / Zooko 51 / Arbel 44**；Tier B+ **Smith 45 / Adamson 44 / Panetti 41**。未核项按 50% 保守计入 |
| Morpheus / StreamCast + iMesh | `morpheus-imesh-developers-followup.md` | 诉讼记录路线成立：**Darrell Smith**（CTO/"chief software developer"，Scottsdale AZ=UTC-7，高曝光）、**Paul Panetti**、**Rob Adamson**（Morpheus 2.0，Win32 C++，极低曝光）；FastTrack 内核 = Heinla/Kasesalu/Tallinn（爱沙尼亚）；iMesh 创始人 = Nadav/Habousha（以色列）；`mpesrc1.zip` 实为 **Gnucleus** 源码 |

口径文件：`satoshi-profile.md`（画像）、`candidate-scorecard.md`（逐轴评分）、`profile-vs-candidates.md`（上一份名单逐轴比对）、`stokes-verification.md`（复核方法）、`birth-record-audit.md`（生年证据分级新口径）。
