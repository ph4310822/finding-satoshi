# Satoshi Nakamoto Full-Stack Engineering Capability Audit: A Source-Code Comparison of All Six Bitcoin v0.1.0 Subsystems Against 2000–2008 Open-Source Benchmarks

> **Scope and Positioning**: Extending the comparative source-code methodology established in [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md), this report audits **all six core technical subsystems of Bitcoin v0.1.0 (January 2009)**—**P2P networking, cryptography & security, Berkeley DB storage, the Script virtual machine, consensus state machine & core data structures, and desktop GUI / build & testing engineering**—against **10 contemporaneous 2000–2008 C/C++ open-source codebases**, while systematically cataloging and referencing prior audits and historical postmortems (`[Ref-1]`–`[Ref-13]`).
>
> **Methodology**: Strictly separates **(1) line-numbered primary-source facts**, **(2) stage/domain confound controls (deliberate MVP subtraction vs. unmistakable "scar-tissue" gaps)**, and **(3) the convergent cross-subsystem professional profile of Satoshi Nakamoto**.
>
> **Date**: 2026-12-31

---

## 1. Comprehensive Survey of Prior Work & References

No prior public study has placed all six subsystems of Bitcoin v0.1.0 side-by-side against contemporaneous open-source C/C++ implementations to build a unified engineering capability profile. However, crucial subsystem-specific audits, reviews, and incident postmortems exist and are indexed below:

### 1.1 Holistic Code Reviews & Forensic Studies
- **`[Ref-1]` Ray Dillinger (*cryddit* / *bear*, Nov 2008 pre-release review & 2018 retrospective)**: Reviewed Satoshi's November 2008 pre-release archive alongside Hal Finney; praised the cryptographic chaining as "tight" while recounting his alarm at early floating-point currency accounting before Satoshi shifted to 64-bit integer satoshis (`dillingers.com` retrospective & BitcoinTalk).
- **`[Ref-2]` Dan Kaminsky (2011 security audit talks & interviews)**: Renowned DNS security researcher who set out to break Bitcoin's code; initially thought the formatting looked "insane," yet found every subtle attack vector he devised had already been anticipated, calling the code's defensive foresight *"alien quality"* ("either a team of world-class experts or this guy is a genius").
- **`[Ref-3]` Gavin Andresen (2010–2014 successor interviews)**: Graded Satoshi's initial delivery around **B+**, praising his C++ foundation and execution while critiquing giant monolithic files (`main.cpp`, `ui.cpp`), global coupling, and lack of automated tests.
- **`[Ref-4]` Gregory Maxwell (early core maintainer, Reddit / BitcoinTalk)**: Forcefully refuted *"script-kiddie"* dismissals, arguing v0.1 was unusually clean and low-defect for a solo prototype of its era.
- **`[Ref-5]` Jeff Garzik (early core developer)**: Famously likened Satoshi's coding style to that of a **"physicist, biologist, or academic researcher"**—hyper-focused on making the mathematical and economic simulation run, indifferent to enterprise modularity or TDD.
- **`[Ref-6]` Zigher Research, *Finding Satoshi* Edition 20 (Dec 2026, `satoshi.zigher.xyz/#code`)**: Audited 305 pre-2009 C/C++ repos with `v35` framework stripping (proving the Shareaza/eMule similarity is a Windows MFC dialect trap), ran a global scan of 17 rare macros (0 external hits), and independently reproduced 6 build forensics items (including the 2008-08-28 277-second custom MinGW32 build of stripped OpenSSL 0.9.8h `libeay32.dll` and 7 dormant Marketplace/Poker wxFormBuilder dialogs). Archived in [zigher-finding-satoshi-code-summary.md](../06-external-references/zigher-finding-satoshi-code-summary.md).

### 1.2 Subsystem-Specific Audits & Historical Postmortems
- **`[Ref-7]` Robert Graham (Errata Security, quoted on `whowrotebitcoin.com`)**: The only public source-level P2P socket comparison (Shareaza 2.0 vs. Bitcoin 0.1), diagnosing Satoshi's socket layer as "textbook" with subtle non-blocking `connect()` / partial `send()` bugs. See [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md).
- **`[Ref-8]` Pieter Wuille (`sipa`) — BIP 66 (*Strict DER signatures*, 2015) & `libsecp256k1` (2013–2016)**: Exposed how binding consensus to OpenSSL's permissive ASN.1 BER/DER `ECDSA_verify` created cross-platform fork risks, driving the multi-year removal of OpenSSL from Bitcoin consensus.
- **`[Ref-9]` BIP 50 (*March 2013 Chain Fork Post-Mortem*, Gavin Andresen, Pieter Wuille, Gregory Maxwell, 2013)**: Documented the March 11, 2013 accidental hard fork at Block `225,430`, triggered when Satoshi's hardcoded 10,000-lock Berkeley DB ceiling in `db.cpp` silently became an undocumented consensus limit.
- **`[Ref-10]` ArtForz / Satoshi / Gavin Andresen (July–Aug 2010 emergency patches) & CVE-2010-5141 / CVE-2010-5139**: Disclosed and patched the `OP_1 OP_RETURN` "spend anyone's coins" Script concatenation bug (CVE-2010-5141), `OP_LSHIFT`/`OP_CAT` DoS crashes, and the August 15, 2010 Block `74,638` 184-billion-BTC signed-integer overflow bug (CVE-2010-5139).
- **`[Ref-11]` Sergio Demian Lerner & Bitcoin Core Advisory — CVE-2012-2459 (May 2012)**: Disclosed block-hash malleability / invalid-block cache DoS caused by `BuildMerkleTree()` duplicating odd trailing transaction hashes.
- **`[Ref-12]` BitMEX Research, *A Complete History of Bitcoin's Consensus Forks* (2017–2021)**: Comprehensive catalog of Bitcoin's early consensus bugs, emergency forks, and edge-case failures.
- **`[Ref-13]` Bitcoin Takeover / Vlad Costea & Early Code Archaeology**: Documented Satoshi's direct extraction of `sha.cpp`/`sha.h` from Wei Dai's Crypto++ 5.5.2 (2007-09-24) and dormant `market.cpp` / `uiproject.fbp` remnants.

---

## 2. Full-Stack Engineering Capability Radar (All Six Subsystems)

