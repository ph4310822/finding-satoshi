# Bitcoin v0.1.0 vs. Contemporaneous Open-Source P2P Networking Implementations: A Source-Code-Level Forensic Audit of Satoshi Nakamoto's Engineering Capabilities

> **Motivation and Scope**: This report first systematically verifies whether any existing public study evaluates Satoshi Nakamoto's engineering ability by comparing Bitcoin's peer-to-peer (P2P) source code implementation against contemporaneous P2P project codebases. Confirming a clear gap in the public literature, we extract primary networking source code from **Bitcoin v0.1.0** (January 2009) alongside **four contemporaneous 2000–2008 C++ P2P open-source projects** (Shareaza, aMule 2.1.3, DC++, and libtorrent-rasterbar `RC_0_14`), conducting a line-by-line comparative audit across six engineering dimensions.
>
> **Methodological Principle**: Following the standards of this repository, we strictly separate **source-verified hard facts (with exact filenames, line numbers, and SHA-256 provenance)**, **stage/domain confound controls (deliberate architectural subtraction vs. genuine experience boundaries)**, and **inferences for Satoshi's developer profile**.
>
> **Date**: 2026-12-31

---

## 1. Prior Literature Check: Has Anyone Conducted This Comparison?

Across English and Chinese technical communities, security blogs, academic attribution studies, and this repository's existing archives, the finding is clear: **no systematic, primary-source, line-by-line comparative report evaluating Satoshi Nakamoto's P2P engineering capabilities against multiple contemporaneous P2P codebases currently exists in the public domain.** Existing commentary is fragmented across four disconnected categories, none of which covers the core angle of this audit:

| Category of Existing Work | Representative Sources | Focus | Gap Relative to This Study |
|---|---|---|---|
| **1. Single-Point Source Comparison Remark** | **Robert Graham** (Errata Security), quoted on `whowrotebitcoin.com` | Directly compared the socket networking code of `Shareaza 2.0` and `Bitcoin 0.1`, observing that Shareaza's socket layer is battle-hardened while Satoshi's socket code is "textbook" and prone to subtle bugs (in-progress `connect()`, partial `send()`), arguing they could not share the same author (Michael Stokes) | **The only public comment directly linking cross-project P2P code comparison to engineering experience**, yet limited to a brief paragraph, a single benchmark (Shareaza), and low-level socket calls—lacking multi-project benchmarking or assessment of Satoshi's contrasting strengths in protocol, concurrency, buffering, and adversarial design |
| **2. Code Stylometry** | **Zigher Research** (Edition 20, `#code`, 305 pre-2009 C/C++ repos including 36 P2P/Net repos), `whowrotebitcoin.com`, and this repo's `02-p2p-candidates/` & `04-pre2008-oss-and-stylometry/` | Indentation, brace style, Hungarian notation, `C`-prefixed classes, rare macro fingerprints, and MFC vs. wxWidgets framework stripping | Focused on **authorship attribution** ("who does the code look like?"), not on network engineering proficiency, concurrency safety, flow control, DoS hardening, or architectural trade-offs ("how strong is the engineering?") |
| **3. Single-Codebase Audits & Impressions** | **Dan Kaminsky** (2011 security audit, praising its *"alien quality"*), **Gregory Maxwell** (refuting *"script-kiddie"* claims), **Gavin Andresen** (rating early code ~B+, criticizing monolithic files), **Ray Dillinger** (pre-release review praising tight crypto while flagging floats/coupling), **Jeff Garzik** (likening style to a physicist/academic), Bitcoin Wiki / Bitcoin Takeover `net.cpp` walkthroughs | Reviewing Bitcoin v0.1 on security, architecture, or C++ cleanliness | Strictly **single-codebase commentary** lacking 2000–2008 P2P open-source baselines, which frequently polarizes debate into either "amateur spaghetti code" or "omniscient coding deity" |
| **4. Textbook Topology Comparisons** | Academic papers and blogs comparing Gnutella / eMule / BitTorrent / Kademlia DHT against Bitcoin | High-level conceptual contrasts: unstructured flooding vs. DHT, Tit-for-Tat vs. PoW, central tracker vs. DNS/IRC seed | **Never examines actual C++ networking source code**, leaving Satoshi's hands-on engineering competency and training background unmeasured |

