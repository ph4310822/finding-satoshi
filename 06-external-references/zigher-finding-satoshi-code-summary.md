# Zigher Research《Finding Satoshi》工作总结（重点：`#code` 源码与构建取证模块）

- **来源网址**：https://satoshi.zigher.xyz/#code （主站：https://satoshi.zigher.xyz/）
- **版本与时间**：`Edition 20 · 28 Dec 2026`（文体模型：`Unified Champion v27`；代码模型：`v34 / v35 Framework-Blind & Full-50`）
- **整理日期**：2026-12-29
- **核心结论**：在 **20,798 名** 2009 年前公开档案作者（Waves 1–21）与 **305 个**去重后的非中本聪 2009 年前 C/C++ 代码库（含 Bitcoin Nov 2008 预发布版与 Jan 2009 `0.1.0` 共 307 个）中，**0 个候选达到判定阈值（全部 ABSTAIN / 弃权）**；针对 17 个 Bitcoin 0.1.0 罕见宏/习语的全球级检索（~1,007 个 2009 年前代码库 + GitHub + Debian + 教程站 + Usenet）同样为 **0 个非比特币源头命中**。

---

## 一、项目整体定位与规模

Zigher Research 的《Finding Satoshi》是一套以**严格防混淆（confound-controlled）、低误报（zero-FA calibrated）与可复现审计**为核心原则的跨模态归因研究平台，覆盖两大主线及配套诊断体系：

1. **文本风格计量（`01 / The comparison` · `Unified Champion v27`）**：对比中本聪的邮件与论坛帖子（刻意不单用正式白皮书，避免文体混淆）与 **20,798 名** 2009 年前 Usenet/邮件列表/论坛作者（18 个特征视图 `V0–V18`，其中 `V8` 排版换行权重归零以消除 68 列旧邮件客户端自动折行干扰）。
2. **源码风格与构建产物取证（`02 / Source code` · `#code`）**：对 **305 个严格去重的 2009 年前 C/C++ 仓库**进行编码 DNA 比对、MFC vs wxWidgets 框架剥离实验、罕见宏/习语全网扫描、25 对跨项目同作者基准验证、代码注释跨模态桥接审计，以及 6 项独立复现的二进制/PGP/PDF 构建取证。
3. **方法论边界与对照实验（`03–09`）**：包含 11 个未解加密化名、8 个已知真实身份对照、12 位著名中本聪嫌疑人复核、Saberhagen/Sarang 正式规范文体混淆案例研究，以及 10 项「混淆因素 X 光（Confound X-Ray）」诊断。

---

## 二、`#code` 模块深度拆解（7 个子标签页全貌）

### 2.1 语料规模与 Bitcoin 0.1.0 编码 DNA

- **代码库规模**：共 307 个仓库（剔除 v33 的 7 个重复标签、启用跨仓库 SHA-256 去重防护，并排除 3 个高重叠 fork/版本对照：`TightVNC 1.3.9`、`StrongDC++ 2.21`、`eMule 0.49b`）：
  - 参考基准：**Bitcoin Nov 2008 预发布版**（4 文件）+ **Bitcoin 0.1.0 Jan 2009**（22 个干净文件，12,209 LOC）
  - 非中本聪 2009 年前仓库：**305 个**（按类别：`Win/MFC/wx 67`、`P2P/Net 36`、`Boost 20`、`Crypto/Unix 36`、`Games/Sys 146`；目录细分为 `systems c cpp 115`、`windows mfc wx 67`、`p2p net cpp 36`、`crypto unix c 36`、`game gfx cpp 31`、`boost modern cpp 20`）
- **Bitcoin 0.1.0 实测编码特征**：
  - 命名与布局：True Hungarian（真实匈牙利命名）`24.9%`、`m_/kLOC` `23.9`、Allman 大括号 `82.3%`、Tab 缩进 `0.0%`、4 空格缩进 `99.2%`、`if( x )` 内空格 `0.0%`、`//` 注释占比 `99.0%`、左贴指针（`T* p`）`91.1%`、`printf / kLOC` `18.0`、`snake_case` 标识符 `5.1%`。
  - 框架无关的纯打字微习惯：`T& x` 左贴引用 `99.6%`、`const T` `91.3%`、`} else` 同行 `0.0%`、`goto/kLOC` `0.0`、显式 `std::` `12.5%`、后缀 `i++` `86.4%`、`#pragma once` `0.0%`。