| # | Subsystem | Bitcoin v0.1.0 Core Files | Contemporaneous Benchmarks (≤2008) | Macro Architecture / Adversarial Intuition | Low-Level Implementation / Production Polish | Defining Asymmetry |
|---|---|---|---|---|---|---|
| **1** | **P2P Networking** | `net.cpp`, `net.h`, `irc.cpp`, `main.cpp` | Shareaza, aMule 2.1.3 (wx), DC++ (`select`), libtorrent `RC_0_14` | **S** (`/24` Sybil bucketing, 2-min `AskFor` failover, birthday-paradox pub/sub, trust decoupling) | **C** (`select` `0..hSocketMax` WinSock bug, blocking `connect`, uncapped inbound, 1-byte `recv`) | Elite adversarial networking intuition, lacking veteran WinSock high-concurrency reflexes |
| **2** | **Cryptography & Security** | `key.h`, `bignum.h`, `util.cpp`, `sha.cpp`, `base58.h`, `libeay32.dll` | Crypto++ 5.5.2 (Wei Dai), OpenSSL 0.9.8h (`rand_win.c`/`ecs_asn1.c`), PuTTY 2006 (`sshrand.c`) | **A+ / S** (`secp256k1` tradeoff, custom-stripped OpenSSL, bias-free `GetRand`, `Base58Check`, stack randomization, zeroing awareness) | **B- / C+** (consensus coupled to permissive OpenSSL DER; deprecated `RAND_screen` + 250 KB stack `HKEY_PERFORMANCE_DATA` duplicating OpenSSL instead of `CryptGenRandom`; optimizable `memset`; unchecked empty vectors) | Strong applied-crypto integrator, not a career cryptographic library author |
| **3** | **Storage & Persistence** | `db.cpp`, `db.h`, `main.cpp` (`blk*.dat` + `Reorganize`) | Apache Subversion 1.5.0 (`libsvn_fs_base/bdb/env.c`, `fs.c`), Git 1.6.0 (`sha1_file.c`) | **A** (immutable append-only flat blocks + separate index, atomic BDB-transactional `Reorganize()`, `lsn_reset` portable wallets) | **C+** (hardcoded `10000` locks planting BIP 50 fork, no `DB_CONFIG`, no `set_lk_detect` deadlock detector, checkpoint on every `Close()`, leaked `FILE*`) | Understands ACID transactions and real BDB tricks, lacks large-scale production BDB ops discipline |
| **4** | **Script Virtual Machine** | `script.cpp`, `script.h` | Embedded bytecode VM discipline (Forth / Lua 5.1 / SQLite VDBE) | **S** (deliberate non-Turing-completeness, composable `SIGHASH`, `OP_NOTEQUAL` canonical-encoding insight) | **D / C-** (`OP_2DROP` missing stack underflow check → crash; `scriptSig+scriptPubKey` concatenation → `OP_1 OP_RETURN` coin theft; `OP_CAT`/`OP_LSHIFT` DoS bombs; `OP_CHECKMULTISIG` off-by-one; `OP_VER` fork trap) | Visionary financial predicate primitive × textbook "first-time adversarial bytecode VM author" |
| **5** | **Consensus, Data Structures & Math** | `main.h`, `main.cpp`, `uint256.h`, `serialize.h`, `util.cpp` | Crypto++ (`secblock.h`), Git 1.6.0 (`commit.c`), standard C++98 systems/finance idioms | **S** (UTXO state machine, $O(1)$ sliding-cursor `CDataStream`, union-safe `base_uint`, 3-chronometer median clock, chaos drop-test hook) | **C+ / B-** (`CheckTransaction` missing overflow → 184B BTC CVE-2010-5139; Merkle odd-tail duplication → CVE-2012-2459; 2,015-interval difficulty off-by-one; `>>= 64` UB; `delete` vs `delete[]`) | Crisp C++98 data structures, lacking formal boundary verification and fuzzing |
| **6** | **GUI, Architecture & Build/Testing** | `ui.cpp`, `uiproject.fbp`, `market.cpp`, `headers.h`, `makefile.vc` | FileZilla 3.0.0-beta2 (Tim Kosse, wx), aMule 2.1.3 (wx), BOINC 5.4.11 (wx) | **B** (pragmatic solo delivery of complete end-to-end desktop product in ~18 months) | **C-** (3,228-LOC UI touching core locks/DB 17×, 0 namespaces, global `headers.h`, `-kill /f bitcoin.exe` in makefile, dead `market.cpp` shipped live, 0 unit tests) | Pure solo Windows desktop workstation workflow; virtually zero multi-contributor OSS hygiene |

---

## 3. Subsystem-by-Subsystem Source-Code Audit

### Subsystem 1: P2P Networking (Summary & Cross-Reference)

Full five-codebase audit is documented in [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md). In brief, Satoshi's P2P layer pairs **world-class adversarial algorithms** (`/24` Sybil bucketing, 2-minute staggered `AskFor` failover, $O(\log H)$ `CBlockLocator`, birthday-paradox meet-in-the-middle pub/sub deriving $1-0.99^{1000}=99.995\%$, 288-line `irc.cpp` Base58Check bootstrap + Day-1 SOCKS4 proxy) with **unmistakable WinSock muscle-memory gaps** (`select()` error fallback looping `0..hSocketMax` into WinSock's 64-entry `fd_set`, blocking `connect()` before `FIONBIO`, `send()` ignoring `WSAGetLastError()`/`WSAEWOULDBLOCK`, 1-byte `recv(..., 1)` + unreachable dead `else`, 3 unchecked `gethostbyname` dereferences, and uncapped inbound `accept()` sharing `nMaxConnections = 15` with outbound dialing)—directly corroborating and expanding Robert Graham `[Ref-7]`.

---

### Subsystem 2: Cryptography & Security Engineering

**Benchmarks**: **Crypto++ 5.5.2** (Wei Dai, 2007—whose `sha.cpp` Satoshi directly extracted), **OpenSSL 0.9.8h** (`crypto/rand/rand_win.c`, `crypto/ecdsa/ecs_asn1.c`—the exact version Satoshi compiled), **PuTTY 2006** (`sshrand.c`, Simon Tatham, locally archived inside FileZilla).

