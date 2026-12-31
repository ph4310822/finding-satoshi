# 中本聪全栈工程能力源码级解剖报告：Bitcoin v0.1.0 六大子系统与 2000–2008 同期开源项目横向对比

> **研究定位**：本报告延续 [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md) 的源码对照方法，将审计视野从 P2P 网络层扩展至 **Bitcoin v0.1.0（2009-01）全部六大核心技术子系统**——**P2P 网络、密码学与安全、Berkeley DB 存储引擎、Script 脚本虚拟机、共识状态机与底层数据结构、桌面 GUI 与构建/测试工程**。每个子系统均选取 2000–2008 年同期具有代表性的 C/C++ 开源项目一手源码作为对照基线（共涵盖 **10 个同期开源代码库**），并系统梳理、引注各子系统的前人研究与历史事后复盘（`ref`）。
>
> **核心方法论**：严格区分**（1）源码逐行硬事实**、**（2）阶段/问题域混淆控制（刻意减法 vs 真实“疤痕记忆”缺口）**、**（3）跨六大子系统的一致性能力收敛画像**。
>
> **写作日期**：2026-12-31

---

## 一、前人研究全景梳理与参考文献索引（Prior Work & Refs）

公开领域从未有人把 Bitcoin v0.1.0 的全部六大子系统逐一摆在同期开源项目的真实源码旁边做横向工程能力体检；但各个子系统均有零散而宝贵的早期审计、事故复盘与取证研究。下文按子系统归类并编号引注（正文以 `[Ref-N]` 标注）：

### 1.1 综合代码审阅与风格取证类
- **`[Ref-1]` Ray Dillinger（*cryddit* / *bear*，2008-11 预发布审阅 & 2018 回顾）**：与 Hal Finney 共同审阅中本聪 2008 年 11 月预发布源码；肯定密码学衔接“紧凑（tight）”，但指出极早期草稿曾用浮点表示货币而引发激烈讨论，随后改回 64 位整数（见 `dillingers.com` 十年回顾与 BitcoinTalk 历史披露）。
- **`[Ref-2]` Dan Kaminsky（2011 安全审计演讲与访谈）**：DNS 安全权威，曾试图攻破比特币源码，最初认为代码格式“古怪疯狂”，但每次想到巧妙攻击面都发现代码中已有对应防线，称其具有 *"alien quality"*（“要么是一支世界级团队，要么这个人是个天才”）。
- **`[Ref-3]` Gavin Andresen（2010–2014 核心接班人访谈）**：给中本聪初始代码质量打分约 **B+**；赞赏 C++ 功底与执行力，但批评其将核心逻辑打包进极少数单体巨型文件（`main.cpp`、`ui.cpp`）且缺乏自动化测试与解耦。
- **`[Ref-4]` Gregory Maxwell（早期核心维护者，Reddit / BitcoinTalk 评论）**：严厉反驳将中本聪代码贬为 *"script-kiddie"* 的论调，强调 v0.1 在其时代背景下结构克制、缺陷密度远低于常见单人项目，真正问题多属早期共识边界而非“不会写 C++”。
- **`[Ref-5]` Jeff Garzik（早期核心开发者）**：著名画像比喻——中本聪的代码风格更像“**物理学家、生物学家或学术研究者**”，极度专注让数学与仿真闭环跑通，不遵循企业级模块化与测试驱动开发规范。
- **`[Ref-6]` Zigher Research《Finding Satoshi》Edition 20（2026-12，`satoshi.zigher.xyz/#code`）**：对 305 个 2009 前 C/C++ 代码库进行 `v35` 框架剥离（证伪“Shareaza/eMule 相似 = 同作者”的 MFC 方言陷阱）、17 宏全网扫描（0 外源命中）以及 6 项独立复现构建取证（含 2008-08-28 耗时 277 秒自定义编译裁剪版 OpenSSL 0.9.8h `libeay32.dll`、wxFormBuilder 7 个未上线市场/扑克对话框）。本仓库归档见 [zigher-finding-satoshi-code-summary.md](../06-external-references/zigher-finding-satoshi-code-summary.md)。

### 1.2 分领域专项事故复盘与代码研究
- **`[Ref-7]` Robert Graham（Errata Security，引自 `whowrotebitcoin.com`）**：唯一公开将 Bitcoin 0.1 与同期 P2P 客户端（Shareaza 2.0）做底层 socket 实现对照的短评，指出中本聪的 socket 写法属于“教科书级”（非阻塞 `connect()` 与部分 `send()` 隐患），不可能是 Shareaza 作者所写。详见本仓库 [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md)。
- **`[Ref-8]` Pieter Wuille（`sipa`）— BIP 66《Strict DER signatures》（2015）& `libsecp256k1`（2013–2016）**：揭示中本聪直接绑定 OpenSSL `ECDSA_verify`（ASN.1 宽松 BER/DER 解析）造成的跨版本/跨平台共识分叉隐患，并推动彻底将 OpenSSL 移出比特币共识层。
- **`[Ref-9]` BIP 50《March 2013 Chain Fork Post-Mortem》（Gavin Andresen, Pieter Wuille, Gregory Maxwell, 2013）**：完整复盘 2013-03-11 区块 `225,430` 触发的意外硬分叉——根源正是中本聪在 `db.cpp` 中写死的 Berkeley DB 10,000 锁上限隐蔽地演化为未文档化的共识规则。
- **`[Ref-10]` ArtForz / Satoshi / Gavin Andresen（2010-07–08 紧急安全修复）& CVE-2010-5141 / CVE-2010-5139**：揭露 `script.cpp` 拼接执行导致的 `OP_1 OP_RETURN` 盗币漏洞（CVE-2010-5141）、`OP_LSHIFT`/`OP_CAT` 崩节点漏洞，以及 2010-08-15 区块 `74,638` 的 1844 亿 BTC 整数溢出漏洞（CVE-2010-5139）。
- **`[Ref-11]` Sergio Demian Lerner & Bitcoin Core Advisory — CVE-2012-2459（2012-05）**：揭露 `BuildMerkleTree()` 对奇数末尾交易哈希重复拼接导致的区块哈希延展性与无效块缓存 DoS 漏洞。
- **`[Ref-12]` BitMEX Research《A Complete History of Bitcoin's Consensus Forks》（2017–2021）**：系统编目比特币早期全部共识分叉、紧急修复与协议边界 bug。
- **`[Ref-13]` Bitcoin Takeover / Vlad Costea & 早期源码考据**：考证 `sha.cpp`/`sha.h` 直接摘自 Wei Dai 的 Crypto++ 5.5.2（2007-09-24），以及 `market.cpp`、`uiproject.fbp` 等早期未上线残留。

---

## 二、全栈对照总表：Bitcoin v0.1.0 六大子系统工程能力雷达

为保证横向对比的公平性，每个子系统均采用 **2008 年前真实开源 C/C++ 代码库** 作为参照基准：

| # | 子系统 | Bitcoin v0.1.0 核心文件 | 同期开源基准（≤2008） | 宏观架构 / 对抗直觉 | 底层实现 / 生产级边界打磨 | 关键能力断层（一语定性） |
|---|---|---|---|---|---|---|
| **1** | **P2P 网络层** | `net.cpp`, `net.h`, `irc.cpp`, `main.cpp` | Shareaza, aMule 2.1.3 (wx), DC++ (`select`), libtorrent `RC_0_14` | **S 级**（`/24` 防 Sybil、`AskFor` 2min 错峰、生日悖论 pub/sub、信任剥离） | **C 级**（`select` `0..hSocketMax` WinSock 误用、阻塞 `connect`、入站无上限、单字节 `recv`） | 顶层对抗算法极强，但缺乏公网百万级 WinSock 实战肌肉记忆 |
| **2** | **密码学与安全工程** | `key.h`, `bignum.h`, `util.cpp`, `sha.cpp`, `base58.h`, `libeay32.dll` | Crypto++ 5.5.2 (Wei Dai), OpenSSL 0.9.8h (`rand_win.c`/`ecs_asn1.c`), PuTTY 2006 (`sshrand.c`) | **A+ / S 级**（`secp256k1` 选型、裁剪 OpenSSL、无模偏 `GetRand`、`Base58Check`、栈随机化、内存清零意识） | **B- / C+ 级**（共识绑定 OpenSSL 宽松 DER、用已弃用 `RAND_screen` + 250KB 栈缓冲重复造轮子而非 `CryptGenRandom`、普通 `memset` 易被优化、空向量未判） | 老练的应用密码集成者，非职业底层密码库作者 |
| **3** | **存储与持久化引擎** | `db.cpp`, `db.h`, `main.cpp` (`blk*.dat` + `Reorganize`) | Apache Subversion 1.5.0 (`libsvn_fs_base/bdb/env.c`, `fs.c`), Git 1.6.0 (`sha1_file.c`) | **A 级**（不可变顺序大文件 + 独立索引、BDB 事务原子链重组、`lsn_reset` 可移植钱包） | **C+ 级**（写死 10,000 锁埋下 BIP 50 硬分叉、无 `DB_CONFIG`、无死锁检测 `set_lk_detect`、每次 `Close()` 强刷 checkpoint、泄漏 `FILE*`） | 懂数据库事务语义与基本 BDB 技巧，但缺大规模生产 BDB 运维经验 |
| **4** | **Script 脚本虚拟机** | `script.cpp`, `script.h` | 传统嵌入式字节码 VM 规范（Forth / Lua 5.1 / SQLite VDBE） | **S 级**（故意非图灵完备防停机、可组合 `SIGHASH`、`OP_NOTEQUAL` 防非规范编码洞见） | **D / C- 级**（`OP_2DROP` 漏栈下溢检查直接崩、`scriptSig+scriptPubKey` 拼接致 `OP_1 OP_RETURN` 盗币、`OP_CAT`/`OP_LSHIFT` 内存炸弹、`OP_CHECKMULTISIG` off-by-one、`OP_VER` 必然分叉） | 惊艳的协议原语构想 × 典型的“首次手写对抗性字节码解释器” |
| **5** | **共识、数据结构与算术** | `main.h`, `main.cpp`, `uint256.h`, `serialize.h`, `util.cpp` | Crypto++ (`secblock.h`), Git 1.6.0 (`commit.c`), 标准 C++98 金融/系统库 | **S 级**（UTXO 状态机、$O(1)$ 滑动指针 `CDataStream`、`base_uint` 联合体兼容模板、三时钟中位数校准、混沌丢包注入） | **C+ / B- 级**（`CheckTransaction` 漏溢致 1844 亿 BTC 事故、Merkle 奇数尾复制致 CVE-2012-2459、难度重调 2015 间隔 off-by-one、`>>= 64` UB、`delete` vs `delete[]`） | 极强的数据结构/协议编码力，但缺少形式化边界审计与模糊测试 |
| **6** | **GUI、架构与构建/测试** | `ui.cpp`, `uiproject.fbp`, `market.cpp`, `headers.h`, `makefile.vc` | FileZilla 3.0.0-beta2 (Tim Kosse, wx), aMule 2.1.3 (wx), BOINC 5.4.11 (wx) | **B 级**（单人 18 个月交付完整可运行端到端桌面产品，实用主义极强） | **C- 级**（3,228 行 UI 直抓 `cs_main` 等核心锁、0 `namespace`、全量塞入单 `headers.h`、`-kill /f bitcoin.exe` 写进 makefile、带死代码 `market.cpp` 发布、0 单元测试） | 典型的“单兵 Windows 桌面极客工作站习惯”，几乎零多人开源协作工程规范 |

