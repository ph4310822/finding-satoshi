# John Marshall / “Swabby” / Gnucleus 复核

## 身份已核实

Gnucleus 论坛历史页 [For Swabby: Question about push routes](https://www.gnutellaforums.com/gnucleus-windows/2866-swabby-question-about-push-routes.html) 直接显示：

- 用户名：`swabby`；
- 头衔：Gnucleus Developer；
- 地点：Boston, MA；
- 回复签名：**John Marshall**；
- 回复内容谈到 GUID、push route、bug 修复和当前 CVS build。

另一条 2002 年的 [Gnucleus 状态页](https://www.gnutellaforums.com/gnucleus-windows/7576-current-status.html?mode=hybrid)同样显示 `swabby` 的头衔和 Boston, MA，并链接到 `c0re.net` 主页。

## GnucDNA 历史源码已取得

GitHub 镜像 [swax/GnucDNA](https://github.com/swax/GnucDNA) 保留了官方 CVS 的历史快照，提交记录显示 2006 年仍使用 `swabby` 身份；源码版权头直接写：

```text
Copyright (C) 2000-2005 John Marshall Group
E-Mail: swabby@c0re.net
```

这把作者归属从论坛签名进一步推进到源码版权和邮箱层面。仓库含 162 个 C/C++ 文件、约 46,260 行，可作为 GnucDNA 代码家族样本；它不是完整的 2001 年 Gnucleus GUI 工程，但已经是 John Marshall Group 署名的可归属源码。

## 统一代码指标

- tab 86.8%，4 空格 13.2%；
- `if(x)` 81.8%，`if (x)` 16.8%；
- Allman 52.3%；
- `//` 4,378，`/*` 2,719；
- `m_` 约 275.6/千行；
- 指针类型侧 64.6%；
- C 前缀类 61；
- `NULL` 582，`nullptr` 0；
- `BOOL bFoo` 4，`bool fFoo` 0。

## 与 Bitcoin v0.1 对照

| 轴 | GnucDNA/Marshall Group | 判断 |
|---|---|---|
| P2P | Gnutella/G2 核心库 | 强匹配 |
| 年代 | 版权 2000–2005；2006 CVS 提交 | 强匹配 |
| 地点 | Boston, MA | UTC-5 强匹配 |
| Windows C++ | C++、WinSock/MFC 传统 | 匹配，但 MFC/wxWidgets冲突 |
| 4 空格/无 tab | tab 86.8% | **强冲突** |
| `if (x)` | 仅 16.8%，`if(x)` 81.8% | **强冲突** |
| Allman | 52.3% | 局部接近 |
| C 前缀/指针/NULL | 部分接近 | 局部匹配 |
| `bool fFoo` | 0 | 冲突 |

## 结论

John Marshall 现在有了**可归属的历史 C++ 源码**，但代码指纹对 Bitcoin v0.1 的否定更明确：大量 tab、`if(x)`、无 `f` 布尔命名，并且原 Gnucleus 工程是 MFC。其 Boston/低曝光/P2P/Windows C++画像仍很强，但代码轴应明确判定为不匹配。