#### 2.1 High-Competency Applied Cryptography Evidence
1. **First-Principles `secp256k1` Trade-Off (`key.h:6-28`)**: Explicitly compares key/signature sizes of `secp160k1`, `secp192k1`, `secp224k1`, and `secp256k1`, cites `www.keylength.com`, and aligns signature length (72 bytes) with Script's 1-byte push limit (`<= 75`).
2. **Competent OpenSSL Integration & Security Instincts**:
   - **Custom-stripped OpenSSL 0.9.8h build**: Independently verified by Zigher `[Ref-6]` (2008-08-28, 277-second MinGW32 build removing AES/DES/RC4/RSA/DH/SSL2/3/Kerberos while retaining ECDSA/SHA/BIGNUM).
   - **Proper OpenSSL multithreading lock registration (`util.cpp:14-48`)**: Registers `CRYPTO_set_locking_callback(win32_locking_callback)` in `CInit` (a step routinely missed by novices).
   - **Tri-state `ECDSA_verify` awareness (`key.h:136-138`)**: Checks `!= 1` with explicit comment `// -1 = error, 0 = bad sig, 1 = good`.
   - **Modulo-bias-free random sampling (`util.cpp:280-292`)**: `GetRand(uint64 nMax)` implements proper rejection sampling (`nRange = (_UI64_MAX / nMax) * nMax`).
   - **Pragmatic reuse of Wei Dai's `sha.cpp` (`sha.cpp:1-10`)**: Extracted verbatim from Crypto++ 5.5.2 (2007-09-24) rather than rolling a custom SHA-256 `[Ref-13]`.
   - **Anti-phishing & UX-aware `Base58Check` (`base58.h:6-14`)**: Strips confusable glyphs `0OIl`, prevents email line-breaks, enables double-click whole-word selection, and appends a 4-byte double-SHA256 checksum.
   - **WinXP defense-in-depth habits**: `BN_clear_free(this)` in `~CBigNum()` (`bignum.h:77`), `secure_allocator` zeroing (`serialize.h:681-687`), and hand-rolled `IMPLEMENT_RANDOMIZE_STACK` (`util.h:328-337`) on pre-ASLR Windows XP.

#### 2.2 Gaps Revealed Against Contemporaneous Crypto Libraries
1. **Coupling Global Consensus to OpenSSL's Permissive ASN.1 Parser (`key.h:137` vs. `openssl-0.9.8h/ecs_asn1.c:60-67`)**: `ECDSA_verify` decodes `ECDSA_SIG` via OpenSSL's loose BER/DER `ASN1_SEQUENCE` parser without strict DER or low-S enforcement—planting the cross-platform consensus hazard later resolved by Pieter Wuille via **BIP 66** and **`libsecp256k1`** `[Ref-8]`.
2. **Redundant Windows Entropy Scraping + 250 KB Stack Buffer (`util.cpp:36-78` vs. `openssl-0.9.8h/rand_win.c` & `cryptopp-5.5.2/osrng.cpp`)**:
   - Inspecting `openssl-0.9.8h/crypto/rand/rand_win.c` directly shows OpenSSL 0.9.8h **already called `CryptGenRandom`** (L217), **already queried `HKEY_PERFORMANCE_DATA` ("Global")** with dynamic heap growth (L310-328), and marked `RAND_screen()` as deprecated backward-compatibility code (L625).
   - **Crypto++ 5.5.2 `osrng.cpp:47-85`** cleanly invokes `CryptAcquireContext(..., CRYPT_VERIFYCONTEXT)` + `CryptGenRandom`; **PuTTY `sshrand.c`** maintains a self-contained 1,200-byte two-pass CFB entropy pool.
   - Yet Satoshi called deprecated `RAND_screen()`, re-implemented `HKEY_PERFORMANCE_DATA` manually with a reckless **250 KB stack array (`unsigned char pdata[250000]`)** (stack-risky alongside 50-frame `IMPLEMENT_RANDOMIZE_STACK` on a 1 MB Windows thread stack!), and silently dropped performance data on `ERROR_MORE_DATA`.
3. **Half-Way Memory Hygiene (`serialize.h:681-687` vs. `cryptopp-5.5.2/secblock.h:42-115`)**: Plain `memset(p, 0, sizeof(T) * n)` is vulnerable to compiler dead-store elimination under `-O2` and lacks `VirtualLock` page-pinning—whereas Wei Dai's `AllocatorWithCleanup` enforces overflow-checked `CheckSize(n)`, 16-byte alignment, and `volatile` `SecureWipeBuffer`.
4. **C++ micro-defects**: `&vchPrivKey[0]` / `&vchPubKey[0]` / `&vchSig[0]` dereferenced without `.empty()` guards (`key.h:82, 102, 137`); `bignum.h:122` `n = -n` signed overflow UB on `INT64_MIN`.

**Subsystem 2 Verdict**: A **skilled applied-cryptography integrator**, clearly **not** a career cryptographic library maintainer like Wei Dai, OpenSSL authors, or Pieter Wuille.

---

### Subsystem 3: Storage, Database & Persistence Engine

**Benchmarks**: **Apache Subversion 1.5.0** (`libsvn_fs_base/bdb/env.c` & `fs.c`, 2008—flagship production C Berkeley DB transactional user), **Git 1.6.0** (`sha1_file.c`, 2008—content-addressed flat packfile + index architecture).

#### 3.1 Strong Hybrid Storage Design
1. **Immutable Append-Only Block Files + Separate BDB Index (`blk0001.dat` + `blkindex.dat`)**: Converges independently with **Git 1.6.0 (`sha1_file.c`)** on immutable sequential data files plus lightweight mutable index (`CDiskTxPos`), avoiding B-Tree bloat and write amplification.
2. **Atomic BDB-Transactional Chain Reorganization (`main.cpp:975-1060` `Reorganize()`)**: Wraps `DisconnectBlock` → `ConnectBlock` → `WriteHashBestChain` inside a single `CTxDB` transaction (`TxnCommit()` / `TxnAbort()`), cleanly rolling back invalid branches and resurrecting disconnected mempool transactions.
3. **Hands-On BDB Familiarity (`db.cpp:71, 146`)**: Uses `dbenv.lsn_reset(strFile.c_str(), 0)` so `wallet.dat` can be copied portably across machines, and explicitly notes `///dbenv.log_set_config(DB_LOG_AUTO_REMOVE, 1); /// causes corruption`.

#### 3.2 Production BDB Deficits vs. Subversion 1.5.0
1. **Hardcoded 10,000-Lock Ceiling → Direct Root Cause of the March 2013 BIP 50 Hard Fork (`db.cpp:68-69` vs. `subversion-1.5.0/fs.c:310-356`, `env.c:325, 456-470`)**:
   - **Subversion 1.5.0** emits an external tunable `DB_CONFIG` (`set_lk_max_locks`, `set_lk_max_lockers`, `set_lk_max_objects`, `set_lg_max`), enables deadlock detection (`set_lk_detect(bdb->env, DB_LOCK_RANDOM)`), and tracks `DB_PANIC_ENVIRONMENT` / `DB_RUNRECOVERY`.
   - **Satoshi (`db.cpp:68-69`)** hardcodes `set_lk_max_locks(10000)` and `set_lk_max_objects(10000)` with neither `DB_CONFIG` nor `set_lk_detect`—unintentionally elevating a BDB tuning knob into an undocumented consensus limit that split the Bitcoin network at Block `225,430` (**BIP 50** `[Ref-9]`).