### 2.2 `2D Map (307 Repos)` 与 `Compare Any Two`：基线 Top-3 与「Windows MFC 方言陷阱」

- **基线 30 特征 S-Norm 排名（305 个非中本聪仓库）**：
  1. **#1 Password Safe 3.15** · Rony Shapiro / Schneier (MFC Crypto)：`+2.249`（`+2.25`）
  2. **#2 Shareaza 2.0** · Michael Stokes (MFC)：`+2.206`（`+2.21`）
  3. **#3 KeePass 1.14** · Dominik Reichl (MFC Crypto)：`+2.179`（`+2.18`）
  - 其余知名项目参考：`#4 Eraser 5.82 (+2.162)`、`#5 WinMerge MFC (+2.045)`、`#6 eMule 0.29c (+2.028)`、`#11 TortoiseGit (+1.888)`、`#13 MPC-HC (+1.797)`、`#14 Gnucleus 0.9.1b (+1.794)`、`#20 BOINC wxWidgets (+1.677)`、`#23 FileZilla 3.1.6 wx (+1.534)`、`#29 aMule wx (+1.408)`、`#33 FileZilla 2.2.4 MFC (+1.351)`、`#46 Paul Le Roux E4M 1999 (+1.084)`、`#68 Wei Dai Crypto++`、`#77 Jason Rohrer MUTE wx (+0.713)`、`#128 Hal Finney RPOW`、`#203 Adam Back Hashcash`。
- **判定结果**：#1 领先 #2 的优势（Lead margin）仅 `+0.043`，远低于校准后的 `0%-FA` 阈值 `1.888` → **严格 ABSTAIN（弃权）**。
- **核心发现（Windows MFC P2P Dialect Trap）**：Top 候选清一色是微软 MFC 应用，体现的是**共享的 1990s–2000s MSVC/MFC 编程方言**，而非同一作者证据。

### 2.3 `MFC vs. wx ★`（`#mfcwx` — Edition 20 核心突破：`v35` 两层剥离实验）

这是 Edition 20 最关键的方法论突破，直接拆解了「为什么 Bitcoin 用 wxWidgets 写，代码相似度却全贴在 MFC 项目上」：

1. **生态聚类差异（305 仓库基线）**：
   - **Microsoft MFC（N=13）**：中位排名 `#11`（中位分 `+1.89`，**10/13 进入 Top-20**）
   - **wxWidgets 应用（N=18）**：中位排名 `#51.5`（中位分 `+1.05`，仅 `1/18` 进入 Top-20，即 `#20 BOINC`）
   - **其他 Win32/WTL（N=36）**：中位排名 `#77`（`+0.75`）
2. **同作者跨框架重写对照：Tim Kosse（`FileZilla 2.2.4 MFC` ↔ `FileZilla 3.1.6 wxWidgets`）**：
   - 对 Bitcoin 0.1.0：`FileZilla 2` 排 `#33`（`+1.351`），`FileZilla 3` 排 `#23`（`+1.534`）。
   - 两者互相对比：`FZ2 → FZ3` 排 `#2/304`（`+2.799`），`FZ3 → FZ2` 排 `#1/304`（`+2.787`）；在 `v35 Pure Framework-Blind` 下飙升至 **`+3.16 / +3.21`**。
   - **含义**：一方面证明 GUI 框架会显著拉偏原始代码相似度；另一方面也说明中本聪用 wxWidgets 写出浓厚 MFC 方言，指向其**早期 MSVC 6.0 / MFC 工作背景**，但不能据此指向任何具体 MFC 作者。
