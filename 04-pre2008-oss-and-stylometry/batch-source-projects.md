# 批次源码项目清单 — blind-scan 第二批（2008 年前 C++/wxWidgets，网络 / P2P / 加密）

> 目的：为 `blind-scan/` 的**代码画像盲筛**补充「2008 年前 + C++/wxWidgets + 网络/P2P/加密」的**真实源码**样本（可下载、可校验、可复算指标）。
> 本轮只做**项目层与代码层事实记录**（项目名、版本日期、下载 URL、许可证、作者 provenance、代码画像指标）。**不做任何身份归因，不把任何作者推为候选人，也不做相似度结论。**
> 检索方式：全部通过 `curl` 直取归档索引与官方/镜像 tarball，**未使用任何人物姓名或主题关键词做检索**（只用项目名 + 归档包名）。
> 与本目录中第一批的关系：第一批已完成 **aMule / FileZilla / Difro**（见 `blind-scan/batch/PROVENANCE-filezilla-amule-2008.md`、`blind-scan/batch/manifest.json`、`blind-scan/difro/`）。**本文件新增 3 个第一批没有的项目：xMule 1.9.5、Amaya 9.4、BOINC 5.4.11**，并在 §4 把 6 个项目放在同一张画像表里对比。

---

## 0. 一页结论

| # | 项目 | 类型 | 版本 / 版本日期（可核） | 许可证 | 2008 年前源码 | 本批次状态 |
|---|---|---|---|---|---|---|
| 1 | **xMule** | C++ / wxWidgets / eD2k P2P / 含 Crypto++ 客户端标识 | `1.9.5`，ChangeLog-UNSTABLE 记 **2005-01-06**；Debian 快照池 **2005-03-12** | GPL v2（COPYING 原文；源码头写 "version 2 … or any later version"） | ✅ 有源码发布包 | **本批新增，已下载并校验** |
| 2 | **Amaya** | C++ / wxWidgets / Web 浏览器编辑器 / HTTP(S) 网络客户端 | `9.4`，Debian 快照池 **2006-03-03**；COPYRIGHT 记 INRIA+W3C **1995-2006** | W3C IPR Software Notice（`Amaya/amaya/COPYRIGHT`；© 1995-2006 INRIA and W3C (MIT, ERCIM, Keio)） | ✅ 有源码发布包 | **本批新增，已下载并校验** |
| 3 | **BOINC** | C++ / wxWidgets(manager GUI) / 分布式计算网络 / RSA·MD5 签名 | `5.4.11`（`version.h`）；Debian 快照池 **2006-08-29**；`checkin_notes` 末条 **2006-01-04** | LGPL v2.1+（各源码头原文；© University of California） | ✅ 有源码发布包 | **本批新增，已下载并校验** |
| 4 | aMule | C++ / wxWidgets / eD2k+Kad P2P | `2.1.3`；Debian 快照池 **2006-07-22** | GPL v2 | ✅ | 第一批已做，本文件只做交叉引用 |
| 5 | FileZilla | C++ / wxWidgets / FTP·SFTP 网络客户端 | `3.0.0~beta2`；Debian 快照池 **2006-10-20**（另有 `2.9.4+cvs20060919`） | GPL v2 | ✅ | 第一批已做，本文件只做交叉引用 |
| 6 | Difro | C++ / wxWidgets / 「64-bit 加密」桌面工具 | `1.0`（wxDifro-src-1.0.zip，**2002-11-10**） | GPL v2 | ✅ | 第一批已解压并出过画像（`blind-scan/difro/metrics.json`） |

**一句话**：本轮实际取得并校验了 **3 个新项目的 2008 年前源码包**（xMule 1.9.5 / Amaya 9.4 / BOINC 5.4.11，合计约 32.4 MB 压缩包），三者都满足「C++ + wxWidgets + 网络/P2P/加密 + 2008 年前 + 有明确许可证与可核查作者 provenance」，全部落在 `blind-scan/batch/`。加上第一批的 aMule / FileZilla / Difro，本目录现有 **6 个** 可用于代码画像盲筛的 2008 年前项目。

---

## 1. 方法、可达性与取证脚本