**Literature Summary**: Robert Graham opened an unusually sharp analytical vein (identifying a capability chasm between Satoshi's socket layer and veteran P2P client authors), yet subsequent work gravitated almost entirely toward identity stylometry. Nobody has placed Satoshi's **low-level socket defects** alongside his **high-level protocol and adversarial engineering sophistication** in a multi-project source-verified matrix.

---

## 2. Audit Corpus and Controlled Benchmark Design (5 C++ P2P Codebases)

To avoid anachronism (judging 2008 code by modern networking libraries) or cross-language distortion, we selected **four classic 2001–2008 C++ open-source P2P projects** spanning MFC, wxWidgets, WTL, and Boost.Asio as controlled benchmarks against Bitcoin v0.1.0:

| Project & Version | Era & Lead Author(s) | GUI / System Stack | Controlled Benchmark Purpose | Primary Source Files Audited |
|---|---|---|---|---|
| **Bitcoin v0.1.0** | Jan 2009, Satoshi Nakamoto (solo) | Windows C++98 / **wxWidgets** / Raw WinSock2 (`select`) | Target under audit | `net.cpp` (1,067 LOC), `net.h` (856 LOC), `irc.cpp` (288 LOC), `main.cpp` (P2P lines 1,610–2,135), `util.h` (399 LOC), `serialize.h` (1,151 LOC) |
| **Shareaza** (2.x lineage) | 2002–2008+, Michael Stokes & team | Windows C++ / **MFC** / Native `WSAEventSelect` + `WSAAccept` | **Exact project cited by Robert Graham**; tests battle-hardened Windows C++ multi-protocol P2P (G1/G2/eD2k/BT) WinSock depth | `Connection.cpp` (957 LOC), `Network.cpp` (1,586 LOC), `Handshakes.cpp` (373 LOC), `Neighbour.cpp` (598 LOC) |
| **aMule 2.1.3** | 2003–2006 (derived from 2002 Merkur eMule) | Cross-platform C++ / **wxWidgets** (`wxSocketClient` / `wxThread`) | **Same-framework control (wxWidgets vs. wxWidgets)**; tests how a mature P2P client (eD2k + Kademlia DHT) handles throttling, framing, and concurrency in wxWidgets (archived locally in this repo) | `EMSocket.cpp` (775 LOC), `ListenSocket.cpp` (275 LOC), `UploadBandwidthThrottler.cpp` (550 LOC) |
| **DC++** | 2001–2008, Jacek Sieka (solo-led for years) | Windows C++ / **WTL** / Raw BSD/WinSock (**`select()`**) | **Same-primitive + solo-led control**; hand-wraps raw `select()` and SOCKS in Windows C++, directly isolating `select()` engineering maturity | `Socket.cpp` (628 LOC), `BufferedSocket.cpp` (464 LOC), `ConnectionManager.cpp` (745 LOC) |
| **libtorrent-rasterbar `RC_0_14`** | 2005–2008, Arvid Norberg (solo-led) | Cross-platform modern C++ / **Boost.Asio** (async Proactor) | **Pre-2009 C++ P2P engineering ceiling**; benchmarks peak solo/small-team async I/O, zero-copy `iovec`, backpressure, and timeout state machines | `peer_connection.cpp` (4,210 LOC), `bt_peer_connection.cpp` (2,764 LOC), `session_impl.cpp` (2,683 LOC) |

---

## 3. Core Overview: A Strongly Asymmetric, Bimodal Engineering Profile

Line-by-line comparison reveals a far richer conclusion than the simplistic "good coder vs. bad coder" dichotomy: **Satoshi's P2P implementation in Bitcoin v0.1.0 exhibits a steep capability chasm (an Asymmetric / Bimodal Engineering Profile)**—markedly weaker than contemporaneous professional P2P client authors at the OS/WinSock plumbing and high-concurrency flow-control layer, yet operating at a senior/world-class level in custom C++98 container abstraction, security-defense instincts, wire-protocol forward compatibility, and adversarial distributed algorithms.

| Engineering Dimension | Bitcoin v0.1.0 (Satoshi) Source Evidence | Four Pre-2009 P2P Benchmarks Source Evidence | Relative Engineering Verdict |
|---|---|---|---|
| **1. Low-Level Socket API & WinSock Fluency** | Blocking `connect()`; `select()` error fallback loops `0..hSocketMax` ignoring WinSock `FD_SETSIZE=64`; `send()` error ignores `WSAGetLastError()` and never sets `fDisconnect`; `irc.cpp` 1-byte `recv(..., 1)` + unreachable dead `else`; unchecked `gethostbyname` NULL dereference | Shareaza (`WSAEventSelect` + `WSAConnect` + `TCP_NODELAY`); DC++ (`select` checking `wfd+efd` + `SO_ERROR` + `EINTR` retry + `writeAll`/`readAll`); aMule (`wxSOCKET_NOWAIT` + `WOULDBLOCK`); libtorrent (`Boost.Asio` async + `iovec` zero-copy) | **Significantly weaker** (textbook / small-tool level; lacks veteran P2P muscle memory) |
| **2. Connection Governance, Flow Control & Network DoS** | Uncapped inbound `accept()` sharing `nMaxConnections = 15` with outbound dialing (15 inbound slots freeze outbound); unbounded `vRecv` (256 MB single-message cap); no connect/handshake/idle timeouts; uncapped `addr`/`inv`/`getblocks` arrays; no bandwidth metering or priority queues | Shareaza (`WSAAccept` kernel blacklist `AcceptCheck` + `TCPBandwidthMeter` + `DelayClose`); aMule (`UploadBandwidthThrottler` + control/data dual queues + `TooManySockets` stop-listening); DC++ (`MAX_COMMAND_LENGTH` + 30s timeout); libtorrent (5-class timeout state machine + disk backpressure + hierarchical token bucket) | **Clearly deficient** (unhardened by hostile high-concurrency public-internet exposure) |
| **3. Buffering, Memory Safety & Wire Protocol Abstraction** | Custom `CDataStream` sliding read cursor (`nReadPos` gives $O(1)$ front erase and rewind) + `secure_allocator` zeroing on deallocation + non-UTF-8/alignment-aware magic bytes + Day-1 16-byte IPv6 wire format + `SetVersion(min)` negotiation + `SER_BLOCKHEADERONLY` | Shareaza `CBuffer`, aMule manual `pendingHeader`, DC++ line/zlib/data 3-mode state machine, libtorrent `iovec` disk-buffer direct reads | **Upper-mid to strong** (seasoned C++98 abstraction and strong protocol foresight) |
| **4. Concurrency, Locking & Fault Tolerance** | Custom `CRITICAL_BLOCK`/`TRY_CRITICAL_BLOCK` macros (with `__FILE__`/`__LINE__` deadlock tracking and `break`-catching `assert`); 5-min deferred ref-counted node teardown + 4-level nested `TRY_CRITICAL_BLOCK`; exception-safe `BeginMessage/EndMessage/AbortMessage` + built-in `nDropMessagesTest` chaos hook; but coarse global locks + `Sleep` polling | Shareaza (event-driven threads + `CQuickLock`); aMule (`wxMutexLocker` + event callbacks); DC++ (per-connection `BufferedSocket` thread + task queue); libtorrent (Boost.Asio single I/O thread lock-free event loop) | **Upper-mid, old-school Win32 style** (solid concurrency defense instincts, archaic polling architecture) |
| **5. Peer Discovery, NAT & Bootstrap Pragmatism** | 288-line `irc.cpp` (Freenode `#bitcoin` + Base58Check-verified IP nicknames) for zero-infra bootstrap + Day-1 native SOCKS4 proxy; hardcoded 2-site HTTP IP scrape, no UPnP, RFC1918 misses `172.16/12` | Shareaza (3-tier UPnP + Win Firewall API + HostCache + async DNS); aMule (eD2k + Kademlia DHT); DC++ (Hub + SOCKS5 UDP relay); libtorrent (Tracker + DHT + PEX + UPnP/NAT-PMP) | **Extreme MVP hacker pragmatism** (deliberately bypasses DHT/UPnP quagmire; prioritizes Tor/proxy) |
| **6. Adversarial Distributed Algorithms & Security Architecture** | Class-C (`/24`) random bucketing against address flooding/Sybil + exponential backoff with deterministic jitter; `INV→GETDATA` + `AskFor` 2-min staggered failover queue; $O(\log H)$ `CBlockLocator`; orphan-tx DAG BFS unlocking; median-time clock; birthday-paradox meet-in-the-middle pub/sub ($1-0.99^{1000}=99.995\%$); WinXP hand-rolled stack randomization; trust fully decoupled from transport to cryptographic ledger | Traditional P2P focuses on file search, piece scheduling, and bandwidth reciprocity (Tit-for-Tat / credit queues); complex transport layer without global Byzantine consensus | **Generationally ahead** (world-class distributed security architect, far beyond file-sharing P2P) |

---

## 4. Line-by-Line Source Audit Across Six Dimensions

### Dimension 1: Low-Level Socket API & WinSock Muscle Memory (Sharpest Weakness)

This dimension directly corroborates and substantially deepens Robert Graham's remark: **virtually every defensive WinSock reflex acquired through years of maintaining high-concurrency public P2P clients is absent in Bitcoin v0.1.0**:

1. **The Most Diagnostic "Unix-Textbook-on-WinSock" Bug: Looping `0..hSocketMax` After `select()` Failure (`net.cpp:540-548`)**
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
   - **Why it is revealing**: On POSIX/Unix, file descriptors are small consecutive integers starting from `0` indexed into a bitmask. On **Windows WinSock**, `SOCKET` values are arbitrary kernel handles (often `184`, `312`, `1600`, etc.) and `fd_set` is a **fixed-capacity array of `FD_SETSIZE = 64` handles** (`fd_array[64]`). Looping `0..hSocketMax` fills all 64 slots with bogus integers `0..63`, silently dropping every real socket handle above 63!
   - **Benchmarks**:
     - **DC++** (`Socket.cpp:462-510`, also hand-wrapping raw `select()`): Never loops over integer ranges; precisely sets `FD_SET(sock, ...)`, retries on `EINTR`, and during non-blocking `connect()` (`Socket.cpp:475-492`) explicitly monitors both `wfd` **and `efd`** (critical on WinSock, where failed non-blocking `connect()` reports via `exceptfds` rather than `writefds`), followed by `getsockopt(sock, SOL_SOCKET, SO_ERROR, ...)`.
     - **Shareaza** (`Connection.cpp:207-247, 345-368`): Avoids `select()`'s 64-handle limit altogether via native `WSAEventSelect` + `WSAEnumNetworkEvents` (`FD_CONNECT` / `FD_READ` / `FD_WRITE` / `FD_CLOSE`), setting `TCP_NODELAY`, `SO_REUSEADDR`, and `SO_EXCLUSIVEADDRUSE` (`Handshakes.cpp:96`).

2. **Blocking `connect()` with Inverted Non-Blocking Setup (`net.cpp:49-54, 357`)**
   - `ConnectSocket()` performs a **synchronous blocking `connect()`**; `ioctlsocket(hSocket, FIONBIO, &nOne)` is only called *after* `ConnectSocket()` succeeds (`net.cpp:357`). A single blackholed/firewalled peer stalls the entire `ThreadOpenConnections` thread for Windows' 20+ second TCP SYN timeout.
   - By contrast, **Shareaza** (`Connection.cpp:213-244`) sets `FIONBIO` *before* `WSAConnect` and handles `WSAEWOULDBLOCK`; **DC++** (`BufferedSocket.cpp:99-127`) sets non-blocking first and polls with a 30-second timeout; **libtorrent 0.14** (`peer_connection.cpp:3840`) uses fully asynchronous `m_socket->async_connect()`.

3. **Partial Send/Recv & Error-Code Blind Spots**
   - **Main send path (`net.cpp:641-665`)**: When `send()` returns `< 0`, Satoshi prints `printf("send error %d\n", nBytes);` (printing `-1` instead of `WSAGetLastError()`!), fails to distinguish `WSAEWOULDBLOCK` from hard disconnect errors like `WSAECONNRESET`, and fails to set `pnode->fDisconnect = true`.
   - **SOCKS4 (`net.cpp:65-75`) & HTTP IP scrape (`net.cpp:97`)**: Checks `send(...) != nSize` / `recv(..., 8, 0) != 8` without partial-transfer loops; `GetMyExternalIP2()` ignores the `send()` return value altogether.
   - **Benchmarks**: **Shareaza** (`Connection.cpp:583-595`) loops `while (nLimit)` advancing `pData += nSend`; **DC++** (`Socket.cpp:331-365`) implements timeout-guarded `readAll()` / `writeAll()` chunked by `SO_SNDBUF`; **aMule 2.1.3** (`EMSocket.cpp:575-605`) cleanly distinguishes `wxSOCKET_WOULDBLOCK` (`m_bBusy = true`) from real errors.

4. **Rough Edges in `irc.cpp` (`irc.cpp:57-105, 156`)**
   - **1-byte-per-syscall `recv`**: `RecvLine()` (`irc.cpp:63`) executes `recv(hSocket, &c, 1, 0)` in a tight loop (also reused for HTTP parsing in `GetMyExternalIP2()`).
   - **Mathematically unreachable dead `else` branch**: `irc.cpp:64-90` branches on `if (nBytes > 0)` → `else if (nBytes <= 0)` → `else { // socket error ... WSAGetLastError() }`, making the entire socket-error block unreachable.
   - **Unchecked NULL & bounds**: `gethostbyname(...)` is dereferenced without a NULL check at three call sites (`net.cpp:143, 159`, `irc.cpp:156`); `irc.cpp:101` indexes `vWords[0]` without checking `vWords.empty()`.
   - **Incomplete RFC 1918 filtering**: `CAddress::IsRoutable()` (`net.h:263-266`) filters `10/8`, `192.168/16`, `127/8`, and `0/8`, omitting `172.16.0.0/12` and link-local `169.254.0.0/16` (vs. Shareaza's comprehensive `IsFirewalledAddress` + `IsReserved`).

---

### Dimension 2: Connection Lifecycle, Flow Control & Network-Layer DoS Defense

1. **Uncapped Inbound `accept()` Sharing `nMaxConnections = 15` → Trivial Self-Eclipse (`net.cpp:576-589, 710-716`)**
   - Inbound `accept()` imposes zero cap on `vNodes`, while `ThreadOpenConnections2` halts outbound dialing whenever `vNodes.size() >= 15`. Because `vNodes` mixes inbound and outbound peers, an attacker opening **15 inbound TCP connections** completely freezes outbound dialing and eclipses the victim.
   - **Benchmarks**: **Shareaza** (`Handshakes.cpp:337-357`) installs a kernel-level `WSAAccept` callback (`AcceptCheck`) returning `CF_REJECT` for denied IPs; **aMule 2.1.3** (`ListenSocket.cpp:110-128`) enforces `TooManySockets(true)` → `StopListening()` backpressure; **libtorrent 0.14** partitions global/per-torrent caps and actively evicts idle/uninterested peers (`peer_connection.cpp:2972-2989`).

2. **Unbounded Receive Buffers & Stalled Half-Packet DoS (`net.cpp:609-620`, `main.cpp:1653-1662`)**
   - `vRecv.resize(nPos + 0x10000)` has zero cap; `CMessageHeader::IsValid()` (`net.h:106`) permits single payloads up to `0x10000000` (**256 MB**). When `nMessageSize > vRecv.size()`, `ProcessMessages()` rewinds the header and executes `Sleep(100)` with a candid self-note:
     ```cpp
     ///// need a mechanism to give up waiting for overlong message size error
     ```
   - **Benchmarks**: **DC++** (`BufferedSocket.cpp:225-227`) disconnects immediately if `line.size() > SETTING(MAX_COMMAND_LENGTH)`; **libtorrent 0.14** (`peer_connection.cpp:2919-2995, 3421`) enforces a **5-class timeout state machine** (connect, handshake, inactivity, unchoked-no-request, mutual-no-interest) plus `max_outstanding_disk_bytes_per_connection` disk backpressure.

3. **Protocol Amplification & Single-Peer IBD Stall**
   - `addr` (`main.cpp:1750-1770`), `inv` (`main.cpp:1774-1792`), and `getblocks` (`main.cpp:1845-1865`) lack vector/count caps (`getblocks` queues the entire chain in one pass).
   - `static bool fAskedForBlocks` (`main.cpp:1730-1735`) requests initial blocks **only from the very first full node connected**; if that peer drops or stalls, initial block download never automatically fails over.

4. **Zero Bandwidth Metering or Packet Prioritization**
   - Bitcoin v0.1.0 lacks rate-limiting or control/data separation, contrasting with **Shareaza**'s 100ms-granularity circular `TCPBandwidthMeter` (`Connection.cpp:778-895`), **aMule 2.1.3**'s dedicated `UploadBandwidthThrottler` thread with MTU-aware `minFragSize` and `m_control_queue`/`m_standard_queue` (`EMSocket.cpp:475-620`), and **libtorrent 0.14**'s hierarchical token buckets. *(Substantially a domain trade-off; see Section 5.)*

---

### Dimension 3: Buffering, Memory Safety & Binary Wire Abstraction (Correcting Common Misconceptions)

Shallow reviews of `net.cpp` often misread `vSend.erase(vSend.begin(), vSend.begin() + nBytes)` (`net.cpp:646`) as an $O(N)$ `std::vector` front-shift (`memmove`). **Inspecting `serialize.h:680-835` directly refutes this misconception and reveals strong C++98 container craftsmanship**:

1. **Hand-Rolled $O(1)$ Sliding-Cursor Double-Ended Buffer `CDataStream` (`serialize.h:692-835`)**
   - Satoshi explicitly notes the algorithmic rationale: `// Fills with data in linear time; some stringstream implementations take N^2 time.` (reflecting knowledge of MSVC 6.0 / older STL `stringstream` pitfalls).
   - Both `erase(first, last)` from the front (`serialize.h:814-831`) and `insert(begin(), ...)` for header rewind (`serialize.h:781-790`) implement **$O(1)$ fast paths via `nReadPos` pointer adjustment**, clearing `vch` only when fully consumed.
2. **Paranoid Memory-Zeroing Habit (`serialize.h:680-699`)**
   - `CDataStream` uses `vector<char, secure_allocator<char> >`, invoking `memset(p, 0, sizeof(T) * n)` on deallocation—accepting slight network-buffer overhead to guard against residual key material in RAM.
3. **Seasoned Wire-Protocol Forward Compatibility**
   - **Self-synchronizing magic bytes (`net.h:49-52`)**: `0xf9, 0xbe, 0xb4, 0xd9`, chosen to avoid printable ASCII, valid UTF-8, and small integers at any alignment.
   - **Day-1 IPv6 wire readiness (`net.h:122-128`)**: Serializes `CAddress` as 16-byte IPv4-mapped IPv6 (`pchReserved[12]` + `ip`).
   - **Graceful evolution hooks**: Bidirectional `SetVersion(min(pfrom->nVersion, VERSION))` (`main.cpp:1716-1717`), silent ignoring of unknown commands (`main.cpp:2038`), verbatim byte-stream relay of higher-version messages (`main.cpp:1932`), and SPV `SER_BLOCKHEADERONLY` wired from Day 1 (`main.cpp:1722-1724`).

---

### Dimension 4: Concurrency, Locking & Fault Tolerance

1. **Diagnostic RAII Win32 Lock Macros (`util.h:93-135`)**: Notes explicitly `// Could use wxCriticalSection for portability, but it doesn't support TryEnterCriticalSection`; records `__FILE__`/`__LINE__` for deadlock inspection and embeds `assert(("break caught by CRITICAL_BLOCK!", !fcriticalblockonce))` to trap accidental `break` statements inside the macro loop.
2. **Deadlock-Free Deferred Ref-Counted Teardown (`net.cpp:495-527`)**: Holds disconnected `CNode*` in `vNodesDisconnected` for 5 minutes until `GetRefCount() <= 0`, then acquires all four per-node locks via **4-level nested `TRY_CRITICAL_BLOCK`** before `delete pnode`, preventing both use-after-free and lock-order inversion deadlocks.
3. **Exception-Safe Message Transactions & Built-In Chaos Injection (`net.h:549-650`, `main.cpp:1697`)**: `PushMessage` wraps `BeginMessage` / `EndMessage` / `AbortMessage` in `try/catch`; both send and receive paths include `nDropMessagesTest` random packet-drop fault injection for resilience testing.
4. **Macro-Architecture Lag**: Despite deft micro-level Win32 lock tricks, the macro architecture remains a coarse-grained global-lock (`cs_main`, `cs_vNodes`) + 4-thread `_beginthread` + `Sleep(10/100/500)` polling loop—far behind Shareaza/aMule event callbacks and libtorrent's single-thread Boost.Asio Proactor.

---

### Dimension 5: Peer Discovery, NAT & Bootstrap Pragmatism

- **288-Line `irc.cpp` Masterstroke**: Whereas **aMule 2.1.3** maintains tens of thousands of lines for eD2k + Kademlia DHT (42 KB in `KademliaUDPListener.cpp` alone) and **Shareaza** implements GWebCache + HostCache + 3-tier UPnP + Windows Firewall APIs, Satoshi bootstrapped a global network in 288 lines by piggybacking on Freenode `#bitcoin` with `EncodeBase58Check`-verified IP nicknames.
- **Revealing Value Ordering**: Zero UPnP NAT traversal, yet **Day-1 native SOCKS4 proxy support** (`net.cpp:57-83`) tailored for Tor anonymity—reflecting cypherpunk privacy priorities over consumer file-sharing throughput.

---

### Dimension 6: Adversarial Distributed Algorithms & Security Architecture (Generationally Ahead)

1. **Class-C (`/24`) Anti-Sybil Address Selection (`net.cpp:726-773`)**: Explicitly models an adversary controlling contiguous IP blocks and equalizes selection probability per `/24` subnet via `std::map` `lower_bound`/`upper_bound`, paired with exponential backoff and deterministic jitter `(addr.nLastFailed * addr.ip * 7777U) % 20000`.
2. **`INV → GETDATA` Deduplication & 2-Minute Staggered Failover (`net.h:536-548`, `main.cpp:2102-2114`)**: `AskFor()` schedules duplicate peer announcements 2 minutes apart in `mapAskFor`, cancelling redundant requests upon arrival (`AlreadyHave`) while providing automatic failover if the first peer stalls.
3. **$O(\log H)$ `CBlockLocator` Sync & Orphan-Tx DAG BFS Resolution (`main.cpp:1833-1915`)**.
4. **Birthday-Paradox Meet-in-the-Middle Pub/Sub (`net.cpp:253-257`)**: Comment derives $1 - 0.99^{1000} = 99.995\%$ for 1,000-node random broadcast/subscription sets in a 100,000-node network—echoing the whitepaper's Feller 1957 probabilistic reasoning.
5. **Pre-ASLR WinXP Stack Randomization (`util.h:328-337`)**: `IMPLEMENT_RANDOMIZE_STACK` recursively shifts thread stack frames by 1–50 calls to mitigate buffer-overflow exploits on Windows XP.
6. **Architectural Decoupling of Trust**: Moving trust and incentives completely out of the transport layer (eliminating Tit-for-Tat, credit queues, encrypted links, and structured DHT routing) into the cryptographic consensus layer allowed even a barebones plaintext TCP flood to power a Byzantine-fault-tolerant global ledger.

---

## 5. Confound Controls: Deliberate Subtraction vs. Genuine Experience Boundaries

- **Class A (Deliberate MVP / Domain Subtraction — NOT a skill deficit)**: Omitting Kademlia DHT, bandwidth throttling/Tit-for-Tat, transport encryption, UPnP, and full DoS ban-scoring in a solo v0.1.0 release.
- **Class B (Low-Cost Muscle-Memory Gaps — CANNOT be explained away as "MVP haste")**: Writing `for (int i = 0; i <= hSocketMax; i++) FD_SET(i, ...)` on WinSock (`FD_SETSIZE = 64`), blocking `connect()` before `FIONBIO`, ignoring `WSAGetLastError()`/`WSAEWOULDBLOCK` on `send()`, 1-byte `recv(..., 1)` with unreachable dead `else`, 3 unchecked `gethostbyname` dereferences, sharing `nMaxConnections = 15` across uncapped inbound and outbound peers (ironically right beside his `/24` Sybil defense!), and `static bool fAskedForBlocks` stalling on a dead first peer.

---

## 6. Direct Implications for Satoshi Profiling

1. **Strong Orthogonal Evidence Against Veteran Mass-Market P2P Client Maintainers**: Independent of text and code stylometry (which Zigher Edition 20 already showed suffers from the MFC dialect trap), this engineering-capability fingerprint sharply lowers the prior probability that Satoshi was a long-time lead author of a public high-concurrency file-sharing client (Shareaza, eMule, DC++, WinMX, libtorrent).
2. **Positive Profile Alignment**: Points toward an **independent 1990s–2000s Windows C++98 systems/security developer with graduate-level probability, cryptography, and adversarial distributed-systems mastery**, who had built small-to-medium networked tools but had not maintained a public-internet high-concurrency P2P transport engine.
3. **Convergence with Supply-Side Screening**: Reinforces this repository's pivot in [`07-supply-side-screening/`](../07-supply-side-screening/) away from famous P2P file-sharing developers toward interdisciplinary cryptography + probability + systems engineering talent pools.

---

## 7. Appendix: Audited Primary Source Manifest & SHA-256 Provenance

### 7.1 Remotely Fetched Public Repositories (Verified 2026-12-31)

| Project | File | Lines | Bytes | SHA-256 | Source URL |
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

### 7.2 Locally Archived Same-Framework Control (aMule 2.1.3, 2006, C++/wxWidgets)

- `../../05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/EMSocket.cpp` (775 lines)
- `../../05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/ListenSocket.cpp` (275 lines)
- `../../05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/UploadBandwidthThrottler.cpp` (550 lines)
- `../../05-experiments-and-data/blind-scan/batch/aMule-2.1.3/src/kademlia/net/KademliaUDPListener.cpp` (42,794 bytes)
