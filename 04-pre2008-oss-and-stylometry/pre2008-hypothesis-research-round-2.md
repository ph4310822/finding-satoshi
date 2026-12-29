# 新假设续研第 2 轮：cypherpunks / hashcash 与文字指纹扫描

> 目标：继续验证「中本聪在 Bitcoin 之前参加过其他开源/密码学项目」这一假设。上一轮已证明代码库不存在“内容+年代+语言”一体化搜索；本轮转向两个可批量获取的历史讨论语料，并核查三个 wxWidgets 项目。
>
> 关联报告：`pre2008-hypothesis-research-round.md`、`pre2008-collab-tooling-archive-map.md`、`code-search-backend-feasibility.md`。

## 0. 本轮结论

1. **cypherpunks 1992–1998 + hashcash 2004–2012 的语料已完整拉取并扫描**：99,426 封邮件、23,423,538 词、9,194 个地址。
2. 文字画像中只有「句号后双空格」有明显判别力；em dash、`I/we` 比例、`e-mail/email` 都不能单独支持作者反查。
3. 与 Satoshi 同一扫描器计算后，双空格率达到 Satoshi 基线（约 97.72%）的地址约占 **1.08%**；在 ≥5,000 词、按显示名合并的 602 人漏斗中，四项文字硬指标同时满足者为 **0**。
4. **1992–1998 cypherpunks 档案中没有 Bitcoin**；`hashcash` 首现 1997-03-28，`b-money` 首现 1998-11-27。`satoshi` 的 5 次命中全部是 `Masatoshi Shima` 相关文本；`nakamoto`、`vistomail`、`gmx.com` 均为 0。
5. 术语参与和文字风格并不重合：Adam Back、Robert Hettinga、Wei Dai、Hal Finney 等在相关术语上很深，但并不同时位于文字风格相似度前列。因此不能用“最像 Satoshi 的文字”直接推出“最可能参与 Bitcoin 前史”。
6. 1999–2003 仍是关键缺口：cypherpunks 可得档案到 1998，Gmane 的 hashcash 只从 2004 开始。这个时间段比本轮已覆盖的 1992–1998 更接近 Bitcoin 开发前夕，应列为下一轮首要目标。

## 1. 语料获取

### 1.1 cypherpunks