3. **`v35` 模型升级与两层剥离结果**：
   - 新增 20 项框架无关的个人打字微习惯 + 仅含标识符的语法 3-gram。
   - 在 **21 位真实单作者 × 双向 = 42 次跨项目试验**中：
     - `v34 基线`：Top-1 `23/42`、Top-3 `30/42 (71.4%)`、MRR `0.647`
     - `v35 Pure Framework-Blind`（纯去框架版）：Top-1 `25/42`、Top-3 `33/42 (78.6%)`、MRR `0.700`
     - `v35 Full-50`（含命名习惯）：Top-1 `26/42 (61.9%)`、Top-3 `34/42 (81.0%)`、MRR `0.715`
   - **对 Bitcoin 0.1.0 的两层对照（MFC 墙瞬间消失）**：
     - **含 MFC 命名（`v35 Full-50`）**：Top-10 中 **8/10 为 MFC**（MFC 中位 `#7.0`：`#1 Password Safe +2.227`、`#2 KeePass1 +2.188`、`#3 Eraser +2.146`、`#4 Shareaza +2.143`、`#5 WinMerge +2.099`、`#6 MPC-HC +1.980`、`#7 eMule +1.958`、`#8 GDAL +1.942`、`#9 TortoiseGit +1.917`、`#10 AbiWord +1.917`；Lead `+0.039` → ABSTAIN）。
     - **剥离匈牙利/MFC 命名（`v35 Pure Framework-Blind`）**：MFC 中位暴跌至 **`#50.0`（仅 1/10 在 Top-10，与 wxWidgets 中位 `#46.5` 持平）**，Top-10 全面转向 2000 年代 STL/Boost/3D C++ 项目：`#1 Celestia (+1.977)`、`#2 Stellarium (+1.913)`、`#3 OpenSceneGraph (+1.793)`、`#4 qBittorrent (+1.709)`、`#5 MPC-HC MFC (+1.697)`、`#6 MongoDB 2008 (+1.696)`、`#7 FileZilla3 wx (+1.685)`、`#8 FreeOrion Boost (+1.676)`、`#9 Boost ProgramOptions (+1.579)`、`#10 POCO (+1.566)`（Lead `+0.064` → ABSTAIN）。

### 2.4 `Rare Idioms ★`（`#idioms` — 罕见习语与 17 宏全网扫描）

- **305 仓库深度审计**：
  - `vch[A-Z]`（字节向量前缀，Bitcoin 出现 `220×`）：**0 / 305**
  - `CRITICAL_BLOCK(`（锁宏，Bitcoin 出现 `89×`）：**0 / 305**
  - `#define loop`（Bitcoin 出现 `1×`）：**0 / 305**
  - `strprintf(`（格式化辅助函数，Bitcoin 出现 `58×`）：**1 / 305**（仅 `Smartmontools CPP`，出现 `14×`，S-Norm `-0.99`）
  - 另统计：`cs_` 锁前缀（`34/305`，Bitcoin `129×`）、`foreach/BOOST_FOREACH`（`19/305`，Bitcoin `99×`）、`0% Tabs + Allman ≥70%`（`41/305`）。
- **六大来源全球 17 宏扫描（取自 `util.h` & `serialize.h`，经正对照验证）**：
  1. **522 个严格 2009-01-01 前 Debian Lenny 上游源码包**（182 SourceForge C++ + 340 wxWidgets/Boost/BDB/OpenSSL，94,274 文件 / 991.8 MB）→ **0 / 522**；
  2. **252 个 2009 前 Windows C++ SourceForge 源码包**（33,756 文件 / 360.7 MB）+ 社区 `0xPurp` 推荐的 7 个经典 Win32/MFC 项目（TrueCrypt 6.1a、Password Safe 3.15、VirtualDub 1.8.8、Eraser 5.82、TightVNC 1.3.9、StrongDC++ 2.21、eMule 0.49b，合计 781 包 = 131,263 文件 / 1.38 GB；去重约 **1,007 个** 2009 年前独立代码库）→ **15 个自定义锁/序列化/字节向量宏全部 0 命中**（仅 2 处通用单项命中：`smartmontools` 的 `strprintf` 与 `axpipe 2002` 的通用 Win32 `OutputDebugStringF`）；
  3. **20,798 名 2009 年前 Usenet 作者**（含 Wave-21 `comp.lang.c` / GCC / Windows / PGP 324,442 条消息）→ **0 / 17**；
  4. **已认证 GitHub Code Search**（排除加密币与 seeder 衍生库）→ 所有自定义锁/序列化/`vch` 宏 **0 命中**（仅有通用 `OutputDebugStringF` 及 52 个非币圈 `#define loop for (;;)`）；
  5. **Debian Code Search（~30,000 包）**→ **0 包**；
  6. **2009 年前 Windows/MFC 教程站（CodeProject、CodeGuru、Dr. Dobb's）**→ `CRITICAL_BLOCK` / `CCriticalBlock` / `IMPLEMENT_SERIALIZE` / `UBEGIN` / `vch[A-Z]` 全部 **0 非比特币源头**。