### 1.1 本轮实测的源站可达性（curl，2026-12-23，本机出口 IP）

| 源站 | 实测结果 | 说明 |
|---|---|---|
| `snapshot.debian.org` | ✅ **主用**（HTTP 200，但**高丢包**：约 50% 请求返回 `curl (35) LibreSSL SSL_ERROR_SYSCALL` / `000`） | 必须带重试；重试 3–10 次后稳定 200 |
| `sourceforge.net` / `downloads.sourceforge.net` | ❌ HTTP **403**（Cloudflare 拦截，含项目页与直接文件） | 第一批曾成功取到 aMule SourceForge 上游包，本轮同一路由已 403 |
| `web.archive.org`（CDX / 页面 / 文件） | ❌ 403 / 000 | 本轮完全不可用 |
| `archive.softwareheritage.org` | ⚠️ 时好时坏（一次 200，随后 000；`/api/1/origin/search/` 曾返回 Anubis 反爬挑战页） | 未作为本轮主源 |
| `filezilla-project.org` | ⚠️ 页面 200，但历史版本 tarball 链接走 403 镜像 | 已由第一批用 Debian 快照解决 |
| `boinc.berkeley.edu` | ⚠️ `download_all.php` 200，但只保留近年二进制安装包，无 2006 年源码包 | 改用 Debian 快照 |
| `www.w3.org` / `deb.debian.org` / `www.cryptopp.com` | ❌ 000 | 未使用 |

### 1.2 Debian snapshot 的三个可用入口（本轮踩过的坑，供复现）

1. 版本列表：`https://snapshot.debian.org/mr/package/<srcpkg>/` → JSON（需 `Accept: application/json`）。
2. 源码文件哈希：`https://snapshot.debian.org/mr/package/<srcpkg>/<debian-version>/srcfiles`
   ⚠️ **结尾不能带 `/`**，带斜杠返回 404；版本号必须写**含 Debian 修订的完整版本**（如 `2.1.3-1`，不是 `2.1.3`）。
3. 归档路径（取字节用）：`https://snapshot.debian.org/package/<srcpkg>/<debian-version>/` HTML 页里的
   `/archive/debian/<YYYYMMDD>T000000Z/pool/main/<首字母>/<srcpkg>/<file>` 链接。

脚本（本轮新建，均在本目录 `meta/`）：
- `blind-scan/batch/meta/sget.sh`：带 8 次重试的单文件抓取（200 且 >200 字节才算成功）。
- `blind-scan/batch/meta/snapmeta.sh`：抓 `mr` 版本表 + `srcfiles` + 版本 HTML 页。
- `blind-scan/batch/meta/get3.sh`：本轮 3 个 tarball 的实际下载脚本（含 URL、重试、落盘）。
- 原始响应留档在 `blind-scan/batch/meta/`（`mr-*.json`、`srcfiles-*.json`、`page-*.html`）。

### 1.3 校验方法

每个 tarball 下载后本地重算 **SHA-1**，并与 snapshot `srcfiles` 返回的哈希逐一比对（3 个全部命中），再记录 **SHA-256**：

| 文件 | 字节 | SHA-1（= snapshot 索引） | SHA-256 | 校验 |
|---|---:|---|---|---|
| `xmule_1.9.5.orig.tar.gz` | 1,624,913 | `9827867f6da31b28218ecad1bb808ff8fb56745a` | `8434f56ec32a3c105331dbdc87f873ff0bf1ee58ba6572bb35c307262b4ec400` | ✅ 命中 `xmule 1.9.5-1 srcfiles` |
| `amaya_9.4.orig.tar.gz` | 24,672,990 | `df5c7021f0ba610a920294e10f5e4430d3c3e10c` | `bacf1927df9bb4797447e978823b259257920d85a7f98033cd45e2f03a10646e` | ✅ 命中 `amaya 9.4-1 srcfiles` |
| `boinc_5.4.11.orig.tar.gz` | 5,561,690 | `e52c67c494175a78b28a25a81b58072fccfb997c` | `13021d6ac1d11301679032837421bbe53b5c734755345e9609e32327aaefe505` | ✅ 命中 `boinc 5.4.11-1 srcfiles` |

