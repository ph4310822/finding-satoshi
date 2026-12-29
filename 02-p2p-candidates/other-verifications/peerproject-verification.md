# PeerProject Windows C++ 对照复核

## 结论

PeerProject 不是单一早期候选人的源码，而是 Shareaza/Gnutella/eDonkey 生态的后续 Windows C++ 代码家族。它显示了与 Bitcoin v0.1 共享的部分 Windows C++ 传统（C 前缀类、匈牙利命名、`m_`、`NULL`、`//`），但 tab、`BOOL bFoo`、MFC/大型 GUI 工程习惯明显不同。

## 样本

公开 PeerProject 仓库，1,558 个 C/C++ 文件、528,015 行代码。

## 统计

- tab 81.0%，4 空格 19.0%。
- `if ( x )` 58.4%，`if (x)` 17.4%，与 Bitcoin 相反。
- Allman 48.1%，接近但略低。
- `//` 171,330，`/*` 25,160。
- `BOOL bFoo` 2,381；C 前缀类 792；`m_` 146.2/千行；匈牙利前缀高；`NULL` 13,981。
- 指针类型侧 54.7%，比许多 MFC 项目接近 Bitcoin，但仍不如 Bitcoin 的约 91%。

## 解释

这类 Windows P2P 项目能解释 Bitcoin v0.1 的 C 前缀/匈牙利/`m_`/`NULL` 传统，但 Bitcoin 的 4 空格、`if (x)`、无 tab、`bool fFoo` 和手写轻量 GUI 仍然更独特。PeerProject 不能归给 Stokes、Gnucleus 或某个单独作者，故只做代码生态对照。
