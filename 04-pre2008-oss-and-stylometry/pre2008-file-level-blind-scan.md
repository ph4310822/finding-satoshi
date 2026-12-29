# pre-2008 个人文件集合盲筛：文件级结果

## 1. 目的与口径

前几轮对整个项目树评分会混入第三方库、生成代码和多人贡献。本轮改为逐文件扫描，优先使用：

- Difro `src/`
- xMule 1.9.5 `src/`
- BOINC 5.4.11 `clientgui/`
- FileZilla 3.0.0 beta2 源码树
- aMule 2.1.3 `src/`

扫描器：`blind-scan/file_metrics.py`。它按文件输出 tab、4 空格、`if (` / `if(`、大括号、注释、C 前缀类、`bool f*`、NULL、wx、OpenSSL 等指标。所有结果都是启发式统计，不是作者 attribution。

## 2. 文件级排名摘要

使用最低规模门槛：至少 80 行、至少 3 个 `if`。下面是按一个透明的初筛分数排序的前列。该分数只用于发现文件，不是身份概率：

| 项目 | 最高分文件 | 行数 | 主要原因 | provenance 结论 |
|---|---|---:|---|---|
| Difro | `maindialog.cpp` | 173 | 无 tab，全部 3 个 if 带空格，wx 调用多 | 小项目，但无 C 前缀类、无 f 布尔；不能支持作者匹配 |
| xMule | `listbase.h` | 481 | 无 tab，3/3 为 `if (`，wx 很多 | 文件头实际写明这是 wxListCtrl 派生/改造文件，原作者为 Vadim Zeitlin，xMule 版权头为 Theodore R. Smith；不能把风格归给单一人 |
| BOINC | `wizardex.cpp` | 739 | 无 tab，34/34 为 `if (` | 文件头明确：原始 wxWizard 作者 Vadim Zeitlin，修改者 Robert Cavanaugh / Robert Vazan；是第三方 wx 代码，不是 BOINC 核心作者文件 |
| aMule | `Observable.h` | 307 | 无 tab，3/3 为 `if (` | 文件头明确为 Mikkel Schubert 与 aMule Team，存在 xMule/lMule/eMule 衍生声明；小文件且不代表整个项目 |
| FileZilla | `viewheader.cpp` | 496 | 局部无 `if (` 命中优势，wx/C++ | 实际使用 tab；未见该文件个人版权头，不能归给 Project Leader |

## 3. 最重要的 provenance 纠正

### 3.1 xMule `listbase.h` 不能当作 Theodore Smith 的原创风格样本

文件头同时包含：

```text
Copyright (c) 2004 Theodore R. Smith
Name: wx/listctrl.h
Author: Vadim Zeitlin
```

因此它是基于 wxWidgets `wxListCtrl` 的派生/拷贝/修改文件。它的“无 tab + `if (`”正好可能来自 wxWidgets 上游，而不是 xMule 维护者。这个文件应从个人代码样本中降权或排除。

### 3.2 BOINC `wizardex.cpp` 是 wxWidgets 上游衍生代码

文件头写明：

```text
Author: Vadim Zeitlin
Modified by: Robert Cavanaugh / Robert Vazan
Licence: wxWindows licence
```

因此它不能作为 BOINC 作者的代码证据。它是本轮文件级排名最高的 BOINC 文件，但 provenance 明确排除其作为 BOINC 个人样本。

### 3.3 aMule `Observable.h` 有明确但混合的版权头

文件头写明：

```text
Copyright (C) 2005-2006 Mikkel Schubert
Copyright (C) 2005-2006 aMule Team
Any parts ... derived from the xMule, lMule or eMule project...
```

它可以作为“待进一步用版本历史拆分”的文件，但不能把 307 行全部归因于 Mikkel Schubert。

### 3.4 FileZilla 文件级排序仍受 tab 风格主导

FileZilla 的文件头和代码普遍使用 tab。即使某些文件在简单正则评分中靠前，也没有出现同时满足：

```text
无 tab + if (x) + f 前缀布尔 + 明确个人原创 provenance
```

的文件集合。

## 4. 盲筛结论

文件级扫描产生了几个“看起来更像”的文件，但 provenance 检查立即解释了其中最强的两个：

1. xMule `listbase.h` 的风格来自 wxWidgets 上游 `wx/listctrl.h` 传统；
2. BOINC `wizardex.cpp` 直接声明 Vadim Zeitlin 为原作者，是 wxWidgets 衍生代码。

这验证了文件级方法的价值：它不仅能找高分文件，也能发现项目树中的第三方代码污染。**当前没有一个文件集合同时具备高画像分数和可靠的目标项目个人原创 provenance。**

## 5. 当前不能推出的结论

- 不能因为 Theodore Smith 的版权头出现在 xMule 文件中，就把他与目标画像联系起来；
- 不能因为 BOINC 中某个 wx 文件风格接近，就把 Vadim Zeitlin 或 BOINC 开发者列为候选；
- 不能把 aMule 的 Mikkel Schubert 版权头等同于全部文件作者；
- 不能把局部代码风格相似解释成同一作者。

## 6. 下一步

下一阶段应从项目源码包转向真正的历史版本控制记录：

1. 获取 CVS/SVN/Git 的 pre-2008 revision history；
2. 对每个候选作者执行 `blame`/revision 聚合，建立其个人原创文件集合；
3. 排除 wxWidgets、TinyXML、PuTTY、libjpeg、libpng 等第三方目录；
4. 只在个人原创文件集合达到足够规模后计算画像；
5. 对高分集合再核对邮件文字和技术背景。