---

## 三、六大子系统逐行源码对照解剖

### 子系统一：P2P 网络层（摘要与索引）

本子系统已完成完整 5 项目专项审计，详见 [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md)。核心源码级对照要点归入总框架如下：

- **显著强项**：Class-C (`/24`) 随机分桶防地址洪泛与 Sybil（`net.cpp:726-773`）；`INV→GETDATA` + `AskFor` 2 分钟错峰容灾队列（`net.h:536-548`）；$O(\log H)$ `CBlockLocator` 同步与孤儿交易 BFS 拓扑解锁（`main.cpp:1833-1915`）；生日悖论 `meet-in-the-middle` 广播订阅（注释手推 $1 - 0.99^{1000} = 99.995\%$，`net.cpp:253-257`）；288 行 `irc.cpp` 借 Freenode + Base58Check 零成本冷启动 + Day-1 原生 SOCKS4 代理；信任从传输层彻底剥离至密码学账本。
- **显著短板（对照 Shareaza / aMule 2.1.3 / DC++ / libtorrent `RC_0_14`）**：`select()` 报错后 `for (int i = 0; i <= hSocketMax; i++) FD_SET(i, ...)` 把 Unix 小整数 fd 误用于默认 `FD_SETSIZE = 64` 且句柄不连续的 WinSock（`net.cpp:540-548`）；阻塞 `connect()` 后才设 `FIONBIO`（`net.cpp:49, 357`）；`send()` 错误不查 `WSAGetLastError()` 且不设断连（`net.cpp:652-662`）；`irc.cpp:63-90` 逐字节 `recv(..., 1)` 且含不可达死代码 `else`；3 处 `gethostbyname` 裸解引用；入站 `accept()` 无上限且与出站共用 `vNodes.size() >= 15` 导致 15 条入站连接即可冻结出站拨号。
- **印证前人**：实证复现并大幅深化了 Robert Graham `[Ref-7]` 的判断——**缺乏常年维护公网高并发 WinSock 客户端的一线肌肉记忆**。

---

### 子系统二：密码学与安全工程

**对照基准**：**Crypto++ 5.5.2**（Wei Dai，2007，中本聪本人直接借用了其中的 `sha.cpp`）、**OpenSSL 0.9.8h**（`crypto/rand/rand_win.c`、`crypto/ecdsa/ecs_asn1.c`，中本聪亲自编译打包的精确版本）、**PuTTY 2006**（Simon Tatham，`sshrand.c`，本地已归档于 FileZilla 源码包内）。

#### 2.1 展现高水准应用密码素养的硬证据
1. **清晰的曲线工程权衡与 `secp256k1` 选型（`key.h:6-28`）**：
   - 文件顶部注释逐一列出 `secp160k1`、`secp192k1`、`secp224k1`、`secp256k1` 的私钥/公钥/签名长度，直接引用 `www.keylength.com`，并精确对齐脚本单字节压栈上限（`// script supports up to 75 for single byte push`，而 `secp256k1` 签名上限 72 字节恰好落入单字节 push 区间）。在当时主流全盘押注 NIST `P-256` 的背景下选择 Koblitz 曲线 `secp256k1`，兼具数学透明性与字节效率。
2. **老练的 OpenSSL 集成细节与安全习惯**：
   - **亲自裁剪编译 OpenSSL 0.9.8h**：Zigher `[Ref-6]` 复现了随 v0.1.0 发布的 `libeay32.dll`（2008-08-28 耗时 277 秒 MinGW32 编译），手工剔除了 AES/DES/RC4/RSA/DH/SSL2/3/Kerberos，仅保留 ECDSA/SHA/BIGNUM。
   - **正确注册 OpenSSL 多线程锁回调（`util.cpp:14-48`）**：`CInit` 构造函数里正确调用了 `CRYPTO_set_locking_callback(win32_locking_callback)`（许多初次在多线程 C++ 中使用 OpenSSL 的开发者会遗漏此步而遭遇随机崩溃）。
   - **避开 OpenSSL 三态返回值陷阱（`key.h:136-138`）**：`ECDSA_verify(...) != 1` 旁专门注明 `// -1 = error, 0 = bad sig, 1 = good`——避免把 `-1` 当成非零 `true` 验签通过的经典高危坑。
   - **无模偏（Modulo-Bias-Free）随机采样（`util.cpp:280-292`）**：`GetRand(uint64 nMax)` 没有偷懒写 `rand % nMax`，而是严格实现了拒绝采样：
     ```cpp
     // bitcoin-0.1.0/src/util.cpp:286-291
     uint64 nRange = (_UI64_MAX / nMax) * nMax;
     uint64 nRand = 0;
     do
         RAND_bytes((unsigned char*)&nRand, sizeof(nRand));
     while (nRand >= nRange);
     return (nRand % nMax);
     ```
   - **直借 Wei Dai 的 SHA-256（`sha.cpp:1-10`）**：没有“自己手搓加密原语”，而是务实地从 **Crypto++ 5.5.2（2007-09-24）** 抽出独立公有领域 `sha.cpp` 用于高频挖矿哈希 `[Ref-13]`。
   - **首创兼具防钓鱼与 UX 工程的 `Base58Check`（`base58.h:6-14`）**：注释清晰说明剔除易混淆字形 `0OIl`（防视觉仿冒钓鱼）、剔除非字母数字字符（防邮件自动折行、支持双击整串选中），并附加 4 字节双 SHA-256 校验和。
   - **WinXP 无 ASLR 时代的纵深防卫直觉**：`CBigNum::~CBigNum()` 调用 `BN_clear_free(this)`（`bignum.h:77`）；全系统序列化缓冲使用 `secure_allocator` 析构清零（`serialize.h:681-687`）；线程入口手写 `IMPLEMENT_RANDOMIZE_STACK` 随机偏移栈帧（`util.h:328-337`）。

#### 2.2 与同期专业密码库对照暴露的真实短板
1. **将全球共识直接耦合进 OpenSSL 宽松 ASN.1 解析器（`key.h:137` vs `openssl-0.9.8h/ecs_asn1.c:60-67`）**：
   - 核对 OpenSSL 0.9.8h `ecs_asn1.c` 可见，`ECDSA_SIG` 直接由通用 ASN.1 宏 `ASN1_SEQUENCE(ECDSA_SIG)` 解析（`d2i_ECDSA_SIG`），允许各种非严格 DER/BER 变体、多余前导零、正负填充等。中本聪直接把 `ECDSA_verify()` 的返回值当成**全网共识有效性的唯一判据**，未对签名编码和 `s` 值规范性（低-S）做前置约束。正如 Pieter Wuille 在 **BIP 66** `[Ref-8]` 中指出的，OpenSSL 跨版本/跨平台解析差异构成潜在全网硬分叉雷区，最终迫使社区耗时数年重写 `libsecp256k1` 将 OpenSSL 彻底逐出共识层。