（校验和另存：`blind-scan/batch/SHA256SUMS-xmule-amaya-boinc-2006`。）

解压位置：`blind-scan/batch/xmule/xmule-1.9.5/`（8.3 MB）、`blind-scan/batch/amaya/amaya-9.4/`（137 MB）、`blind-scan/batch/boinc/boinc-5.4.11.orig/`（21 MB）。

---

## 2. 逐项目记录

### 2.1 xMule 1.9.5 — C++ / wxWidgets / eD2k P2P / Crypto++ 标识

| 项 | 内容 |
|---|---|
| 项目 | **xMule**（自称 "The Multiplatform Fork of the eMule Client"） |
| 上游版本 | `1.9.5`（`configure.ac`: `AC_INIT([xMule],[1.9.5],[http://www.xmule.ws/])`） |
| 版本日期 | `ChangeLog-UNSTABLE` 顶部 **"Version 1.9.5 / 2005/01/06"**（tarball 内原文，硬证据）；Debian 归档池时间戳 **2005-03-12**（`20050312T000000Z`） |
| 下载 URL（实测 200） | `https://snapshot.debian.org/archive/debian/20050312T000000Z/pool/main/x/xmule/xmule_1.9.5.orig.tar.gz` |
| 归档页面（可复查） | `https://snapshot.debian.org/package/xmule/1.9.5-1/`（留档 `meta/page-xmule_1.9.5-1.html`） |
| 许可证 | **GPL v2**：`COPYING` 为 GNU GPL Version 2, June 1991 原文；`src/*.h|cpp` 头写 "GNU General Public License … version 2 of the License, or (at your option) any later version" |
| 作者 provenance | `AUTHORS`：维护者 **Ted R. Smith (HopeSeekr, Un-Thesis)**、**Avi Vahl (Avi)**；并声明「部分代码可能取自 eMule / aMule / lMule」；致谢名单含 Timo Kujala、Kry、Alo Sarv (Madcat)、MikaelB、uberpenguin、Marcelo Falero、pure_ascii、Fuentes Xavierx、Malware、plaenky、Carlo wood (Run, Aleric)、fsch2010；`AUTHORS` 末写「last updated on: August 5, 2004」。源码头逐字：`Copyright (c) 2004 Theodore R. Smith (hopeseekr@xmule.ws / http://www.xmule.ws/)`，同一头里另带一行 **`DSA-1024 Fingerprint: 10A0 6372 9092 85A2 BB7F 907B CB8B 654B E33B F1ED`**；另有 `Copyright (C)2002 Merkur ( merkur-@users.sourceforge.net / http://www.emule-project.net )` |
| wxWidgets 证据 | `README` 首段："a multiplatform fort [sic] of eMule client using **wxWindows** class library"；`src/` 内实打实的 wx 头：`<wx/sizer.h>`(15)、`<wx/string.h>`(14)、`<wx/textctrl.h>`(13)、`<wx/settings.h>`(11)…；`xLibs/{DynPrefs,xrc,zlib}` 随包 |
| 网络 / P2P | eD2k 客户端：`src/` 内有 `BaseClient`、`ClientCredits`、`ClientList`、`SharedFileList`（`configure.ac` 的 `AC_CONFIG_SRCDIR([src/SharedFileList.h])`）、`ChatWnd`、`PPgNotify` 等；`README` 说明 4662/TCP、4672/UDP 端口与 server.met |
| 加密 / 安全 | `src/ClientCredits.cpp`：`#include <cryptopp/config.h> <cryptopp/osrng.h> <cryptopp/base64.h> <cryptopp/files.h> <cryptopp/sha.h>`；`src/CryptoXMpp.{cpp,h}`；`ChangeLog` 1.8.2c 条：「No further need to install libcryptopp for xmule (all needed functionality is integrated now)」「Additional Secuident-Security (new cryptkey generation on every xmule-start if wanted)」 |
| 本地 | `blind-scan/batch/xmule/xmule-1.9.5/`；指标 `xmule.metrics.src.json`（仅 `src/`）、`xmule.metrics.json`（整树） |

### 2.2 Amaya 9.4 — C++ / wxWidgets / Web 编辑器与 HTTP 客户端（W3C·INRIA）

