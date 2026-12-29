# eMule 早期线复核补充

使用了第二个 eMule 源码镜像 `favoritejonny/Emule-Next` 做交叉检查。它不是 2002 年初始 Merkur 快照，且包含大量第三方库/后期代码，因此不能用于精确恢复原作者风格；但项目风格仍显示：

- `if (x)` 96.4%，与 Bitcoin v0.1 接近。
- `//` 与 `/*` 数量接近，不如 Bitcoin 的纯 `//` 极端。
- C 前缀类名 387 个、`NULL` 10,929 个、匈牙利前缀和 `m_` 均大量出现，这些与 Bitcoin 的传统 Windows C++ 习惯有局部重合。
- tab 43.5%，4 空格 56.5%；指针类型侧仅 4.5%，与 Bitcoin 的类型侧指针方向相反。
- `BOOL bFoo` 276 个，Bitcoin 主要是 `bool fFoo`，命名约定冲突。
- Allman 比例 38.4%，低于 Bitcoin v0.1 的约 55%。

**更新结论**：eMule 的“核心 Windows C++ 传统”确实比 Rohrer、GNUnet 等更接近 Bitcoin，但 MFC、tab、`BOOL bFoo`、指针绑定和欧洲时区仍使其不是强候选。后续若取得 2002–2003 Merkur 原始版本，才有必要重新精确评分。