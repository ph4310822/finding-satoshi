# 比特币 v0.1.0 与同期 P2P 开源项目网络层代码对比：中本聪工程能力的源码级解剖报告

> **研究缘起与定位**：本报告首先系统核查公开领域是否已有“通过对比比特币 P2P 代码实现与其他 P2P 项目代码实现来评估中本聪工程能力”的研究；在确认公开领域存在明显空白后，直接提取 **Bitcoin v0.1.0**（2009-01）与 **4 个 2000–2008 年同期主流 C++ P2P 代码库**（Shareaza、aMule 2.1.3、DC++、libtorrent-rasterbar `RC_0_14`）的一手网络层源码，围绕六大工程维度开展逐行对照审计。
>
> **方法论原则**：沿用本仓库一贯口径，严格区分**源码级硬事实（含精确文件名、行号与 SHA-256 溯源）**、**阶段/问题域混淆控制（刻意减法 vs 真实经验边界）**与**对中本聪人物画像的推断**。
>
> **写作日期**：2026-12-31

---

## 一、先行文献核查：公开领域是否已有同类研究？

经跨中英文技术社区、安全博客、学术归因研究与本仓库既有归档系统检索，结论明确：**公开领域尚未出现系统性的、基于一手源码横向对照多个 P2P 项目的“中本聪 P2P 工程能力评估报告”。** 现有讨论分散为四个互相割裂的象限，均未能覆盖本报告的核心切口：

| 既有研究/讨论类型 | 代表来源 | 核心内容 | 与本课题的差距（为何构成空白） |
|---|---|---|---|
| **1. 单点源码对比短评** | **Robert Graham**（Errata Security），被 `whowrotebitcoin.com` 引述 | 直接对比 `Shareaza 2.0` 与 `Bitcoin 0.1` 的 Sockets 代码，指出 Shareaza 网络层老练健壮，而中本聪的 socket 代码是“教科书级别”，存在非阻塞 `connect()` 在进行中（in-progress）与 `send()` 部分发送等典型隐患，借此否定“二者同作者（Michael Stokes）” | **唯一真正触及“跨项目 P2P 代码实现 → 工程经验水平”的公开评述**，但仅有一段短评、仅对照 Shareaza 一家、仅停留在底层 socket API 单一层面，未做系统拆解，也未评估中本聪在协议、并发、缓冲、对抗设计上的反差 |
| **2. 代码风格计量（Stylometry）** | **Zigher Research**（Edition 20，`#code`，305 个 2009 前库含 36 个 P2P/Net 库）、`whowrotebitcoin.com`、本仓库 `02-p2p-candidates/` 与 `04-pre2008-oss-and-stylometry/` | 统计缩进、大括号、匈牙利命名、`C` 前缀类、宏指纹与 MFC/wx 框架剥离 | 聚焦**作者身份归因**（写代码“像谁”），不评估网络工程质量、并发安全、流控、DoS 防护与系统权衡能力（写代码“水平如何”） |
| **3. 单一代码库审计与印象点评** | **Dan Kaminsky**（2011 审计安全设计，称具 *"alien quality"*）、**Gregory Maxwell**（反驳 *"script-kiddie"* 论）、**Gavin Andresen**（评初期代码约 B+、单体大文件）、**Ray Dillinger**（早期审阅，赞密码学衔接紧密、批浮点与耦合）、**Jeff Garzik**（称像物理学家/学者写的原型代码）、Bitcoin Wiki / Bitcoin Takeover `net.cpp` 导读 | 从安全、架构或 C++ 整洁度角度评价 Bitcoin v0.1 | 全部属于**“就比特币论比特币”**，缺乏 2000–2008 年同期 P2P 开源实现作为工程对照基线（Baseline），导致评价极易滑向两极（要么贬为“业余面条代码”，要么神化为“全能工程之神”） |
| **4. 教科书式宏观拓扑对比** | 各类论文、技术博客对 Gnutella / eMule / BitTorrent / Kademlia DHT 与 Bitcoin 的对比 | 停留在“非结构化泛洪 vs DHT”、“Tit-for-Tat vs PoW”、“中心 Tracker vs DNS/IRC Seed”的概念层 | **完全不触及真实 C++ 网络源码实现**，无法回答“中本聪的工程功底究竟强在哪里、弱在哪里、受过何种工程训练” |

**文献核查小结**：Robert Graham 撕开了一个极有价值的口子（发现中本聪在底层 socket 工程熟练度上与职业 P2P 客户端作者存在断层），但后续研究几乎全被“找中本聪是谁”的风格计量吸走了，没有人把**底层 socket 缺陷**与**高层协议/对抗工程造诣**放在同一张多项目源码对照表上做系统解剖。

---

## 二、审计样本与对照设计（5 大 C++ P2P 代码库）

为避免“拿现代库欺负 2008 年老代码”或“跨语言/跨框架失真”，本报告刻意选取 **4 个 2001–2008 年代、均采用 C++ 编写的经典 P2P 开源项目**与 Bitcoin v0.1.0 组成受控对照组：