2. **Windows 熵源采集：重复造了 OpenSSL 已内置的轮子，且埋下 250 KB 栈炸弹（`util.cpp:36-78` vs `openssl-0.9.8h/rand_win.c` & `cryptopp-5.5.2/osrng.cpp`）**：
   - 一手核对 `openssl-0.9.8h/crypto/rand/rand_win.c` 发现：OpenSSL 0.9.8h 内部**已经调用了 `CryptGenRandom`**（L217），**已经查询了 `HKEY_PERFORMANCE_DATA` ("Global")** 并做了堆动态扩容（L310-328），且明确把 `RAND_screen()` 标注为遗留兼容函数（L625：`/* function available for backward compatibility */`）。
   - 对照 **Crypto++ 5.5.2 `osrng.cpp:47-85`**（Wei Dai）：在 Windows 上干净利落地通过 `CryptAcquireContext(..., CRYPT_VERIFYCONTEXT)` + `CryptGenRandom` 采集操作系统 CSPRNG，绝不手动刮屏幕或塞大数组到栈上；对照 **PuTTY `sshrand.c`**（Simon Tatham）：维护独立的 1,200 字节双趟 CFB 搅拌池并定期混合多源噪声，架构自洽。
   - 反观中本聪在 `util.cpp:36-78`：既调用已过时的 `RAND_screen()`，又手写了一份 `HKEY_PERFORMANCE_DATA` 采集，甚至在栈上直接声明 `unsigned char pdata[250000];`（**250 KB 栈数组**，在默认 1 MB 栈的 Windows 线程里又叠加 `IMPLEMENT_RANDOMIZE_STACK` 最多 50 层递归！），且遇到 `ERROR_MORE_DATA`（250 KB 不够装性能数据时）静默丢弃全部性能数据。
3. **内存安全原语的“半步专业化”（`serialize.h:681-687` vs `cryptopp-5.5.2/secblock.h:42-115`）**：
   - 中本聪的 `secure_allocator::deallocate` 用普通 `memset(p, 0, sizeof(T) * n)`，在现代/高优化编译器（`-O2`）下容易被死存储消除（Dead Store Elimination）优化掉，且未加 `VirtualLock` 防止私钥被换出到页面文件；反观 Wei Dai 的 `CryptoPP::AllocatorWithCleanup`（`secblock.h`）同时具备整数乘法溢出保护 `CheckSize(n)`、16 字节对齐与 `volatile` 安全擦除循环 `SecureWipeBuffer`。
4. **C++ 细部漏洞**：`key.h:82, 102, 137` 直接取 `&vchPrivKey[0]`、`&vchPubKey[0]`、`&vchSig[0]` 而未检查 `.empty()`（空向量解引用 UB）；`bignum.h:122` 中 `setint64` 对 `INT64_MIN` 执行 `n = -n` 存在有符号溢出 UB。

**子系统二定性**：中本聪绝非“不懂密码学的业余爱好者”（能够权衡 `secp256k1`、裁剪编译 OpenSSL、写无模偏 `GetRand`、避开 `ECDSA_verify` 三态坑、设计 `Base58Check`），但**同样绝非 Wei Dai / OpenSSL / Pieter Wuille 这类长期维护工业级密码库的专职密码实现工程师**——他是典型的**“高水平应用密码学集成者”**。

---

### 子系统三：存储、数据库与持久化引擎

**对照基准**：**Apache Subversion 1.5.0**（2008，`libsvn_fs_base/bdb/env.c` & `fs.c`，当年最著名的生产级 C/C++ Berkeley DB 事务用户之一）、**Git 1.6.0**（2008，`sha1_file.c`，同期内容寻址不可变平文件 + 索引架构代表）。

#### 3.1 高明的混合存储架构设计
1. **不可变顺序追加区块文件 + 独立 BDB 索引（`main.cpp` + `db.cpp`）**：
   - 中本聪没有把整条区块链塞进 Berkeley DB，而是把原始区块按顺序写入扁平二进制文件 `blk0001.dat`，BDB（`blkindex.dat`）只存轻量索引（`CBlockIndex`、`CTxIndex` 及偏移 `CDiskTxPos(nFile, nBlockPos, nTxPos)`）。这与 **Git 1.6.0（`sha1_file.c`）** 的不可变 packfile + `.idx` 索引架构不谋而合——既避免了 B-Tree 存大二进制块的写放大与膨胀，又让区块校验与顺序读取极为高效。
2. **基于 BDB 事务的原子链重组（`main.cpp:975-1060` `Reorganize()`）**：
   - 当分叉链超过主链时，`Reorganize()` 在同一个 `CTxDB` BDB 事务内依次执行：`DisconnectBlock`（回滚旧分支所有 `vSpent`）→ `ConnectBlock`（验证并连接新分支）→ `WriteHashBestChain` → `txdb.TxnCommit()`；一旦新分支中任一区块验证失败，立即 `txdb.TxnAbort()` 原子回滚，并清理无效分支索引，随后再把被回滚分支的普通交易复活进内存池（`vResurrect`）。这套 ACID 状态机设计非常干净。
3. **非泛泛之辈的 BDB 实操细节（`db.cpp:71, 146`）**：
   - `db.cpp:146` 在刷新闲置数据库文件时调用 `dbenv.lsn_reset(strFile.c_str(), 0)`，专门清除 BDB 页内日志序列号（LSN），使 `wallet.dat` 能够脱离环境日志文件独立拷贝到另一台机器——这不是随便扫一眼 BDB 教程就会用到的冷门 API；
   - `db.cpp:71` 注释 `///dbenv.log_set_config(DB_LOG_AUTO_REMOVE, 1); /// causes corruption` 表明他在 Windows 上亲手踩过 BDB 自动删日志导致恢复损坏的坑。

#### 3.2 对照 Subversion 1.5.0 暴露的生产级 BDB 工程欠缺
1. **写死 10,000 锁上限，直接埋下 2013 年 BIP 50 硬分叉炸弹（`db.cpp:68-69` vs `subversion-1.5.0/fs.c:310-356`）**：
   ```cpp
   // bitcoin-0.1.0/src/db.cpp:66-70
   dbenv.set_lg_dir(strLogDir.c_str());
   dbenv.set_lg_max(10000000);
   dbenv.set_lk_max_locks(10000);
   dbenv.set_lk_max_objects(10000);
   dbenv.set_errfile(fopen("db.log", "a")); /// debug
   ```
   - 对比 **Subversion 1.5.0（`fs.c:310-356` & `env.c:325, 456-470`）**：生产级 BDB 工程从不把锁上限硬编码死在二进制里，而是显式生成并挂载可调配置文件 `DB_CONFIG`（同时配 `set_lk_max_locks`、`set_lk_max_lockers`、`set_lk_max_objects`）；显式开启死锁检测 `set_lk_detect(bdb->env, DB_LOCK_RANDOM)`；严格监控 `DB_PANIC_ENVIRONMENT` 与 `DB_RUNRECOVERY` 状态，并采用独立引用计数缓存管理 `DbEnv` 生命周期。
   - 反观中本聪：把 `10000` 硬编码进 C++（无 `DB_CONFIG`、无死锁检测器 `set_lk_detect`），也完全没有意识到**“单区块内修改的 BDB 页锁数 > 10,000 会导致 `ConnectBlock` 事务失败”**——四年后这行代码在区块 `225,430` 引爆了比特币历史上最著名的意外硬分叉 **BIP 50** `[Ref-9]`！
2. **粗暴的事务检查点与资源泄漏**：
   - `CDB::Close()`（`db.cpp:124`）在**每一次关闭数据库句柄时无条件调用 `dbenv.txn_checkpoint(0, 0, 0)`**，极大拖慢频繁读写；
   - `db.cpp:70` 的 `fopen("db.log", "a")` 句柄终生未保存也未关闭（资源泄漏）；
   - BDB 4.7 私有环境标志 `DB_PRIVATE`（`db.cpp:78`）虽简化单进程部署，却使外部标准 `db_recover` 运维工具无法离线介入修复损坏钱包。

**子系统三定性**：中本聪具备**很强的存储架构直觉（扁平不可变日志 + 事务索引）与一定程度的 BDB 实战踩坑经验（`lsn_reset`）**，但缺乏像 Subversion/OpenLDAP 团队那样在大规模高并发场景下运维嵌入式事务数据库（死锁检测、锁表扩容、崩溃隔离、外部可配置）的成熟工程纪律。

---

### 子系统四：Script 脚本虚拟机与领域特定语言

**对照基准**：2000s 经典嵌入式字节码虚拟机工程范式（Forth、Lua 5.1 `lvm.c`、SQLite 3 VDBE、BPF）。

这是全代码库中**“架构思想的耀眼光芒”与“实现细节的惨烈漏洞”反差最剧烈**的子系统。

#### 4.1 惊艳的语言与密码学协议构想
1. **刻意非图灵完备的谓词状态机（`script.cpp:36-38`）**：
   - 注释开门见山：`// Script is a stack machine (like Forth) that evaluates a predicate returning a bool indicating valid or not. There are no loops.`——主动放弃循环与跳转以保证停机性，在 2008 年就为“去信任网络中的可编程货币”划出了正确的安全边界。
2. **极具前瞻性的可组合签名标志（`script.cpp:794-840`）**：
   - v0.1.0 首日即完整实现了 `SIGHASH_ALL`、`SIGHASH_NONE`、`SIGHASH_SINGLE` 与 `SIGHASH_ANYONECANPAY` 掩码组合，使得众筹合约（assurance contracts）、原子交换、部分签名交易在协议层原生可能。
3. **老辣的反规范编码直觉（`script.cpp:494-496`）**：
   - 解释为何注释掉 `OP_NOTEQUAL`：
     > `// OP_NOTEQUAL is disabled because it would be too easy to say something like n != 1 and have some wiseguy pass in 1 with extra zero bytes after it (numerically, 0x01 == 0x0001 == 0x000001)`
   - 这证明他并非没有对抗意识——他甚至能提前想到字节表示非唯一性导致的逻辑绕过。

#### 4.2 典型的“首次手写对抗性字节码解释器”灾难现场（一手逐行实证）
与成熟的嵌入式字节码引擎（如 Lua 5.1 / SQLite VDBE 严格执行操作数栈边界、固定字宽算术、硬性内存/指令配额、不可信输入与受信任字节码严格隔离）形成刺眼反差，Bitcoin v0.1.0 的 `script.cpp` 存在 **6 处教科书级严重缺陷**：

