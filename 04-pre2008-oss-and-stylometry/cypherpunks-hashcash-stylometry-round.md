# cypherpunks（1992–1998）+ hashcash 邮件列表：文字指纹与术语扫描实测

> **本轮性质**：独立实测。全部数字由本轮 `curl` / `python3` 现场下载并计算，原始语料与可复算索引均已落盘。
> **不做身份断言**。本文只给事实、统计口径、样本量和候选排名。任何单轴高分都不构成同一人的证明。
> 工作目录：`/Users/daniel/workspace/satoshi/cypherpunks-hashcash-stylometry/`

---

## 0. 一句话结论

在 **23,423,538 词 / 99,426 封邮件 / 9,194 个地址** 的 1992–1998 cypherpunks + 2004–2012 hashcash 语料上，用**与 Satoshi 基线完全相同的扫描器**跑完后：

1. **Satoshi 画像里 3 个"硬指标"文字特征，在这个年代的人群里只有 1 个有判别力**：
   - **em dash**：整个 23.4 M 词语料里 **U+2014 出现 0 次**（原始字节层面也是 0，2,883 个作者的 `max` 也是 0）→ 该项对 100% 的人都是满分，完全不能区分。
   - **`I_share`（I vs we）**：人群**中位数 = 0.7143**，而 Satoshi 实测就是 **0.7143** → 他正好站在中位线上，**零判别力**。
   - **`e-mail` 而非 `email`**：p50 = 0.25，25.66% 的地址只用 `e-mail`，41.83% 只用 `email` → 折中得分几乎人人可得。
2. **真正稀有的是"句号后双空格"**：全语料基线 59.35%；只有 **1.08%** 的地址达到 Satoshi 的 0.9772 水平，**3.36%** ≥0.95。这是唯一有实打实区分度的单项。
3. **"四项硬指标同时满足"的作者数 = 0**（602 个 ≥5,000 词的人里一个都没有）。
4. 综合相似度分最高的作者约 **0.97**（Michael H. Warfield，仅 6,310 词；Eric S. Johansson 0.9566 / 46,751 词），但**排名前列的人里绝大多数对 hashcash / b-money / timestamp 术语零参与**，而术语参与最深的（Adam Back、Wei Dai、Hal Finney、Jonathan Morton）相似度分反而不在最前列。
5. **硬事实：1992–1998 cypherpunks 档案里 "Bitcoin" 出现 0 次**（先前的 7 次命中全是 "1024-bit coin" 的 `bit\s*coin` 误匹配）。"hashcash" 首现 1997-03-28（Adam Back 的公告），"b-money" 首现 1998-11-27（Wei Dai），与已知历史吻合。

---

## 1. 语料获取与传输证据

### 1.1 cypherpunks 年度档案（GitHub 镜像 → cryptome.org 原始布局）

**仓库**：`https://github.com/Famicoman/cypherpunks-mailing-list-archives`
API 元数据（`/Users/daniel/workspace/satoshi/github-api/repo.json`，抓取时间 2026-12-23 UTC）：

| 字段 | 值 |
|---|---|
| `full_name` | `Famicoman/cypherpunks-mailing-list-archives` |
| `default_branch` | `master` |
| `created_at` | 2016-10-18T19:11:24Z |
| `pushed_at` | 2026-11-11T14:38:27Z |
| `license` | `null`（无显式许可） |

仓库根含 4 项：`README.md`、`cryptome.org/`、`cypherpunks.venona.com/`、`cypherpunks.venona.com.url`。

**实际下载的年度文本**在 `cryptome.org/` 目录下（即 cryptome.org 原始文件的镜像布局），7 个文件，无 1991：

`https://raw.githubusercontent.com/Famicoman/cypherpunks-mailing-list-archives/master/cryptome.org/cyp-<YEAR>.txt`

**HTTP 证据**（每文件响应头已存 `cypherpunks-hashcash-stylometry/evidence/http-cyp-<YEAR>.headers.txt`）：

| 文件 | HTTP | Content-Length（实测字节数） | GitHub API 报告 size | 一致？ | ETag（前 16 位） |
|---|---|---|---|---|---|
| cyp-1992.txt | 200 | 2,254,089 | 2,254,089 | ✅ | `c8facf1597ae3fb4` |
| cyp-1993.txt | 200 | 21,564,267 | 21,564,267 | ✅ | `f627419f7b3985d9` |
| cyp-1994.txt | 200 | 34,176,952 | 34,176,952 | ✅ | `7d148e86b1bcf91e` |
| cyp-1995.txt | 200 | 29,133,386 | 29,133,386 | ✅ | `eddefbdea32f1012` |
| cyp-1996.txt | 200 | 61,664,183 | 61,664,183 | ✅ | `8d5b057605975634` |
| cyp-1997.txt | 200 | 59,523,642 | 59,523,642 | ✅ | `ccdb2a2dd939e6cf` |
| cyp-1998.txt | 200 | 31,488,001 | 31,488,001 | ✅ | `15d90bf3ac304b46` |

合计 **239,805,120 字节（≈228.7 MiB）**。`content-type` 为 `text/plain; charset=utf-8`（1995/1998 为 `application/octet-stream`）。

**关于"1991"的事实**（这是本轮一个必须记下的边界）：

- `cryptome.org/` 目录下**只有 1992–1998**，没有 1991 文件。
- 镜像里的另一套结构 `cypherpunks.venona.com/date/` 年份索引只有：`1992 1993 1994 1995 1996 1997 1998 2000` + 若干异常目录名（`1000 1900 1908 1933 1956 1978 1982 1989 1990 2136`）。
- 直接探测 `cypherpunks.venona.com/date/1991/index.html` → **HTTP 404**（`evidence/venona-1992-early-months.txt`）。
- 实测最早一封：**1992-09-21**（Russel E. Whitaker，"Long but good: Hammill on encryption"）。
- venona 树的 `1992/` 下有 `03 05 06 09 10 11 12` 七个月；其中 `03`/`05`/`06` 各只有 **1 条**消息（实测：`msgNNNNN.html` 计数 1/1/1，`09` 月 18 条）→ 即 cryptome 年度文件之外大约只漏了 **3 封 1992 年上半年的信**，对统计无实质影响。

**结论**：所谓"1991–1998 cypherpunks 档案"实际是 **1992-09 起**；1991 年不存在可下载档案。这不是抓取失败，是档案本身如此。

### 1.2 hashcash 邮件列表（Gmane NNTP，协议层实测）

**可用的路由**：`news.gmane.io:119`（INN NNRP）。
**协议证据**（完整 JSON 见 `cypherpunks-hashcash-stylometry/evidence/hashcash-nntp-evidence.json`）：

```
BANNER: 200 news.gmane.io InterNetNews NNRP server INN 2.7.3 ready (posting ok)
GROUP gmane.mail.spam.hashcash
   → 211 1013 1 1025 gmane.mail.spam.hashcash
XOVER 1-1025
   → 224 Overview information for 1-1025 follows   （1013 行）
ARTICLE 1..1025（按 overview 的 1013 个有效编号逐篇取）
   → fetched 1013 / failed 0   elapsed 462.1s
QUIT → 205 Bye!
```

抓取脚本：`fetch_hashcash_nntp.py`（纯 socket 裸实现，`..` 反转义、dot-terminated block 完整处理）。
产出：`raw/hashcash/hashcash-gmane-nntp.mbox`（**6,626,043 字节**，1013 封，每封以标准 mbox `From ` 行分隔）。
overview 索引已存 `evidence/nntp-xover-hashcash.tsv`（含 subject/from/date/message-id/bytes/lines）。

**其它路由的实测失败记录**（都试过，均不可用）：

