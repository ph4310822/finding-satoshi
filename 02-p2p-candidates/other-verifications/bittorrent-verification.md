# Bram Cohen / BitTorrent 代码与画像复核

## 结论

Bram Cohen 是早期 P2P 经验最强的候选之一，但 BitTorrent 的技术路线与 Bitcoin v0.1 明显不同：**Python，而不是 Windows C++/wxWidgets/Win32**。因此平台代码画像基本否决；这里只能作为 P2P 协议经验和算法思想的对照。

## 样本

使用 BitTorrent 早期 Python 代码镜像 `mbologna/BitFountain`（107 个 `.py` 文件、约 23,252 行、约 101,004 词）。样本包含 BitTorrent/Tracker/Downloader 等核心模块，并可检索到 Bram Cohen 的 `Written by Bram Cohen` 文件头。它不是原始 2001 年提交的完整快照，因此只作风格代表样本。

## 代码与文字特征

- Python 代码使用**空格缩进**，没有 tab；但这不能与 C++ 的 4 空格指标直接等价。
- `if (` 约 48 次，`if(` 仅 1 次；说明他偏好关键字和左括号之间留空格，这一点与 Satoshi 的 `if (x)` 表面一致。
- 没有 C++ 的 C 前缀类、匈牙利变量、指针星号、`NULL`、`f` 布尔前缀等可比指标。
- Python 的函数多为小写命名，和 Bitcoin v0.1 的 PascalCase 方法/`C` 前缀类型不同。
- 样本文档/注释中的句号后双空格数量为 399，但这是代码文件注释混合样本，不能直接当作自然语言指纹。

## 画像对照

| 轴 | Bram Cohen | 判断 |
|---|---|---|
| P2P 经验 | BitTorrent(2001)、Mojo Nation | ✓ 极强 |
| 生年 | 1975-10-12 | ✓ |
| 地点 | 美国 | ✓ 大方向 |
| 平台 | **Python/Unix** | **✗ 与 Windows C++ 硬冲突** |
| 密码学 | 有协议/分布式系统素养，但不是强密码朋克代码型 | 中 |
| 曝光度 | 很高 | ✗ 低曝光画像 |

## 评级

**P2P 经验：极强；生年/北美：符合；代码平台：强冲突；低曝光：冲突。**

BitTorrent 不能解释 Bitcoin v0.1 的 wxWidgets、Win32、C++98、匈牙利命名和 C 前缀类名组合，因此不进入代码匹配候选。