1. **`OP_2DROP` 彻底遗漏栈下溢检查（`script.cpp:181-187`）**：
   ```cpp
   // bitcoin-0.1.0/src/script.cpp:181-187
   case OP_2DROP:
   {
       // (x1 x2 -- )
       stack.pop_back();
       stack.pop_back();
   }
   break;
   ```
   紧邻的 `OP_2DUP`、`OP_3DUP`、`OP_DROP` 全写了 `if (stack.size() < ...)`，唯独 `OP_2DROP` 漏检——在空栈上执行 1 字节 `0x6d`（`OP_2DROP`）即直接触发 `std::vector::pop_back()` 未定义行为与堆内存破坏崩溃！
2. **`scriptSig + scriptPubKey` 拼接执行 + `OP_RETURN` 早退 = 盗走全网任意币（`script.cpp:159-163, 1126` → CVE-2010-5141 `[Ref-10]`）**：
   ```cpp
   // bitcoin-0.1.0/src/script.cpp:159-163
   case OP_RETURN:
   {
       pc = pend;
   }
   break;
   // bitcoin-0.1.0/src/script.cpp:1126
   return EvalScript(txin.scriptSig + CScript(OP_CODESEPARATOR) + txout.scriptPubKey, txTo, nIn, nHashType);
   ```
   将攻击者完全控制的 `scriptSig` 与锁定条件 `scriptPubKey` 拼接成同一段字节码流执行，且 `OP_RETURN` 直接令 `pc = pend` 跳至末尾检查栈顶为真——攻击者只需在 `scriptSig` 填 `OP_1 OP_RETURN`，即可彻底跳过任何 `scriptPubKey` 验签，**2 字节偷光全网所有地址的比特币**。在任何有安全隔离意识的 VM 设计里，绝不会把“不可信参数段”和“受信任校验程序”直接拼成一个指令流运行。
3. **无任何资源边界：内存/CPU 指数级炸弹（`script.cpp:365-374, 587-598`）**：
   - **0 栈深度限制、0 单元素字节上限（520 字节限制是后来补的）、0 操作码总数上限（201 上限是后来补的）**，且直接将 OpenSSL 任意精度 `CBigNum` 暴露给不可信脚本；
   - `OP_DUP OP_CAT` 重复 30 次（60 字节脚本）即可把 1 字节膨胀为 1 GB 内存耗尽节点；`OP_LSHIFT` 直接执行 `bn = bn1 << bn2.getulong()`，传入超大移位值瞬间打爆内存或令 OpenSSL 崩溃。
4. **`OP_CHECKMULTISIG` 经典 1-based vs 0-based Off-by-One（`script.cpp:695-749`）**：
   - 偏移变量 `int i = 1;` 用于负索引 `stacktop(-i)`，末尾却直接用 `while (i-- > 0) stack.pop_back();` 弹出，导致多弹 1 个无关栈元素——这一低级计数错误最终永久固化为比特币共识规则（所有传统多签交易必须白白塞一个哑元 `OP_0`）。
5. **`SIGHASH_SINGLE` 越界返回常量 `1`（`script.cpp:818-824`）**：
   - 当输入索引 `nIn >= txTmp.vout.size()` 时，`SignatureHash()` 没有抛错或返回失败标志，而是打印一行日志后 `return 1;`——导致 `CheckSig()` 把 `0x0000...0001` 当成合法待签哈希（同样永久固化为比特币共识历史怪癖）。
6. **必然引发共识分裂的 `OP_VER` / `OP_VERIF` / `OP_VERNOTIF`（`script.cpp:102-118`）**：
   - 直接在共识脚本中执行 `CBigNum(VERSION) >= CBigNum(vch)`——这意味着只要未来发布新版本节点（`VERSION` 递增），新老节点对同一笔历史交易就会得出相反的验证结果，**瞬间引发确定性全网硬分叉**（2010 年紧急禁用并替换为 `OP_NOP1..10` 软分叉钩子）。

**子系统四定性**：这是全报告最有力的“排他指纹”之一——**中本聪此前几乎肯定从未从头写过暴露于不可信输入的生产级字节码解释器或脚本 VM**。他用极短时间凭第一性原理构想出了极其超前的 Forth 式金融谓词模型，但在 VM 实现的几乎每一个经典安全检查点（输入/代码隔离、栈下溢、资源配额、版本确定性、边界返回码）上都踩了初学者的坑。

---

### 子系统五：核心数据结构、共识状态机与算术/精度安全

**对照基准**：**Crypto++ 5.5.2**（`secblock.h`）、**Git 1.6.0**（`commit.c`）、标准 C++98 金融与系统工程规范。

#### 5.1 扎实且富有巧思的 C++98 底层构件
1. **`CDataStream` 滑动读指针双端流（`serialize.h:692-835`）**：
   - 如我们在 P2P 报告中纠偏证实的，中本聪不仅清楚老版本 STL `stringstream` 的 $O(N^2)$ 增长缺陷（注释 L693），还专门用 `nReadPos` 实现了前向 `erase()` 与头部回退 `insert()` 的 **$O(1)$ 零拷贝快路径**，加上 1,151 行无外部依赖的统一反射宏 `IMPLEMENT_SERIALIZE`（同时支持网络、磁盘、哈希三种模式与版本号条件分支），C++98 模板手感相当纯熟。
2. **联合体兼容的定宽大整数模板 `base_uint<BITS>`（`uint256.h:25-160`）**：
   - 专门拆出无构造函数的基类 `base_uint`（注释 L24：`// We have to keep a separate base class without constructors so the compiler will let us use it in a union`），说明作者熟稔 C++98 的 POD/Union 语法限制；实现完整的位运算、移位与 64 位进位加减法。
3. **三时钟中位数抗操纵网络校时（`util.cpp:304-355`）**：
   - 援引航海格言 *"Never go to sea with two chronometers; take one or three."*，按源 IP 去重收集节点时间偏移并取中位数（`nTimeOffset`），天然抵御少数恶意节点虚报时间戳。

#### 5.2 缺乏形式化边界审计与模糊测试暴露的四大经典共识/算术硬伤
1. **CVE-2010-5139：1844 亿 BTC 整数溢出漏洞（`main.h:442-466, 489-499`, `main.cpp:849` `[Ref-10]`）**：
   - `CheckTransaction()` 仅检查 `if (txout.nValue < 0)`，**完全未检查单笔输出上限 `MAX_MONEY` 及 `GetValueOut()` 中有符号 `int64` 累加溢出**。
   - **极具诊断力的内部矛盾**：中本聪并非“不懂整数溢出”——他在 GUI 金额解析函数 `ParseMoney()`（`util.cpp:234`）里**专门写了 `if (nValue / 100 != nWhole) return false;` 防 64 位溢出**，却在最核心的共识校验函数 `CheckTransaction()` 里漏掉了！结合 Ray Dillinger `[Ref-1]` 回忆（2008-11 预发布早期草稿甚至一度用浮点记账），清晰反映出其**并非来自金融清算/交易撮合系统（核心账务防溢出是绝对铁律）**。
2. **CVE-2012-2459：Merkle 树奇数末尾重复拼接漏洞（`main.h:868-885` `[Ref-11]`）**：
   - `int i2 = min(i+1, nSize-1);` 将奇数层最后一个交易哈希与自身配对哈希，使交易列表 `[A, B, C]` 与 `[A, B, C, C]` 产生完全相同的 Merkle 根。虽然白皮书引用了 Merkle 1980，但实现时忽略了二义性树结构的域分离（domain separation）与尾节点碰撞证明。
3. **难度调整 2,015 间隔 Off-by-One 与无符号下溢隐患（`main.cpp:701-708`）**：
   - `for (int i = 0; pindexFirst && i < nInterval-1; i++)` 往回跳 2,015 步而非 2,016 步，使每轮难度调整永久少算 1 个区块间隔（0.05% 系统偏差）；紧接着 `unsigned int nActualTimespan = pindexLast->nTime - pindexFirst->nTime;` 使用无符号减法，若时间戳倒挂会瞬间下溢成约 42.9 亿秒并被钳位到 `4 * nTargetTimespan`。
4. **区块奖励减半右移 UB（`main.cpp:680`）与 C++ 细部 UB（`util.cpp:139`）**：
   - `nSubsidy >>= (nBestHeight / 210000);` 在第 64 次减半时触发 `int64 >> 64` 未定义行为（x86 移位指令对移位计数取模 64，会导致奖励回卷复活为 50 BTC！）；
   - `util.cpp:139, 150` 对 `new char[limit]` 调用 `delete p;` 而非 `delete[] p;`（标准 C++ 内存释放不匹配 UB）。

---

### 子系统六：桌面 GUI、模块架构、构建与测试工程

**对照基准**：本仓库已归档的 **3 个 2006 年同框架（C++/wxWidgets）开源项目**——尤其是 **FileZilla 3.0.0-beta2**（Tim Kosse 单人主导从 MFC 重写为 wxWidgets，Zigher `[Ref-6]` 也将其作为核心跨框架标杆）、**aMule 2.1.3**、**BOINC 5.4.11**。