| 尝试 | 结果 |
|---|---|
| `LIST` 全量（5,424 个组）搜索 `cypher`/`cypherpunk` | **0 个组**（Gmane 没有 cypherpunks 组） |
| `GROUP gmane.comp.security.hashcash` | `411 No such group` |
| `http://news.gmane.io/gmane.mail.spam.hashcash/` | **HTTP 404**（Gmane 网页界面未恢复） |
| `http://www.freelists.org/archives/hashcash` | **HTTP 403**（Cloudflare "Just a moment..." 人机挑战，非空页面） |
| `https://gmane.org/` | DNS 不解析（`Could not resolve host`） |
| `http://www.hashcash.org/list/` | **HTTP 200**，页面明确指向 `news.gmane.org/gmane.mail.spam.hashcash` 与 `freelists.org/archives/hashcash`（`evidence/hashcash-org-mlist.html`） |

**hashcash 列表档案的时间边界**：Gmane 组内最早一封为 **2004-03-04**（Jason R. Mastaler，"hashcash list on Gmane"），列表本体为 `hashcash@freelists.org`。
→ **1997–2003 年的 hashcash 讨论不在这个 mbox 里**（那段只能靠 cypherpunks 档案本身，本轮已在 cypherpunks 语料里覆盖到 1997-03 起的 hashcash 线索）。

> 注：`XOVER` 在 INN 上是 `XOVER low-high`，`XOVER 1 5`（空格）会返回 `501 Syntax is: XOVER [range]` —— 实测踩过。

---

## 2. 统计口径（精确、可复算）

### 2.1 解析与清洗

| 步骤 | 做法 |
|---|---|
| mbox 切分 | 行首 `^From \S+.*\d{4}\s*$` 为分隔；cypherpunks 的 MHonArc 分隔符形如 `From cypherpunks@MHonArc.venona  Wed Dec 17 23:17:14 2003` |
| 伪造分隔符审计 | 用 `grep -cE '^From \S+.*[0-9]{4}[[:space:]]*$'` 与解析器 yield 数逐文件对账，**完全一致**：1992 **976** / 1993 **9,484** / 1994 **15,087** / 1995 **13,029** / 1996 **27,240** / 1997 **22,096** / 1998 **10,552**。另抽查 `From ` 开头的行，只有 ~0.4% 是正文而非分隔符（如 `From the …`），且全部不满足"行尾 4 位数字"条件，故未被误切 |
| 传输编码 | 按 `Content-Transfer-Encoding` 解码 quoted-printable / base64（hashcash 列 231/1013 封是 QP，**必须解**；cypherpunks 仅约 0.2%） |
| 去引用 | 丢弃 `>` 开头的引用行 |
| 去签名 | 遇 `--` / `__` 等签名分隔行即截断 |
| 折行合并 | 先把行尾空白删掉，再把换行替换为**单个空格**（MHonArc 档案是硬折行 ~72 列，不合并会把大量句界藏起来） |
| 作者键 | 从 `From:` 抽 e-mail 地址（小写）为主键；显示名另存 |

### 2.2 指标定义

| 指标 | 定义为 | 备注 |
|---|---|---|
| **双空格率** `double_space_rate` | 句界候选 = `[.!?]` + `(1 个以上空格)` + 非空格字符；排除 `...`、`e.g.`/`i.e.`/`etc.` 等缩写、单字母缩写 `J.`、小数 `3.5`。分母 = 通过筛选的句界数；分子 = 其中后跟 ≥2 个空格的数 | **这是与 `satoshi-profile.md` 一致的思路，但独立实现**，因此基线数字会与旧文档略有差异（见 §4） |
| **em dash** | U+2014 计数；另记 U+2013 | 0 值代表不用 em dash |
| **`e-mail` vs `email`** | `\be-mail` 与 `\bemail` 计数；`email_hyphen_share = hyphen/(hyphen+plain)`，Satoshi 画像期望值 1.0 | |
| **句长** | 按通过筛选的句界切句，词 = `[A-Za-z][A-Za-z'\-]*`；均值 + 直方图中位数 | |
| **`I` vs `we`** | `I` 用 `(?<![A-Za-z'/-])I(?![A-Za-z'/])`；we 组 = `we|us|our|ours|ourselves`（含首字母大写）。`I_share = I/(I+we组)` | |
| **缩写（contractions）** | 固定 30 项清单（it's / don't / I'm / can't / …），每千词 | |

### 2.3 样本量门槛

- 全量地址数 **9,194**；≥1,000 词 **2,205**；≥5,000 词 **670**；≥20,000 词 **178**。
- 排名/分布统一要求 **≥5,000 词且 ≥100 个句界**（句界数门槛防止双空格率被小样本抖动）。
- 按显示名合并地址后（同一人多地址）：**602 人**（≥5,000 词）。

全量地址级统计在 `derived/author_stats.csv`；逐封邮件索引在 `derived/message_index.csv`。

---

## 3. 语料规模与年份覆盖

| 语料 | 文件 | 消息数 | 词数（去引用后） | 平均词/封 | 地址数 |
|---|---|---|---|---|---|
| cypherpunks | cyp-1992..1998.txt（7 个） | **98,413** | **23,075,261** | 234.5 | 9,117（仅此语料） |
| hashcash | hashcash-gmane-nntp.mbox | **1,013** | **348,277** | 343.8 | 75（仅此语料） |
| 合计 | | **99,426** | **23,423,538** | | **9,194** |

**年份分布（实测，`derived/keyword_timeline.json`）**：

| 年份 | 消息数 | 词数 |
|---|---|---|
| cypherpunks 1992 | 975 | 257,083 |
| 1993 | 9,457 | 2,276,973 |
| 1994 | 15,059 | 3,430,427 |
| 1995 | 12,966 | 2,750,222 |
| 1996 | 27,258 | 5,618,065 |
| 1997 | 22,086 | 5,639,727 |
| 1998 | 10,555 | 3,080,904 |
| 1999 | 52 | 20,228 | ← **档案伪迹**（见下） |
| hashcash 2004 | 713 | 175,600 |
| 2005 | 114 | 123,570 |
| 2006 | 102 | 34,704 |
| 2007 | 24 | 4,980 |
| 2008 | 1 | 161 |
| 2011 | 53 | 8,276 |
| 2012 | 6 | 986 |

**档案伪迹说明**：`Date:` 形如 `Tue Sep 07 12:37:41 1999` 的 52 封（多在 cyp-1993.txt，是当年 Clipper Chip 消息被重新灌入 MHonArc 时打的日期）不属于真实 1999 年流量。另外**没有** 2012/2017 真实日期；早期版本日期解析器会把 `Sep 07 12:36:54` 误读成 2012 年，已修正（`timeline.py` 改用 4 位年份优先的解析）。

---

## 4. Satoshi 基线（**同一扫描器、同一口径**）

为避免"拿旧文档的数和新手写的代码比"，本轮用 `stylometry.py` 的**同一套计数器**重跑了本机既有的 metzdowd "cryptography" 列表 mbox（`pilot-mailfilter/*.txt.gz`，60 个月，8,410 封，654 作者，2004-04 → 2008-10），抽出 Satoshi Nakamoto 本人的 15 封：

| 指标 | 本轮实测（同扫描器） | `satoshi-profile.md` 旧值 |
|---|---|---|
| 消息数 / 词数 | 15 封 / **4,275 词** | 18 封 / 5,199 词（含 2009 年，本机无 2009 文件） |
| **双空格率** | **0.9772**（214/219） | 96.1%（论坛）/ 94.8%（邮件） |
| em dash | **0** | 0 |
| `e-mail` / `email` | 1 / 0（share **1.0**） | 9 / 0 |
| 平均句长 | **19.52** 词（中位 17） | 17.1 词（论坛） |
| `I_share` | **0.7143**（I=20, we组=8） | I 513 vs we组 195 → 0.725 |
| 缩写/千词 | **15.67**（67 项） | 28.3（论坛，口径不同） |
| 关键词 | hashcash 3、timestamp 1、P2P 6、bitcoin 15 | — |