### 2.5 `Build Forensics ★`（6 项独立复现与审计的构建/二进制/文档取证）

所有产物均基于 `bitcoin-0.1.0.tgz`（SHA-256 `ce9da46516e3042741224a7f9061e3181a5a4d17abba72b6e82922af3753d756`）及公开存档独立复现：

1. **自定义精简 OpenSSL 0.9.8h DLL（`libeay32.dll`）**：
   - 时间戳：`2008-08-28`（早于白皮书发布 64 天），`buildinf.h` (`01:18:38`) → PE Export (`01:23:08`) → PE COFF (`01:23:15 UTC`)，耗时 277 秒的自定义 MinGW32 编译。
   - 裁剪掉了对称加密（AES/DES/RC4/BF 等）、RSA、DH、SSL2/3 与 Kerberos，仅保留 ECDSA/SHA/Bignum；但未 strip（保留 12,959 个 COFF 符号），随 `mingwm10.dll`（`2007-08-03`）一起打包。
2. **OpenPGP 密钥（`satoshinakamoto.asc`）**：
   - 创建于 `2008-10-30 18:19:19 UTC`（早于白皮书发布邮件 23 小时 50 分钟），使用 `GnuPG v1.4.7 (MingW32)`（2007 年 3 月旧版 Windows 二进制，尽管 1.4.9 已于 2008 年 3 月发布）。DSA-1024 主钥与 ElGamal-2048 子钥共享同一创建时间戳。
3. **Windows 客户端（标称 `0.1.0` 压缩包内实为 `0.1.1 Alpha`）及后续版本**：
   - 内部 `VERSION = 101`；PE `.rsrc` 编译于 `2009-01-10 23:08:02 UTC`，COFF 链接于 `23:16:00 UTC`（`wxWidgets 2.8.9 Debug`）。
   - `0.1.3` 链接时间为 `2009-01-12 05:20:24 UTC`（说明不存在狭窄的固定 UTC 编译作息窗口）。
   - `src/readme.txt` 同时混用 MSVC 6.0 SP6 与 MinGW GCC 3.4.5，且依赖路径全放在磁盘根目录（`\wxWidgets`、`\OpenSSL`、`\DB`、`\Boost`）。
   - **纠偏审计**：Linux `0.2.0` 与 `0.3.19` 中重复出现的 `GCC 4.3.3-5ubuntu4` 注释段来自静态链接的 Ubuntu `libdb_cxx`，不能当作中本聪唯一开发机指纹。
4. **wxFormBuilder 界面蓝图（`src/uiproject.fbp`，wxFormBuilder v1.9）**：
   - 共 16 个对话框，包含 **7 个未启用的内置市场（Marketplace）与在线扑克（Online Poker）界面**：`CProductsDialogBase`、`CEditProductDialogBase`、`CViewProductDialogBase`、`CViewOrderDialogBase`、`CEditReviewDialogBase`、`CPokerLobbyDialogBase`、`CPokerDialogBase`。
   - 硬编码 Windows 经典灰背景 RGB `(240,240,240)` 及 Tahoma 字体覆盖。
5. **白皮书 PDF 元数据、`d:\tmp` `/ID` 破解复现与字体指纹（`bitcoin.pdf`，`2009-03-24 11:33:15 -06:00`）**：
   - OpenOffice.org 2.4 Writer 导出，US Letter 纸张、`en-GB` 语言标签，三版草稿时区偏移依次变动（`-07:00` → `-08:00` → `-06:00`）；内嵌字体复现了 WizSec/COPA 结论（Windows XP SP2/SP3 的 Times New Roman/Arial v3.00 + MS Office 的 Century Schoolbook Bold v2.35 + OpenSymbol v1.10）。
   - 本地 **128/128 bit 独立复现**了 Conor Grogan（2026-12-27）对 Sergio Demian Lerner 2014 年 MD5 `/ID` 谜题的破解：`MD5 /ID = CA1B0A44BD542453BEF918FFCD46DC04` ← `file:///d:/tmp/sv32m.tmp/sv33g.tmp`（64 Hz 时钟第 13 tick = 203 ms，零用户名泄露）。
   - 审慎备注：`0.1.0` 与 `0.1.3` RAR 目录中共享的 3 个 1/64s tick 不能单独证明同一台唯一物理机。
