# Rohrer 早期 P2P 文件隔离复核

从 minorGems 中单独抽取 `network/p2pParts/` 与 `protocol/p2p/` 的 14 个 C++/头文件、1,309 行，作为 MUTE/Konspire2b 相关小样本。

- 4 空格 100%，tab 0；这一项与 Bitcoin 一致。
- 但 `if(x)` 100%，Bitcoin 是 `if (x)`。
- 14 个文件中 Allman 花括号 0，K&R 同行花括号 97 次。
- 指针类型侧 0%，全部为 `Type *p`。
- C 前缀类 0；匈牙利变量/`f` 布尔也没有。
- 注释样本较小，`//` 73、`/*` 47。

这说明 Rohrer 在早期 P2P 子项目中并没有转成 Bitcoin 风格；其代码冲突不是后来游戏代码演化造成的，而是 2003 年前后已经存在的个人习惯。Rohrer 的画像优势仍在 wxWidgets、年龄、北美、匿名 P2P 和文字双空格，但代码轴应继续一票否决。