**口径差异必须说明**：

- 旧文档的双空格率 94.8% 是"只在同一物理行内统计"；本轮先合并折行，因此句界数从 132 升到 **219**，率也升到 97.72%。这是**更接近真实打字习惯**的口径（折行处会把真正的双空格压成单空格），但对所有人都同样处理，所以可比。
- 缩写 28.3 vs 15.67 是两件事：旧文档用 bitcointalk 论坛语域 + 不同词表；本轮是固定 30 项清单 + 邮件语域。**不要跨口径混用**。
- 因此下文的"综合接近度分"把 Satoshi 自身定为 1.000（按构造），且**分量和权重都是显式给出的**，可以自行改权重重算。

---

## 5. 全人口分布：哪些特征真有判别力

这是本轮最有信息量的一节。数据来自 `derived/population_distribution.json`。

> 两个不同的样本门槛，别混：**§5.1 的分位数表**统一用「句界 ≥30」（n 为 2,883 / 2,003 / 2,862）；**§5.2 的判别力统计**里 `ds_*` 用「句界 ≥30」（n=2,883），而 `emdash_*` / `I_*` / `email_*` 用「词数 ≥1,000」（n 分别为 2,205 / 2,195 / 1,621）。这就是为什么 §0 引用的「25.66% 只用 e-mail」与 §5.1 表里 n=2,003 的分位数不是同一批人。

### 5.1 分布（地址级，门槛：句界 ≥30）

| 指标 | n 作者 | min | p10 | p25 | p50 | p75 | p90 | p99 | max | mean |
|---|---|---|---|---|---|---|---|---|---|---|
| **双空格率** | 2,883 | 0.0 | 0.2839 | 0.4025 | **0.6364** | 0.8466 | 0.9157 | 0.9792 | 1.0 | 0.6137 |
| **em dash / 万词** | 2,883 | 0.0 | 0.0 | 0.0 | **0.0** | 0.0 | 0.0 | 0.0 | **0.0** | 0.0 |
| **`e-mail` share** | 2,003 | 0.0 | 0.0 | 0.0 | **0.25** | 1.0 | 1.0 | 1.0 | 1.0 | 0.4225 |
| 平均句长（词） | 2,883 | 0.42 | 14.45 | 17.31 | **20.83** | 24.35 | 29.24 | 59.73 | 4,138 | 24.41 |
| **`I_share`** | 2,862 | 0.0 | 0.1111 | 0.4615 | **0.7143** | 0.8621 | 0.9615 | 1.0 | 1.0 | 0.6327 |
| 缩写 / 千词 | 2,883 | 0.0 | 1.43 | 4.32 | **8.74** | 13.83 | 19.51 | 31.00 | 50.75 | 9.78 |
| 句长中位数 | 2,883 | 2 | 11 | 13 | **16** | 19 | 21 | 27 | 46 | 16.15 |

**三个"命中"在这个表里一眼可见**：

- **Satoshi 的 `I_share` = 0.7143 恰好等于这个人群的中位数 0.7143**（`min` 0.0 → `max` 1.0，p25 0.46 / p75 0.86）。→ **人称比例在这批语料里是零判别力特征**，Satoshi 只是"普通人"。
- Satoshi 的双空格率 0.9772 落在 **p99 = 0.9792 附近**（略低于 p99）→ 稀有，但仍在自然分布内，**不是异类**。
- Satoshi 的 em dash = 0 等于人群的 **max = 0**（2,883 个作者**全部**是 0）→ 完全无信息量。

`double_space_rate` 的 `max = 1.0` 与 `avg_sent_len` 的 `max = 4,138` 说明分布右尾有极端值（小样本 + 大段代码/表格），这也是为什么要设 ≥100 句界的门槛。

### 5.2 判别力关键统计

| 统计 | 值 | 含义 |
|---|---|---|
| **em dash = 0 的作者占比** | **1.0000（2,205/2,205）** | **零方差，完全不能区分人** |
| 全语料原始字节里 U+2014（`E2 80 94`）/ U+2013（`E2 80 93`）/ 弯引号出现次数 | **0 / 0 / 0**（扫描 246,430,563 字节） | 1992–1998 是 7-bit ASCII 邮件时代，**em dash 这个特征在这批语料里根本不存在** |
| 双空格率 ≥0.90 | 13.70% | |
| 双空格率 ≥0.95 | 3.36% | |
| **双空格率 ≥0.9772（Satoshi 水平）** | **1.08%** | 稀有，但**不是唯一**：约 31 个地址 |
| 双空格率 ≤0.50 | 37.63% | 反过来，约 38% 的人几乎从不双空格 |
| **全语料加权双空格率** | **0.5935**（621,196 / 1,046,616 句界） | 基线很高（打字机时代习惯），但仍能拉出区分度 |
| `e-mail` 独占（share=1.0） | 25.66% | |
| `email` 独占（share=0.0） | 41.83% | 1990 年代后期 `email` 已经过半 |
| `I_share` 落在 0.60–0.85 | 约 33% | 不具区分度 |

**小结**：`satoshi-profile.md` 里列为"硬指标"的 3 项文字特征（双空格、不用 em dash、写 e-mail 不写 email），在这批 1992–1998 语料上**只有双空格可用**；另两项是年代默认值。这一条本身就值得写进方法论文档。

---

## 6. 按 From/作者聚合与候选排名

### 6.1 综合"画像接近度分"（显式公式，可改权重）

对每个作者取 6 个分量，归一到 [0,1]，Satoshi 同口径基线取 §4 的实测值：

```
s_double_space = clip(1 - |r - 0.9772| / 0.9772)
s_emdash       = clip(1 - em_per_10k / 2.0)
s_email_style  = email_hyphen_share            # Satoshi = 1.0
s_sent_len     = clip(1 - |L - 19.52| / 19.52)
s_first_person = clip(1 - |I_share - 0.7143| / 0.7143)
s_contraction  = clip(1 - |ab - 15.67| / 15.67)

权重: 双空格 0.30 / em dash 0.15 / e-mail 0.15 / 句长 0.15 / 人称 0.15 / 缩写 0.10
缺失分量按剩余权重重新归一
```

> 注意：因为 `s_emdash` 对所有人恒为 1.0，等于给每人加常数 0.15，**对排序没有影响**；真正的排序由双空格 + e-mail + 句长 + 人称决定。

### 6.2 严格交集（四项硬指标同时满足）

条件：`双空格 ≥0.95` **且** `em dash = 0` **且** `e-mail share = 1.0` **且** `I_share ∈ [0.60, 0.85]`，词数 ≥5,000。

**结果：0 人。**

漏斗（602 个名字合并后 ≥5,000 词的人）：

| 步骤 | 剩余人数 |
|---|---|
| 基数（≥5,000 词，名合并） | 602 |
| 双空格 ≥0.95 | **10** |
| …且 em dash = 0 | 10（因为人人都是 0） |
| …且 `e-mail share = 1.0` | **1** |
| …且 `I_share ∈ [0.60, 0.85]` | **0** |

那 10 个双空格 ≥0.95 的人是：

