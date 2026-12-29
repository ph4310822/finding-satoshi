# Ian Clarke / Freenet 复核

## 身份与年代

[Ian Clarke 资料](https://en.m.wikipedia.org/wiki/Ian_Clarke_(computer_scientist))记录：

- 1977-02-16 生于爱尔兰 Navan；
- 1999 年开始在伦敦 Logica 任软件开发者；
- 2000 年离开伦敦，之后前往美国加州 Santa Monica；
- Freenet 的原始设计者和 lead developer；
- 2003 年获得 Technology Review Young Innovator。

这确认他在 Bitcoin 之前已经有非常强的匿名/抗审查 P2P 协议经验，并且 2000 年后位于美国西海岸。

## 源码与语言

本轮取得 [Freenet/fred](https://github.com/freenet/fred) 当前仓库：1,364 个 Java 文件、约 282,694 行。它不是 2000 年原始快照，但明确验证了 Freenet 生态的主语言为 Java，而不是 Bitcoin v0.1 的 C++/wxWidgets/Win32。

因此不能把当前 Java 代码直接当作 Clarke 2000 年个人代码风格；不过 Java 平台方向与 Bitcoin 的原生 Windows C++ 画像存在硬冲突。

## 画像对照

| 维度 | 结果 | 判断 |
|---|---|---|
| P2P 经验 | Freenet 原始设计者/lead developer | 强匹配 |
| 协议方向 | 匿名、抗审查、分布式存储 | 密码/协议画像强匹配 |
| 年代 | 1999–2000 已开发 Freenet | 强匹配 |
| 生年 | 1977 | 画像上沿，匹配 |
| 地点 | 爱尔兰出生；2000 后 Santa Monica | 美洲时区部分匹配，但非北美出生 |
| 语言 | Java 生态 | **与 Bitcoin C++ 硬冲突** |
| 低曝光 | 早期技术圈低曝光，后来公开度较高 | 部分匹配 |
| 代码指纹 | 当前 Java；原始代码未做个人风格统计 | 不匹配/不足 |

## 结论

Clarke 是协议经验和密码学/匿名网络方向上很强的历史候选，但 Java/欧洲教育背景/西海岸迁移与 Bitcoin v0.1 的 Windows C++ 代码画像冲突。保留为“协议思想相似、代码平台不匹配”的对照候选。