1. **GUI 与核心引擎零解耦（`ui.cpp` vs `FileZilla 3.0.0-beta2`）**：
   - **FileZilla 3.0.0-beta2（Tim Kosse，2006）**：同样由单人主导、同样用 C++/wxWidgets，但目录从一开始就严格切分为 `src/engine/`（纯引擎，通过 `CFileZillaEngine::Command()` / `GetNextNotification()` 异步消息队列交互）与 `src/interface/`（纯界面），GUI 层绝不直接持有核心引擎互斥锁。
   - **Bitcoin v0.1.0**：`ui.cpp` 高达 **3,228 行**（全项目最大单文件，甚至超过 `main.cpp` 的 2,660 行！），实测在 `ui.cpp` 中直接出现 **17 处** `cs_main`、`cs_mapWallet`、`cs_vNodes`、`CWalletDB`、`CTxDB` 跨层调用——界面按钮回调直接上核心共识锁、直接读写数据库。这解释了为何 Gavin Andresen `[Ref-3]` 与后来团队耗费数年才艰难将无头守护进程 `bitcoind` 从 GUI 中剥离。
2. **头文件卫生与命名空间（`headers.h`）**：
   - 全项目 26 个 `.cpp/.h` 文件 **0 个自定义 `namespace`**；`headers.h`（71 行）先将 `using namespace std; using namespace boost;` 全部倒进全局命名空间，再把项目几乎全部 14 个自有 `.h`（甚至含 `uibase.h` 和 `ui.h`）一口气塞进单个预编译头（`/YX /Fpobj/headers.pch`），同时保留着 `#define BOUNDSCHECK 1` 和并未使用的 `<mswsock.h>`。这与成熟开源 C++ 库（Boost / Crypto++ / FileZilla / DC++ / libtorrent）的模块化边界习惯截然相反。
3. **极度个人化的单机工作站构建脚本（`makefile.vc`）**：
   - 所有第三方库路径硬编码在盘符根目录（`/I"/boost"`, `/I"/DB/build_windows"`, `/I"/OpenSSL/include"`, `/I"/wxWidgets/include"`）；
   - 默认构建配置居然是 `BUILD=debug`（`/Od /D__WXDEBUG__`），唯有挖矿热点 `sha.obj` 单独加了 `/O2`；
   - 链接目标里甚至直接写着 `-kill /f bitcoin.exe & sleep 1`（`makefile.vc:70`）——每次编译前强杀本机正在跑的 `bitcoin.exe` 再链接覆盖！这是无比鲜活的**单人 Windows 桌面开发环境（非团队 CI/CD 或开源发行工程）**一手铁证。
4. **带着未删干净的实验死代码上线（`market.cpp` & `uiproject.fbp`）**：
   - 正如 Zigher `[Ref-6]` 与早期考据 `[Ref-13]` 指出，v0.1.0 直接带着 264 行 `market.cpp`、7 个未启用的去中心化市场/在线扑克 wxFormBuilder 对话框以及网络层 `MSG_PRODUCT`/`MSG_TABLE` 订阅代码发布——没有企业级发布门禁或分支清理流程。
5. **测试哲学：零自动化单元测试，却有混沌故障注入**：
   - 没有任何单元测试框架（仅有 `irc.cpp` 末尾 15 行 `#ifdef TEST` 和 `uint256.h` 中声明的 `Testuint256AdHoc`），印证了 Jeff Garzik `[Ref-5]` 的“学者/独行极客原型”印象；但同时在网络发送/接收路径内嵌了 `nDropMessagesTest` 随机丢包混沌注入钩子（`net.h:587`, `main.cpp:1697`）——说明他倾向用**端到端随机压力仿真**而非企业级 TDD 来验证系统健壮性。

---

## 四、混淆因素控制：排除误判的严谨边界

在做出人物背景推论前，必须严格区分**“阶段/单人原型减法”**与**“暴露经验边界的低成本硬伤”**：

1. **不能作为能力短板扣分的项（刻意减法 / 单人 MVP 理性取舍）**：
   - 不写 DHT、不做 UPnP、不做带宽限速、不做传输加密、直接复用 OpenSSL/BDB/wxWidgets/Crypto++ `sha.cpp`、初期不做完整 DoS 封禁体系、不做复杂 MVC 与自动化 CI——对于单人在约 18 个月内从零验证一个颠覆性金融协议而言，这些全部是**极高明的工程裁剪**。
2. **无法用“偷懒/赶工/MVP”洗白的真实验证信号（几乎零代码成本的肌肉记忆缺口）**：
   - 写对和写错代码量几乎完全相同，但暴露出作者此前未在对应领域受过长期生产实战拷打的硬证据：
     - **网络领域**：`select()` 报错后 `0..hSocketMax` 循环套进 WinSock `FD_SETSIZE=64`、`connect()` 后才设 `FIONBIO`、单字节 `recv(..., 1)` + 死代码 `else`、入站与出站共用 15 槽位；
     - **密码库领域**：共识直接绑定 OpenSSL 宽松 DER、手写 250 KB 栈缓冲重复采集 OpenSSL 已采集的 `HKEY_PERFORMANCE_DATA` 而非调用 `CryptGenRandom`、用可被优化掉的普通 `memset` 做安全清零；
     - **数据库运维领域**：BDB 写死 10,000 锁且不设死锁检测器与 `DB_CONFIG`、每次 `Close()` 强刷 checkpoint；
     - **VM / 编译器领域**：`OP_2DROP` 漏栈下溢检查、`scriptSig + scriptPubKey` 拼接致 `OP_1 OP_RETURN` 盗币、`OP_CHECKMULTISIG` off-by-one、`OP_VER` 版本分叉陷阱；
     - **金融清算/形式化边界领域**：`CheckTransaction` 漏有符号 `int64` 溢出、`BuildMerkleTree` 奇数尾碰撞、`nSubsidy >>= 64` UB、难度 2,015 间隔 off-by-one。

---

## 五、跨六大子系统的一致性收敛：中本聪究竟是哪一类工程师？

把六大子系统的源码审计结果拼合起来，出现了一个**惊人一致、高度可证伪的跨维度收敛画像**——不是某一个子系统偶然偏科，而是**全部六个子系统同时呈现完全相同的结构性特征**：

### 5.1 五类“高置信度排他结论”（不是谁）
1. **极不太可能是常年维护大型公网文件共享 P2P 客户端的专职主程**（Shareaza / eMule / DC++ / WinMX / libtorrent 路径）：底层 WinSock 肌肉记忆全线缺席。
2. **极不太可能是底层基础密码库作者**（Wei Dai / OpenSSL / Pieter Wuille 路径）：对 Windows CSPRNG、常量时间/抗优化清零、ASN.1 DER 共识隔离缺乏职业密码库本能。
3. **极不太可能是专职数据库内核/大规模 BDB 运维工程师**（Subversion / OpenLDAP 路径）或**金融核心清算系统工程师**（早期草稿用浮点 + `CheckTransaction` 漏 64 位金额溢出）。
4. **极不太可能是语言运行时/虚拟机/编译器工程师**（Lua / SQLite VDBE 路径）：`script.cpp` 几乎踩遍了首次写对抗性字节码解释器的全部经典坑。
5. **极不太可能是大厂规范化/多人开源客户端架构师**（Tim Kosse FileZilla 3 / 工业界团队工程总监路径）：0 `namespace`、全量 `headers.h`、3,228 行 UI 直抓 `cs_main`、`-kill /f bitcoin.exe` 写进 makefile、带死代码上线、0 单元测试。

### 5.2 正向收敛画像（最可能是哪类人）
跨越六个子系统，真正能够同时解释**所有强项**与**所有短板**的唯一自洽人物原型是：

> **一位具有 1990s 末–2000s 初 Windows C++98 独立开发熟练度的「研究型系统通才（Generalist Research-Engineer / Systems Polymath）」**：
> - **强项轴**：具备研究生及以上级别的**应用数学/概率论、密码学协议设计、博弈论与分布式对抗直觉**（体现在 PoW 共识、UTXO、`/24` 防 Sybil、生日悖论 pub/sub、无模偏 `GetRand`、三时钟中位数、非图灵完备 Forth 谓词、`SIGHASH`、`Base58Check`、混沌丢包注入）；同时拥有**极强的单兵 Windows C++98 端到端落地生产力**（能独立手写 $O(1)$ `CDataStream`、`uint256`、RAII 锁宏、wxFormBuilder GUI、自定义裁剪 OpenSSL DLL、BDB 事务状态机）。
> - **短板轴**：几乎所有工作都是**单兵闭门构建中小规模研究原型、内部工具或桌面安全应用**，**从未长期负责过上述六大领域中任何一个面向百万级恶意公网用户的生产级基础设施维护**——因此每个领域都呈现出**“第一性原理构想达到 S 级，而一线生产‘疤痕记忆’停留在教科书/首次实作级”**的统一指纹。
> - **附带证伪“庞大国家情报机构专业多专家团队”假说**：如果 Bitcoin v0.1.0 出自某情报机构或顶级大厂各派一名专职 P2P 专家、密码库专家、DB 专家、VM 专家、C++ 架构师协作编写，几乎不可能在**全部六个子系统上都呈现出完全一致的“同一只手、同一种单兵风格、同一种缺少各细分领域生产疤痕”的特征**（与本仓库 [intelligence-hypothesis-factcheck.md](bitcoin-prehistory-findings/intelligence-hypothesis-factcheck.md) 独立互相印证）。

### 5.3 对本仓库后续搜索策略的直接修正建议
1. **对 `02-p2p-candidates/` 与 `04-pre2008-oss-and-stylometry/`**：进一步确认应降低“著名公网开源 P2P / 开源密码库 / 大型开源桌面软件主程”的权重——公开大型开源协作老兵通常不会写出 `headers.h` + `makefile.vc` + `ui.cpp` 这种高度私密的单机工作站结构。
2. **对 `07-supply-side-screening/`**：本次全栈工程能力指纹与本仓库转向**“密码学/概率论/分布式系统跨学科研究训练 + 具备独立 Windows C++ 工程落地能力的低曝光个体（含闭源工具/科研院所/独立咨询/量化或安全研究者）”**的供给侧筛选策略高度同向收敛。