| 双空格率 | 作者 | 词数 | e-mail share | I_share | 句长 | 接近度 |
|---|---|---|---|---|---|---|
| 0.9805 | Jon 'Iain' Boone | 5,377 | （无 e-mail/email 用词） | 0.741 | 26.23 | 0.9144 |
| 0.9791 | RYAN Alan Porter | 5,645 | （无） | 0.871 | 29.55 | 0.8096 |
| 0.9787 | Graham-John Bullers | 6,798 | 0.000（写 `email`） | 0.512 | 48.21 | 0.5571 |
| 0.9761 | Lefty | 7,710 | 0.000 | 0.864 | 20.45 | 0.7729 |
| 0.9756 | Xcott Craver | 5,224 | 0.000 | 0.592 | 21.24 | 0.7958 |
| 0.9647 | （无显示名，仅地址） | 5,012 | 0.000 | 0.862 | 14.74 | 0.7371 |
| 0.9622 | Eric Hollander | 5,412 | （无） | 0.736 | 18.60 | 0.9561 |
| 0.9572 | （无显示名，仅地址） | 6,866 | 1.000 | 0.570 | 18.36 | 0.9085 |
| 0.9554 | John Draper | 9,749 | 0.000 | 0.752 | 21.76 | 0.7738 |
| 0.9520 | Jonathan Morton | 60,428 | 0.941 | 0.843 | 48.34 | 0.7560 |

**读法**：双空格达标的人里，绝大多数写 `email` 而不是 `e-mail`（或根本不用这个词），人称比例也常偏离。**同时命中多项的人一个都没有。**

### 6.3 接近度排名 TOP 40（名合并，≥5,000 词 + ≥100 句界）

完整文件：`derived/ranking_name_merged_ge5000w.csv`（602 人）。
`pctds` = 双空格率在人群里的百分位。

| # | 接近度 | 作者 | 词数 | 双空格 | e-mail share | 句长 | I_share | 缩写/千词 | pctds |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **0.9711** | Michael H. Warfield | 6,310 | 0.9496 | 1.000 | 18.72 | 0.647 | 15.69 | 97.1% |
| 2 | **0.9566** | Eric S. Johansson | 46,751 | 0.9177 | 0.909 | 18.67 | 0.692 | 15.72 | 90.7% |
| 3 | **0.9561** | Eric Hollander | 5,412 | 0.9622 | — | 18.60 | 0.736 | 12.38 | 97.9% |
| 4 | 0.9423 | Brad Huntting | 6,275 | 0.9340 | 1.000 | 19.73 | 0.815 | 12.27 | 94.9% |
| 5 | 0.9383 | Lee Tien | 7,420 | 0.8564 | 1.000 | 19.03 | 0.700 | 18.46 | 76.0% |
| 6 | 0.9357 | Shaen Bernhardt | 5,429 | 0.8384 | 1.000 | 18.28 | 0.761 | 15.29 | 73.3% |
| 7 | 0.9281 | John Deters | 12,200 | 0.8893 | 0.941 | 21.44 | 0.625 | 16.07 | 83.9% |
| 8 | 0.9249 | Frank Willoughby | 7,685 | 0.9202 | 1.000 | 21.89 | 0.762 | 11.06 | 91.6% |
| 9 | **0.9248** | Carl Ellison | 50,881 | 0.8995 | 0.925 | 23.67 | 0.699 | 14.88 | 86.3% |
| 10 | 0.9192 | Mark Aldrich | 6,620 | 0.8825 | 1.000 | 19.94 | 0.611 | 11.48 | 82.1% |
| 11 | 0.9144 | Jon 'Iain' Boone | 5,377 | 0.9805 | — | 26.23 | 0.741 | 13.39 | 99.1% |
| 12 | 0.9114 | Ben | 6,408 | 0.9066 | 1.000 | 19.30 | 0.587 | 21.69 | 88.2% |
| 13 | 0.9093 | David L Womack | 5,394 | 0.9212 | 0.750 | 16.35 | 0.767 | 15.76 | 91.9% |
| 14 | 0.9085 | （无显示名） | 6,866 | 0.9572 | 1.000 | 18.36 | 0.570 | 8.45 | 97.7% |
| 15 | 0.9083 | John Kelsey | 9,632 | 0.8561 | 1.000 | 24.32 | 0.764 | 14.53 | 76.0% |
| 16 | 0.9073 | （无显示名） | 13,748 | 0.8998 | 1.000 | 25.04 | 0.612 | 16.44 | 86.3% |
| 17 | 0.9052 | Eli Brandt | 17,472 | 0.8702 | 1.000 | 17.58 | 0.832 | 19.17 | 79.4% |
| 18 | 0.9021 | Claborne, Chris | 5,643 | 0.8981 | 1.000 | 17.97 | 0.644 | 8.33 | 86.1% |
| 19 | 0.9018 | Peter Hendrickson | 34,144 | 0.8965 | 1.000 | 15.92 | 0.658 | 10.34 | 85.7% |
| 20 | 0.9018 | Joey Grasty | 5,732 | 0.9269 | 1.000 | 19.04 | 0.848 | 7.68 | 93.0% |
| 21 | 0.9013 | Mark O. Aldrich | 11,424 | 0.9441 | 1.000 | 23.65 | 0.556 | 19.35 | 96.4% |
| 22 | 0.9012 | （无显示名） | 9,159 | 0.8193 | 1.000 | 18.81 | 0.787 | 11.03 | 70.2% |
| 23 | 0.9011 | Joel McNamara | 9,057 | 0.8602 | 1.000 | 21.46 | 0.917 | 14.80 | 77.2% |
| 24 | 0.9004 | strick at Jihad | 6,407 | 0.9189 | — | 21.65 | 0.886 | 13.42 | 91.1% |
| 25 | 0.9001 | Joe Thomas | 9,169 | 0.8807 | 0.875 | 23.27 | 0.805 | 16.25 | 81.5% |
| 26 | 0.8984 | Jim Miller | 36,515 | 0.8951 | 0.971 | 18.16 | 0.820 | 9.50 | 85.3% |
| 27 | 0.8902 | Jim Gillogly | 31,364 | 0.7970 | 0.800 | 20.74 | 0.765 | 16.36 | 67.3% |
| 28 | 0.8886 | Against Moderation | 7,949 | 0.7852 | 1.000 | 18.97 | 0.934 | 15.35 | 65.6% |
| 29 | 0.8869 | andrew fabbro | 6,325 | 0.8598 | 1.000 | 23.96 | 0.865 | 13.91 | 77.0% |
| 30 | 0.8850 | Mark Shewmaker | 6,804 | 0.8489 | — | 20.56 | 0.516 | 17.05 | 74.9% |
| 31 | 0.8827 | M. Stirner | 5,488 | 0.8571 | 1.000 | 20.10 | 0.849 | 8.20 | 76.1% |
| 32 | 0.8805 | Zooko Journeyman | 7,486 | 0.8931 | 0.889 | 19.05 | 0.917 | 10.82 | 84.9% |
| 33 | 0.8799 | Andrew Loewenstern | 16,733 | 0.9322 | 0.714 | 23.14 | 0.739 | 10.88 | 94.2% |
| 34 | 0.8795 | Ryan Russell/SYBASE | 10,031 | 0.7267 | 1.000 | 22.29 | 0.626 | 16.25 | 58.1% |
| 35 | 0.8795 | Brian A. LaMacchia | 8,165 | 0.7814 | 1.000 | 22.31 | 0.670 | 11.02 | 65.1% |
| 36 | 0.8793 | Blake Coverett | 5,338 | 0.8008 | — | 21.27 | 0.873 | 15.92 | 67.8% |
| 37 | 0.8788 | Scott Collins | 25,213 | 0.8867 | 0.900 | 19.04 | 0.808 | 7.02 | 83.1% |
| 38 | 0.8760 | Murdering Thug | 11,008 | 0.7747 | 1.000 | 21.75 | 0.799 | 11.45 | 64.2% |
| 39 | 0.8743 | henry strickland | 5,754 | 0.7387 | — | 20.05 | 0.622 | 14.08 | 59.5% |
| 40 | 0.8741 | Mike McNally | 37,747 | 0.8960 | 1.000 | 23.94 | 0.862 | 21.30 | 85.6% |

