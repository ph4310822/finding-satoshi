# Ian Clarke / Freenet 复核

## 结论

Freenet 是强匿名 P2P 协议经验，但其 Java 代码、爱尔兰/欧洲背景和复杂团队开发模式与 Bitcoin v0.1 画像不合。它不进入代码候选。

## 样本

使用 [freenet/fred](https://github.com/freenet/fred)：1,364 个 Java 文件、约 284,003 行。当前仓库远晚于 2000 年原始 Freenet，统计仅作风格参考。

## 特征

- tab 开头约 181,978 行，4 空格约 50,979 行，tab 占主导。
- `if (` 18,364，`if(` 14,414，括号习惯不统一。
- `//` 13,191，`/*` 8,371；Java 类约 1,846 个。
- 无 C++ 指针、C 前缀、NULL、匈牙利变量等可比指标。

## 画像对照

Freenet/匿名路由经验强；Ian Clarke 生年约 1977，但爱尔兰/英国与 Java 栈不合。**P2P 强，代码平台硬冲突，时区冲突。**