2. **Coarse Checkpointing & Resource Leak**: `CDB::Close()` (`db.cpp:124`) forces `dbenv.txn_checkpoint(0, 0, 0)` on *every* handle close; `fopen("db.log", "a")` (`db.cpp:70`) leaks its `FILE*` handle; `DB_PRIVATE` blocks offline `db_recover` tools.

---

### Subsystem 4: Script Virtual Machine & Domain-Specific Language

**Benchmarks**: Embedded bytecode VM discipline (Forth, Lua 5.1, SQLite 3 VDBE, BPF). This subsystem exhibits the **widest gulf in the entire codebase between visionary protocol concept and novice VM implementation**:

#### 4.1 Visionary Protocol Design
- Deliberately non-Turing-complete stack predicate VM (`script.cpp:36-38`: `There are no loops.`); Day-1 composable `SIGHASH_ALL / NONE / SINGLE / ANYONECANPAY` (`script.cpp:794-840`); sharp canonical-encoding intuition in disabling `OP_NOTEQUAL` (`script.cpp:494-496`: warning that a *"wiseguy"* could pad `0x01` as `0x0001`).

#### 4.2 Classic "First-Time Adversarial Bytecode VM" Defects (Line-Verified)
1. **`OP_2DROP` Missing Stack-Underflow Check (`script.cpp:181-187`)**: Calls `stack.pop_back()` twice with **zero `if (stack.size() < 2) return false;`** check (unlike all neighboring opcodes)—a 1-byte `0x6d` script crashes any node via heap corruption/UB!
2. **`scriptSig + OP_CODESEPARATOR + scriptPubKey` Concatenation + `OP_RETURN` (`script.cpp:159-163, 1126` → CVE-2010-5141 `[Ref-10]`)**: Executes attacker-controlled `scriptSig` in the same instruction stream as `scriptPubKey`, where `OP_RETURN` sets `pc = pend`—allowing `OP_1 OP_RETURN` (2 bytes) to **steal any UTXO on the blockchain**.
3. **Zero Resource Caps (`script.cpp:365-374, 587-598`)**: Zero stack-depth cap, zero element-size cap (520B added later), zero opcode-count cap (201 added later), and arbitrary-precision OpenSSL `CBigNum` exposed to untrusted scripts → 60-byte `OP_DUP OP_CAT` 1 GB memory bomb and `OP_LSHIFT` crash.
4. **`OP_CHECKMULTISIG` 1-Based vs. 0-Based Off-by-One (`script.cpp:695-749`)**: Pops one extra dummy stack item, permanently baked into Bitcoin consensus.
5. **`SIGHASH_SINGLE` Returning Constant `uint256(1)` on Out-of-Range Input (`script.cpp:818-824`)**: Also permanently baked into Bitcoin consensus.
6. **Consensus-Splitting `OP_VER` / `OP_VERIF` / `OP_VERNOTIF` (`script.cpp:102-118`)**: Evaluates `CBigNum(VERSION) >= CBigNum(vch)` inside consensus validation—guaranteed to hard-fork the network on any software version bump!

**Subsystem 4 Verdict**: Virtually conclusive evidence that **Satoshi had never previously built a production bytecode interpreter exposed to untrusted inputs**.

---

### Subsystem 5: Core Data Structures, Consensus State Machine & Arithmetic Safety

**Benchmarks**: **Crypto++ 5.5.2** (`secblock.h`), **Git 1.6.0** (`commit.c`), C++98 systems/financial safety conventions.

- **Strengths**: $O(1)$ sliding-cursor `CDataStream` + 1,151-line template serialization (`serialize.h:692-835`); union-compatible `base_uint<BITS>` (`uint256.h:25-160`); 3-chronometer median-time clock (`util.cpp:304-355`).
- **Critical Boundary & Arithmetic Oversights**:
  1. **CVE-2010-5139 (184 Billion BTC Overflow, `main.h:442-466, 489-499`, `main.cpp:849` `[Ref-10]`)**: `CheckTransaction()` checks `txout.nValue < 0` with zero `MAX_MONEY` or signed `int64` overflow check—ironically right after Satoshi *did* guard against 64-bit overflow in GUI `ParseMoney()` (`util.cpp:234`: `if (nValue / 100 != nWhole) return false;`)! Combined with Ray Dillinger's pre-release floating-point account `[Ref-1]`, this strongly rules out a background in core financial clearing/matching engines.
  2. **CVE-2012-2459 (Merkle Odd-Tail Duplication, `main.h:868-885` `[Ref-11]`)**: `i2 = min(i+1, nSize-1)` duplicates the last odd transaction hash, breaking commitment uniqueness.
  3. **Difficulty Retargeting Off-by-One & Unsigned Underflow (`main.cpp:701-708`)**: Steps back `nInterval - 1` (2,015 intervals instead of 2,016) and computes `unsigned int nActualTimespan = pindexLast->nTime - pindexFirst->nTime` (vulnerable to unsigned wraparound on backward timestamps).
  4. **Subsidy Halving Shift UB (`main.cpp:680`) & `delete` Mismatch (`util.cpp:139, 150`)**: `nSubsidy >>= (nBestHeight / 210000)` triggers x86 shift-wrap UB at halving 64; `strprintf()` calls `delete p` instead of `delete[] p` on `new char[limit]`.

---

### Subsystem 6: Desktop GUI, Module Architecture, Build & Testing

**Benchmarks (locally archived C++/wxWidgets 2006 projects)**: **FileZilla 3.0.0-beta2** (Tim Kosse, solo-led MFC→wxWidgets rewrite), **aMule 2.1.3**, **BOINC 5.4.11**.