| 项目与版本 | 时代与主要作者 | GUI / 系统栈 | 对照设计意图（控制变量） | 本次一手核验核心文件 |
|---|---|---|---|---|
| **Bitcoin v0.1.0** | 2009-01，Satoshi Nakamoto（单人） | Windows C++98 / **wxWidgets** / Raw WinSock2 (`select`) | 被审计目标 | `net.cpp` (1,067 行)、`net.h` (856 行)、`irc.cpp` (288 行)、`main.cpp` (P2P 段 1,610–2,135 行)、`util.h` (399 行)、`serialize.h` (1,151 行) |
| **Shareaza**（2.x 系） | 2002–2008+，Michael Stokes 起步（Windows P2P 团队） | Windows C++ / **MFC** / 原生 `WSAEventSelect` + `WSAAccept` | **Robert Graham 直接点名的对照组**；检验同属 Windows 桌面 C++ 传统下，资深多协议 P2P 客户端（G1/G2/eD2k/BT）的 WinSock 实战深度 | `Connection.cpp` (957 行)、`Network.cpp` (1,586 行)、`Handshakes.cpp` (373 行)、`Neighbour.cpp` (598 行) |
| **aMule 2.1.3** | 2003–2006（派生自 2002 Merkur eMule） | 跨平台 C++ / **wxWidgets**（`wxSocketClient` / `wxThread`） | **同框架对照组（wxWidgets vs wxWidgets）**；检验在完全相同的 wxWidgets 生态下，成熟 P2P 客户端（eD2k + Kademlia DHT）如何处理流控、分包与并发（本仓库本地已归档原包） | `EMSocket.cpp` (775 行)、`ListenSocket.cpp` (275 行)、`UploadBandwidthThrottler.cpp` (550 行) |
| **DC++** | 2001–2008，Jacek Sieka（核心单人主导多年） | Windows C++ / **WTL** / Raw BSD/WinSock (**`select()`**) | **同底层原语 + 单人主导对照组**；同样手写 C++ 封装原生 `select()` 与 SOCKS 代理，直接暴露同样用 `select()` 时的工程老练度差异 | `Socket.cpp` (628 行)、`BufferedSocket.cpp` (464 行)、`ConnectionManager.cpp` (745 行) |
| **libtorrent-rasterbar `RC_0_14`** | 2005–2008，Arvid Norberg（核心单人主导） | 跨平台现代 C++ / **Boost.Asio**（异步 Proactor） | **2008 年前 C++ P2P 工程天花板对照组**；展示同期顶尖单人/小团队 C++ 网络库在异步 I/O、零拷贝、背压、超时状态机上的极限水准 | `peer_connection.cpp` (4,210 行)、`bt_peer_connection.cpp` (2,764 行)、`session_impl.cpp` (2,683 行) |

---

## 三、核心发现总览：极度不对称的「双峰型工程能力画像」

源码逐行对照揭示了一个远比“好程序员 / 差程序员”二元论更深刻的结论：**中本聪在 Bitcoin v0.1.0 的 P2P 实现中呈现出极其陡峭的能力断层（Asymmetric / Bimodal Engineering Profile）**——在“系统边界向下（OS / WinSock 底层与高并发网络流控）”明显弱于同期职业 P2P 客户端作者，但在“数据结构抽象、安全防御意识、协议前瞻性与对抗性分布式算法”层面则达到顶级架构师甚至降维领先的水准。

| 工程维度 | Bitcoin v0.1.0（Satoshi）源码实证 | 同期 4 大 P2P 基准源码实证 | 相对工程水准定位 |
|---|---|---|---|
| **1. 底层 Socket API 与 WinSock 熟练度** | 阻塞 `connect()`；`select()` 错用 Unix `0..hSocketMax` 循环无视 WinSock `FD_SETSIZE=64`；`send()` 错误不查 `WSAGetLastError()` 且不设断连；`irc.cpp` 单字节 `recv(..., 1)` + 不可达死代码 `else`；`gethostbyname` 裸解引用 | Shareaza（`WSAEventSelect` + `WSAConnect` + `TCP_NODELAY`）；DC++（`select` 同时查 `wfd+efd` + `SO_ERROR` + `EINTR` 重试 + `writeAll`/`readAll`）；aMule（`wxSOCKET_NOWAIT` + `WOULDBLOCK`）；libtorrent（`Boost.Asio` 异步 + `iovec` 零拷贝） | **显著偏弱**（教科书/中小规模工具级，缺失职业 P2P 肌肉记忆） |
| **2. 连接治理、流控与网络层 DoS 防护** | `accept()` 无上限且与出站共享 `nMaxConnections = 15`（15 入站即冻结出站拨号）；`vRecv` 无上限（单包允 256 MB）；无连接/握手/读写超时踢出；`addr`/`inv`/`getblocks` 无数组上限；无带宽计量与优先级队列 | Shareaza（`WSAAccept` 内核态黑名单 `AcceptCheck` + `TCPBandwidthMeter` + `DelayClose`）；aMule（`UploadBandwidthThrottler` 独立线程 + 控制/数据双队列 + `TooManySockets` 停听）；DC++（`MAX_COMMAND_LENGTH` + 30s 超时）；libtorrent（5 类精细超时 + 磁盘背压 + 分层令牌桶） | **明显欠缺**（未受公网大规模并发与恶意流量实战洗礼） |
| **3. 缓冲区、内存安全与二进制协议抽象** | 自研 `CDataStream` 滑动读指针（`nReadPos` 实现 $O(1)$ 前向擦除与回退）+ `secure_allocator` 析构清零 + 魔数防对齐/非 UTF-8 设计 + IPv6 预留 16 字节 + `SetVersion(min)` 版本协商 + `SER_BLOCKHEADERONLY` 预埋 | Shareaza `CBuffer`、aMule 手动 `pendingHeader`、DC++ 文本/zlib/数据三态机、libtorrent `iovec` 磁盘直写缓冲 | **中上至优秀**（老派 C++98 抽象老道，协议前瞻性极强） |
| **4. 并发、锁封装与容错工程** | 自写 `CRITICAL_BLOCK`/`TRY_CRITICAL_BLOCK` 宏（含 `__FILE__`/`__LINE__` 死锁追踪与 `break` 断言捕获）；断连节点 5 分钟延迟引用计数回收 + 四重嵌套 `TRY_CRITICAL_BLOCK` 防死锁；`BeginMessage/EndMessage/AbortMessage` 异常安全事务 + 内置 `nDropMessagesTest` 混沌丢包钩子；但全局粗锁 + `Sleep` 轮询 | Shareaza（事件唤醒线程 + `CQuickLock`）；aMule（`wxMutexLocker` + 事件回调）；DC++（每连接 `BufferedSocket` 线程 + 任务队列）；libtorrent（Boost.Asio 单 I/O 线程无锁化事件循环） | **中上但偏老派**（具备扎实 Win32 并发防雷意识，但未采用现代事件驱动架构） |
| **5. 节点发现、NAT 与冷启动实用主义** | 288 行 `irc.cpp`（Freenode `#bitcoin` + Base58Check 校验昵称）零基础设施冷启动 + Day-1 内置 SOCKS4 代理；但 HTTP 硬编码 2 站抓取外网 IP、无 UPnP、RFC1918 漏判 `172.16/12` | Shareaza（3 级 UPnP + Win 防火墙 API + HostCache + 异步 DNS）；aMule（eD2k + Kademlia DHT）；DC++（Hub + SOCKS5 UDP Relay）；libtorrent（Tracker + DHT + PEX + UPnP/NAT-PMP） | **极致 MVP 黑客实用主义**（主动绕开 DHT/UPnP 泥潭，优先保障 Tor/代理） |
| **6. 分布式对抗算法与架构安全直觉** | Class-C (`/24`) 随机分桶抗地址洪泛/Sybil + 指数退避加确定性抖动；`INV→GETDATA` + `AskFor` 2 分钟错峰容灾队列；$O(\log H)$ `CBlockLocator` 同步；孤儿交易 DAG 依赖 BFS 递归入池；中位数时间校准；生日悖论 `meet-in-the-middle` 广播订阅（手推 $1-0.99^{1000}=99.995\%$）；WinXP 手写栈随机化宏；信任完全从传输层解耦到密码学账本 | 传统 P2P 聚焦文件搜索、分块调度与带宽互惠（Tit-for-Tat / 积分队列），传输层极复杂但缺乏全局拜占庭共识边界 | **降维级顶尖**（顶级分布式安全架构师水准，远超传统文件共享 P2P） |