来源是 [Famicoman/cypherpunks-mailing-list-archives](https://github.com/Famicoman/cypherpunks-mailing-list-archives) 的 `master/cryptome.org/cyp-YYYY.txt`：

- 1992–1998 共 7 个纯文本文件；每个 HTTP 200；实测 `Content-Length` 与仓库元数据逐文件一致。
- 合计 239,805,120 字节。
- 没有 1991 文件；`cypherpunks.venona.com/date/1991/index.html` 实测 404。
- 实测最早邮件日期为 1992-09-21；1992 年早期月目录仅有极少数邮件，存在档案缺口，但不改变总体统计。

原始语料、HTTP headers、SHA-256 与扫描脚本位于：

`cypherpunks-hashcash-stylometry/`

### 1.2 hashcash

来源是 `news.gmane.io:119` 的 NNTP 组 `gmane.mail.spam.hashcash`：

```text
GROUP gmane.mail.spam.hashcash
211 1013 1 1025 gmane.mail.spam.hashcash
```

逐篇 `ARTICLE` 拉取：**1013/1013 成功，0 失败**，保存为标准 mbox，覆盖 2004-03-04 至 2012-06-17。需要注意：这个 Gmane 组没有 1997–2003 的 hashcash 讨论。

## 2. 文字指纹结果

### 2.1 与 Satoshi 同一扫描器的基线

Satoshi 的 2008 年 metzdowd 邮件样本（15 封、4,275 词）得到：

| 指标 | Satoshi 基线 |
|---|---:|
| 双空格率 | **0.9772** |
| em dash | 0 |
| `e-mail` share | 1.0 |
| 句长 | 19.52 |
| `I_share` | 0.7143 |

### 2.2 全体分布

| 指标 | 结果 |
|---|---|
| em dash | 全语料 0 次，无法区分作者 |
| `I_share` | 人群中位数 0.7143，恰好等于 Satoshi 基线，无法区分 |
| `e-mail/email` | 人群中位数 0.25；只有部分作者始终写 `e-mail`，判别力弱 |
| 双空格 | 全语料基线约 59.35%；约 1.08% 地址达到 Satoshi 的 0.9772 水平，3.36% ≥0.95 |

在 ≥5,000 词并按显示名合并的 602 人漏斗中，四项硬指标逐层筛选为：

```text
602 → 10 → 10 → 1 → 0
```

这说明「多轴文字指纹」可以排除很多人，但本轮没有产生一个同时满足全部条件的作者。

### 2.3 风格与术语是两条不同的轴

接近度前列包括 Michael H. Warfield、Eric S. Johansson、Eric Hollander、Brad Huntting、Lee Tien 等，但前 40 名中只有少数命中过目标术语。

相反，术语参与最深的作者包括：

- Adam Back：hashcash、timestamp、电子现金等术语大量命中；
- Robert Hettinga：电子现金/支付相关术语大量命中；
- Wei Dai：`b-money` 23 次、`timestamp` 43 次；
- Hal Finney：多个相关术语命中。

这些作者没有同时位于文字相似度最高列。**“写得像”与“讨论过相关话题”不能合并为一个分数后直接解释为作者身份。**

## 3. 时间线与名称检索

在 1992–1998 cypherpunks 文件中复核：

| 术语 | 首次命中 |
|---|---|
| `timestamp` | 1992-10-06 |
| `e-cash` | 1992-12-07 |
| `P2P` / `peer-to-peer` | 1993-04-29 |
| `hashcash` | 1997-03-28，Adam Back 公告 |
| `b-money` | 1998-11-27，Wei Dai |
| `Bitcoin` | **0 次**（先前 `bit\s*coin` 误把 “1024-bit coin” 算入，已修正） |
| `satoshi` | 5 次，均为 `Masatoshi Shima` 相关内容 |
| `nakamoto` | 0 |
| `vistomail` | 0 |
| `gmx.com` | 0 |

因此，本轮没有找到 Satoshi 署名、邮箱或笔名痕迹，也没有找到 Bitcoin 这个名称在 1992–1998 cypherpunks 档案中的提前出现。

## 4. 相关人物只做统计，不做身份判断

按地址/显示名聚合时必须谨慎：同一个人会使用多个地址，`Anonymous` 也会被误合并成一个“大作者”。报告中已保留逐地址统计。

实测摘要：

| 人物/地址组 | 词数/邮件量 | 双空格率 | 说明 |
|---|---:|---:|---|
| Adam Back（多个地址） | 约 357,406 词 / 1,058 封 | 0.8895 | 与 Satoshi 的双空格、`e-mail` 两项不同；这里只记录统计 |
| Hal Finney 主地址 | 229,613 词 | 0.9182 | 低于 Satoshi 基线 |
| Wei Dai | — | 0.7833 | `b-money`、timestamp 术语明显 |
| Nick Szabo | — | I_share 0.418 | 不代表任何身份结论 |
| Timothy May | — | 0.3528 | 不代表任何身份结论 |

## 5. 三个 wxWidgets 项目的源码核查

完整证据见 `wxwidgets-three-projects-source-audit.md`（331 行；原始取证在 `wx-three-audit/raw/`）。这一项把上一轮的“新名字”从目录线索推进到源码可得性层：

| 项目 | 2008 年前存在 | 开源/许可 | 源码状态 | 结论边界 |
|---|---|---|---|---|
| **BitWise Chat / IM** | 2002 首发，2004 v1.0 | 专有 EULA，只许可 binary code version | 仅二进制 | 作者/公司为 Kevin Hock、Jon McKenzie、BitWise Communications；没有源码，不进入代码指纹分析 |
| **Shinkuro** | 公司/产品自 2002 起，2004–2008 有连续存档 | 未见开源许可；下载/注册码/出口管制材料指向专有产品 | 仅二进制 | Steve Crocker、Jeffrey Kay 是公司层事实；wxWidgets 目前只有官网应用清单单一自报，标为部分验证 |
| **Difro** | SourceForge 注册 2001-01-28；2001–2002 有版本 | **GNU GPL v2**；源码内 `LICENSE` 为 GPL v2 | **已实际下载并解压** `wxDifro-src-1.0.zip`：24,440 字节、10 个 C/C++/头文件，SHA-256 `b0d67d77ad2c90f6e4683516a634c8a6a6eeefb864ea1b6e25eff57c386281a0` | 三者中唯一可做代码盲筛的项目；实际代码明显偏离 Satoshi 画像（tab、多数 `if(x)`、无 C 前缀类、无 `f` 布尔、无 OpenSSL），详见 §5.1 |

上一轮报告中有一处日期需要校正：这三个条目**不在** 2004-02-23 的 `apps2.htm` 快照中；BitWise/Shinkuro 的首个实测条目是 2004-04-16，Difro 是 2004-10-10。这个更正已在 `wxwidgets-three-projects-source-audit.md` 中记录。

### 5.1 Difro 实际代码画像

对解压后的 10 个源码文件、1,056 行运行 `blind-scan/code_fingerprint.py`：

| 指标 | Difro | Satoshi v0.1 画像 | 判断 |
|---|---:|---:|---|
| 源码规模 | 10 文件 / 1,056 行 | 26 文件 / 19,846 行 | 小型 GUI 加密工具，规模不可比 |
| tab 行 | 333 | 0 | **明确冲突** |
| 4 空格行 | 77 | 主导 | 弱 |
| `if` 总数 | 28 | — | — |
| `if (x)`（括号后有空格） | 0 | 主导 | **明确冲突** |
| `if(x)` | 28 | 画像偏好相反 | **明确冲突** |
| 同行大括号 `) {` | 31 | 少见 | 冲突倾向 |
| 下一行大括号 | 30 | 常见 | 局部相似 |
| `//` 注释 | 39 | 绝对主力 | 仅弱相似 |
| `/*` 注释 | 15 | 25 处/26 文件 | 不是决定性指标 |
| C 前缀类名 | 0 | 76 | **明确冲突** |
| `bool fFoo` | 0 | 139 处 | **明确冲突** |
| `NULL` | 2 | 使用 | 局部相似 |
| `namespace` / `nullptr` | 0 / 0 | 0 / 0 | C++98 时代相符 |
| wxWidgets | 260 处 API/配置 | 3,671 处引用 | **技术路线相符** |
| OpenSSL 标记 | 0 | 133 | **未见 OpenSSL 使用** |
| STL 容器标记 | 3 | 355 | 很少 |

源文件版权头直接写：`Copyright (C) 2001 J.R. Wessels and Jordan Wilberding`；邮箱为 `jwessels@cse.unl.edu` 与 `reter7@hotmail.com`。这证明了源码 provenance，但不是身份相似度结论。

**盲筛结论**：Difro 命中“早期 wxWidgets + Windows/Linux 加密工具 + C++98”这一项目级入口；但在最有辨别力的代码轴上，tab、`if(x)`、无 C 前缀类、无 `f` 布尔四项同时冲突。因此 Difro 作者不进入高相似度候选；这不是根据名字排除，而是根据实际源码排除。

这三个项目没有产生 Satoshi 的直接线索：两个闭源，Difro 的作者账号已具名且代码轴明确冲突。因此不能把它们提升为候选人证据。

## 6. 对原假设的更新判断

### 6.1 被支持的部分

- 2008 年前密码学/P2P 社区确实留下了大量邮件、术语和作者元数据；
- cypherpunks、hashcash、b-money、电子现金和时间戳讨论之间存在可复查的历史连接；
- 用风格扫描可以构造候选排序，尤其是双空格率对老式技术邮件有一定稀有性；
- 代码仓库检索仍有价值，但必须在先锁定项目/作者之后进行。

### 6.2 尚未被支持的部分

- 本轮没有发现 Satoshi 在 1992–1998 cypherpunks 或 2004–2012 hashcash 存档里的直接痕迹；
- 没有发现能把 Satoshi 与某个前 Bitcoin 开源项目直接连接起来的姓名、邮箱、账号或提交记录；
- 高文字相似度作者并不自动是电子现金/P2P 领域作者，相关术语作者也不具备 Satoshi 文字基线。

### 6.3 最大缺口

**1999–2003**。这是现有语料覆盖最薄、但对“Bitcoin 之前是否参与过项目”最关键的时间窗：

- cypherpunks 年度镜像到 1998；
- Gmane hashcash 从 2004 才有；
- P2P Research Wayback 档案从 2007-11 才开始；
- 许多当时的项目改用 SourceForge CVS/SVN、个人邮件列表、Gmane 或 Usenet，不能靠单一代码搜索 API 解决。

## 7. 下一轮执行顺序

1. 优先补齐 1999–2003 的 hashcash、cypherpunks、电子现金、P2P-hackers、freenet-dev、gnutella-dev 等列表，优先 MARC、Gmane NNTP、Mail Archive、Wayback mbox 和年度文本镜像。
2. 以**地址级**而不是显示名级做人物归并，特别处理 Adam Back、多地址作者和 Anonymous remailer。
3. 按年份分层计算 `e-mail/email` 和双空格，避免把明显的年代变化误认为个人差异。
4. 只有当某个作者在讨论语料中同时满足“相关主题 + 稀有文字风格 + 低曝光”时，才进入 SWH/SourceForge/Google Code 的代码核验阶段。
5. 三个 wxWidgets 新项目已完成项目级核查；Difro 已实际取得源码并完成盲筛，BitWise/Shinkuro 因仅有二进制不进入代码指纹排名。

## 8. 可复算文件

- `cypherpunks-hashcash-stylometry-round.md`
- `cypherpunks-hashcash-stylometry/`：原始语料、脚本、HTTP/NNTP 证据、逐地址和逐邮件索引
- `hashcash.mbox`：本轮主目录下载的 Gmane hashcash mbox（完整 1013 封）
- `cypherpunks-archives/`：本轮主目录下载的 1992–1998 年度文本
- `blind-scan/code_fingerprint.py`：本轮新建的代码画像扫描器；输出缩进、括号、注释、C 前缀类、`f` 布尔、wx/OpenSSL/STL 等可复算指标
- `blind-scan/difro/wxDifro-src-1.0.zip`：实际下载的 Difro 2002 源码包，SHA-256：`b0d67d77ad2c90f6e4683516a634c8a6a6eeefb864ea1b6e25eff57c386281a0`
- `blind-scan/difro/metrics.json`：Difro 代码画像指标