| 项 | 内容 |
|---|---|
| 项目 | **Amaya**（W3C/INRIA 的 Web 浏览器 + 编辑器；本项目同时含 Thot 库） |
| 上游版本 | `9.4`（tarball 名与归档索引 `amaya_9.4.orig.tar.gz`；包内 `Amaya/amaya_wx.spec` 的 `%define version 9.3` 是**过期残留**，不能当版本依据，特此标注） |
| 版本日期 | Debian 归档池时间戳 **2006-03-03**（`20060303T000000Z`）；`Amaya/amaya/COPYRIGHT` 记 **Copyright © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio)**；`Amaya/thotlib/internals/h/constpiv.h` 记 `(c) COPYRIGHT INRIA, 1996-2005` |
| 下载 URL（实测 200） | `https://snapshot.debian.org/archive/debian/20060303T000000Z/pool/main/a/amaya/amaya_9.4.orig.tar.gz` |
| 归档页面 | `https://snapshot.debian.org/package/amaya/9.4-1/`（留档 `meta/page-amaya_9.4-1.html`） |
| 许可证 | **W3C IPR Software Notice**：`Amaya/amaya/COPYRIGHT` 开头 "W3C IPR SOFTWARE NOTICE / Copyright © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio), All Rights Reserved / http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231"；`Amaya/README.wx` 明写 "Amaya is covered by the W3C and INRIA Copyright Statements. Please read the COPYRIGHT files in sub-directories."（同目录另有 `Amaya/batch/COPYRIGHT`、`Amaya/pluginlib/COPYRIGHT`；随包第三方有 `libwww/LICENSE.html`、`redland/COPYING`(LGPL)、`Mesa`、`freetype`） |
| 作者 provenance | `Amaya/configure.in` 首部逐字：「Autoconf script for Amaya and Thot. / **Daniel Veillard and Irene Vatton, 1997**」；包内 `Amaya/README.amaya`、`Amaya/README.wx` 给出的官方反馈渠道为 `www-amaya@w3.org` 与 `http://lists.w3.org/Archives/Public/www-amaya/`；`README.wx` 记 "The first version of this testbed was released in **April 1996**" |
| wxWidgets 证据 | **随包自带完整的 wxWidgets 2.6.2**（`wxWidgets/include/wx/version.h`：`wxMAJOR_VERSION 2` / `wxMINOR_VERSION 6` / `wxRELEASE_NUMBER 2`；该目录 **57 MB**）；`Amaya/README.wx`（"Amaya wxWidgets" 编译说明）、`Amaya/WindowsWX/`、`Amaya/amaya_wx.spec`、`Amaya/amaya/wxdialogapi.c`、`Amaya/amaya/wxdialog/`、`Amaya/doc/WX/` |
| 网络 | Web 浏览器/编辑器：包内含 `Amaya/libwww/`（libwww HTTP 栈）、`Amaya/davlib/`（WebDAV）、`Amaya/annotlib/`（注释服务）；`configure.in` 引用 redland（RDF）等 |
| 加密 | 无 OpenSSL 使用（`openssl` 标记 0）；网络侧以 HTTP/WebDAV 为主 |
| 本地 | `blind-scan/batch/amaya/amaya-9.4/`（137 MB；`Amaya/` 子树 1,092 个 C/C++/头文件、596,495 行）；指标 `amaya.metrics.json` |

### 2.3 BOINC 5.4.11 — C++ / wxWidgets(GUI) / 分布式计算网络 / RSA 加密