---

## 四、六大维度逐行源码解剖

### 维度一：底层 Socket API 与 WinSock 肌肉记忆（最明显的短板）

这一维度直接复现并大幅扩展了 Robert Graham 的观察——**凡是需要长年维护高并发公网 WinSock 客户端才会刻入肌肉记忆的细节，Bitcoin v0.1.0 几乎全线失守**：

1. **最具诊断力的“跨平台教科书错位 Bug”：`select()` 失败后的 `0..hSocketMax` 循环（`net.cpp:540-548`）**
   ```cpp
   // bitcoin-0.1.0/src/net.cpp:540-548
   if (nSelect == SOCKET_ERROR)
   {
       int nErr = WSAGetLastError();
       printf("select failed: %d\n", nErr);
       for (int i = 0; i <= hSocketMax; i++)
       {
           FD_SET(i, &fdsetRecv);
           FD_SET(i, &fdsetSend);
       }
       Sleep(timeout.tv_usec/1000);
   }
   ```
   - **硬伤解析**：在 POSIX/Unix 上，文件描述符是从 `0` 开始分配的小连续整数，且 `fd_set` 是位图；但在 **Windows WinSock** 中，`SOCKET` 是内核句柄（典型值常为 `184`、`312`、`1600` 等不连续整数），而 `fd_set` 实际上是一个**默认容量仅 `FD_SETSIZE = 64` 的 `SOCKET` 数组**（`fd_array[64]`）！当 `select()` 出错时，循环 `0..hSocketMax` 会把 `0, 1, 2, ..., 63` 这些根本不是合法 socket 的假数字塞满整个 `fd_set`，64 之后的真实句柄全部被 WinSock `FD_SET` 宏静默丢弃。
   - **对照**：
     - **DC++**（同样手写原生 `select()`，`Socket.cpp:462-510`）：从不遍历整数区间，而是精准 `FD_SET(sock, &rfd/wfd/efd)`，并在 `EINTR` 时 `do...while` 重试；更关键的是，在非阻塞 `connect()` 等待阶段（`Socket.cpp:475-492`），Jacek Sieka 明确同时监听 `wfd` **和 `efd`**（Windows 上非阻塞 `connect` 失败是经由 `exceptfds` 而非 `writefds` 通知的！），随后调用 `getsockopt(sock, SOL_SOCKET, SO_ERROR, ...)` 取出异步连接错误码。
     - **Shareaza**（`Connection.cpp:207-247, 345-368`）：根本绕开了 `select()` 的 64 句柄上限，直接使用 Windows 原生 `WSAEventSelect` + `WSAEnumNetworkEvents`，异步处理 `FD_CONNECT` / `FD_READ` / `FD_WRITE` / `FD_CLOSE`，且显式设置 `TCP_NODELAY` 与 `SO_REUSEADDR`（监听端还用了 `SO_EXCLUSIVEADDRUSE`，见 `Handshakes.cpp:96`）。

2. **阻塞 `connect()` 与非阻塞时序颠倒（`net.cpp:49-54, 357`）**
   - `ConnectSocket()` 中 `connect()` 是**同步阻塞**调用，直到返回成功之后才在 `ConnectNode()` 第 357 行调用 `ioctlsocket(hSocket, FIONBIO, &nOne)` 设为非阻塞。一旦目标 IP 被防火墙黑洞丢弃，整个 `ThreadOpenConnections` 线程会被 Windows 默认 TCP SYN 超时卡死 20 秒以上。
   - 反观 **Shareaza**（`Connection.cpp:213-244`）在 `WSAConnect` **之前**设置 `FIONBIO` 并正确处理 `WSAEWOULDBLOCK`；**DC++**（`BufferedSocket.cpp:99-127`）在 `setSocket()` 中先设非阻塞再异步 `wait(POLL_TIMEOUT, WAIT_CONNECT)` 并执行 30 秒超时控制；**libtorrent 0.14**（`peer_connection.cpp:3840`）全程 `m_socket->async_connect()` 零阻塞。

