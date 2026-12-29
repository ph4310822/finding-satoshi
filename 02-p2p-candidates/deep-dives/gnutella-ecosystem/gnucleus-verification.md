# Gnucleus / GnucDNA 复核

## 结论

Gnucleus 不能作为代码指纹的正向匹配。能核实的早期 Gnucleus 工程是 **Microsoft Foundation Class Library（MFC）/ Visual C++ AppWizard** 项目；这与 Bitcoin v0.1 的 wxWidgets/Win32、无 MFC 画像冲突。完整 CVS 源码本轮未能下载，因此暂不虚构精确的 12 项统计。

## 已核实资料

- [Gnucleus 官方源码说明](https://www.gnucleus.org/Gnucleus/dev/source.html)：项目使用 SourceForge CVS；源码模块包括 `Gnucleus`、`GnucleusR2`、`GnucleusR3`、`GnucDNA`，编译说明要求打开 `Gnucleus.sln` 使用 Microsoft Visual Studio。
- [GnucDNA 官方源码说明](https://www.gnucleus.org/GnucDNA/docs/source.html)：列出的 CVS 根路径为 `/cvsroot/gnucleus`，网络核心后来从 GnucleusR2 分离为 GnucDNA。
- 旧源码镜像 [Gnucleus_Source](https://www.dssz.com/1647524.html) 的文件目录包含 `Gnucleus.dsp`、`Gnucleus.dsw`、`StdAfx.h`、`MainFrm.h`、`GnucleusDoc.h`、`ChildFrm.h` 等典型 MFC AppWizard 文件。其页面描述直接写明“基于 Gnutella 协议、由 MFC 编写”。
- CSDN 镜像的源码预览保留了 Microsoft AppWizard 原文：`MICROSOFT FOUNDATION CLASS LIBRARY : Gnucleus`、`AppWizard has created this Gnucleus application`，并提到 `MFC42XXX.DLL`。这排除了此前“可能是 WTL、非 MFC”的猜测。
- 官方主页保留联系地址 `swabby@c0re.net`，但本轮没有找到足以证明“Swabby = John Marshall”的一手身份证据；因此作者姓名仍标为**候选归属、待核实**。

## 与画像逐轴对照

| 轴 | Gnucleus | 判断 |
|---|---|---|
| P2P 经验 | Gnutella 客户端；GnucDNA 是独立网络核心 | ✓ |
| Windows 桌面 | 明确是 Visual Studio/Windows 工程 | ✓ |
| C++ | `.dsp/.dsw/.sln`、MFC AppWizard，C++ 项目 | ✓ |
| wxWidgets / 非 MFC | 明确使用 MFC | **✗ 硬冲突** |
| 生年 | 未找到可靠公开资料 | ? |
| 地点/时区 | `swabby@c0re.net` 不能证明地点 | ? |
| 低曝光 | 很低 | ✓ |
| 源码可比对 | CVS 仍有历史指针，但本轮 CVS/WebCVS 被 403，镜像下载需登录 | 部分受限 |

## 代码风格判断

由于完整源码无法取得，本轮只做保守判断：

1. MFC AppWizard 工程通常会带 `StdAfx.h`、`CChildFrame`/`CDocument`/`CView` 结构和资源类，表明它的 GUI/工程骨架与 Bitcoin v0.1 的 wxWidgets/手写 Win32 方向不同。
2. 这不是单纯的库选择差异：Bitcoin v0.1 对 MFC 的静态检索结果为 0；Gnucleus 的旧工程元数据则把 MFC 作为项目基础。
3. 因而即使其网络核心可能存在与 Satoshi 相似的 C++ 细节，也不能把 Gnucleus 标为“非 MFC 的强匹配”。

## 当前评级

**P2P 经验：强；Windows C++：强；低曝光：强；代码画像：弱/冲突；身份、生年、时区：未核实。**