1. **Zero GUI–Engine Separation (`ui.cpp` vs. `FileZilla 3.0.0-beta2`)**: Tim Kosse cleanly isolated `src/engine/` (`CFileZillaEngine::Command()` / `GetNextNotification()`) from `src/interface/`. Bitcoin v0.1.0 packs **3,228 lines** into `ui.cpp` (the largest file in the repo) with **17 direct touches** to core locks and DBs (`cs_main`, `cs_mapWallet`, `cs_vNodes`, `CWalletDB`, `CTxDB`).
2. **Global-Namespace Monolithic Header (`headers.h`)**: Zero custom `namespace` across all 26 files; dumps `using namespace std; using namespace boost;` and all 14 project headers (including `ui.h`) into one precompiled header (`/YX`), retaining unused `<mswsock.h>` and Borland/MSVC6-era `#define BOUNDSCHECK 1`.
3. **Solo Windows Workstation Build Script (`makefile.vc`)**: Hardcodes root paths (`/boost`, `/DB/build_windows`, `/OpenSSL/include`, `/wxWidgets`), defaults to `BUILD=debug` (`/Od`) with `/O2` only on `sha.obj`, and executes `-kill /f bitcoin.exe & sleep 1` (`makefile.vc:70`) inside the link target!
4. **Live Dormant Experimental Code (`market.cpp` & `uiproject.fbp`)**: Ships 264-line `market.cpp` and 7 unused Marketplace/Poker dialogs straight into v0.1.0 `[Ref-6, Ref-13]`.
5. **Testing Philosophy**: Zero automated unit-test suite (only `#ifdef TEST` in `irc.cpp` and `Testuint256AdHoc`), corroborating Jeff Garzik `[Ref-5]`, yet includes an end-to-end **chaos fault-injection hook (`nDropMessagesTest`)**.

---

## 4. Confound Controls: Separating MVP Subtraction from Scar-Tissue Gaps

- **Not penalizable (rational solo MVP cuts)**: Skipping DHT, UPnP, bandwidth throttling, transport encryption, full MVC, CI/CD, and reusing OpenSSL/BDB/wxWidgets/Crypto++ `sha.cpp`.
- **Unmistakable scar-tissue gaps (zero extra code cost to write properly)**: WinSock `0..hSocketMax` `FD_SET` loop, blocking `connect()` before `FIONBIO`, 1-byte `recv` + dead `else`, inbound/outbound sharing 15 slots; OpenSSL DER consensus coupling & 250 KB stack `HKEY_PERFORMANCE_DATA`; hardcoded 10,000 BDB locks without `set_lk_detect`; `OP_2DROP` missing underflow check, `scriptSig+scriptPubKey` concatenation, `OP_CHECKMULTISIG` off-by-one, `OP_VER` fork trap; `CheckTransaction` missing overflow, Merkle odd-tail duplication, `>>= 64` UB, 2,015-interval off-by-one.

---

## 5. Cross-Subsystem Convergence: What Kind of Engineer Was Satoshi?

Across all six subsystems, **the exact same pattern repeats with striking consistency**:

### 5.1 Five High-Confidence Exclusions
1. **Unlikely a career lead maintainer of a mass-market P2P file-sharing client** (Shareaza / eMule / DC++ / WinMX / libtorrent).
2. **Unlikely a career low-level cryptographic library author** (Wei Dai / OpenSSL / Pieter Wuille).
3. **Unlikely a career production BDB/database ops or core financial clearing-engine developer**.
4. **Unlikely a career language-runtime / bytecode VM / compiler engineer** (Lua / SQLite VDBE).
5. **Unlikely a career multi-contributor OSS or enterprise software architect** (Tim Kosse / FileZilla 3).

### 5.2 The Single Coherent Positive Archetype
> **A rare "Generalist Research-Engineer / Systems Polymath" fluent in late-1990s / early-2000s solo Windows C++98 development**:
> - **Strength Axis**: Graduate-level mastery of applied math, probability theory, cryptographic protocol composition, game theory, and adversarial distributed-systems thinking—paired with high solo Windows C++98 productivity (`CDataStream`, `uint256`, RAII Win32 locks, wxFormBuilder GUI, custom-stripped OpenSSL DLL, BDB ACID transactions).
> - **Gap Axis**: Consistently lacked the **production scar tissue** of maintaining *any* of these six subsystems under multi-year, hostile public-internet, multi-contributor load—producing the unified signature of **S-tier first-principles architecture paired with textbook/first-time boundary bugs** in every single subsystem.
> - **Collateral Falsification of the "Multi-Specialist Intelligence Team" Hypothesis**: A coordinated agency or corporate team assigning dedicated P2P, crypto-library, database, VM, and C++ architecture specialists would not exhibit the exact same solo workstation habits and uniform absence of specialist scar tissue across all six domains (independently corroborating [intelligence-hypothesis-factcheck.md](bitcoin-prehistory-findings/intelligence-hypothesis-factcheck.md)).

### 5.3 Implications for Ongoing Search Strategy
Down-weight celebrity public P2P / crypto-library / OSS desktop maintainers in `02-p2p-candidates/` and `04-pre2008-oss-and-stylometry/`, and stay aligned with [`07-supply-side-screening/`](../07-supply-side-screening/): low-profile individuals combining **interdisciplinary cryptography / probability / distributed-systems research training** with **solo Windows C++ desktop/tooling fluency**.

---

## 6. Archetype Hypotheses & Subjective Bayesian Probability Distribution

> **Methodological Note**: The probabilities below are **structured subjective Bayesian posteriors** grounded in the six-subsystem source-code audit (cross-referenced with verified repository forensics: OpenOffice.org 2.4 Writer PDF export, Windows XP / MSVC 6.0 builds, and 2008–2010 solo behavioral traces). They quantify relative explanatory power across professional archetypes rather than frequentist statistical confidence.

### 6.1 Stress-Testing the "University Professor" Hypothesis: Strong Supporting Signals vs. Four Key Frictions

The stark contrast across all six subsystems—**world-class scientific/mathematical rigor paired with naive production-level bugs**—strongly and naturally evokes a **university professor**. Under disciplined Bayesian evaluation, this intuition captures the single strongest primary signal, yet must also account for four concrete forensic frictions:

- **Strong Supporting Signals (Why the Academic/Research Lineage Dominates)**:
  1. **Faculty-Level Theoretical & Literature Mastery**: The whitepaper fluently synthesizes Merkle 1980, Haber–Stornetta 1991/93/97, Massias 1999, Dai 1998, Back 2002, and **Feller 1957 (*An Introduction to Probability Theory and Its Applications*)**; a casual C++ comment derives the birthday-paradox pub/sub bound $1 - 0.99^{1000} = 99.995\%$; and Satoshi switches effortlessly between formal academic register (`we`, zero contractions) and terse forum engineering speech.
  2. **Consistent "Research Prototype" Signature Across All Six Subsystems**: Every subsystem achieves end-to-end conceptual closure while missing specialist production scar tissue (`0..hSocketMax` WinSock `FD_SET`, unchecked `OP_2DROP`, hardcoded 10,000 BDB locks, zero unit tests, dead `market.cpp` shipped live)—closely matching Jeff Garzik's `[Ref-5]` "physicist/academic researcher" diagnosis.
  3. **Financial & Schedule Autonomy (2007–2010)**: Spending 18–24 months building solo without VC funding or monetization—and walking away without touching 1.1M BTC—fits a tenured academic, sabbatical researcher, or financially independent scientist.