**只看双空格这一项**（≥20,000 词，名合并）的头几名是：Jonathan Morton 0.9520（60,428 词）、Alex Strasheim 0.9379（35,627）、（无显示名）0.9222（31,431）、Nathaniel Borenstein 0.9201（29,807）、Jeff Weinstein 0.9192（25,257）、Eric S. Johansson 0.9177（46,751）、jim bell 0.9169（271,375）、Hal 0.9168（269,491）、Robert A. Costner 0.9127（24,183）、Eric Hughes 0.9099（202,776）。

### 6.4 候选是否对术语有参与？（高分 ≠ 对上话题）

接近度 TOP 40 里，对 `hashcash / b-money / bit gold / timestamp / P2P / bitcoin` 有**任何**一次命中的人只有 **6 个**：

| 作者 | 接近度 | 词数 | 术语命中 |
|---|---|---|---|
| Eric S. Johansson | 0.9566 | 46,751 | hashcash 108、timestamp 1、P2P 3 |
| Eric Hollander | 0.9561 | 5,412 | timestamp 7 |
| John Kelsey | 0.9083 | 9,632 | e-cash 2 |
| Peter Hendrickson | 0.9018 | 34,144 | e-cash 14、timestamp 2 |
| （无显示名 13,748 词） | 0.9073 | 13,748 | timestamp 21 |
| Joe Thomas | 0.9001 | 9,169 | timestamp 3 |

反过来，**双空格 ≥0.90 且对上述术语有参与**的人共 **29 位**（名合并，≥5,000 词；`derived/ranking_name_merged_ge5000w.csv` 可复算）：

| # | 作者 | 主地址 | 词数 | 双空格 | 接近度 | 术语命中 |
|---|---|---|---|---|---|---|
| 1 | Eric S. Johansson | `esj@harvee.org` | 46,751 | 0.9177 | **0.9566** | 112 |
| 2 | Eric Hollander | `hh@soda.berkeley.edu` | 5,412 | 0.9622 | **0.9561** | 7 |
| 3 | Andrew Loewenstern | `andrew_loewenstern@il.us.swissbank…` | 16,733 | 0.9322 | 0.8799 | 5 |
| 4 | Scott Brickner | `sjb@universe.digex.net` | 17,177 | 0.9287 | 0.8410 | 7 |
| 5 | Eric Hughes | `hughes@ah.com` | 202,776 | 0.9099 | 0.8202 | 54 |
| 6 | jim bell | `jimbell@pacifier.com` | 271,375 | 0.9169 | 0.8053 | 10 |
| 7 | Douglas R. Floyd | `dfloyd@io.com` | 5,838 | 0.9136 | 0.7936 | 4 |
| 8 | ghsvax! Hal Finney | `hal@uunet.uu.net` | 5,338 | 0.9305 | 0.7898 | 1 |
| 9 | Hubert Chan | `hubert@uhoreg.ca` | 11,162 | 0.9198 | 0.7889 | 103 |
| 10 | （无显示名） | `marc.ringuette@gs80.sp.cs.cmu.edu` | 6,829 | 0.9096 | 0.7860 | 1 |
| 11 | Robert J. Woodhead | `trebor@foretune.co.jp` | 5,183 | 0.9184 | 0.7796 | 1 |
| 12 | Robert A. Costner | `pooh@efga.org` | 24,183 | 0.9127 | 0.7732 | 60 |
| 13 | Kent Borg | `kentborg@world.std.com` | 9,164 | 0.9364 | 0.7724 | 1 |
| 14 | Jonathan Morton | `chromi@chromatix.demon.co.uk` | 60,428 | 0.9520 | 0.7560 | **384** |
| 15 | Hal（Finney 主地址） | `hfinney@shell.portal.com` | 269,491 | 0.9168 | 0.7510 | 128 |
| 16 | （无显示名） | `nospam-seesignature@ceddec.com` | 13,217 | 0.9125 | 0.7509 | 10 |
| 17 | Nathan Zook | `nzook@bga.com` | 18,271 | 0.9024 | 0.7460 | 11 |
| 18 | （无显示名） | `tzeruch@ceddec.com` | 9,957 | 0.9326 | 0.7411 | 2 |
| 19 | （无显示名） | `jonwienke@aol.com` | 5,217 | 0.9292 | 0.7321 | 1 |
| 20 | Bill Sommerfeld | `sommerfeld@orchard.medford.ma.us` | 9,389 | 0.9177 | 0.7210 | 1 |
| 21 | （无显示名） | `aba@dcs.exeter.ac.uk` | 31,431 | 0.9222 | 0.7114 | 20 |
| 22 | Mike Duvos | `mpd@netcom.com` | 74,602 | 0.9027 | 0.7112 | 9 |
| 23 | Nathaniel Borenstein | `nsb@nsb.fv.com` | 29,807 | 0.9201 | 0.7091 | 17 |
| 24 | Ryan Lackey | `rdl@mit.edu` | 25,441 | 0.9029 | 0.7080 | 11 |
| 25 | Alex Strasheim | `cp@proust.suba.com` | 35,627 | 0.9379 | 0.7022 | 8 |
| 26 | Tom Weinstein | `tomw@netscape.com` | 6,181 | 0.9314 | 0.6715 | 1 |
| 27 | （无显示名） | `aba@atlas.ex.ac.uk` | 8,535 | 0.9278 | 0.6671 | 7 |
| 28 | Jim McCoy | `mccoy@ccwf.cc.utexas.edu` | 40,599 | 0.9034 | 0.6098 | 6 |
| 29 | Nickey MacDonald | `i6t4@jupiter.sun.csd.unb.ca` | 8,462 | 0.9468 | 0.5859 | 1 |

**注意第 21 与第 27 行**：`aba@dcs.exeter.ac.uk` / `aba@atlas.ex.ac.uk` 的显示名为空，自动归并没有把它们并到 "Adam Back" 名下（见 §9.5）。

**这不是一份"嫌疑人名单"**，它的正确读法是：**这两条轴（文字像不像 / 在不在话题里）在这批语料上基本互不重合** —— 接近度前 40 里只有 6 人对任何目标术语有命中；而术语命中最多的人（Adam Back 921、Robert Hettinga 509、Jonathan Morton 384、Anonymous 139、Hal Finney 128、Eric S. Johansson 112）大多不在接近度前列（其中只有 Eric S. Johansson 同时进了两个前列）。这与上一轮"代码轴 vs 文字轴互不重叠"的结论一致（见 `satoshi-fingerprint-comparison.md` §二.3）。

---

## 7. 术语扫描

### 7.1 全语料总量（去引用后正文，`derived/keyword_totals.json`）

| 术语 | 命中数 | 备注 |
|---|---|---|
| `digicash` | 2,033 | 1990 年代主线是 Chaum 的 DigiCash |
| `chaum` | 1,416 | |
| `e-cash` | 2,649 | 含 `ecash` / `e cash` |
| `hashcash` | **2,427** | 含 `hash cash` |
| `timestamp` | 718 | |
| `adam back` | 752 | |
| `double spend` | 444 | |
| `wei dai` | 303 | |
| `P2P` / `peer-to-peer` | 64 | 1990 年代很少有人用这个词 |
| **`b-money`** | **58** | |
| `bit gold` | **2** | 两次都在 hashcash 列表（2004） |
| **`bitcoin`（严格 `\bbitcoins?\b`）** | **3** | **全部在 2012 年 hashcash 列表；cypherpunks 1992–1998 = 0** |
| `bit coin`（带空格，`\bbit\s+coin\b`） | 5 | 指 "1024-bit coin" 这类密码货币单位，**与 Bitcoin 无关** |