3. **部分发送/接收（Short Send/Recv）与错误码盲区**
   - **主循环 `send()`（`net.cpp:641-665`）**：当 `send()` 返回负值时，中本聪只打印 `printf("send error %d\n", nBytes);`（甚至打的是返回值 `-1` 而非 `WSAGetLastError()`！），既不区分 `WSAEWOULDBLOCK`（缓冲区满，正常）与 `WSAECONNRESET`（对端重置，应断开），也没有在真出错时置 `pnode->fDisconnect = true`！
   - **SOCKS4 握手（`net.cpp:65-75`）与 HTTP 探测（`net.cpp:97`）**：直接写 `if (send(...) != nSize)`、`if (recv(..., 8, 0) != 8)`，未做循环补发/补收；`GetMyExternalIP2()` 甚至未检查 `send()` 返回值。
   - **对照**：**Shareaza**（`Connection.cpp:583-595`）在 `OnWrite()` 中用 `while (nLimit)` 循环推进指针 `pData += nSend` 直到配额耗尽或遇到阻塞；**DC++**（`Socket.cpp:331-365`）封装了带超时与 `SO_SNDBUF` 分块的 `readAll()` / `writeAll()`；**aMule 2.1.3**（`EMSocket.cpp:575-605`）精确区分 `wxSOCKET_WOULDBLOCK`（置 `m_bBusy = true` 等 `OnSend` 回调）与其他真错误。

4. **`irc.cpp` 中的低级粗糙细节（`irc.cpp:57-105, 156`）**
   - **逐字节系统调用**：`RecvLine()`（`irc.cpp:63`）在紧循环中执行 `recv(hSocket, &c, 1, 0)`，每收 1 字节陷入一次内核态（且被 `GetMyExternalIP2()` 复用去读 HTTP 响应）。
   - **数学不可达死代码**：`irc.cpp:64-90` 依次写了 `if (nBytes > 0)` → `else if (nBytes <= 0)` → `else { // socket error ... WSAGetLastError() }`，第三个 `else` 分支**永远无法执行**（原作者显然是把 `nBytes == 0` 改成 `<= 0` 后忘了清理下面 10 行错误处理分支）。
   - **空指针与越界隐患**：`net.cpp:143, 159` 与 `irc.cpp:156` 调用 `gethostbyname(...)` 后**未判空**即解引用 `phostent->h_addr_list[0]`（断网或 DNS 失败即空指针崩溃）；`irc.cpp:101` 的 `if (vWords[0] == "PING")` 未检查 `vWords.empty()`。
   - **私网地址过滤遗漏**：`CAddress::IsRoutable()`（`net.h:263-266`）仅屏蔽了 `10.0.0.0/8`、`192.168.0.0/16`、`127.0.0.0/8` 和 `0.0.0.0/8`，遗漏了 RFC 1918 的 `172.16.0.0/12` 以及链路本地 `169.254.0.0/16`（对比 Shareaza `IsFirewalledAddress` + `IsReserved` 完整覆盖）。

---

### 维度二：连接治理、流控与网络层 DoS 防护（未受公网大规模实战洗礼）

如果说维度一暴露的是 WinSock 熟练度，维度二暴露的则是**是否经历过真实公网数十万恶意节点、慢速连接、吸血客户端与带宽拥塞的长期拷打**：

1. **入站无上限 + 入出站混用 `nMaxConnections = 15` 导致天然日食（Eclipse）**
   - `ThreadSocketHandler2` 接收新连接（`net.cpp:576-589`）**没有任何数量上限检查**（无限 `accept()` 并 `vNodes.push_back(pnode)`，直到突破 WinSock 64 句柄静默失效）。
   - 与此同时，`ThreadOpenConnections2`（`net.cpp:710-716`）用 `while (vNodes.size() >= 15)` 控制出站拨号——由于 `vNodes` 混装入站与出站节点，攻击者只需建立 **15 条入站连接**，就能彻底冻结受害节点的全部主动出站拨号，轻而易举将其孤立（Eclipse）。
   - **对照**：**Shareaza**（`Handshakes.cpp:337-357`）在 `WSAAccept` 阶段直接挂接内核态回调 `AcceptCheck`，IP 在黑名单直接 `CF_REJECT` 拒收；**aMule 2.1.3**（`ListenSocket.cpp:110-128`）在 `OnAccept()` 中调用 `TooManySockets(true)` 触发 `StopListening()` 主动停止接单背压；**libtorrent 0.14** 严格分离全局 `max_connections` 与单 torrent 配额，并对不活跃/无兴趣节点执行主动驱逐（`peer_connection.cpp:2972-2989`）。

2. **接收缓冲区无上限 + 慢速半包锁死（`net.cpp:609-620`, `main.cpp:1653-1662`）**
   - `ThreadSocketHandler2` 每次 `recv()` 无条件 `vRecv.resize(nPos + 0x10000)`，无任何总大小上限；`CMessageHeader::IsValid()`（`net.h:106`）允许单个消息高达 `0x10000000`（**256 MB**）。
   - 在 `ProcessMessages()`（`main.cpp:1653-1662`），若声称的 `nMessageSize > vRecv.size()`，代码回退消息头并执行 `Sleep(100)` 后 `break`——中本聪甚至自己留了一行极为诚实的注释：
     ```cpp
     ///// need a mechanism to give up waiting for overlong message size error
     ```
     加上全局无连接静默超时踢出机制，恶意节点只需发送一个合法 20 字节包头（声称长度 200 MB）再保持静默，就能让目标节点每次轮询空转并永久占用槽位。
   - **对照**：**DC++**（`BufferedSocket.cpp:225-227`）严格校验 `line.size() > SETTING(MAX_COMMAND_LENGTH)` 超限即抛异常断连；**libtorrent 0.14**（`peer_connection.cpp:2919-2995`）内置 **5 类精细超时状态机**（连接超时、握手超时 `handshake_timeout`、无活动超时 `m_timeout`、解阻塞 20 秒无请求超时、双向无兴趣超时），以及 `max_outstanding_disk_bytes_per_connection` 磁盘写背压（`peer_connection.cpp:3421`）防内存爆炸。