- **Four Key Frictions (Why Not Simply a Stereotypical Pure-CS Tenured Professor)**:
  1. **Windows XP + MSVC 6.0 + Heavy MFC Dialect**: In 2000–2008, the vast majority of US/UK CS/cryptography/distributed-systems faculty lived in **Linux / FreeBSD / Solaris / macOS + GCC + Emacs/Vim + POSIX** environments—not Windows-only `_WIN32_WINNT 0x0400`, `CRITICAL_SECTION`, `OutputDebugString`, `HKEY_PERFORMANCE_DATA`, MFC Hungarian naming, and `makefile.vc` (`-kill /f bitcoin.exe`).
  2. **Whitepaper Exported from OpenOffice.org 2.4 Writer, NOT LaTeX**: Independently verified by WizSec/COPA and Zigher `[Ref-6]`, all three original PDFs were generated by OpenOffice Writer on Windows XP—an unusual anomaly for a standard CS/math professor who publishes constantly in LaTeX.
  3. **Desktop Product GUI Fixation (wxFormBuilder Marketplace & Poker Dialogs)**: Academic proof-of-concept prototypes are overwhelmingly CLI tools, rarely shipping 16 hand-crafted Windows-gray wxFormBuilder dialogs including 7 dormant marketplace and online-poker UIs (`uiproject.fbp` + `market.cpp`).
  4. **2008–2010 Full-Time Release/Forum Cadence with Zero Academic Trail**: Two years of rapid releases and 539 forum replies with no visible co-author/PhD-student leakage or parallel academic publication trail.

Accordingly, we partition the broad research/academic umbrella into **five mutually exclusive professional archetypes (plus a non-research control bucket)** and assign explicit Bayesian posteriors summing to 100%:

---

### 6.2 Six Candidate Archetypes & Posterior Probabilities (Sum = 100%)

| Rank | Archetype | Point Estimate | Plausible Range | Key Evidence Fit (Strong Boosts) | Key Frictions (Penalties / Constraints) |
|---|---|---:|---:|---|---|
| **1** | **"Non-Typical / Industry-Experienced" University Professor or Departmental Senior Researcher**<br>*(e.g., Applied Math, Physics, EE, InfoSec, or CS faculty who previously wrote Windows C++ desktop/simulation/commercial software)* | **28%** | 20%–35% | Cleanly explains faculty-level math/probability/literature mastery + uniform absence of public-internet production scar tissue across all 6 subsystems + financial/sabbatical autonomy; prior industry or EE/physics Windows background resolves the MSVC/MFC dialect friction | OpenOffice Writer (instead of LaTeX) remains a mild friction; 2009–2010 high-frequency solo support requires substantial schedule autonomy |
| **2** | **Corporate or National Research Lab Scientist**<br>*(e.g., PhD researcher at Microsoft Research (MSR), applied crypto/security R&D labs, or corporate/national research institutes)* | **26%** | 20%–33% | **Simultaneously scores high on both seemingly contradictory axes**: (a) genuine PhD-level scientific/crypto/probability rigor; (b) corporate Windows environments natively standardize on **Windows XP / MSVC / C++98 / Office (OpenOffice)**; (c) builds research prototypes and internal tools rather than operating public million-user production infrastructure | Corporate IP clauses and workplace compliance create legal risk—though Satoshi's extraordinary OpSec (Tor, username-free `d:\tmp`, strict anonymity) actually aligns well with someone avoiding employer IP/compliance exposure |
| **3** | **Graduate-Trained Independent / Retired Systems Researcher**<br>*(Trajectory: 1990s MS/PhD research training → Windows C++ desktop/security/shareware work → financially independent solo research)* | **22%** | 15%–28% | **Zero hard-friction fit across all forensic artifacts**: effortlessly explains MFC/wxFormBuilder desktop-product instincts (including Marketplace/Poker UI), OpenOffice Writer, solo `makefile.vc` habits, full-time 2007–2010 availability + clean exit, and graduate-level Feller/crypto literacy | Must restrict prior commercial work to single-machine / LAN / small-scale desktop tools rather than million-user P2P or financial clearing engines |
| **4** | **Traditional Tenured US/UK CS / Cryptography / Distributed-Systems Professor (Pure Ivory-Tower Academic)** | **12%** | 7%–18% | Near-perfect fit on scientific rigor, citation lineage, adversarial theory, and textbook/first-time bugs across WinSock, BDB, Script VM, and testing | Down-weighted by the **four frictions**: Windows-only MSVC/MFC dialect, OpenOffice instead of LaTeX, wxFormBuilder poker/marketplace GUI, and OpSec difficulty inside a high-visibility academic department |
| **5** | **Quantitative Finance / Financial-Engineering Researcher (Quant PhD)**<br>*(Physics/Math/Stats PhD → quant trading / derivatives pricing)* | **8%** | 4%–14% | Strong fit on Windows C++98/MSVC, Feller probability & stochastic processes, monetary/game-theory intuition, and financial independence (never moving 1.1M BTC); even **naturally explains Ray Dillinger's `[Ref-1]` note on early floating-point `double` money** (quants price in `double` daily) | Cypherpunk Crypto Wars (*"arms race"*) rhetoric, Day-1 Tor/SOCKS4 priority, custom-stripped OpenSSL, and WinXP stack randomization fit slightly less tightly than Archetypes 1–3 |
| **6** | **Non-Research Production Veteran or Multi-Specialist / Agency Team**<br>*(Mass-market P2P lead, crypto-library author, enterprise architect, or intelligence agency team)* | **4%** | 1%–7% | Preserves Bayesian floor for extreme edge cases (deliberate capability obfuscation or a tightly coupled 2-person complementary pair) | Heavily penalized by uniform single-author workstation habits and consistent absence of specialist scar tissue across all 6 subsystems |

---

### 6.3 Cluster Summary: Where Does the "University Professor" Intuition Land?

Aggregating the six archetypes yields a sharp strategic picture:

1. **Active University Faculty (Archetypes 1 + 4): ~40% combined posterior (range 27%–53%)**—indeed the single largest traditional occupational label, but weighted more toward a **"hybrid / industry-experienced or Physics/EE/Applied-Math faculty member" (28%)** than a pure Linux/LaTeX ivory-tower CS professor (12%).
2. **Broader Academic / Research-Trained Lineage (Archetypes 1 + 2 + 3 + 4): ~88% combined posterior**—confirming that graduate/doctoral scientific training combined with a **research-prototype (non-production-ops) engineering habitat** is the overwhelming dominant explanation of the full-stack code evidence.
3. **Top Twin Archetypes to Track Alongside Professors**: **Corporate/National Research Lab Scientists (26%)** and **Independent Graduate-Trained Systems Researchers (22%)** share the exact same *"S-tier scientific rigor + production-level rookie bugs"* bimodal signature while cleanly resolving the **Windows XP / MSVC / OpenOffice Writer / wxFormBuilder desktop-app** frictions that challenge a pure ivory-tower professor hypothesis.

---

### 6.4 Calibrating Satoshi Nakamoto's Academic Level: World-Class Applied Modeling × Non-Formal-Proof School

Establishing that a broad research-trained lineage dominates (~88%) still leaves a critical calibration question: **what specific academic tier and scholarly school does the evidence point to?** Synthesizing the whitepaper, mailing-list/forum corpus, and full-stack source audit yields a sharp coordinate:

> **One-Line Calibration**: Satoshi's formal training sits at the level of a **US/UK research-university research M.S./M.Eng. through PhD or senior corporate research-lab scientist**; his scholarly lineage belongs to **applied math / physics / electrical engineering (EE) / systems-prototype research**, and is **distinctly outside the formal-proof theoretical school (CRYPTO / STOC / PODC)**.

#### 1. Literature Literacy, Modeling Instinct & Interdisciplinary Abstraction (Senior Researcher / Field-Founding Level)
- **High-Precision Cross-Disciplinary Citation Synthesis**: In just 8 references, the whitepaper bridges three distinct lineages—cryptographic timestamping chains (Merkle 1980, Haber–Stornetta 1991/93/97, and the obscure KU Leuven paper Massias–Avila–Quisquater 1999), cypherpunk e-cash & proof-of-work (Wei Dai 1998, Adam Back 2002), and the classic graduate probability textbook **William Feller (1957)** *An Introduction to Probability Theory and Its Applications*.
- **Probability Internalized as Engineering Reflex**: Whitepaper Section 11 models double-spend attacks via Gambler's Ruin and a Poisson approximation; a casual code comment in `net.cpp:253-257` derives the birthday-paradox pub/sub hit rate $1 - 0.99^{1000} = 99.995\%$; and `util.cpp:286` implements strict modulo-bias-free rejection sampling in `GetRand()`.
- **Effortless Dual-Register Fluency**: Satoshi switches cleanly between formal academic prose in the whitepaper (3,420 words, 0 contractions, 10 editorial `we`, 0 `I`) and terse engineering discourse on BitcoinTalk (539 posts, mean 17.1 words/sentence, 28.3 contractions per 1k words, 513 `I`)—consistent with sustained formal research-writing training.

#### 2. Mathematical Depth & Formal-Proof Rigor (Solid STEM Graduate / Applied PhD; NOT Pure-Theory Top-Venue School)
- **Intuitive Approximation + Numerical Code Over Exact Closed-Form Proofs**: Whitepaper Section 11 relies on a Poisson approximation and embeds a C snippet for numerical evaluation rather than deriving the exact negative-binomial / regularized incomplete Beta closed form (later supplied by Meni Rosenfeld 2014 and Grunspan–Pérez-Marco 2017).
- **Zero Modern Provable-Security Formalism**: The paper contains no security-game reductions, no Universal Composability (UC) framing, and no formal Definition–Lemma–Theorem–Proof apparatus (the formal consensus proof arrived later via Garay–Kiayias–Leonardos 2015, *The Bitcoin Backbone Protocol*).
- **Formal-Boundary Slips in Implementation**: `main.h:868-885` duplicates odd trailing Merkle hashes without domain separation or uniqueness proofs (CVE-2012-2459 `[Ref-11]`), while `script.cpp:102-118` couples consensus validation directly to client version numbers (`OP_VER`/`OP_VERIF`), revealing blind spots in formal state-machine invariant verification.

#### 3. Academic Toolchain & Community Conventions (Distinctly Outside Pure CS Theory Departments)
- **OpenOffice Writer Instead of LaTeX**: Independently verified by WizSec/COPA and Zigher `[Ref-6]`, all three original whitepaper PDFs were exported from **OpenOffice.org 2.4 Writer on Windows XP**—a sharp departure from the near-universal LaTeX norm in US/UK theoretical CS and mathematics departments.
- **Problem-Driven Outsider to BFT Theory Circles**: The whitepaper omits foundational BFT literature (Lamport–Shostak–Pease 1982, Castro–Liskov PBFT 1999); Satoshi invoked the "Byzantine Generals Problem" only afterward on the mailing list when pressed by James A. Donald—strongly indicating an outsider to PODC/DISC distributed-theory circles solving a concrete problem from first principles.

#### 4. Problem Definition & Architectural Originality (World-Class / Paradigm-Defining Breakthrough)
- Formal training tier must be distinguished from historical originality: where permissioned-BFT academia and blind-signature e-cash had stalled for two decades, Satoshi fused PoW, longest-chain consensus, dynamic difficulty adjustment, UTXO accounting, non-Turing-complete Script, economic incentives, and minimal plaintext P2P into a working permissionless Byzantine consensus system—a genuinely world-class, field-founding breakthrough.

#### Academic Calibration Summary

| Evaluation Dimension | Calibrated Academic Coordinate & Evidentiary Grounding |
|---|---|
| **Interdisciplinary Problem Definition & Originality** | **World-class / field-founding** (broke a 20-year impasse across permissioned BFT and centralized e-cash) |
| **Applied Probability, Crypto Primitive Synthesis & Academic Writing** | US/UK research-university **M.S./PhD to senior researcher** (Feller 1957, Massias 1999, birthday-paradox pub/sub, bias-free `GetRand`, fluent dual-register prose) |
| **Pure Math / Provable Security / BFT Formal Specification** | **Non-**CRYPTO/STOC/PODC formal-proof school (~STEM M.S. to early applied PhD; Poisson + C numerical code, no UC/reductions, omitted PBFT, Merkle odd-tail collision) |
| **Implementation & Toolchain Signature** | **Solo Windows C++98 research-prototype builder** (OpenOffice Writer whitepaper, MSVC/MFC + wxFormBuilder prototype; best fits corporate/national lab scientist, applied/interdisciplinary faculty, or graduate-trained independent researcher) |