---

## 六、基于全栈工程指纹的典型人物画像与主观贝叶斯概率分布

> **方法论声明**：以下概率分布是基于本文六大子系统源码硬证据（并交叉结合本仓库已核实的白皮书 OpenOffice 导出、Windows XP / MSVC 6.0 构建与 2008–2010 单兵行为证据）给出的**结构化主观贝叶斯后验估计（Subjective Bayesian Posterior）**，用于量化不同职业原型对全部观测证据的解释力，而非频率派统计置信度。

### 6.1 专项检验：「高校教授」假说的强支持信号与四大关键摩擦

读完六大子系统的“极高科学/数学素养 × 生产级低级错误”反差，最直观的第一联想往往是**高校教授（University Professor）**。用严谨的贝叶斯视角拆解，这一直觉抓住了**最核心的一阶信号**，但同时必须正面处理四项不可忽视的**反向摩擦信号**：

- **强支持信号（为何“高校/科研谱系”占据主导概率）**：
  1. **学者级理论与文献训练**：白皮书准确串联 Merkle 1980、Haber–Stornetta 1991/93/97、Massias 1999、Dai 1998、Back 2002 与经典教材 **Feller 1957《概率论导论》**；源码注释随手推导生日悖论 $1 - 0.99^{1000} = 99.995\%$；能在正式学术语域（`we`、0 缩写）与极简工程语域间自如切换。
  2. **“论文原型级”代码特征全栈一致**：六大子系统无一例外呈现“把核心概念/算法闭环跑通即止”，缺失所有细分领域的公网生产疤痕（`0..hSocketMax` `FD_SET`、`OP_2DROP` 漏检、10,000 BDB 锁、0 单元测试、带死代码发布），高度贴合 Jeff Garzik `[Ref-5]` 的“物理学家/学者原型”观察。
  3. **时间与经济自主性**：2007–2010 年无需风投/商业变现即可闭门打磨并全身而退、110 万枚 BTC 分文未动，与拥有稳定教职/科研薪资或财务独立的研究者高度相容。

- **四大关键摩擦信号（为何不能简单等同于“传统纯高校 CS 教授”）**：
  1. **纯 Windows XP + MSVC 6.0 + 浓厚 MFC 命名方言**：2000–2008 年欧美高校 CS / 密码学 / 分布式系统教职人员压倒性生活在 **Linux / FreeBSD / Solaris / macOS + GCC + Emacs/Vim + POSIX** 生态中；而中本聪的代码充斥 Windows 桌面原生习惯（`_WIN32_WINNT 0x0400`、`CRITICAL_SECTION`、`OutputDebugString`、`HKEY_PERFORMANCE_DATA`、`C` 前缀类 + 匈牙利命名、`makefile.vc` + `-kill /f bitcoin.exe`）。
  2. **白皮书用 OpenOffice.org 2.4 Writer 撰写，而非 LaTeX**：Zigher `[Ref-6]` 与 WizSec/COPA 取证已实锤三版原始 PDF 均由 Windows XP 上的 OpenOffice Writer 导出——对于在欧美 CS/数学系常年发顶会的标准高校教授而言，写含数学公式的密码学/概率论论文却不用 LaTeX 是极强的反常信号。
  3. **产品级桌面 GUI 执念（wxFormBuilder 市场与在线扑克界面）**：传统学者做概念验证原型通常只写命令行程序（CLI），很少在 v0.1.0 就用 wxFormBuilder 精细拖出 16 个 Windows 经典灰对话框，甚至顺手画了 7 个去中心化电商市场与在线扑克大厅界面（`uiproject.fbp` + `market.cpp`）。
  4. **2008–2010 全天候单兵运维节奏与学术发表空白**：两年内高频发版、逐条回复 539 篇论坛帖，却未在任何同期学术圈留下明显指导学生/合作者痕迹或发论文痕迹。

因此，最科学的处理方式是**将“广义学术/科研训练谱系”按平台环境与职业轨迹细分为 5 个互斥的典型画像（再加 1 个非研究型对照组），逐一给出证据拟合与后验概率**：

---

### 6.2 六大典型人物画像与后验概率表（合计 100%）

| 排序 | 典型人物画像 | 点估计概率 | 合理区间 | 核心契合点（强加分） | 主要摩擦点（扣分/约束） |
|---|---|---:|---:|---|---|
| **1** | **「工业界背景 / 非纯 Linux 路线」高校教授或院系资深研究员**<br>（例：应用数学、物理、电子工程 EE、信息安全或计算机系中，早年有过 Windows 商业/工具 C++ 经历，或专攻桌面仿真/工程软件的教职人员） | **28%** | 20%–35% | 完美解释“教授级科学/概率/文献素养 + 全部六大子系统均缺大规模公网生产疤痕 + 稳定薪资/学术休假支持闭门单干”；工业界前史或 EE/物理系背景自然消解 Windows/MSVC/MFC 摩擦 | 白皮书不用 LaTeX 而用 OpenOffice Writer 仍有轻度摩擦；2009–2010 高频全天候发版答疑需较强的教学/科研时间自由度 |
| **2** | **「工业界 / 国家科研院所研究院科学家（Research Lab Scientist）」**<br>（例：微软研究院 MSR、密码/信息安全研发实验室、大型企业研究院或国家级实验室的 PhD 研究员） | **26%** | 20%–33% | **同时高分命中两大看似矛盾的轴**：（a）纯正博士级科学/密码/概率训练；（b）企业内网天然以 **Windows XP / MSVC / C++98 / Office（OpenOffice）** 为标准办公开发环境；（c）日常只写概念验证原型/内部工具，**从不运维公网高并发服务**，故完美复现全部六大子系统的“原型级低级错误” | 企业/院所知识产权条款与内网合规审计风险较高（但中本聪极端严密的 Tor + 无用户名 `d:\tmp` + 零暴露 OpSec 反而与之高度呼应！） |
| **3** | **「受过研究生级科研训练的独立/退隐型系统研究者」**<br>（轨迹：1990s 硕博科研训练 → 曾从事 Windows C++ 桌面/安全/共享软件或小团队开发 → 财务自由后独立闭门研究） | **22%** | 15%–28% | **对全部硬证据的“零明显冲突”解**：完美兼容 MFC/wxFormBuilder 桌面产品思维（含市场/扑克 UI）、OpenOffice Writer、`makefile.vc` 单机工作站习惯、极高时间自由度（2007–2010 全职单干+干脆退场）以及研究生级 Feller/密码学文献底子 | 若早年在工业界做过公网产品，需限定其曾做的是**单机/局域网/中小规模桌面工具**，而非百万级高并发 P2P 或核心交易系统 |
| **4** | **「传统欧美高校 CS / 密码学 / 分布式系统终身教职教授（纯象牙塔学者）」**<br>（典型路径：博士 → 博后 → 助理/终身教授，长期扎根高校 CS 系） | **12%** | 7%–18% | 在科学素养、文献谱系、对抗理论直觉、以及“不懂公网生产运维/零单元测试/Script VM 与 WinSock 教科书式缺陷”上近乎满分 | 受限于前述**四大强摩擦**：全套 Windows XP + MSVC/MFC 命名方言、白皮书不用 LaTeX、热衷 wxFormBuilder 桌面市场/扑克界面、以及高曝光学术圈的隐匿成本 |
| **5** | **「量化金融 / 金融工程研究型程序员（Quant PhD / 独立量化研究者）」**<br>（轨迹：物理/数学/统计 PhD → 量化对冲/衍生品定价/自营交易） | **8%** | 4%–14% | 高度契合 Windows C++98/MSVC、Feller 概率论与随机过程、通缩/铸币税/博弈直觉、财务自由不动币；甚至能**极自然地解释 Ray Dillinger `[Ref-1]` 发现的“早期草稿竟用 `double` 浮点记账”**（量化定价日常全用浮点！） | 密码朋克深层话语（Crypto Wars *"arms race"*）、Day-1 内置 Tor/SOCKS4、手工裁剪 OpenSSL 与手写 WinXP 栈随机化等安全偏执痕迹略弱于前几类 |
| **6** | **「非科研型纯工业/开源老兵或多人/机构团队」**<br>（公网大型 P2P 主程、底层密码库作者、大厂架构总监、或情报机构多专家团队） | **4%** | 1%–7% | 保留对极端小概率情形（如极端刻意伪装能力水平、或极小规模 2 人互补搭档）的贝叶斯底噪 | 被本文六大子系统高度一致的“单兵工作站指纹 + 六域全线缺失专职生产疤痕”强烈压低 |

---

### 6.3 聚类汇总结论：你的“高校教授”直觉落在什么位置？

将上述六类按核心维度合并，可得出极为清晰的概率判断：

1. **「在职高校教职（画像 1 + 画像 4）」合计后验概率：约 40%（区间 27%–53%）**——单一职业标签中确实位居前列，但**更可能不是纯 Linux/LaTeX 象牙塔式的传统 CS 教授（12%），而是兼具早期 Windows 工程背景或偏应用数学/物理/EE/安全工程路线的“非典型教授/院系研究员”（28%）**。
2. **「广义学术与科研训练谱系（画像 1 + 画像 2 + 画像 3 + 画像 4）」合计后验概率：约 88%**——换言之，中本聪拥有**博士/研究生级别严格科学训练，且长期工作于“重理论原型、轻公网大规模生产运维”的科研环境**，是当前全栈源码证据支持度最高、最具统治力的判断。
3. **最值得与“高校教授”并列盯防的孪生画像**：**工业界/国家研究院科学家（画像 2，26%）**与**前学术背景的独立闭门研究者（画像 3，22%）**。这两类人保留了与高校教授完全相同的“顶级科学严谨度 + 生产级低级错误”双峰特征，同时还顺带完美解释了 **Windows XP / MSVC / OpenOffice Writer / wxFormBuilder 桌面产品思维**这组让纯高校教授假说最棘手的硬证据。

