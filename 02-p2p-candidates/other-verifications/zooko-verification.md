# Zooko Wilcox-O'Hearn / Tahoe-LAFS 复核

## 结论

Zooko 的密码朋克、匿名存储和 P2P 经验很强，但可取得的 Tahoe-LAFS 代码是 Python 为主，和 Bitcoin v0.1 的 Windows C++/wxWidgets/Win32 技术栈不匹配。代码样本只能作为“密码协议作者”对照，不能作为直接代码指纹匹配。

## 样本

使用公开 [tahoe-lafs/tahoe-lafs](https://github.com/tahoe-lafs/tahoe-lafs) 仓库：358 个 Python 文件、约 132,322 行。当前仓库包含多年后续代码，不等于 2006 年 Mnet/Tahoe 初始版本。

## Python 样本特征

- 0 个 tab 开头行，4 空格缩进为主。
- `if (` 明确多于 `if(`（51 对 1），与 Satoshi 的括号空格习惯表面一致。
- Python 没有可比的 C++ 类前缀、指针星号、`NULL`、匈牙利变量或 `f` 布尔前缀。
- 代码/注释中的句号后双空格约 5,761 次，但属于代码文档混合统计，不能直接与 Satoshi 的自然语言 corpus 比较。

## 画像对照

| 轴 | Zooko | 判断 |
|---|---|---|
| P2P/匿名系统 | Mojo Nation、Mnet、Tahoe-LAFS | ✓ 强 |
| 密码朋克/密码学 | 很强 | ✓ |
| 生年 | 1974-05-13 | ✓ |
| 北美 | 美国科罗拉多 | ✓ |
| Windows C++ | 主要是 Python/C/Unix | **✗** |
| 公开曝光 | 很高 | ✗ |
| 代码指纹 | 无可比 C++ 样本；Python 不能替代 | 不判定 |

## 评级

**P2P：强；密码学：强；生年/北美：符合；Windows C++：冲突；低曝光：冲突。**

Zooko 保留为密码朋克/P2P 历史对照，不进入当前 Windows C++ 代码匹配榜。