> **Implication for Downstream Candidate Screening**: When screening along the research-trained lineage, avoid restricting searches to pure-theory top-venue authors (CRYPTO / EUROCRYPT / STOC / PODC). The highest-yield target band lies in **applied mathematics, physics, electrical engineering (EE), applied cryptography/security engineering, and corporate/national research labs** that combine strong mathematical modeling with hands-on prototype building.

---

### 6.5 Engineering Hard-Pruning: Excluding "Paper-Only Academics" & What "Solo Windows C++98 Capability" Actually Implies

Combining Section 6.4's academic calibration with the full-stack code audit yields an immediate pruning rule: **heavily down-weight or exclude "paper-only" professors and researchers** whose work stops at theorems, pseudocode, small MATLAB/Python scripts, or delegating implementation to graduate students. Bitcoin v0.1.0 is not a few hundred lines of paper-accompanying simulation code—it is a **~15,000-line runnable Windows desktop C++98 product** delivered solo in ~18 months, complete with multithreaded networking, BDB ACID chain reorganization, a custom MinGW32-stripped OpenSSL `libeay32.dll`, and 16 wxFormBuilder GUI dialogs.

Decomposing **"solo Windows C++98 capability"** as an independent screening variable reveals five high-resolution biographical fingerprints:

1. **Career Formation Window (~1995–2003 Coding Muscle Memory)**:
   - The codebase is saturated with **Visual C++ 6.0 / MFC-era reflexes**—`_WIN32_WINNT 0x0400` (NT 4.0), `CRITICAL_SECTION`, `OutputDebugString`, `#define BOUNDSCHECK 1`, legacy `/YX` precompiled headers, `C`-prefixed classes (`CBlock`/`CNode`/`CWalletDB`), and Hungarian notation (`vch`/`psz`/`nHeight`/`fClient`).
   - This fits neither post-2005 newcomers (who grew up on C#/.NET, Java, Python, and modern C++) nor 1980s Unix/C-only academics; it points squarely to someone who wrote serious Windows/MSVC C++ code in the **mid-to-late 1990s through early 2000s** (roughly **ages 30–48 in 2008**).
2. **Working Ecosystem (Windows-First Desktop Habitat, Not Pure Unix/Linux Academic Servers)**:
   - In 2000–2008, mainstream US/UK CS departments overwhelmingly lived in Linux / FreeBSD / Solaris + GCC + Emacs/Vim + LaTeX. Satoshi's build script (`makefile.vc`), debugging idioms, paper tooling (OpenOffice Writer on Windows XP), and GUI designer are all natively Windows-first (with Linux support retrofitted via wxWidgets).
   - This pulls the candidate pool toward **Windows-first corporate research/security labs, former Windows commercial/shareware/security/card-game desktop developers who moved into research or independent retirement, and applied-math/physics/EE/quant researchers who built desktop simulation tools in MSVC**.
3. **Hands-On C++98 Fluency (Not a Novice—Prior Non-Toy Desktop Delivery Required)**:
   - Despite missing public-internet and adversarial-VM scar tissue, Satoshi's core C++98 craft is genuinely seasoned: avoiding legacy STL `stringstream` $O(N^2)$ behavior via an $O(1)$ sliding-cursor `CDataStream` and 1,151-line template serialization macros; factoring out a constructor-less `base_uint<BITS>` base class for `union` compatibility; properly wiring OpenSSL thread-lock callbacks; invoking `dbenv.lsn_reset()` for portable wallets; and cross-compiling a custom-stripped `libeay32.dll`. He clearly did *not* learn C++ on the fly just to ship Bitcoin.
4. **Historical Collaboration Mode (Long-Term Solo or 1–2 Person Closed-Room Builder)**:
   - Zero custom `namespace`s, a single global `headers.h`, a 3,228-LOC `ui.cpp` grabbing `cs_main` directly, `-kill /f bitcoin.exe` inside `makefile.vc`, zero unit tests, and dormant `market.cpp` shipped live—all point to someone largely unconditioned by big-tech code review, CI gates, or multi-contributor modularization discipline.
5. **Product Mentality (End-User Desktop Software Instinct, Not Academic CLI PoC)**:
   - Pure academics normally ship command-line prototypes to generate benchmark tables. Satoshi built Day-1 Bitcoin around double-clicking a Windows `.exe`, minimizing to the system tray, and using graphical dialogs (even sketching built-in marketplace and online-poker UIs)—reflecting ingrained desktop-product instincts.

#### The Double-Edged Pruning Funnel (Academic Calibration $\cap$ Solo Windows C++98)

Intersecting Sections 6.4 and 6.5 cuts away noise from both sides simultaneously:
- **Left Cut (Excluded)**: Pure paper-only, Linux/LaTeX-only theorists who prove theorems or supervise students without personally shipping 10k+ LOC Windows C++ desktop applications.
- **Right Cut (Excluded)**: Non-research coders lacking probability/cryptographic-protocol/academic-writing training, as well as career maintainers of mass-market P2P clients, low-level crypto libraries, or large multi-contributor OSS codebases.
- **High-Purity Target Intersection**: **Cross-disciplinary solo builders combining graduate/doctoral training in applied math, cryptography, or distributed systems with a real 1995–2005 track record of shipping Windows C++/MSVC desktop programs, internal R&D tools, or small-team software**. In downstream biographical and publication screening, any candidate with 1995–2008 cryptography/timestamping/distributed-systems/probability papers who *also* leaves traces of standalone Windows `.exe` / MSVC / MFC / wxWidgets desktop tools on personal homepages, archives, patents, or résumés should jump immediately to top priority.

---

## 7. Appendix: Full-Stack Audited Primary Source Manifest & SHA-256 Provenance

### 7.1 Newly Fetched Public Repositories (Verified 2026-12-31)

| Project | File | Lines | Bytes | SHA-256 | Source URL |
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

### 7.2 Locally Archived & Prior P2P Audit Codebases
- **Local repository archives**: `FileZilla 3.0.0-beta2` (`src/engine/FileZillaEngine.cpp`, `src/putty/sshrand.c`), `aMule 2.1.3` (`src/EMSocket.cpp`, `src/ListenSocket.cpp`, `src/UploadBandwidthThrottler.cpp`), `BOINC 5.4.11`.
- **Prior P2P audit corpus** (SHA-256 hashes in [bitcoin-vs-p2p-engineering-capability-audit.md](../02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md)): Bitcoin v0.1.0 (`net.cpp`/`net.h`/`irc.cpp`/`main.cpp`/`util.h`/`serialize.h`), Shareaza, DC++, libtorrent `RC_0_14`.