---

### 6.4 中本聪学术水平定级：应用建模与原创力顶级 × 非纯形式化顶会派

在确认广义科研训练谱系占主导（~88%）之后，还需进一步校准中本聪的**具体学术层级与学科派系**，避免将其误等同于“纯理论 CS 顶会大师”。综合白皮书、邮件列表/论坛语料与全栈源码硬证据，可给出如下精确坐标：

> **一句话定级**：中本聪的学术训练层级相当于欧美研究型大学的**研究型硕士（M.S./M.Eng.）至博士（PhD）/ 企业研究院资深科学家**；其学术血统属于**应用数学 / 物理 / 电子工程（EE）/ 系统原型研究派**，而**明显不是 CRYPTO / STOC / PODC 式的纯形式化证明顶会派**。

#### 1. 文献素养、建模直觉与跨学科抽象（资深研究者 / 开宗立派级）
- **极高密度的跨学科文献裁剪**：白皮书正文仅列出 8 条参考文献，却精准桥接了三条彼此独立的学术与工程谱系——密码学时间戳链（Merkle 1980、Haber–Stornetta 1991/93/97、以及比利时 UCLouvain 密码组较为冷门的 Massias–Avila–Quisquater 1999）、密码朋克电子现金与工作量证明（Wei Dai 1998、Adam Back 2002），以及经典研究生概率论教材 **William Feller (1957)** *An Introduction to Probability Theory and Its Applications*。
- **概率论已内化为工程本能**：白皮书第 11 节自然运用赌徒破产模型与泊松近似量化双花攻击概率；源码 `net.cpp:253-257` 注释中随手推演生日悖论 pub/sub 碰撞概率 $1 - 0.99^{1000} = 99.995\%$；`util.cpp:286` 严格写出无模偏拒绝采样 `GetRand()`，而非草率取模。
- **熟练的双语域学术写作能力**：白皮书（3,420 词、0 缩略词、10 次学术复数 `we`、0 次 `I`）与 BitcoinTalk 工程讨论（539 帖、平均 17.1 词/句、每千词 28.3 次缩略词、513 次 `I`）之间切换毫无违和感，符合长期接受正规科研写作训练者的语言肌肉记忆。

#### 2. 数学深度与形式化证明严谨度（扎实理工硕博 / 应用博士级，非纯理论顶会派）
- **偏向直觉近似与数值验证，而非严格闭式推导**：白皮书第 11 节对双花攻击概率采用泊松近似并直接嵌入一段 C 代码做数值求值，未给出精确的负二项分布 / 正则化不完全 Beta 函数闭式解（该严格解析解直到 Meni Rosenfeld 2014 与 Grunspan–Pérez-Marco 2017 才在后续学术论文中补全）。
- **零现代可证明安全（Provable Security）形式化框架**：通篇不存在安全博弈归约（Security Game Reduction）、通用可组合（UC）框架或标准的 Definition–Lemma–Theorem–Proof 结构（比特币共识的严格密码学形式化证明由 Garay–Kiayias–Leonardos 2015 *The Bitcoin Backbone Protocol* 补完）。
- **实现层的形式化边界疏漏**：`main.h:868-885` 的 Merkle 树奇数末尾哈希重复拼接忽略了承诺唯一性与域分离证明（导致 CVE-2012-2459 `[Ref-11]`）；`script.cpp:102-118` 直接在共识层引入依赖客户端版本的 `OP_VER`/`OP_VERIF`，反映出在协议状态机形式化不变量检查上的盲区。

#### 3. 学术工具链与学科圈层惯例（显著偏离纯 CS 理论系主流）
- **OpenOffice Writer 而非 LaTeX**：WizSec/COPA 与 Zigher `[Ref-6]` 独立核验三版原始白皮书 PDF 均导出自 Windows XP 上的 **OpenOffice.org 2.4 Writer**——与欧美高校 CS/数学理论系几乎清一色使用 LaTeX 撰写含公式论文的惯例形成尖锐反差。
- **问题驱动的 BFT 圈外人**：白皮书正文完全未引用分布式共识理论的奠基文献（Lamport–Shostak–Pease 1982、Castro–Liskov PBFT 1999），直到邮件列表上被 James A. Donald 质询后才借用“拜占庭将军问题”回应，表明其并非长期活跃于 PODC/DISC 分布式理论顶会圈的体制内专家。
- **微妙的「开放获取（Open Access）」文献信号**：白皮书全部 8 条参考文献呈现出一个耐人寻味的共性——几乎全部为 2007–2008 年在公网上**无需高校图书馆付费墙即可直接免费读到全文**的资料（`weidai.com` 网页、**CiteSeer 免费收录的 Massias–Avila–Quisquater 1999**、公网流传的 Haber–Stornetta 与 Merkle 经典稿、`hashcash.org` 以及经典教材 Feller 1957），而 2000–2008 年间大量位于 IEEE / ACM / Springer 付费墙后的分布式共识与时间戳新论文一篇未引。此项虽不构成硬排除证据，但进一步倾向于**已离开高校图书馆订阅体系、习惯通过 CiteSeer / Google Scholar 等开放学术索引自查文献的独立研究者或工业界研发人员**。

#### 4. 问题定义与系统级原创力（世界级 / 范式突破级）
- 学术“训练层级”与历史“原创贡献”并不等价：在许可制 BFT 与中心化盲签名电子现金停滞近二十年的背景下，中本聪独立将工作量证明、最长链共识、动态难度调整、UTXO、非图灵完备脚本、经济激励与极简 P2P 耦合为开放准入（Permissionless）拜占庭共识系统，在**问题定义与系统原创力**维度无疑达到世界级、开宗立派的水准。

#### 学术坐标汇总表

| 评估维度 | 对应学术坐标与证据定性 |
|---|---|
| **跨学科问题定义与系统原创力** | **世界级 / 开宗立派级**（打破许可制 BFT 与中心化电子现金二十年僵局） |
| **应用概率、密码原语组合与学术写作** | 欧美研究型大学 **M.S./PhD ～ 资深研究者**（Feller 1957、Massias 1999、生日悖论、`GetRand` 拒绝采样、规范双语域切换） |
| **纯数学 / 可证明安全 / BFT 形式化规范** | **非** CRYPTO / STOC / PODC 形式化证明派（约理工硕士～应用博士初段；泊松近似 + C 数值求值、无 UC/归约、漏引 PBFT、Merkle 尾节点碰撞） |
| **工程实现与学术工具链习惯** | **单兵 Windows C++98 研究原型构建者**（OpenOffice Writer 排论文、MSVC/MFC + wxFormBuilder 桌面原型；最契合研究院科学家、应用/交叉学科教授或受过硕博训练的独立研究者） |

> **对后续检索的直接含义**：在沿学术与科研谱系筛选候选人时，切忌将视野窄化为 CRYPTO / EUROCRYPT / STOC / PODC 等纯理论顶会大牛；真正高命中的学术靶区应当是**应用数学、物理、电子工程（EE）、密码应用/信息安全工程以及企业/国家研究院**等重“应用建模 + 原型落地”的交叉谱系。

---

### 6.5 工程侧硬剪枝：排除“纯发论文型学者”与「单兵 Windows C++98 能力」的五重履历含义

结合 `6.4` 的学术定级，可以立即确立一条极具杀伤力的反向剪枝规则：**应当大幅降权甚至直接排除“只发 paper、不亲手交付完整桌面工程”的纯理论教授与纯纸面研究员**（典型特征：工作产出停留在定理证明、伪代码、MATLAB/Python 小脚本，或完全由博士生代写实验代码）。原因很直接——Bitcoin v0.1.0 绝不是一篇论文附带的几百行仿真脚本，而是**同一个人**在约 18 个月内从零交付的约 **1.5 万行可运行 Windows 桌面 C++98 完整产品**（含多线程网络、BDB 事务状态机、手工 MinGW32 裁剪编译的 OpenSSL `libeay32.dll`，以及 wxFormBuilder 拖出的 16 个桌面对话框）。

将**「单兵 Windows C++98 能力」**作为独立特征拆解，它为候选人画像提供了五重高分辨力的履历指纹：

1. **年代与职业成型窗口（约 1995–2003 年形成编码肌肉记忆）**：
   - 源码遍布 **Visual C++ 6.0 / MFC 时代惯性**——`_WIN32_WINNT 0x0400`（NT 4.0）、`CRITICAL_SECTION`、`OutputDebugString`、`#define BOUNDSCHECK 1`、老式预编译头 `/YX`，以及整套 MFC 风格 `C` 前缀类（`CBlock`/`CNode`/`CWalletDB`）与匈牙利命名（`vch`/`psz`/`nHeight`/`fClient`）。
   - 这既不同于 2005 年后入行的新生代（主流已转向 C#/.NET、Java、Python 与现代 C++），也不同于只写 1980s Unix/C 的老派学院派；最吻合 **1990s 中后期至 2000s 初在 Windows/MSVC 下高强度敲过真实工程的从业者**（推算 2008 年约 **30–48 岁**）。