| 项 | 内容 |
|---|---|
| 项目 | **BOINC**（Berkeley Open Infrastructure for Network Computing） |
| 上游版本 | `5.4.11`（`version.h`：`BOINC_MAJOR_VERSION 5` / `MINOR 4` / `RELEASE 11` / `BOINC_VERSION_STRING "5.4.11"`） |
| 版本日期 | Debian 归档池时间戳 **2006-08-29**（`20060829T000000Z`）；`checkin_notes` 末条为 **"Rom 4 Jan 2006"**，`checkin_notes*` 文件 mtime 到 2006-08-03（与 8 月打包一致）。上游正式发布日期 tarball 内**无直接记载**，见 §5 边界 |
| 下载 URL（实测 200） | `https://snapshot.debian.org/archive/debian/20060829T000000Z/pool/main/b/boinc/boinc_5.4.11.orig.tar.gz` |
| 归档页面 | `https://snapshot.debian.org/package/boinc/5.4.11-1/`（留档 `meta/page-boinc_5.4.11-1.html`） |
| 许可证 | **LGPL v2.1 或更高**：几乎所有源码头逐字写 "Copyright (C) 2005 University of California … GNU Lesser General Public License … either version 2.1 of the License, or (at your option) any later version"（抽查 `sched/main.h`、`clientgui/MainFrame.cpp`、`lib/crypt.C`、`sched/validate_util.h` 均一致）；随包第三方 `zip/zip/LICENSE`、`zip/unzip/LICENSE` 另行声明 |
| 作者 provenance | 源码头：`// Berkeley Open Infrastructure for Network Computing / http://boinc.berkeley.edu / Copyright (C) 2005 University of California`；`checkin_notes*` 是逐条带作者名与日期的提交记录（如末条 `Rom 4 Jan 2006`、部分文件头带 `// Author: Christian Soettrup`）。**本文件不据此做任何身份推断** |
| wxWidgets 证据 | `clientgui/` 即以 wxWidgets 2.6 构建的 manager：`configure.ac` 第 463 行起 `dnl ---------- wxWidgets ----------` + `AM_PATH_WXCONFIG([2.6.0], …)`；源文件 `clientgui/stdwx.cpp`、`MainFrame.cpp`、`wizardex.cpp`、`hyperlink.cpp`、`msw/taskbarex.cpp`、`_wx_intellisense.h`；静态链接列表含 `wx*` |
| 网络 / 分布式 | 客户端-调度服务器架构：`client/`、`clientgui/`、`sched/`、`api/`、`lib/`；`checkin_notes` 记录 RPC 与调度逻辑；客户端通过 HTTP 与调度器通信 |
| 加密 | `lib/crypt.C`、`lib/crypt.h`、`lib/crypt_prog.C`（签名/验签工具）、`lib/base64.C`、随包 `RSAEuro/`（RSA 实现） |
| 本地 | `blind-scan/batch/boinc/boinc-5.4.11.orig/`（21 MB；538 个 C/C++/头文件、174,308 行）；指标 `boinc.metrics.json` |

---

## 3. 三个新项目的作者 provenance 原文摘录（逐字，便于复核）

- **xMule**：`AUTHORS`
  > `xMule's Maintainers: Ted R. Smith (HopeSeekr, Un-Thesis) / Avi Vahl (Avi)`
  > `Some parts of the code may have been taken from other projects including: eMule - http://www.emule-project.net / aMule - http://www.amule.org / lMule - http://lmule.sf.net`
  源码头：`Copyright (c) 2004 Theodore R. Smith (hopeseekr@xmule.ws / http://www.xmule.ws/)` + `DSA-1024 Fingerprint: 10A0 6372 9092 85A2 BB7F 907B CB8B 654B E33B F1ED` + `Copyright (C)2002 Merkur ( merkur-@users.sourceforge.net / http://www.emule-project.net )`
- **Amaya**：`Amaya/configure.in`：`Autoconf script for Amaya and Thot. / Daniel Veillard and Irene Vatton, 1997`；`Amaya/amaya/COPYRIGHT`：`Copyright © 1995-2006 INRIA and W3C (MIT, ERCIM, Keio)`
- **BOINC**：`// Berkeley Open Infrastructure for Network Computing / http://boinc.berkeley.edu / Copyright (C) 2005 University of California`

> 这些是**项目内自述的作者/维护者事实**，只用于「源码 provenance 可核查」，不作为任何身份线索使用。

---

## 4. 代码画像对比（`blind-scan/code_fingerprint.py` 可复算）

指标脚本：`blind-scan/code_fingerprint.py <root> --out <json>`；下表为脚本实际输出（`if_inner_space` = `if (` 后带空格，`if_inner_nospace` = `if(`）。