6. **CryptoNote 白皮书 4 份 PDF 审计（v1.0 & v2.0）**：
   - 揭示 2014 年两次不同的 Windows W32TeX + Acrobat Pro 签名重发（Group A 5/7 月：TeX Live 2013 + Acrobat 11 + Key A；Group B 8–10 月：降级至 TeX Live 2012 + Acrobat 9 + Key B，但复用了相同自定义证书序列号与签名秒数，删去 7 条 v1 引文并在第 18/20 页嵌入带签名的隐藏 tooltip）。同时指出 TeX 自动拉宽句间空白（~1.51×），因此拿 TeX PDF 与 OpenOffice PDF 对比「句号双空格」方法学上无效。

### 2.6 `Cross-Project (25 Pairs)`：跨项目同作者基准验证

- 在清理所有拷贝文件、移植滤镜、vendored 库与许可证头后，测试 **21 对真实单作者（42 次双向试验）+ 4 个团队对照**（Tcpdump、Apache Core、NLnet Labs、Tcl/Tk）：
  - **21 对单作者（42 试验）**：`v34` 下 `23/42` Top-1、`30/42` Top-3（`v35 Full-50` 升至 `26/42` Top-1、`34/42 = 81.0%` Top-3）。
  - **严格阈值通过率**：在比特币实际 `0%-FA` 阈值（`1.888`）下仅 **1/42** 通过（D. Richard Hipp：`Fossil → SQLite`，Lead `+2.568` / S-Norm `+5.10`）；在探索性跨项目阈值（`0.890`）下 `11/42` 通过。
  - **反例（同一作者也能排得很低）**：Daniel Stenberg（`curl ↔ libssh2` 排 `#83/#86`）、Nikos Mavrogiannopoulos（`GnuTLS ↔ libmcrypt` 排 `#48/#55`）、Nick Mathewson（`Tor ↔ libevent` 排 `#39/#48`）。
  - **核心方法论结论**：**代码归因弃权（ABSTAIN）绝不能用来排除某位作者。**

### 2.7 `Bitcoin 0.1.0 & Comments`：纯代码注释跨模态桥接与诚实披露

- 在剥离许可证头及 8-gram 重叠后，将 297 个仓库的纯英文代码注释直接投射进 21,083 人文本池：
  - Bitcoin `Jan09` 与 `Nov08` 注释均在邮件基准上排 `#1 / 21,083`（`+0.48` / `+2.74`）；Werner Koch（3 个 C 仓库）、Vadim Zeitlin（wxWidgets）、Eran Ifrah（CodeLite）及 Jari Sundell（`rakshasa/libtorrent`，`+2.29`，但用 `0%` Allman 大括号 vs 中本聪 `82%`）也都命中 `#1`。
- **独立审计披露（诚实降级）**：`Jan09` 与 `Nov08` 注释共享 `55.5%` 的 Nov08 8-gram；一旦剔除 `Jan09` 中触及 `Nov08` 8-gram 的行，中本聪在邮件锚点上的排名从 `#1` 跌至 `#155`（而等长随机子集 `30/32` 仍保持 `#1`），且论坛锚点从未排 `#1`。因此单查询代码注释得分**仅作描述性参考**，不适用双查询文本阈值。

---

## 三、其余核心模块要点速览（文本、嫌疑人与方法论诊断）

1. **全网 20,798 名 2009 年前文本作者排名（`#rankings` · `v27`）**：
   - 阈值：复核 `4.5651`、较高（`@1%`）`7.1276`、严格零误报（`@0%`）`9.427`。
   - **主池（W1–W21，20,798 人）**：`#1 Andy F.`（Wave-4 Economics，Combined `+0.849` / Pure `+1.389` / Lead `+0.5581`），`#2 Dr Tormento (+0.291)`，`#3 Nicolas Capens (-0.017)` → 全部远低于阈值，**ABSTAIN**。
   - **Wave-21 专池（C/GCC/Win/PGP，1,129 人）**：`#1 Archive profile 07`（`comp.lang.c`，Combined `+2.808` / Pure `+3.052` / Lead `+2.3956`）→ 仍为 **ABSTAIN**。