2. **长期工作生态（Windows-first 桌面环境，而非纯 Unix/Linux 学术服务器生态）**：
   - 2000–2008 年欧美主流 CS 院系几乎清一色是 Linux / FreeBSD / Solaris + GCC + Emacs/Vim + LaTeX；而中本聪从构建脚本（`makefile.vc`）、调试习惯、白皮书排版（XP 下 OpenOffice Writer）到 GUI 设计器全为 Windows 原生路线（Linux 支持系后来靠 wxWidgets 兼容层补齐）。
   - 该生态指纹把候选池强力拉向：**Windows-first 企业研究院/安全研发实验室、早年做过 Windows 桌面商业/共享/安全/棋牌客户端的转行或退隐开发者，以及在应用数学/物理/EE/量化领域习惯用 Windows + MSVC 编写桌面仿真工具的研究者**。
3. **实战工程熟练度（非编程生手，此前必有非玩具级 Windows C++ 独立交付史）**：
   - 尽管缺失公网高并发与对抗 VM 的“生产疤痕”，中本聪的 C++98 底层工具手感高度老练：深知老 STL `stringstream` 的 $O(N^2)$ 缺陷而手写 $O(1)$ `CDataStream` 与 1,151 行模板反射宏；为兼容 `union` 拆出无构造基类 `base_uint<BITS>`；熟悉 OpenSSL 多线程锁回调、`dbenv.lsn_reset()` 跨机移植技巧与 MinGW32 裁剪编译 `libeay32.dll`。这证明他绝非“为发比特币临时学 C++ 的纯学者”。
4. **历史协作形态（长期单兵或 1–2 人极小团队闭门作战）**：
   - 0 个自定义 `namespace`、单一大 `headers.h`、3,228 行 `ui.cpp` 跨层直抓核心锁 `cs_main`、`-kill /f bitcoin.exe` 写入 `makefile.vc`、0 单元测试、带着未删死代码 `market.cpp` 发布——强烈说明其长期脱离大厂严格 Code Review、CI 门禁与多人模块解耦规训，习惯单人全权掌控工程。
5. **产品心智（面向普通终端用户的桌面软件思维，而非学术 CLI 原型思维）**：
   - 传统学者做 PoC 往往只交付命令行工具；中本聪则在 v0.1.0 首日即围绕“普通 Windows 用户双击 `.exe`、常驻系统托盘、图形化收发交易”构建体验，并提前规划了内置去中心化市场与在线扑克大厅 UI，显现出鲜明的桌面终端产品直觉。

#### 双刃剪枝漏斗（学术定级 $\cap$ 单兵 Windows C++98）

将 `6.4` 与 `6.5` 联立求交集，可对后续候选人检索实施双向硬过滤：
- **左刀排除**：纯发 paper、纯 Linux/LaTeX、只做形式化理论证明或仅指导学生而不亲手交付万行 Windows C++ 产品的纯纸面学者；
- **右刀排除**：缺乏概率论/密码协议/规范学术写作训练的纯程序员，以及常年维护大型公网 P2P、底层密码库或多人开源框架的工业老兵；
- **高纯度靶区（核心交集）**：**“受过硕博级应用数理 / 密码 / 系统科研训练” $\cap$ “1995–2005 年间有过真实 Windows C++/MSVC 桌面程序、内部研发工具或小团队软件独立交付史”的跨界单兵**。在履历与文献核查中，若一名具备 1995–2008 年密码/时间戳/分布式/概率论文背景的候选人，同时在个人主页、早年源码、专利或经历中留有 Windows `.exe` / MSVC / MFC / wxWidgets 独立桌面工具痕迹，其排查优先级应直接置顶。

---

## 七、附录：全栈一手源码审计清单与 SHA-256 溯源表

### 7.1 本次新增拉取核验的 6 个公开源码库（核验日期：2026-12-31）

| 项目 | 文件 | 行数 | 字节数 | SHA-256 | 来源 URL |
|---|---|---:|---:|---|---|
| **Bitcoin v0.1.0** | `key.h` | 156 | 4,639 | `f631451db96081b0eeb4ca74d2f9c221de934f1079b166077055f4d0cea63e68` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/key.h` |
| **Bitcoin v0.1.0** | `bignum.h` | 498 | 14,096 | `c946d2678051772a771ec2ba9c33fee64d8c1d0c92b6a791d6637ba673b36fc0` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/bignum.h` |
| **Bitcoin v0.1.0** | `sha.cpp` | 554 | 19,000 | `e99fec6d660bf7b06f7455f41567c5454b04c63e0ad0ee16b51ef421110cd0b5` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/sha.cpp` |
| **Bitcoin v0.1.0** | `util.cpp` | 379 | 9,610 | `9fff6bc6eb125a2afffc7cde2643dfb054ddc0d9d71c3e87c5b3f238b3bfb054` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/util.cpp` |
| **Bitcoin v0.1.0** | `db.cpp` | 608 | 16,616 | `d30fa51dedf951e2a36abf7a2096be87c8e0b16bc82fb710de776b754ecd9bf5` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/db.cpp` |
| **Bitcoin v0.1.0** | `script.cpp` | 1,127 | 35,279 | `347c7526932d42a4d10ae487150b709e2ead737aa4b05f50aa9e2eefeb05a5b5` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/script.cpp` |
| **Bitcoin v0.1.0** | `main.h` | 1,317 | 33,212 | `f134c66c90c9ee054573a4f3199a0231b95c9e7a26e1ee45a73748ff4ac3511e` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/main.h` |
| **Bitcoin v0.1.0** | `uint256.h` | 750 | 25,269 | `54818c679957094352ca5a6d7b7d131cfa7052ee54d8481053f87f57217b0c59` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/uint256.h` |
| **Bitcoin v0.1.0** | `base58.h` | 201 | 5,639 | `f74d61273812f0966968f4bdf5e42ff8cc28837f0df463fe09980065e84209eb` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/base58.h` |
| **Bitcoin v0.1.0** | `ui.cpp` | 3,228 | 97,185 | `bec80418526c9fe45f3b83c99c0a708363942df271d3f048c18fec6ebff8fa63` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/ui.cpp` |
| **Bitcoin v0.1.0** | `headers.h` | 71 | 1,639 | `dac61d922a9cdce5f6f6a8acd0e5628721d865ce9bb54ded32b5fa9a7a6e202f` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/headers.h` |
| **Bitcoin v0.1.0** | `makefile.vc` | 77 | 2,647 | `c00a4413d656f958120265590701e0fe2159020e474470726f826f1178d790ed` | `https://raw.githubusercontent.com/trottier/original-bitcoin/master/src/makefile.vc` |
| **Crypto++ 5.5.2** | `osrng.cpp` | 171 | 3,464 | `dc7c360ad631f8b29b8e2da6520a72f71a073377a3200e3d215930bb1a53eb08` | `https://raw.githubusercontent.com/weidai11/cryptopp/CRYPTOPP_5_5_2/osrng.cpp` |
| **Crypto++ 5.5.2** | `secblock.h` | 500 | 13,119 | `d80b2f7c38eb907eda9972d2bff971b148053cdb40be17fac44dd2420324ada8` | `https://raw.githubusercontent.com/weidai11/cryptopp/CRYPTOPP_5_5_2/secblock.h` |
| **OpenSSL 0.9.8h** | `rand_win.c` | 758 | 25,383 | `54650f3cffe86b8b2d1b86926ffabf00f7666ed28c685fd52b0aa3ddd7b7244e` | `https://raw.githubusercontent.com/openssl/openssl/OpenSSL_0_9_8h/crypto/rand/rand_win.c` |
| **OpenSSL 0.9.8h** | `ecs_asn1.c` | 67 | 3,011 | `9dfcee8ed92d527bedd4e9b878102d106fd857429bbb62f0477fafcdd796d488` | `https://raw.githubusercontent.com/openssl/openssl/OpenSSL_0_9_8h/crypto/ecdsa/ecs_asn1.c` |
| **Subversion 1.5.0** | `env.c` | 728 | 22,282 | `319486a960c8c8315cd4c8d386a117bc63c454507fcc90fe12352b26e1722cc1` | `https://raw.githubusercontent.com/apache/subversion/1.5.0/subversion/libsvn_fs_base/bdb/env.c` |
| **Subversion 1.5.0** | `fs.c` | 1,275 | 43,670 | `700bae63690c0c78f4379024a2c599a35d4072bafecd09269d60d9923e0453c4` | `https://raw.githubusercontent.com/apache/subversion/1.5.0/subversion/libsvn_fs_base/fs.c` |
| **Git 1.6.0** | `sha1_file.c` | 2,479 | 63,125 | `9dc8635e379969c7195bbbb8d4b4de9c98bfb32e1aea315d3a0e4daa12d4a88d` | `https://raw.githubusercontent.com/git/git/v1.6.0/sha1_file.c` |

### 7.2 联动引用的本地归档与上一轮 P2P 源码库
- **本仓库本地归档**：`FileZilla 3.0.0-beta2`（`src/engine/FileZillaEngine.cpp`、`src/putty/sshrand.c`）、`aMule 2.1.3`（`src/EMSocket.cpp`、`src/ListenSocket.cpp`、`src/UploadBandwidthThrottler.cpp`）、`BOINC 5.4.11`。
- **上一轮 P2P 专项审计库**（SHA-256 详见 [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md)）：Bitcoin v0.1.0 (`net.cpp`/`net.h`/`irc.cpp`/`main.cpp`/`util.h`/`serialize.h`)、Shareaza、DC++、libtorrent `RC_0_14`。