3. **协议放大与首节点同步单点卡死**
   - `addr`（`main.cpp:1750-1770`）与 `inv`（`main.cpp:1774-1792`）均无 vector 长度上限；`getblocks`（`main.cpp:1845-1865`）无单次返回上限（直接从 `pindex` 循环把整条主链推送到 `vInventoryToSend`）。
   - `version` 处理中的 `static bool fAskedForBlocks;`（`main.cpp:1730-1735`）只向**第一个连上的全节点**发送 `getblocks`；若该节点断线、作恶或响应极慢，客户端启动期间不会自动向其他节点重新发起初始区块下载。

4. **零带宽限速与零报文优先级**
   - Bitcoin v0.1.0 没有任何字节速率限制或控制/数据分流；而 **Shareaza**（`Connection.cpp:778-895`）实现了 1/10 秒粒度的环形滑动窗口 `TCPBandwidthMeter`，**aMule 2.1.3**（`EMSocket.cpp:475-620` + `UploadBandwidthThrottler.cpp`）实现了独立限速线程、MTU 感知分片 `minFragSize` 及 `m_control_queue`（控制包优先）/ `m_standard_queue`（数据包）双级调度，**libtorrent 0.14** 实现了 `session → torrent → peer` 分层令牌桶带宽分配。
   - *（注：带宽限速缺失很大程度属于问题域减法，详见第五节混淆控制。）*

---

### 维度三：缓冲区、内存安全与二进制协议抽象（中上至优秀：纠偏常见误判）

许多仅粗读 `net.cpp` 的评论者误以为 `vSend.erase(vSend.begin(), vSend.begin() + nBytes)`（`net.cpp:646`）是低效的 `std::vector` 头部搬移（$O(N)$ `memmove`），但**实查 `serialize.h:680-835` 直接推翻了这一误判，并暴露出中本聪相当扎实的 C++98 底层抽象功底**：

1. **自研 $O(1)$ 滑动读指针双端流 `CDataStream`（`serialize.h:692-835`）**
   - 中本聪在类注释中明确写明性能动机：
     > `// Fills with data in linear time; some stringstream implementations take N^2 time.`
     这表明他熟知早期 MSVC 6.0 / 传统 STL `stringstream` 的二次增长陷阱。
   - 在 `CDataStream::erase(first, last)`（`serialize.h:814-831`）中，针对前向擦除做了专门快路径——直接推进 `nReadPos = (last - vch.begin())`，实现 **$O(1)$ 零拷贝消费**，仅在读到尾部时一次性 `vch.clear()`；同样，消息头回退调用的 `insert(begin(), ...)`（`serialize.h:781-790`）也具备 `nReadPos -= (last - first)` 的 **$O(1)$ 原地回退快路径**！

2. **近乎偏执的内存安全习惯：`secure_allocator<char>`（`serialize.h:680-699`）**
   - `CDataStream` 底层容器定义为 `vector<char, secure_allocator<char> >`，其在 `deallocate()` 时强制 `memset(p, 0, sizeof(T) * n)` 清零内存。把密钥防残留分配器直接作为全系统序列化流（包括网络收发流）的默认底层，虽有轻微性能损耗，却极为鲜明地暴露出**密码学/安全工程背景者的防御习惯**。

3. **高度老道的二进制线协议（Wire Protocol）前瞻设计**
   - **自同步魔数设计（`net.h:49-52`）**：`0xf9, 0xbe, 0xb4, 0xd9`——注释写明三大挑选约束：非常用高位 ASCII、非合法 UTF-8 序列、任意字节对齐下均构成超大 4 字节整数，专门用于流错位后的可靠重同步。
   - **Day-1 IPv6 线格式兼容（`net.h:122-128`）**：虽只实现 IPv4，但 `CAddress` 在线协议上直接按 16 字节 IPv4-mapped IPv6（`pchReserved[12] = {0..0, 0xff, 0xff}` + `ip`）序列化，避免日后协议硬破坏。
   - **向前/向后兼容机制完整**：握手阶段双向协商 `SetVersion(min(pfrom->nVersion, VERSION))`（`main.cpp:1716-1717`）；`ProcessMessage` 末尾静默忽略未知命令以留出扩展空间（`main.cpp:2038`）；转发 `review` 等对象时明确保留原始字节流（`main.cpp:1932`：*"Relay the original message as-is in case it's a higher version than we know how to parse"*）；甚至在 v0.1.0 就把轻节点（SPV）序列化标志 `SER_BLOCKHEADERONLY`（`main.cpp:1722-1724`）接进了网络流。

---

### 维度四：并发、锁封装与容错工程（老派 Win32 桌面工程师特征鲜明）

对比 5 个项目的并发架构，中本聪呈现出一种**“结构偏原始（粗锁 + 轮询线程），但微观防御手法极为老练”**的典型 1990s–2000s Windows 桌面 C++ 风格：

1. **手写带死锁诊断与防 `break` 陷阱的 RAII 锁宏（`util.h:93-135`）**
   - 注释直接解释工程取舍：`// Could use wxCriticalSection for portability, but it doesn't support TryEnterCriticalSection`。
   - `CRITICAL_BLOCK(cs)` 与 `TRY_CRITICAL_BLOCK(cs)` 利用双层 `for` 宏构造作用域锁，不仅记录持锁源码位置（`cs.pszFile = __FILE__; cs.nLine = __LINE__;`）方便在调试器中抓死锁现场，还特意加上 `assert(("break caught by CRITICAL_BLOCK!", !fcriticalblockonce))` 防止开发者在宏块内误用 `break` 跳出外层循环。