| 项目（版本） | 文件 | 行 | tab 行 | 4 空格行 | `if (` / `if(` | `) {` / `)\n{` | `//` / `/*` | `C*` 前缀类 | `bool f*` | NULL | wx | openssl | STL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **xMule 1.9.5**（`src/`） | 219 | 107,675 | 10,954 | 31,442 | **23 / 5,045** | 7,940 / 6,984 | 15,614 / 1,361 | 300 | 0 | 1,191 | 9,666 | 1 | 916 |
| **Amaya 9.4**（`Amaya/` 子树） | 1,092 | 596,495 | 70,906 | 42,556 | **341 / 37,714** | 30,133 / 27,656 | 4,888 / 65,247 | 5* | 0 | 17,488 | 6,581 | 0 | 4,086 |
| **BOINC 5.4.11**（整树） | 538 | 174,308 | 8,186 | 39,702 | **397 / 10,388** | 11,311 / 1,893 | 21,796 / 11,609 | 110 | 0 | 2,710 | 7,703 | 14 | 1,861 |
| aMule 2.1.3（第一批） | 371 | 173,650 | 88,169 | 8,843 | 2,373 / 5,343 | 13,026 / 4,867 | 33,151 / 3,953 | 676 | 0 | 1,523 | 20,029 | 8 | 2,032 |
| FileZilla 3.0.0~beta2（第一批） | 227 | 88,762 | 46,768 | 12,084 | 334 / 6,110 | 6,568 / 4,434 | 1,755 / 3,179 | 201 | 0 | 1,056 | 4,860 | 38 | 925 |
| Difro 1.0（第一批） | 10 | 1,056 | 333 | 77 | 0 / 28 | 31 / 30 | 39 / 15 | 0 | 0 | 2 | 260 | 0 | 3 |
| **对照画像（目标样本 v0.1）** | 26 | 19,846 | **0** | 主导 | **主导带空格** | 少见 / 常见 | 绝对主力 | **76** | **139** | 使用 | 3,671 | 133 | 355 |

\* Amaya 的 `C*` 前缀类计数来自宏文本（`c_prefix_names` = `["CLASS","CLASS1"]`），属噪声，不应视为该类命名风格。另：Amaya 指标覆盖 `Amaya/` 子树，其中含随包 `libjpeg`、`libpng`、`thotlib`、`libwww` 等第三方/旧库代码，**混合度最高**，解释力最弱；xMule 与 BOINC 的 `src/`/整树输出都另存两份（见 §6）以便换口径复算。

**盲筛观察（只陈述指标，不下身份结论）**
- 三个新项目在最具辨别力的三条轴上**同时与对照画像冲突**：`if(` 不带空格占绝对多数（xMule 5,045:23、BOINC 10,388:397、Amaya 37,714:341）——对照画像恰好相反；`bool f*` 三个都是 **0**；tab 缩进行大量存在（对照画像 tab 行 = 0）。
- 唯一局部相似项是 **C 前缀类**：xMule 300、BOINC 110、aMule 676、FileZilla 201 都成立（对照 76），可见这是 2000 年代 C++/wxWidgets 圈很常见的命名习惯，**不是稀有特征**，不足以支撑任何排他性推断。
- wxWidgets 引用量高（xMule 9,666 / aMule 20,029 / BOINC 7,703 / Amaya 6,581），只证明技术路线一致，不证明作者关系。
- 加密依赖不同源：xMule 用随包 **Crypto++**（openssl 标记仅 1），BOINC 有 `lib/crypt.C` + RSAEuro（openssl 14），aMule/FileZilla 才有 OpenSSL 引用（8 / 38）；三者都与对照画像的 OpenSSL 133 处不同量级。

---

## 5. 边界与未验证项（勿当已确认事实）

