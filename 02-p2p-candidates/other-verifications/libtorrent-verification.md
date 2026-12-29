# Arvid Norberg / libtorrent 代码指纹复核

## 结论

libtorrent 是 C++ P2P 网络核心，代码骨架与 Bitcoin v0.1 有若干惊人重合：4 空格统计受 tab 主导但 `if (x)` 99.7%、Allman 54.4%、指针类型侧 88.1%、`m_` 82.6/千行。然而它是现代 C++/Boost 风格，使用 `nullptr`、大量 `using namespace`，且作者瑞典背景使时区不合。它不是 Satoshi 候选，但证明这些局部 C++ 习惯在 P2P 网络库中并不罕见。

## 样本

公开 [arvidn/libtorrent](https://github.com/arvidn/libtorrent)：813 个 C/C++ 文件、247,659 行。当前代码远晚于 2003 年初始版本，不能直接归因于早期作者，但可作代码家族参考。

## 统计

| 特征 | Bitcoin v0.1 | libtorrent | 判断 |
|---|---:|---:|---|
| `if (x)` | 约 100% | **99.7%** | ✓ |
| Allman 花括号 | 约 55% | **54.4%** | ✓ |
| 指针 `Type* p` | 约 91% | **88.1%** | ✓ |
| `m_` | 95.5/千行 | 82.6/千行 | ✓ 接近 |
| 缩进 | 4 空格无 tab | tab 97.7% | ✗ |
| 注释 | `//` 主导 | `//` 36,612 | ✓ |
| C 前缀类 | 76 | 1 | ✗ |
| `NULL`/`nullptr` | 446/0 | 4/**1,802** | ✗ |
| `bool fFoo` | 139 | 0 | ✗ |

## 画像对照

P2P/C++/网络核心很强；但现代 Boost/C++11 习惯、瑞典时区、作者公开度和没有 Windows GUI 代码，使它不进入目标候选。