2. **知名嫌疑人与对照（`#mini`）**：
   - **12 位知名嫌疑人**：Michael Stokes（Shareaza `#2/305` 属 MFC 陷阱，文本 `#1,944`）、Kevin Hearn（闭源现代 C++ CRTP/variant，网页文本 `#736`，论坛 `#49`）、Hal Finney（RPOW `#128/305`）、Nick Szabo（自控博客 `#1/497 +6.468`，对中本聪 `#351–#383/500`，时区谷值与中本聪相反）、Paul Le Roux（E4M `#46/305`，注释 `#8,834`，菲律宾 UTC+8）、Wei Dai（Crypto++ `#68/305`）、Adam Back（Hashcash `#203/305`）、Len Sassaman（41 次搜索从未进 Top-10）、Craig Wright（2024 英国高等法院 COPA 判决）、Jack Dorsey / Ari Juels / Sergey Nazarov（无 2009 年前 C++ 或非正式长文语料，无法筛查）。
   - **11 个未解化名**（`jrandom`、`Cobra`、`Nicolas van Saberhagen`、`Sunny King`、`Ignotus Peverell`、`Tom Elvis Jedusor`、`thankful_for_today`、`ZmnSCPxj`、`ArtForz`、`NewLibertyStandard`、`The Madhatter`）：在 `v27` 上全部 ABSTAIN。
   - **8 个真身对照**：`Pr0duct Cypher → Mike Ingle (+9.84)`、`BCNext → Come-from-Beyond (#1)`、`slush (#1)`、`coblee (#1)`、`Gavin Andresen (#1)`、`cdecker (#2)`、`fluffypony (#131)` 等，验证模型有效性与盲区并存。
3. **文体混淆与盲区（`#sarang`、`05 / Scope`、`09 / Diagnostics`）**：
   - **正式规范混淆（Sarang 案例）**：往论坛语料池补入 6 份非 Sarang 正式加密规范后，`Saberhagen → Sarang` 领先分暴跌 **-89.4%**（`+4.54 → +0.48`）；切换非正式文本后跌至 `#25/4,578`，而真实 Sarang 仍自匹配 `#2`。证明正式白皮书会把分数强拉 `+4.3~+6.6` 指向任何正式规范。
   - **跨十年漂移盲区**：在实时完整档案池重放 21 位跨 6–15 年真实作者，仅 `4/21 (19.0%)` 通过较高阈值（`13/21` Top-1，0 误报）——约 **70–81% 真实作者会因时代与平台迁移落入弃权区**。
   - **2025–2026 AI/LLM GitHub 污染防护**：严格限定 `created:<2023-01-01`，剔除现代 PR 中 112 处 AI/Claude 标签与模板样板。

---

## 四、对本仓库现有研究的直接启发与对照

1. **交叉验证了我们在 [02-p2p-candidates/](../02-p2p-candidates) 与 [04-pre2008-oss-and-stylometry/](../04-pre2008-oss-and-stylometry) 的多处判断**：
   - 我们此前已否定 Michael Stokes（Shareaza MFC 栈与时区/生年冲突）、排除 eMule/aMule/FileZilla/BOINC/Gnucleus 等公开项目；Zigher 的 305 仓库 `v35` 两层分解与 17 宏全网扫描把「MFC 相似性只是方言共享、罕见宏全网零外源」量化到了最高严谨度。
2. **对后续研究的关键方法论约束**：
   - **不可用代码或文体「未命中」做排除证明**（跨项目代码 `1/42` 过严阈、跨十年文本 `19%` 过严阈）。
   - **必须区分「框架命名方言」与「纯打字微习惯」**（MFC 命名会把几乎所有老派 Windows C++ 应用吸到 Top-10）。
   - **白皮书类正式文本不可直接混入论坛/邮件风格比对**，且 TeX 排版 PDF 的句间空白不可与 OpenOffice PDF 对比双空格。
   - **公开仓库之外的盲区依然存在**：闭源商业 C++ 项目、`<1,500` 词潜水者、未抓取的区域论坛，以及刻意伪装/跨十年风格漂移。