2. **无死锁风险的延迟引用计数节点回收（`net.cpp:495-527`）**
   - 断连的 `CNode*` 并不立即 `delete`，而是移入 `vNodesDisconnected` 保留 5 分钟并等待 `GetRefCount() <= 0`，随后用**四重嵌套 `TRY_CRITICAL_BLOCK`**（依次试锁 `cs_vSend`、`cs_vRecv`、`cs_mapRequests`、`cs_inventory`）确认无任何工作线程持有该节点锁后才 `delete pnode`。这是一种相当老道的避免 Use-After-Free 与锁序反转死锁的手法。

3. **异常安全消息事务与内置混沌测试钩子（`net.h:549-650`, `main.cpp:1697`）**
   - `PushMessage` 模板族用 `try { BeginMessage(); vSend << ...; EndMessage(); } catch (...) { AbortMessage(); throw; }` 保证序列化抛异常时自动回滚半截写入并释放 `cs_vSend`。
   - `EndMessage()`（`net.h:587`）与 `ProcessMessage()`（`main.cpp:1697`）都埋有 `nDropMessagesTest` 随机丢包故障注入开关——说明中本聪在单人开发阶段就主动做过**乱序/丢包混沌测试**来验证共识与同步状态机的自愈能力。

4. **与同期职业 P2P 并发模型的差距**
   - 尽管微观锁技巧老道，宏观上 `net.cpp` 仍停留在“4 条 `_beginthread` 线程 + `Sleep(10/100/500)` 定时轮询 + 全局粗锁 `cs_main`/`cs_vNodes` + `vfThreadRunning` 布尔数组轮询退出”的简陋模式，远不及 **Shareaza / aMule** 的事件驱动回调模型，更不及 **libtorrent 0.14** 基于 `Boost.Asio` 单 I/O 线程的现代无锁化异步状态机。

---

### 维度五：节点发现、NAT 与冷启动实用主义（极致 MVP 裁剪）

- **288 行 `irc.cpp` 的神来之笔**：同期 **eMule/aMule** 写了数万行代码维护 eD2k Server + Kademlia DHT（仅 `aMule 2.1.3` 的 `KademliaUDPListener.cpp` 就达 42 KB），**Shareaza** 维护 GWebCache + HostCache + 三级 UPnP（`MiniUPnPc` + Windows Modern + Legacy）+ Windows 防火墙例外 API。中本聪彻底跳过 DHT 与 UPnP 的工程泥潭，仅用 **288 行 `irc.cpp`** 借用 Freenode `#bitcoin` 频道，把节点 IP+Port 经 `EncodeBase58Check`（自带 4 字节双 SHA-256 校验和）编码成 `u...` 昵称，零运维成本实现去中心化冷启动且免疫频道内普通人类用户的噪声昵称。
- **极具倾向性的功能取舍**：完全不做家用路由器 UPnP 穿透，却在 v0.1.0 **第一天就手写内置了 SOCKS4 代理支持**（`net.cpp:57-83`），优先保障通过 Tor 匿名接入——这一取舍鲜明地体现了密码朋克/隐匿优先的工程价值观，与文件共享 P2P 客户端“一切为了 NAT 穿透和最大下载速度”的取向截然相反。

---

### 维度六：对抗性分布式算法与安全架构直觉（降维级顶尖水准）

把 `net.cpp` 与 `main.cpp` 中“像教科书一样的 socket 调用”和下面这些设计并置在一起，就能直观感受到为什么 Dan Kaminsky 会惊呼其具有 *"alien quality"*：

1. **Class-C (`/24`) 随机分桶抗地址洪泛与 Sybil 选节点（`net.cpp:726-773`）**
   - 在还没有任何真实攻击者的 2008 年，中本聪就在 `ThreadOpenConnections2` 中写下完整威胁模型与对策：
     > *"The IP selection process is designed to limit vulnerability to address flooding. Any class C (a.b.c.?) has an equal chance of being chosen, then an IP is chosen within the class C. An attacker may be able to allocate many IPs, but they would normally be concentrated in blocks of class C's... A lone node in a class C will get as much attention as someone holding all 255 IPs in another class C."*
   - 实现上巧妙借用 `mapAddresses` 的字节序排列，用 `lower_bound` / `upper_bound` 直接定位选定 `/24` 网段，再叠加**按已连接数指数退避 + 确定性伪随机抖动**（`nDelay = (30 * 60) << vNodes.size()`，上限 8 小时，`nRandomizer = (addr.nLastFailed * addr.ip * 7777U) % 20000`）防重试同步风暴。这种“默认全网节点地址簿已被恶意 Sybil 注入污染”的对抗直觉，在同期文件共享 P2P（如 Gnutella/DC++）的早期版本中极为罕见。

2. **`INV → GETDATA` 拉取式去重与 `AskFor` 2 分钟错峰容灾优先队列（`net.h:536-548`, `main.cpp:2102-2114`）**
   - 当多个邻居几乎同时发来同一交易/区块的 `inv` 公告时，`AskFor()` 通过全局 `mapAlreadyAskedFor[inv]` 自动把后续邻居的拉取时间顺延 `2 * 60 * 1000000` 微秒（2 分钟）插入该节点的 `mapAskFor` 优先队列；若第一个邻居正常送达，收到后立即 `mapAlreadyAskedFor.erase(inv)` 并在发 `getdata` 前再次检查 `AlreadyHave()` 取消冗余请求；若第一个邻居掉线或故意卡住，2 分钟后自动无感向第二个邻居容灾拉取。设计极其简洁优雅。

3. **$O(\log H)$ `CBlockLocator` 链同步与孤儿交易依赖 DAG 递归解析（`main.cpp:1833-1915`）**
   - `getblocks` 通过指数稀疏哈希序列 `CBlockLocator` 在对数复杂度内定位任意深度分叉点；`tx` 接收路径用 `vWorkQueue` + `mapOrphanTransactionsByPrev.lower_bound/upper_bound` 实现 BFS 拓扑解锁，从容应对 P2P 网络中父子交易乱序到达。