### 7.2 首次出现（实测，`derived/keyword_timeline.json`）

| 术语 | 首现日期 | 作者 | 主题 |
|---|---|---|---|
| timestamp | **1992-10-06** | Fen Labalme | crypto bibliography |
| e-cash | **1992-12-07** | Hal Finney (`ghsvax! Hal Finney`) | Anonymous address problems, etc. |
| P2P / peer-to-peer | **1993-04-29** | Nickey MacDonald | A link encryption protocol to crytique ;-) |
| **hashcash** | **1997-03-28** | **Adam Back** | `[ANNOUNCE] hash cash postage implementation` |
| **b-money** | **1998-11-27** | **Wei Dai** | `PipeNet 1.1 and b-money` |
| bit gold | **2004-08-25** | Jonathan Morton | A summary of the state of play（hashcash 列表） |
| bitcoin | **2012-06-16** | Bas Steendijk | Re: Hashcash and GPGPU（hashcash 列表） |

hashcash 1997-03-28 与 b-money 1998-11-27 与公开历史一致 —— 这是语料保真度的正向校验。

### 7.3 逐年分布（`derived/keyword_timeline.json`）

| 语料:年 | 消息 | hashcash | b-money | bit gold | e-cash | timestamp | P2P | bitcoin |
|---|---|---|---|---|---|---|---|---|
| cyp:1992 | 975 | 0 | 0 | 0 | 1 | 16 | 0 | 0 |
| cyp:1993 | 9,457 | 0 | 0 | 0 | 2 | 107 | 6 | 0 |
| cyp:1994 | 15,059 | 0 | 0 | 0 | 283 | 216 | 9 | 0 |
| cyp:1995 | 12,966 | 0 | 0 | 0 | 823 | 99 | 9 | 0 |
| cyp:1996 | 27,258 | 0 | 0 | 0 | 896 | 122 | 16 | 0 |
| cyp:1997 | 22,086 | **335** | 0 | 0 | 497 | 93 | 7 | 0 |
| cyp:1998 | 10,555 | 30 | **56** | 0 | 139 | 40 | 7 | 0 |
| hc:2004 | 713 | 1,400 | 2 | 2 | 1 | 3 | 10 | 0 |
| hc:2005 | 114 | 301 | 0 | 0 | 1 | 20 | 0 | 0 |
| hc:2006 | 102 | 194 | 0 | 0 | 0 | 2 | 0 | 0 |
| hc:2007 | 24 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| hc:2011 | 53 | 136 | 0 | 0 | 0 | 0 | 0 | 0 |
| hc:2012 | 6 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |

### 7.4 术语命中最多的作者（地址级，`derived/keyword_authors.csv`）

| 作者 | 目标术语总命中 | hashcash | b-money | bit gold | e-cash | timestamp | P2P | bitcoin |
|---|---|---|---|---|---|---|---|---|
| Robert Hettinga | 920 | 6 | 0 | 0 | 476 | 6 | 21 | 0 |
| **Adam Back**（`adam@cypherspace.org`） | 624 | **599** | 2 | 0 | 1 | 15 | 5 | 2 |
| Jonathan Morton | 381 | **377** | 0 | **2** | 0 | 1 | 1 | 0 |
| **Adam Back**（`aba@dcs.ex.ac.uk`） | 327 | 181 | 15 | 0 | 67 | 32 | 0 | 0 |
| Hal（Finney，`hfinney@shell.portal.com`） | 185 | 0 | 0 | 0 | 122 | 5 | 1 | 0 |
| Lucky Green | 136 | 0 | 0 | 0 | 82 | 0 | 0 | 0 |
| Eric S. Johansson | 112 | 108 | 0 | 0 | 0 | 1 | 3 | 0 |
| Atom 'Smasher' | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bill Stewart | 104 | 3 | 0 | 0 | 12 | 14 | 2 | 0 |
| Hubert Chan | 103 | 102 | 0 | 0 | 0 | 0 | 1 | 0 |
| Wei Dai | 92 | 1 | **23** | 0 | 24 | **43** | 0 | 0 |
| Timothy C. May（`tcmay@got.net`） | 94 | 1 | 0 | 0 | 25 | 6 | 0 | 0 |

**按显示名合并后的术语命中前 12（`derived/ranking_name_merged_ge5000w.csv`）**：

| 排名 | 人物 | 词数 | 术语总命中 | hashcash | b-money | bit gold | e-cash | timestamp | P2P | 双空格 | 接近度 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Adam Back** | 314,480 | **921** | **782** | 17 | 0 | 68 | 47 | 5 | 0.8869 | 0.7535 |
| 2 | Robert Hettinga | 715,362 | 509 | 6 | 0 | 0 | 476 | 6 | 21 | 0.4768 | 0.6613 |
| 3 | Jonathan Morton | 60,428 | 384 | 380 | 0 | **2** | 0 | 1 | 1 | 0.9520 | 0.7560 |
| 4 | Anonymous（合并池，勿当一个人看） | 767,544 | 139 | 6 | 18 | 0 | 100 | 15 | 0 | 0.5529 | 0.6955 |
| 5 | Hal（Finney 主地址） | 269,491 | 128 | 0 | 0 | 0 | 122 | 5 | 1 | 0.9168 | 0.7510 |
| 6 | Atom 'Smasher' | 10,729 | 113 | 113 | 0 | 0 | 0 | 0 | 0 | 0.5202 | 0.4985 |
| 7 | **Eric S. Johansson** | 46,751 | 112 | 108 | 0 | 0 | 0 | 1 | 3 | 0.9177 | **0.9566** |
| 8 | Hubert Chan | 11,162 | 103 | 102 | 0 | 0 | 0 | 0 | 1 | 0.9198 | 0.7889 |
| 9 | **Wei Dai** | 32,795 | 91 | 1 | **23** | 0 | 24 | **43** | 0 | 0.7833 | 0.7857 |
| 10 | Lucky Green | 99,294 | 87 | 0 | 0 | 0 | 87 | 0 | 0 | 0.3867 | 0.5765 |
| 11 | Kyle Hasselbacher | 7,131 | 82 | 82 | 0 | 0 | 0 | 0 | 0 | 0.7441 | 0.6612 |
| 12 | Ian Goldberg | 27,628 | 68 | 0 | 0 | 0 | 67 | 1 | 0 | 0.8202 | 0.7247 |

> "Anonymous" 是多个匿名发信地址被同名合并的结果，**不是一个人**；这一行专门用来提醒名合并会把匿名身份糊成一团。

---

## 8. 关键人物事实表（只列数字，不做断言）

全部来自 `derived/ranking_name_merged_ge5000w.csv`（名合并）与 `derived/watchlist.csv`（地址级）。**这些数字只是文本统计特征，不能推出任何人的身份。**

