# Tier A #1 复核：Jason Rohrer（MUTE）

**结论先说**：**画像层面匹配度极高，代码指纹层面严重不匹配。** 他在 12 项代码特征里只有 2–3 项与 Bitcoin v0.1 相符，8–9 项明确冲突。文字层面反而相当接近。

## 1. 取样说明

MUTE 的官方 tar 包这次拿不到：SourceForge（含所有镜像域）、OSDN、Gentoo distfiles、FreeBSD distcache 全部 403/404，Wayback 只存下了下载页没存下文件本体。

**替代样本**：Rohrer 自己的跨平台库 **minorGems**（`github.com/jasonrohrer/minorGems`）——MUTE 的网络/协议代码就在里面（`network/p2pParts/`、`protocol/p2p/`，文件头写明 2003–2008 年改动记录，且注明"Copied from the konspire2b project"）。

- 全部：637 文件 / 118,040 行
- **只取文件头最早日期 ≤ 2008 的**：**485 文件 / 87,755 代码行**（下表的数字用的是这份"2008 年前子集"）

## 2. 代码指纹对照（同一套脚本）

| 特征 | Bitcoin v0.1.0 | Rohrer（≤2008 子集） | 判定 |
|---|---|---|---|
| 缩进 | 4 空格 **100%**，tab 0 | **tab 42.5%** / 4 空格 57.5% | ✗ 混用 tab |
| `if` 写法 | `if (x)` **100%** | **`if(x)` 85.8%**（无空格） | ✗ 相反习惯 |
| 括号内留空格 | 11 处 | 4,122 处 | ✗ |
| 花括号 | 函数 Allman（整体 55% 行首 `{`） | **K&R 同行 71.6%**（函数也是同行 `{`） | ✗ |
| 注释 | `//` 4,145 vs `/*` **25** | `//` 7,942 vs **`/*` 6,020**（每个文件带 "Modification History" 块） | ✗ |
| 匈牙利前缀 | n=118 / str=29 / psz=9.7（每千行） | **n=1.0 / str=0 / psz=0** | ✗ |
| C 前缀类名 | **76 个**（CBlock、CTransaction…） | **1 个**（COMPort） | ✗ |
| 布尔前缀 | `bool fFoo` **139** | **0**（Rohrer 用 `char` 当布尔） | ✗ |
| `m_` 成员前缀 | 95.5/千行 | **0**（他写 `mAddress`，不带下划线） | ✗ |
| 指针星号 | 贴类型 `Type* p` **91%** | **贴变量 `Type *p` 88%** | ✗ 完全相反 |
| 空指针 | `NULL` 446，`nullptr` 0 | `NULL` 1,590，`nullptr` 0 | ✓ |
| 方法命名 | `GetHeight()`（PascalCase） | `isLookupDone()`、`copy()`（camelCase） | ✗ |

补充：他的文件头是逐条的 `Modification History` 变更日志（"2003-August-7 Jason Rohrer / Created."），Bitcoin v0.1 完全没有这种习惯。

## 3. 文字指纹对照（他的协议文档）

样本：minorGems 里 `protocol/p2p/`（含《Generic peer-to-peer protocol notes》2001 LaTeX）+ `doc/`，共 3,547 词。

| 特征 | Satoshi | Rohrer | 判定 |
|---|---|---|---|
| 句号后双空格 | 96.1% | **88.7%** | ✓ 很接近 |
| `peer-to-peer` 连字符 | 6 次 / 不连字符 0 | **4 次 / 0** | ✓ |
| 缩写密度 | 邮件 19/千词，白皮书 0 | 技术文档 2.5/千词 | ~ 同属正式语域 |
| 英式拼写 | neighbour / colour（代码里） | 0 | ~ |
| e-mail | 4 次 | 无样本 | — |

## 4. 画像其余各轴（回顾）

| 轴 | Rohrer | 判定 |
|---|---|---|
| 生年 | **1977-11-14** | ✓ 在窗口内（偏上沿） |
| 时区 | 2004 美东 Potsdam NY → 2008 新墨西哥（UTC-7） | ✓ 美洲 |
| 平台 | **C++ + wxWidgets**（MUTE 的 GUI 就是 wxWidgets），MinGW/CodeWarrior | ✓ 教科书级吻合 |
| P2P 经验 | Konspire2b(2002)、MUTE(2003)、Ants；**2001 年就在写 P2P 协议笔记** | ✓ |
| 密码学 | 2001 年写过 **HardEncrypt**（加密工具）；MUTE 自带匿名路由与加密层 | ✓ |
| 曝光度 | 2008 年前几乎无人知（2007 后因独立游戏才知名） | ✓ |
| 独立开发 | 全部单人，公有领域发布 | ✓ |

## 5. 判断

- **画像七轴过六轴**，其中"wxWidgets + C++ + 生年 + 美洲时区 + 匿名 P2P + 密码学素养"几乎逐条命中，是迄今最贴合的一位。
- 但**代码指纹把他挡在门外**：缩进混 tab、`if(x)` 无空格、K&R 同行花括号、大块 `/* */` 变更日志、无匈牙利命名、无 C 前缀类名、布尔不用 `f`、指针星号贴变量。这些不是"编辑器设置能改"的项——**命名与括号文化是习惯级别的**。
- 这恰好反过来验证了画像里最硬的部分：**Bitcoin v0.1 那种"全 Allman + `if (x)` + C 前缀 + 匈牙利 + 指针星号贴类型 + 纯 `//` 注释"的组合，在 Windows C++ 开发者里是少数派**；Rohrer 这种"类 Unix 个人风格 C++"反而是更典型的手写派。所以下一步筛人时，**代码指纹仍然是一票否决项**，画像只用来圈人。

## 6. 下一步建议

1. 用同样方法跑 **Falco**（BearShare 闭源 → 只能用 DSPFilters 音频库代偿，代表性弱）与 **Gnucleus（"Swabby"）**（Windows C++，需确认是否 WTL 非 MFC，若是则吻合度高于 Rohrer）。
2. 生年/时区已确的 Tier A 里，剩下能测代码的其实只有 Gnucleus、WASTE（Frankel）、以及若干化名者的项目。
3. 若所有可得源码的候选都在代码轴上失败，说明目标更可能是**没有留下开源代码的人**——那时评估路径要转向"归档考古 + 文本指纹"，而不是代码指纹。