4. **生日悖论 `meet-in-the-middle` 广播订阅算法（`net.cpp:253-257`）**
   - 为内置未启用的去中心化市场（`MSG_PRODUCT` / `MSG_TABLE`）设计的发布/订阅网络注释中，中本聪随手给出精确概率论估算：
     > *"With 100,000 nodes, if senders broadcast to 1000 random nodes and receivers subscribe to 1000 random nodes, 99.995% (1 - 0.99^1000) of messages will get through."*
   - 这与白皮书第 11 节引用 Feller 1957 推导赌徒破产概率的思维方式高度同源——**用极简随机化概率算法替代复杂的确定性结构化路由（DHT）**。

5. **WinXP 时代的手写栈随机化（`util.h:328-337`）**
   - 2008 年 Windows XP 尚未原生支持 ASLR，中本聪在 `ThreadSocketHandler` / `ThreadOpenConnections` / `ThreadMessageHandler` 入口全部插入 `IMPLEMENT_RANDOMIZE_STACK`，通过递归 1–50 次随机偏移线程栈帧基址来缓解栈溢出利用（尽管静态变量 `nLoops` 在多线程下略有竞态，但安全防卫意识直觉鲜明）。

6. **最高维度的架构降维：传输层与信任层彻底解耦**
   - 同期 **eMule/aMule** 耗费数万行代码构造本地积分队列、反吸血客户端识别；**BitTorrent/libtorrent** 耗费大量状态机构造 Choking/Tit-for-Tat 与片哈希校验；**Shareaza** 维护复杂的 G2 Hub/Leaf 层级与查询路由表（QHT）。
   - 中本聪把**安全与激励完全上移至密码学共识层（PoW + ECDSA + Merkle + UTXO）**，从而使 P2P 网络层只需承担“尽力而为的明文 TCP 泛洪广播”，哪怕底层网络代码相对粗糙，系统整体仍具备史无前例的抗拜占庭鲁棒性。

---

## 五、混淆因素控制：区分「刻意架构减法」与「真实经验边界」

为避免过度解读，必须严格控制两项核心混淆因素——**阶段差异**（单人 2009 v0.1.0 原型 vs 历经 4–7 年公网迭代的成熟 P2P 客户端）与**问题域差异**（低频小包共识广播 vs 高吞吐大文件流传输）：

### A 类：属于「刻意架构减法 / 阶段合理取舍」（不应判为能力不足）
- **不做 Kademlia DHT**：比特币需要全网广播而非键值查找，扁平随机图 + IRC/addr 扩散在 v0.1 阶段是最优解。
- **不做带宽限速与 Tit-for-Tat**：早期区块和交易体积小、频率低，无需 eMule/libtorrent 式的字节级流量整形与反吸血博弈。
- **不做传输层加密与 UPnP**：共识校验在应用层完成，传输明文不影响账本安全；单人 MVP 阶段跳过繁琐的跨路由器 UPnP 兼容属理性裁剪。
- **未做全面 DoS 封禁积分与模块化拆分**：v0.1.0 是单人验证概念与冷启动的首发版本（中本聪在 `main.cpp:1656` 与 2010-12-12 最后一帖中也明确知道 DoS 防护尚未做完）。

### B 类：无法用“原型/减法”解释的「真实底层经验边界」（强诊断信号）
以下缺陷**不需要额外代码量或架构复杂度**——凡是长期写过公网高并发 WinSock 客户端的职业作者，写出正确写法和错误写法的代码行数几乎相同，错误写法只会在缺乏此类一线肌肉记忆时自然流露：
1. **`net.cpp:543` 的 `for (int i = 0; i <= hSocketMax; i++) FD_SET(i, ...)`**：把 Unix 连续整数 fd 概念误用到 WinSock `fd_set`（且忽视 `FD_SETSIZE = 64` 静默截断）。
2. **`net.cpp:49` 阻塞 `connect()` 后才设 `FIONBIO`**：导致单条死 IP 卡死整个拨号线程，与 Shareaza / DC++ 在 `connect` 前设非阻塞形成鲜明对比。
3. **`net.cpp:657` `send()` 返回 `< 0` 不查 `WSAGetLastError()`、不区分 `WSAEWOULDBLOCK` 且不置 `fDisconnect = true`**。
4. **`irc.cpp:63-90` 逐字节 `recv(..., 1)` + 数学不可达的 `else` 死代码分支 + `gethostbyname` 裸解引用**（3 处）。
5. **`net.cpp:576, 716` 入站 `accept()` 不设上限且与出站共用 `vNodes.size() >= 15` 判定**：中本聪既然在同文件第 747 行专门写了 `/24` 分桶防地址洪泛（说明高度警惕 Sybil/Eclipse），却没意识到 15 条入站连接就能堵死出站拨号——这正是**“顶层理论/对抗思维极强，但一线公网 P2P 连接治理实操经验不足”**的教科书级实证。
6. **`main.cpp:1730` `static bool fAskedForBlocks` 仅向首位连入节点请求同步**：典型的单机/局域网小规模测试能跑通、但未受公网高流失率（Churn）拷打的逻辑。

---

## 六、对中本聪人物画像与候选排查的直接推论（与本仓库现有研究交叉印证）

将本次跨项目 P2P 源码工程审计与本仓库既有模块交叉，可得出三条高价值方法论结论：