| 人物 | 名合并词数 | 地址数 | 双空格 | e-mail share | em dash | 句长 | I_share | 缩写/千词 | 接近度 |
|---|---|---|---|---|---|---|---|---|---|
| **Adam Back** | 314,480（自动名合并 3 地址）<br>**357,406 / 1,058 封**（人工核对的 6 地址并集） | 3 → **6** | 0.8869<br>**0.8895** | **0.0068**<br>**0.0099** | 0 | 22.31<br>23.14 | 0.778<br>**0.7830** | 10.18<br>10.09 | 0.7535 |
| **Wei Dai** | 32,795 | 1 | 0.7833 | 0.7895 | 0 | 27.86 | 0.732 | 6.98 | 0.7857 |
| **Hal Finney** | 主地址 `hfinney@shell.portal.com` 单独 **229,613 词 / 635 封**（显示名只有 "Hal"）；显示名 "Hal Finney" 另匹配 3 个地址共 26,101 词 | 4 | 0.9182（主）<br>0.883（名合并） | **0.0122**（主）<br>0.0 | 0 | 22.42（主）<br>20.36 | 0.735（主）<br>0.722 | 6.26（主）<br>8.16 | 0.7471（主）<br>0.7651 |
| **Nick Szabo** | 27,102 | 2 | 0.7914 | 0.7778 | 0 | 25.35 | **0.418** | 7.67 | 0.7515 |
| Timothy C. May | 1,327,145 | 6 | **0.3528** | 0.9227 | 0 | 23.25 | 0.641 | 12.45 | 0.7322 |
| Eric Hughes | 202,776 | 8 | 0.9099 | 0.2027 | 0 | **15.87** | 0.702 | 14.26 | 0.8202 |
| John Gilmore | 95,531 | 3 | 0.6922 | 0.4444 | 0 | 21.29 | 0.416 | 6.23 | 0.6927 |
| Perry E. Metzger | 186,935 | 8 | **0.4274** | 0.1667 | 0 | 18.66 | 0.727 | 15.74 | 0.6965 |
| Zooko Journeyman | 7,486 | 2 | 0.8931 | 0.8889 | 0 | 19.05 | 0.917 | 10.82 | 0.8805 |
| John Kelsey | 9,632 | 1 | 0.8561 | 1.000 | 0 | 24.32 | 0.764 | 14.53 | 0.9083 |
| Duncan Frissell | 185,634 | 2 | 0.8828 | 0.2708 | 0 | 20.54 | 0.551 | 10.00 | 0.7832 |
| Jim McCoy | 40,599 | 4 | 0.9034 | 0.000 | 0 | 35.00 | 0.761 | 1.77 | 0.6098 |
| Bill Stewart | 355,037 | 6 | 0.6717 | 0.1254 | 0 | 33.30 | 0.612 | 21.22 | 0.6121 |
| Robert Hettinga | 715,362 | 1 | 0.4768 | 0.5606 | 0 | 24.76 | 0.536 | 9.17 | 0.6613 |
| Jonathan Morton | 60,428 | 2 | 0.9520 | 0.9412 | 0 | 48.34 | 0.843 | 7.76 | 0.7560 |

**只记录、不解释的观察**：

- **Adam Back 有 6 个地址**在语料里（`aba@dcs.ex.ac.uk` 267,783 词 / 732 封、`adam@cypherspace.org` 46,478 / 232、`aba@dcs.exeter.ac.uk` 31,431 / 70、`aba@atlas.ex.ac.uk` 8,535 / 21、`aba@exe.ex.ac.uk` 2,960 / 2、`adam@hashcash.org` 219 / 1）。自动的"名合并"只并到前 3 个（314,480 词），因为另外 3 个 `From:` 显示名为空。**6 个地址合并后**：**357,406 词 / 1,058 封**，双空格 **0.8895**（13,737/15,444），em dash 0，`e-mail` share **0.0099**（6 vs 602，几乎只写 `email`），句长 23.14，`I_share` 0.7830，缩写/千词 10.09；术语命中 hashcash **782**、b-money 17、e-cash 95、timestamp 47、P2P 5、bitcoin 2。**与本轮 Satoshi 基线（0.9772 / share 1.0）在双空格与 `e-mail` 两项上都不同。**
- Hal Finney 的主地址 `hfinney@shell.portal.com` 有 **229,613 词 / 635 封**（本语料最大的作者之一），双空格 0.9182，但 `e-mail` share 只有 **0.0122**（也几乎只写 `email`）。
- Wei Dai 的 b-money 与 timestamp 命中都很高（23 / 43），双空格 0.7833，`e-mail` share 0.7895。
- Nick Szabo 的 `I_share` 只有 **0.418**（明显偏 `we`），与 Satoshi 的 0.714 差异最大的一项。
- Timothy C. May 的双空格率只有 **0.3528**（1.33 M 词），是本轮最低的一档之一。
- 语料里 **`satoshi` 只出现 5 次，全部是 "Masatoshi Shima"（Z-80 设计者）**；`vistomail` / `nakamoto` / `gmx.com` / `tutanota` 在两个语料里 **0 次**。即：**本轮语料里没有 Satoshi 本人任何已知地址的痕迹**。

---

## 9. 限制与偏差（必须一起读）

1. **em dash 特征在这批语料上失效**：扫描全部 246,430,563 字节，`E2 80 94`（U+2014）出现 **0 次**。语料并非纯 ASCII（高字节共 100,557 个），但逐一看过：
   - 绝大多数是**二进制附件/乱码**（uuencode、gzip、x86 机器码；如 `E2 80 B9` 3,567 次、`E2 80 B0` 1,596 次，上下文是 `ÿÿ‹ƒÃ` 这类字节串）；
   - 少量是 UTF-8 重音字母（`0xC3` 27,124 次）；
   - 唯一像样的排版字符是 87 个 `•`（`E2 80 A2`），来自 1997 年一封**垃圾邮件**（"•50% Discount for the month of July"）。
   
   即：**当时根本没人在这两个列表里打 em dash**（7-bit 邮件链路也传不了）。**不能用"不用 em dash"在这批人里选人**，这是本轮最重要的方法论修正。附带代价：这些二进制噪音被当文本计入了词数与句长，是部分作者"平均句长"虚高的原因之一（已在 §9.7 记）。
