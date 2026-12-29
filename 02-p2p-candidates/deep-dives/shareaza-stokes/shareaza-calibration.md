# Shareaza 2.0.0.0 代码校准补充

重跑 `/tmp/shareaza200`（SourceForge SVN tag，662 个可识别源码文件、158,591 行）得到：

- tab 95.4%，4 空格 4.6%。
- `if ( x )` 99.7%，而 Bitcoin 是 `if (x)`；这是强冲突。
- Allman 53.8%，接近 Bitcoin。
- `//` 105,310，`/*` 3,130，注释方向接近。
- `BOOL bFoo` 1,504，`bool fFoo` 6；Bitcoin 的 `f` 布尔命名不匹配。
- C 前缀类 390、匈牙利命名和 `m_` 很高、指针类型侧 84.4%、`NULL` 5,918；这些与 Bitcoin 局部接近。

**解释**：Stokes/Shareaza 与 Bitcoin 共享的是 Windows C++ 传统骨架（C 前缀、匈牙利、成员前缀、类型侧指针、NULL、Allman、`//`），但 tab、`if ( x )`、MFC/Boost 和 `BOOL bFoo` 把它们区分开。这个校准进一步支持“核心传统相似、括号/缩进个人习惯有区分力”的判断。