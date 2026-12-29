# Tom Pepper / Gnutella 复核

## 同时代作者与角色

[CNET，2000-03-14](https://www.cnet.com/tech/services-and-software/aols-nullsoft-creates-software-for-swapping-mp3s/)直接采访了 Tom Pepper，并将其身份写为 **Nullsoft product manager**。Pepper 解释了 Gnutella 与 Napster 的架构差异：用户彼此连接，形成 web/tree，而不是依赖中心化内容站点。他还说 Nullsoft 计划发布 source code，让用户查看和修改程序，并预计支持 Windows、Linux 等系统。

[Washington Post 2000-05-18 全文存档](https://marc.info/?l=cypherpunks&m=95920612410047&q=mbox)称 Justin Frankel 是 Gnutella 的创建者，并称 Tom Pepper 是“software co-creator”和另一名 Nullsoft employee。文章还区分了后来的 clone 作者 Bryan Mayland、Gene Kan、Ian Hall-Beyer、Spencer Kimball 等人与原始 Nullsoft 作者。

[WIRED 2000-03-15](https://www.wired.com/2000/03/open-source-napster-shut-down/)进一步写明 Frankel/Pepper 开发 Gnutella，AOL 将项目定性为 unauthorized freelance project 并关闭下载页面。

## 个人背景线索的来源审计

[Tom Pepper Wikipedia 页面](https://en.wikipedia.org/wiki/Tom_Pepper)记录：

- 1975-08-24 生于 Des Moines, Iowa；
- 与 Frankel 共同创办 Nullsoft；
- 后来在 AOL 与 Frankel、Stephen “Tag” Loomis 开发 SHOUTcast；
- 2004 年离开 AOL 后进入 RAZZ；
- 继续与 Frankel 合作 NINJAM。

本轮检查了该页面的 wikitext：生日和出生地的唯一参考是 Andrew Oram 的 *Peer-to-peer: harnessing the benefits of a disruptive technology*（O’Reilly，2001），而页面其余职业细节部分标为 citation needed。也就是说，1975/Iowa 并非无来源，但目前仍是一本 2001 年书籍的二手书目引用，尚未找到独立同期档案或原始个人资料。应记录为“有书目来源但未独立核实”，不能直接当作高置信度时区事实。

## NINJAM 代码 provenance 检查

取得 [Justin Frankel 的 NINJAM 仓库](https://github.com/justinfrankel/ninjam)。仓库 README 和历史文件显示：

- 当前仓库最早可见提交日期为 2010-08-16，但包含 `wdl_20070509.zip` 等历史快照；
- `ninjam/njclient.cpp` 文件版权头为 `Copyright (C) 2005 Cockos Incorporated`；
- git 历史最早提交者是 Justin Frankel，未发现 Tom Pepper 的提交身份或邮箱；
- 仓库中没有可靠的 `Tom Pepper`/`Pepper` 署名。

这意味着 NINJAM 可以作为 Frankel/WDL 生态的个人代码代理，但**不能作为 Tom Pepper 个人代码代理**。

## 代码与技术栈

原始 Nullsoft Gnutella 源码仍未找到。Wayback 的 `gnutella.nullsoft.com` CDX 当前返回空结果/不可用，直接尝试原始 `gnutella.exe` 也被 429 或 404 阻断。

因此：

- Windows/Linux 多平台计划来自 CNET 同期报道；
- Pepper 个人使用的语言和编译器未核实；
- 后续 clone 代码不能作为 Pepper 个人代码代理；
- NINJAM/WDL 只能作为 Frankel 生态和共同项目环境的非同期、非唯一归属代理。

## 画像对照

| 维度 | 结果 | 判断 |
|---|---|---|
| P2P 经验 | Gnutella 原始项目共同创作者/Nullsoft 产品负责人 | 强匹配 |
| 年代 | 2000 年 | 强匹配 |
| 生年 | 1975-08-24，O’Reilly 2001 书目被 Wikipedia 引用，尚无独立核验 | 暂定匹配，中低置信度 |
| 地点/时区 | Des Moines, Iowa，若成立则 UTC-6 | 中低置信度 |
| 网络理解 | 直接解释去中心化 web/tree 架构 | 强匹配 |
| 语言/平台 | 计划支持 Windows、Linux；个人语言未知 | 部分匹配 |
| 低曝光 | 比 Frankel 低，但仍是 Nullsoft/AOL 员工和公开发言人 | 部分匹配 |
| 源码 | 原始源码缺失；NINJAM 代码不能归 Pepper | 关键缺口 |

## 结论

CNET、Washington Post 和 Wired 将 Pepper 的角色提升为**同期明确的 Gnutella 共同创作者/Nullsoft 项目负责人**。1975/Iowa 线索有一个 2001 年 O’Reilly 书目来源，但尚未独立核实；不应把它当作确定的生日/时区证据。没有个人源码、编译器或可可靠统计的代码指纹，因此 Pepper 仍是强 P2P/作者身份候选，但不是已完成的代码匹配候选。