| # | 事项 | 状态 | 已确认到哪一步 |
|---|---|---|---|
| U1 | xMule / Amaya / BOINC 的**上游正式发布日期** | ⚠️ 部分验证 | 只有 tarball 内可核日期：xMule `ChangeLog-UNSTABLE` 记 **2005-01-06**（较硬）；Amaya 只有 `COPYRIGHT` 的年份区间 1995-2006 / INRIA 1996-2005；BOINC 只有 `checkin_notes` 末条 2006-01-04 与文件 mtime 2006-08-03。Debian 归档池时间戳（2005-03-12 / 2006-03-03 / 2006-08-29）是**打包时间**，不等于上游发布日 |
| U2 | Amaya 9.4 的准确版本号来源 | ⚠️ 部分验证 | 依据归档索引文件名 `amaya_9.4.orig.tar.gz` 与 `mr`/`srcfiles` 元数据；包内 `amaya_wx.spec` 写 `%define version 9.3`（过期），**不能**当 9.4 的包内证据 |
| U3 | BOINC 5.4.11 的许可证是否整包统一 | ⚠️ 部分验证 | 抽查的 4 个不同子树文件（`sched/`、`clientgui/`、`lib/`）头均为 LGPL 2.1+；未逐文件穷举；随包 `zip/`、`RSAEuro/` 等第三方另有自有许可 |
| U4 | Amaya `Amaya/` 子树的画像混合度 | ⚠️ 已知偏差 | 含随包 libjpeg/libpng/thotlib/libwww 等，指标非纯 Amaya 应用代码 |
| U5 | 本轮为 2008 年前设定的**硬边界** | ✅ 已遵守 | 取的全是 2005–2006 年归档包；第一批的 aMule 2.2.1（2008）已被第一批单独放 `_out-of-window-2008/`，本文件**未**使用 |
| U6 | SourceForge / Wayback / SWH 侧的独立第二来源交叉验证 | ❌ 未完成 | 本轮 sourceforge 403、wayback 403/000、SWH 时好时坏；三个包目前**只有 Debian 快照一个来源**（第一批的 aMule/FileZilla 有双来源）。补法：待当日网络恢复后用 `https://sourceforge.net/projects/xmule/files/`（上游 `xmule.ws` 已不可用）或 SWH 的 `swh:1:cnt:` 做逐文件树摘要比对 |

**未能进入本批的候选（供下一轮）**：TortoiseCVS、WinPT（wxWindows + GnuPG 前端）、wxDownloadFast、HydraNode、TrueCrypt 4.x、Crypto++ 5.x、BOINC 5.10.x/6.2.x、FileZilla 3.0.x 后续版本 —— 原因：本机对 `sourceforge.net` 全站 403、`web.archive.org` 403/000、`snapshot.debian.org` 上 `winpt`/`cryptopp`/`truecrypt`/`hydranode`/`wxdownloadfast` 均 404（不在 Debian 主档），需换出口网络或改走 SWH。

---

## 6. 可复算文件

新增（本批）：
- `batch-source-projects.md`（本文件）
- `blind-scan/batch/xmule_1.9.5.orig.tar.gz` + `blind-scan/batch/xmule/xmule-1.9.5/`
- `blind-scan/batch/amaya_9.4.orig.tar.gz` + `blind-scan/batch/amaya/amaya-9.4/`
- `blind-scan/batch/boinc_5.4.11.orig.tar.gz` + `blind-scan/batch/boinc/boinc-5.4.11.orig/`
- `blind-scan/batch/SHA256SUMS-xmule-amaya-boinc-2006`
- `blind-scan/batch/xmule.metrics.json`、`xmule.metrics.src.json`、`amaya.metrics.json`、`boinc.metrics.json`
- `blind-scan/batch/meta/`：`sget.sh`、`snapmeta.sh`、`get3.sh`、`mr-*.json`、`srcfiles-*.json`、`page-*.html`（原始归档响应，含日期与路径证据）

第一批（已存在，本文件仅引用）：
- `blind-scan/batch/PROVENANCE-filezilla-amule-2008.md`、`manifest.json`、`SHA256SUMS-filezilla-amule-2008`
- `blind-scan/batch/aMule-2.1.3/`、`filezilla-3.0.0~beta2/`、`amule/`、`filezilla/`、`amule-upstream/`、`_out-of-window-2008/`
- `blind-scan/difro/`（`wxDifro-src-1.0.zip` + `metrics.json`）
- 画像脚本：`blind-scan/code_fingerprint.py`

---

*本文件仅记录项目与源码层事实（可达性、版本日期、URL、许可证、作者 provenance、可复算指标）。不做任何身份归因，不把任何项目作者列为候选人；所有「未验证 / 部分验证」项已在 §5 明确标注。*