2. **`e-mail` vs `email` 有年代漂移**：1992–1994 基本写 `e-mail`（当时是标准写法），1996 之后 `email` 变主流。整体 `email` 独占 41.83%。**跨年代比较该特征需要按年份分层**，本轮未分层（可作为下一轮）。
3. **折行会稀释双空格率**：合并折行后用单空格连接，因此**落在折行处的句界被记成单空格**。按每行 ~72 字符估算，约 1–2% 的句界受影响。该偏差对所有人一致，但会整体压低率值。
4. **引用的处理**：只删 `>` 开头的引用行。cypherpunks 里大量 "So and so writes:" 式**非 `>` 引用**未被剔除，会把他人的文字计入作者。这是噪声源，尤其对高频辩论者。
5. **作者归并不可靠（实测有多离谱）**：9,194 个地址里约 30–40% 是一人多址（Adam Back 6 个地址、Eric Hughes 8 个、Timothy May 6 个、Bill Stewart 6 个，多因年代/机构变动）。本轮的"名合并"是启发式（显示名归一化），**同时产生过度合并（同名不同人）和漏合并**。实测漏合并的典型：**Adam Back 的 `aba@dcs.exeter.ac.uk`（31,431 词）与 `aba@atlas.ex.ac.uk`（8,535 词）显示名为空，自动归并完全没并到他名下**（§6.4 第 21、27 行就是这么两个"(无显示名)"）。反过来也有把不同人并一起的风险（例如多个 "Anonymous"、"Ben"、"Bill" 之类通用名）。表里"（无显示名）"的行只剩地址，无法可靠归并。**结论：任何按作者的行级数字都要先看它的地址数与显示名是否被人工核对过。**
6. **档案本身有损坏**：部分 `From:` 头被 MHonArc 破坏（例：`From: whitakerNeternity.demon.co.uk.demon.co.uk`），导致地址抽取错误或无地址。实测 **51 封** cypherpunks 消息抽不到可用地址（1993: 12、1994: 20、1995: 16、1997: 3），已在统计中跳过。另：两个语料**只有 2 个地址重合**（`ben@algroup.co.uk` Ben Laurie 1,202 词、`rdump@river.com` Richard Johnson 870 词），所以两个语料基本是独立人群——这也意味着本轮无法做"同一人在两个语料间的一致性检验"。
7. **MIME / 附件噪声未剥离**：只做了 quoted-printable / base64 解码；`multipart/*`、HTML 正文、PGP 密文块、附带二进制文件都还在正文里（实测全语料有 100,557 个高字节，绝大多数是二进制附件乱码）。cypherpunks 归档中带 `Content-Transfer-Encoding` 的消息约 0.2%（1994 年 37/15,087），hashcash 23%（QP，已解）。**PGP 块/代码/机器码会被计入词数与句长，推高部分作者的"平均句长"**（例：Graham-John Bullers 48.21、Jonathan Morton 48.34 明显是技术文本造成）。
8. **年份覆盖不均匀**：1992 仅 975 封（9 月才开始），1996–1997 各 2.2–2.7 万封。**1991 不存在**。hashcash 列表档案从 2004-03 才开始，**1997–2003 的 hashcash 列表讨论缺失**。
9. **样本量门槛的敏感性**：我用了"名合并 ≥5,000 词 + ≥100 句界"，602 人。换门槛（如 ≥1,000 词 → 1,318 人）排名会变。名单里的 5,000–7,000 词作者（如第 1 名 Michael H. Warfield 仅 6,310 词）双空格率的置信区间很宽。
10. **接近度分是启发式**：权重是我定的，分量是绝对距离归一。**换权重排序会变**（和 `satoshi-fingerprint-comparison.md` §二.1 的批评一样：分母/权重不统一 → 排名不稳固）。所有分量都在 CSV 里，可以自行重算。
11. **不同口径的基线不可混用**：本轮双空格基线 0.9772 来自"合并折行后"的口径，`satoshi-profile.md` 的 96.1%/94.8% 来自"只在物理行内"的口径；缩写 15.67 与 28.3 也是不同语料 + 不同词表。**跨文档引用时必须注明口径**。
12. **只到 1998 / 2012**：没有 1999–2003 的 cypherpunks，也没有 2008-10 之后的 hashcash。真正贴近 2008 的窗口（1999–2008）在本轮语料里是**空的**——这是最需要下一轮补的缺口。
13. **不做身份断言**：全部结果都是统计相似度与术语共现。上一轮的结论仍然成立——文字风格学在短文本、刻意的风格切换、以及多人共用写法的年代里，单独使用不可能定论。

---

## 10. 复算方法

```bash
cd /Users/daniel/workspace/satoshi/cypherpunks-hashcash-stylometry

# 1) 重下 cypherpunks 1992-1998（7 个文件，约 228 MiB）
bash fetch_cypherpunks.sh

# 2) 重下 hashcash mbox（Gmane NNTP，约 8 分钟）
python3 fetch_hashcash_nntp.py

# 3) 全部指纹计量（约 80 秒，两个语料一起）
python3 stylometry.py            # -> derived/author_stats.csv, message_index.csv, summary.json

# 4) 同口径重算 Satoshi 基线（用本机 pilot-mailfilter 的 metzdowd mbox）
python3 baseline_satoshi.py      # -> derived/metzdowd_satoshi_baseline.json

# 5) 人口分布、接近度排名、术语作者、关键人物表
python3 ranking.py               # -> derived/ranking_*.csv, population_distribution.json, keyword_*.csv, watchlist.csv

# 6) 年份时间线与术语首现
python3 timeline.py              # -> derived/keyword_timeline.json
```

### 落盘清单

| 路径 | 内容 |
|---|---|
| `cypherpunks-hashcash-stylometry/raw/cypherpunks/cyp-{1992..1998}.txt` | 原始年度档案（239,805,120 字节） |
| `cypherpunks-hashcash-stylometry/raw/hashcash/hashcash-gmane-nntp.mbox` | 原始 mbox（6,626,043 字节，1,013 封） |
| `.../raw/hashcash/…` + `evidence/nntp-xover-hashcash.tsv` | NNTP overview 索引 |
| `.../evidence/http-cyp-*.headers.txt` | 每个年度文件的 HTTP 响应头（200 / Content-Length / ETag） |
| `.../evidence/hashcash-nntp-evidence.json` | NNTP banner / GROUP / XOVER / 抓取结果 |
| `.../evidence/freelists-hashcash-archives.html` | freelists 403 页面（证明不可用） |
| `.../evidence/gmane-web-hashcash.html` | Gmane 网页 404 页面 |
| `.../evidence/hashcash-org-mlist.html` | hashcash.org/list 页面（指向 Gmane 与 freelists） |
| `.../evidence/venona-1992-early-months.txt` | 1992/03、05、06 各 1 封的实测计数 |
| `.../evidence/ranking-run.log` | 排名脚本完整输出 |
| `cypherpunks-hashcash-stylometry/derived/author_stats.csv` | **9,194 个地址的全部指标与计数** |
| `.../derived/message_index.csv` | **99,426 封邮件的逐封索引**（作者/日期/词数/句界/关键词） |
| `.../derived/ranking_name_merged_ge5000w.csv` | 602 人名合并排名（含百分位） |
| `.../derived/ranking_ge20000w.csv` / `ge5000w` / `all_ge1000w` | 地址级排名三个样本量档 |
| `.../derived/population_distribution.json` | 各指标分位数 + 判别力统计 |
| `.../derived/strict_signature_authors.csv` | 严格交集（本轮为空） |
| `.../derived/keyword_authors.csv` / `keyword_totals.json` / `keyword_timeline.json` | 术语聚合、总量、逐年与首现 |
| `.../derived/watchlist.csv` | 关键人物地址级明细 |
| `.../derived/metzdowd_satoshi_baseline.json` | 同口径 Satoshi 基线 + metzdowd 人群对照 |

### 语料指纹（SHA-256 前 16 位，用于核验重下结果一致）

| 文件 | 字节 | SHA-256[:16] |
|---|---|---|
| cyp-1992.txt | 2,254,089 | `0c2e56ee7b88326c` |
| cyp-1993.txt | 21,564,267 | `5034da979828fa24` |
| cyp-1994.txt | 34,176,952 | `376e93b215fa49cc` |
| cyp-1995.txt | 29,133,386 | `f0417eb3c4291eda` |
| cyp-1996.txt | 61,664,183 | `2ac28e6c545573a9` |
| cyp-1997.txt | 59,523,642 | `e6b23de800de07a2` |
| cyp-1998.txt | 31,488,001 | `f36ec73f4ce3eafe` |
| hashcash-gmane-nntp.mbox | 6,626,043 | `84bc4f369d0ee2dc` |

---

## 11. 下一轮最该补的两件事

1. **补 1999–2003 窗口**。本轮 cypherpunks 只到 1998、hashcash 列表只从 2004 开始，**中间 5 年是空的**，而 1999–2003 恰好是 b-money / bit gold / hashcash 讨论最密集且最接近 2008 的时段。来源候选：cypherpunks 的后继列表（`cryptography@metzdowd.com` 本机已有 2004–2008，1999–2003 需另找）、`cypherpunks@al-qaeda.net` 之类后期存档、以及 cryptome 的其它年份文件。
2. **用按年份分层的方式重做 `e-mail` vs `email`**。这个特征有强年代漂移（1992 几乎人人都写 `e-mail`，1998 之后 `email` 过半），不分层会给出错误印象。分层后它可能重新变得有判别力。
