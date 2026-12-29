# 版本历史层：aMule pre-2008 提交与个人文件集合

## 1. 本轮推进

前几轮只看发布包和项目整体代码。本轮首次进入可访问的 Git 历史：

- 仓库：`https://github.com/amule-org/amule`
- 本地 clone：`blind-scan/history/amule-git/`
- 截止点：**2007-12-31 23:59:59 UTC**
- 截止提交：`1d0e97f2fbf699891d3ff14fdcde285cdd59172a`
- 截止点前提交总数：`7,520`
- 2008 年前提交作者计数（按 Git author 字符串）中，前列为：
  - `kry <kry@amule.org>`：2,298
  - `xaignar <xaignar@amule.org>`：1,476
  - `lfroen <lfroen@amule.org>`：943
  - `phoenix <phoenix@amule.org>`：792
  - `gonosztopi`：599

这些是版本控制元数据事实，不是身份推断。

## 2. 版本历史给出的具体 provenance

`src/Observable.h` 与 `src/ObservableQueue.h` 是最适合做小型文件历史验证的样本：

```text
commit a99de84e11f2a1a3ce1cc9e8c0828c36eb190b96
Author: xaignar <xaignar@amule.org>
Date:   2005-02-19 11:30:33 +0000
Subject: Adding a Observer/Observable pattern and a set of subclasses...
```

该提交新增：

- `src/Observable.h`：310 行左右；
- `src/ObservableQueue.h`：431 行左右；
- 合计约 741 行。

截至 2007 年底的 blame 统计：

| 文件 | 主要 author 字符串 | 行数 |
|---|---|---:|
| `Observable.h` | xaignar 264；ken 39；kry 3；leio 1 | 307 |
| `ObservableQueue.h` | xaignar 418；ken 13；kry 3；leio 1 | 435 |

这比项目版权头更强，因为它同时有创建提交和后续逐行归属。但仍要注意：Git blame 归属的是最后修改者，不等于最初设计者或唯一作者。

## 3. xaignar 文件集合

根据 2008 年前 `git log --author=xaignar -- src/` 收集其曾修改过的 C/C++ 文件，在截止提交提取仍存在的文件快照，得到一个**上界集合**：

- 112 个文件；
- 21,845 行；
- 这些文件不是“纯 xaignar 原创集合”，而是“xaignar 曾修改的文件集合”；
- 其余作者的行未被删除，不能把所有指标归给 xaignar。

文件级指标：

| 指标 | xaignar 曾修改文件集合 |
|---|---:|
| 文件数 | 112 |
| 行数 | 21,845 |
| tab 行 | 14,683（约 67.2%） |
| `if (` | 1,211 |
| `if(` | 115 |
| C 前缀类命中 | 74 |
| `bool f*` | 0 |
| wx 标记 | 2,014 |

这组数据有一个重要变化：修正扫描器后，aMule/xaignar 集合的 `if (` 比 `if(` 多，和早先错误口径下的结论不同；但是 tab 仍然占很高比例，`bool f*` 仍为 0。不能把“if 空格”单轴高分解释成作者身份。

## 4. 选定文件的代码与历史核验

### 4.1 `Observable.h`

- 首次新增提交：2005-02-19，author `xaignar`；
- 截止版本的版权头写 Mikkel Schubert / aMule Team；
- blame 的主要行仍是 xaignar；
- 代码为模板、wxMutex、Observer/Observable 机制，属于实际核心设计文件。

它是目前样本中**最接近“个人原创文件 + 技术相关 + 有历史提交”**的文件之一。但它只有约 307 行，且文件头明确允许/承认 aMule/xMule/lMule/第三方 lineage，因此只能列为后续验证对象，不能列为身份候选。

### 4.2 `ObservableQueue.h`

- 同一 2005-02-19 提交新增；
- 截止版本主要 blame 为 xaignar；
- 约 435 行；
- 与 `Observable.h` 构成约 741 行的同一功能簇。

这两个文件组合比单个项目整体评分更有意义，但规模仍不足以支持作者级结论。

### 4.3 `DownloadQueue.cpp`

截止版本 blame 显示多作者混合：

- xaignar 507 行；
- amulecvs 207 行；
- kry 142 行；
- ken 61 行；
- phoenix 61 行；
- 另有多个少量作者。

它不能作为单人代码样本，尽管 xaignar 是最大行数来源者。

## 5. 画像判断

目标代码画像中，较强的组合是：

```text
无 tab
+ if (x)
+ C 前缀类
+ bool fFoo
+ wx/Win32
+ 个人原创 provenance
```

xaignar 文件集合目前显示：

- `if (` 比 `if(` 多：局部相符；
- C 前缀类与 wx 标记存在：技术路线部分相符；
- tab 约 67.2%：与目标“tab 0”冲突；
- `bool f*` 为 0：冲突；
- 个人 provenance 已从 Git 历史得到，但集合仍是“曾修改文件”，不是纯原创代码。

因此本轮结论是：

> xaignar 获得了“版本历史可验证的技术作者样本”地位，但没有达到“代码画像高度匹配”的标准，也不能据此做任何身份判断。

## 6. 重要方法修正

旧版扫描器曾把 `if (` 后面捕获到的条件内容是否以空格开头，当作 `if` 与括号之间的空格。这是错误口径。现已改为直接分别统计：

```regex
\bif\s+\(
\bif\(
```

修正版：

- `blind-scan/code_fingerprint.py`
- `blind-scan/file_metrics.py`

此前报告中基于旧 `if_inner_space` / `if_inner_nospace` 的比例应以本轮修正结果为准。

## 7. 边界

1. GitHub clone 的部分 blob 访问受网络/partial clone fetch 波动影响；本轮报告只使用已经成功读出的提交、日志、blame 和文件对象，不把未取到的对象当作零。
2. xaignar 文件集合是 author-touch 集合，不是纯个人原创集合。
3. blame 是最后修改者归属，不等于设计者或全部作者。
4. aMule 本身是从 lMule/xMule/eMule 演化的多人项目，历史 lineage 会污染项目级代码风格。
5. 本轮没有使用目标人物姓名或主题名称作为召回关键词。

## 8. 下一步

- 对 `Observable.h` 与 `ObservableQueue.h` 逐提交抽取创建版本、后续修改和作者变化；
- 将 xaignar 的 112 个文件按 blame 行比例筛出 ≥80% 归属文件，重新计算画像；
- 对 `kry`、`phoenix`、`lfroen` 做同样的个人集合构建；
- 获取 FileZilla SVN 的可访问历史后，重复同一流程；
- 只把“足够行数 + 高 blame 纯度 + 画像接近”的文件集合送入文字与技术背景交叉验证。
