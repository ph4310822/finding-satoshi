# 2008 年前 C++/wxWidgets 项目代码盲筛：第一批源码

> 本轮严格按修正后的方向执行：不以 `Satoshi`、`Nakamoto`、`Bitcoin` 作为召回词；先按历史技术栈枚举源码，再用 Satoshi v0.1 代码画像做统一指标筛选。

## 1. 本轮样本

| 项目 | 版本/日期 | 来源 | 规模 |
|---|---|---|---:|
| Difro / wxDifro | 1.0，2002-11-10 | SourceForge 历史文件条目；实际下载 | 10 文件 / 1,056 行 |
| aMule | 2.1.3，原始包日期 2006-06-27；Debian snapshot 2007-06-15 | Debian Snapshot | 371 文件 / 173,650 行 |
| FileZilla | 3.0.0 beta2，Debian snapshot 2007-07-23 | Debian Snapshot | 227 文件 / 88,762 行 |

源码产物在 `blind-scan/batch/`；下载包 SHA-256：

- Difro：`b0d67d77ad2c90f6e4683516a634c8a6a6eeefb864ea1b6e25eff57c386281a0`
- aMule：`088a1b3dbd4f51f09e2995d5d4f48c22ea25e555b483b40403e604b45e6074d0`
- FileZilla：`9c8e988825c7f5d265231ad5d679604c561a6ddbb36aa7b9cb5a024f08439ba9`

## 2. 代码画像指标

| 指标 | Satoshi v0.1 | Difro | aMule 2.1.3 | FileZilla 3.0 beta2 |
|---|---:|---:|---:|---:|
| tab 行占比 | 0% | 333/1056 = **31.5%** | 88169/173650 = **50.8%** | 46768/88762 = **52.7%** |
| 4 空格行占比 | 主导 | 77/1056 = 7.3% | 5.1% | 13.6% |
| `if (x)` | 主导 | 0/28 = **0%** | 2373/7716 = 30.8% | 334/6444 = 5.2% |
| `if(x)` | 少 | 28/28 = **100%** | 5343/7716 = 69.2% | 6110/6444 = 94.8% |
| 同行 `) {` | 少 | 31 | 13026 | 6568 |
| 下一行大括号 | 常见 | 30 | 4867 | 4434 |
| C 前缀类名 | 76 | 0 | 676 | 201 |
| `bool fFoo` | 139 | 0 | 0 | 0 |
| `NULL` | 有 | 2 | 1523 | 1056 |
| `nullptr` | 0 | 0 | 0 | 0 |
| namespace | 0 | 0 | 97 | 0 |
| wxWidgets 标记 | 3671 | 260 | 20029 | 4860 |
| OpenSSL 标记 | 133 | 0 | 8 | 38 |
| STL 容器标记 | 355 | 3 | 2032 | 925 |

扫描器：`blind-scan/code_fingerprint.py`。指标是可复算的启发式统计，不等同于作者级 attribution；大型项目包含多人代码与第三方代码，不能把整个项目指标归给项目负责人。

## 3. 作者 provenance

### 3.1 Difro

源码版权头写明：

```text
Copyright (C) 2001 J.R. Wessels and Jordan Wilberding
```

源码中还出现：

```text
jwessels@cse.unl.edu
reter7@hotmail.com
```

Difro 是 GPL v2 wxWidgets 加密 GUI，但源码实际呈现：tab 很多、全部 `if(x)`、没有 C 前缀类、没有 `f` 前缀布尔、没有 OpenSSL。它命中的是“项目技术类别”，不是 Satoshi 代码风格。

### 3.2 aMule

`docs/AUTHORS` 列出多个维护者和开发者。当前维护者包括 Angel Vidal Veiga、K. B.、Mikkel Schubert 等；项目本身是多人协作的 eDonkey/aMule P2P 客户端。

代码有明显的 C 前缀类、wxWidgets、网络 socket、Kademlia、密码/哈希相关标记，但同时：

- tab 行约 50.8%；
- `if(x)` 约 69.2%；
- `bool fFoo` 为 0；
- namespace 97 次；
- 项目规模和多人 provenance 使整体指标不能归因给一个作者。

因此本轮不把 aMule 负责人或任何开发者列为候选，只把它作为“代码筛选器能否排除大型 P2P 项目”的对照样本。

### 3.3 FileZilla

`AUTHORS` 明确列出：

```text
Project leader:
Tim Kosse <tim.kosse@gmx.de>
```

FileZilla 3.0 beta2 具备一些与画像相交的表面特征：wxWidgets、C 前缀类、OpenSSL 标记、C++98 时代代码。但关键冲突很明确：

- tab 行约 52.7%；
- `if(x)` 约 94.8%；
- `bool fFoo` 为 0；
- 同行大括号较多；
- 它是多人项目，不能把全树风格归因给 Tim Kosse。

所以 FileZilla 也不进入高相似度候选。

## 4. 第一批盲筛排序

按当前画像，第一批结果不是“找到作者”，而是形成排除层：

1. **Difro：最小、单一作者 provenance 最清楚，但代码轴直接冲突。**
2. **FileZilla：wx/C++/OpenSSL/C 前缀类相符若干，但 tab、`if(x)`、无 `f` 布尔、多人代码冲突。**
3. **aMule：P2P/网络/wx/C 前缀类强，但大型多人项目、tab/`if(x)`/namespace 冲突，不能归因个人。**

目前没有项目达到“代码画像高度匹配 + 个人源码 provenance 清晰”两个条件同时成立。

## 5. 方法边界

- 当前扫描器是第一版启发式，尚未对宏展开、生成代码、第三方目录、不同作者的文件级贡献做分离。
- `if` 统计只统计简单正则命中，复杂条件、多行条件会产生漏计。
- 项目级指标不能直接转化为个人指标；下一轮必须进入 commit/版权/文件作者级别。
- 这三项目都不能因为“wxWidgets + P2P/加密”就被提升为 Satoshi 候选。画像中真正强的组合是：**无 tab + `if (x)` + C 前缀类 + f 前缀布尔 + wx/Win32 + 个人源码 provenance**。

## 6. 下一步

继续枚举 SourceForge/SWH/Debian Snapshot 中的早期小型项目，优先：

1. 单人或两人项目；
2. 有完整源码和版权头；
3. wxWidgets/Win32；
4. 网络/密码/分布式领域；
5. 源码规模在几千至几万行，避免大型多人项目稀释个人风格。

对进入下一批的项目做**文件级**而不是项目级评分，并区分：项目负责人、核心作者、第三方代码、生成代码。
