# Spencer Kimball / gnubile 复核

## 身份与年代

[Spencer Kimball 资料](https://en.m.wikipedia.org/wiki/Spencer_Kimball_(computer_programmer))记录：

- 1974 年出生；
- UC Berkeley 计算机科学背景；
- 与 Gene Kan 一起开发 Gnutella 网络的开源 Unix/Linux 客户端 `gnubile`；
- 1995 年与 Peter Mattis 共同开发 GIMP；
- 2002 年进入 Google，后参与分布式存储系统。

Kimball 因此有真实的早期 P2P 和分布式系统经历，年龄也落在画像中心窗口。

## 代码代理

`gnubile` 原始源码本轮没有取得。Kimball 的另一项早期可归属开源项目是 GIMP，但当前仓库已经是现代版本，不能等同于 1995–2000 年代码。作为粗略技术传统代理，当前 GIMP 仓库统计为：

- 3,492 个 C/C++ 文件、约 1,062,827 行；
- 4 空格 99.3%、tab 0.7%；
- `if (x)` 98.9%；
- Allman 53.8%；
- `//` 3,874，`/*` 37,172；
- 指针类型侧只有 1.1%，几乎全部为 `Type *p`；
- C 前缀类名 0；
- `NULL` 47,007；
- 匈牙利命名、`m_`、`bool fFoo` 极少。

这个样本在 4 空格、`if (x)`、Allman、NULL 上接近 Bitcoin，但指针绑定、C 前缀、注释方向和项目语言传统明显不同。由于 GIMP 是多人长期项目，只能作为弱代理，不能作为 Kimball 个人指纹。

## 画像对照

| 维度 | 结果 | 判断 |
|---|---|---|
| P2P 经验 | gnubile 共同开发者 | 强匹配 |
| 分布式系统 | 后来参与 Google 分布式存储 | 强匹配 |
| 生年 | 1974 | 强匹配 |
| 地点 | 美国 Berkeley，后 Silicon Valley/New York | 北美匹配 |
| 语言/平台 | Unix/Linux、GIMP；非 Windows GUI | **与 Bitcoin 平台冲突** |
| 低曝光 | 早期技术圈低曝光，后来创业者/CEO | 部分匹配 |
| 代码 | gnubile 未取得；GIMP 代理局部接近 | 不足 |

## 结论

Kimball 是年龄、北美、早期 P2P 和分布式系统经验都很吻合的候选，但 Unix/Linux 和 GNU 图形软件背景与 Bitcoin v0.1 的 wxWidgets/Win32 方向冲突。保留为“经历画像强、平台代码弱”的对照候选。