1. **强力支持排除“长期主笔百万级公网文件共享 P2P 客户端”的传统嫌疑方向**
   - 本仓库 [02-p2p-candidates/p2p-code-audit-round1.md](p2p-code-audit-round1.md) 已从身份/时区/源码指纹层面排除了大多数公开 P2P 客户端作者，而 Zigher Edition 20（[06-external-references/zigher-finding-satoshi-code-summary.md](../06-external-references/zigher-finding-satoshi-code-summary.md)）证明 Bitcoin 像 Shareaza/eMule 属于“Windows MFC 命名方言陷阱”。
   - 本报告提供了**完全独立于文本与代码风格计量的第三条正交证据线（工程能力指纹）**：即便某人故意伪装缩进或命名，一个常年维护 Shareaza / eMule / DC++ / WinMX 这类公网高并发 WinSock 客户端的主程，也极难在核心网络循环里自然写出 `0..hSocketMax` `FD_SET` 循环、阻塞 `connect()`、单字节 `recv(..., 1)`、不区分 `WSAEWOULDBLOCK` 的 `send()` 错误处理以及入出站混用 15 槽位。
   - 因此，**“资深主流文件共享 P2P 客户端核心开发者”假说的先验概率应大幅下调**。

2. **精确刻画中本聪的真实工程出身画像**
   - 综合六大维度，代码指向的不是“职业高并发网络中间件/P2P 客户端专家”，也不是“不会写工程的纯理论密码学者”，而是一位**受过扎实 1990s–2000s Windows C++98 桌面与安全工程训练（熟悉 MSVC/Win32 锁机制、内存安全清零、栈随机化、高效定制容器、二进制序列化与故障注入测试），同时拥有研究生以上级别概率论、分布式系统对抗直觉与密码学综合素养的独立系统建构者**。
   - 他显然读过标准 TCP/socket 教材并写过中小规模网络通信程序，但在写比特币之前，**大概率没有长期运维过公网大规模、多节点高流失率的 P2P 传输引擎**。

3. **与本仓库供给侧筛选方向的战略收敛**
   - 这一源码级工程画像与本仓库 [07-supply-side-screening/](../07-supply-side-screening/) 从“P2P 名人榜”转向“密码学 + 概率论 + 系统/C++ 跨学科供给侧人才池”的研究转向完全同向收敛。后续筛查中，**不应再把“曾开发过大型公网 P2P 文件共享软件”设为加分硬门槛，反而应重点关注具备“密码学/分布式协议理论深度 + 单人 Windows C++ 桌面/工具实战能力”的复合背景者**。

---

## 七、附录：本次一手源码审计清单与 SHA-256 溯源表

### 7.1 远程拉取验证的 4 个公开源码库（核验日期：2026-12-31）

| 项目 | 文件 | 行数 | 字节数 | SHA-256 | 来源 URL |
|---|---|---:|---:|---|---|
| **Bitcoin v0.1.0** | `net.cpp` | 1,067 | 32,774 | `8fadb290c8ff9245fbbda7e246ea283be14438156e9935894d53a830889568a3` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/net.cpp` |
| **Bitcoin v0.1.0** | `net.h` | 856 | 21,397 | `46e9974eaa9b4182381131db12e4ed42d80fd0932ce96251cac78efbd624e43a` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/net.h` |
| **Bitcoin v0.1.0** | `irc.cpp` | 288 | 7,173 | `24eab76785cfd889ffbf80cee1c5674e1bee81064544a60f5bf79ed250a6180e` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/irc.cpp` |
| **Bitcoin v0.1.0** | `main.cpp` | 2,660 | 83,058 | `c7357a9bece0a9efc19de966f6a2c1c6a708918359b27a9c992a7a2873b2057a` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/main.cpp` |
| **Bitcoin v0.1.0** | `util.h` | 399 | 11,482 | `1411b8f3ff7c712ea80f98587e3b8a9cf05b81a1dc8c45021bbf491de6292534` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/util.h` |
| **Bitcoin v0.1.0** | `serialize.h` | 1,151 | 39,878 | `6b4bf47d96a73d53b396b5d19940dba3cc7eb21db46f2f13555ff533ceb72a9c` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/serialize.h` |
| **Shareaza** | `Connection.cpp` | 957 | 31,604 | `2533f660d4650160554005c4c8a5edfb7f656dd28de1310d9cf85fa82d520907` | `https://raw.githubusercontent.com/ivan386/Shareaza/master/shareaza/Connection.cpp` |
| **Shareaza** | `Network.cpp` | 1,586 | 37,543 | `a76e8fc23c9b6b08a678c845fcdb3785d95b9b2e4f34ad75d0ad835a6b6eb2fa` | `https://raw.githubusercontent.com/ivan386/Shareaza/master/shareaza/Network.cpp` |
| **Shareaza** | `Handshakes.cpp` | 373 | 13,316 | `0266179545a979ba6fd84319a9531f6da65a8b73b7121770c463670da1723b8e` | `https://raw.githubusercontent.com/ivan386/Shareaza/master/shareaza/Handshakes.cpp` |
| **DC++** | `Socket.cpp` | 628 | 16,894 | `fbc06b32a60612d1587ea230248f73a2ece87b2c4c233443c5e8f8e8174ba886` | `https://raw.githubusercontent.com/HiT-Hi-FiT-Hai/dcplusplus/master/dcpp/Socket.cpp` |
| **DC++** | `BufferedSocket.cpp` | 464 | 11,442 | `741722ecd5ab5393cf9b5528d9d79941a4db39260e8b443556eb2caa32ba1003` | `https://raw.githubusercontent.com/HiT-Hi-FiT-Hai/dcplusplus/master/dcpp/BufferedSocket.cpp` |
| **libtorrent `RC_0_14`** | `peer_connection.cpp` | 4,210 | 118,329 | `e79b87418b72df1346cdde8aea035bf642e1960a25b2cfdd9480d418808e3ec6` | `https://raw.githubusercontent.com/arvidn/libtorrent/RC_0_14/src/peer_connection.cpp` |

### 7.2 本仓库本地归档的同框架对照组（aMule 2.1.3，2006，C++/wxWidgets）

- `05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/EMSocket.cpp`（775 行）
- `05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/ListenSocket.cpp`（275 行）
- `05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/UploadBandwidthThrottler.cpp`（550 行）
- `05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/kademlia/net/KademliaUDPListener.cpp`（42,794 字节）
