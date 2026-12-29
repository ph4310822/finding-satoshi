# “美国情报人员设计 Bitcoin”线索：事实记录

> 本文件暂时只保留可核查事实、原始材料入口和需要继续核对的事项。已删除关于因果关系、动机和“情报机构创造 Bitcoin”的推演，不把时间相邻或技术相似写成来源结论。

## 1. 已记录事实

### 1.1 1996 年匿名电子现金论文

公开资料中存在题为 **“How to Make a Mint: The Cryptography of Anonymous Electronic Cash”** 的报告，日期为 1996 年 6 月 18 日左右，署名包括 Laurie Law、Susan Sabett 和 Jerry Solinas。报告讨论电子现金的密码学、匿名性、可追踪性、双花和系统失败模式。

报告末尾包含：

> “It may well be concluded that these problems are best avoided by using a secure electronic payment system that provides privacy, but not anonymity.”

材料：

- [MIT 镜像：How to Make a Mint](https://groups.csail.mit.edu/mac/classes/6.805/articles/money/nsamint/nsamint.htm)
- [Internet Archive：How To Make A Mint](https://archive.org/details/HowToMakeAMintCryptographyElectronicCash/page/n1/mode/2up)
- [报告 PDF](http://ia904502.us.archive.org/24/items/CryptographyOfAnonymousElectronicCash/How%20to%20Make%20a%20Mint_%20The%20Cryptography%20of%20Anonymous%20Electronic%20Cash.pdf)

作者当时的机构身份、报告审批和发布背景仍应以原始文档或机构档案进一步核对。

### 1.2 Bitcoin 的公开账本和地址模型

Bitcoin 使用地址和密钥，而不是把用户实名直接写入账本。交易记录公开，地址之间的资金流可以被长期分析；现实身份是否能被关联，取决于地址复用、交易所 KYC、社交媒体、论坛、网络日志和用户操作等因素。

### 1.3 Satoshi 关于弱化“匿名”宣传的邮件

Martti Malmi 后来公开的 Satoshi 邮件档案中，包含 Satoshi 关于 Bitcoin 定位和宣传的讨论，其中有应弱化 “anonymous” 角度的表述。

材料：

- [Martti Malmi 的 Satoshi 邮件档案](https://github.com/mmalmi/mmalmi.github.io/blob/6e20611f204a9b9afd9e9f83e2ffe69754118465/satoshi/index.html)
- [Satoshi–Malmi 邮件镜像](https://bitcoin-takeover.com/satoshi/mirror/files/stylometry/raw/nakamoto-archive/src/mmalmi-satoshi.html)

需要继续保存邮件的完整日期、上下文和原文，而不是只引用摘句。

### 1.4 WikiLeaks 相关发言

2010 年 WikiLeaks 相关讨论中，Satoshi 曾写过：

> “WikiLeaks has kicked the hornet’s nest, and the swarm is headed towards us.”

这一内容来自 BitcoinTalk 时代的公开讨论。2011 年 4 月，Satoshi 给 Mike Hearn 的私人邮件中还出现过 “I've moved on to other things” 一类表述。两者不能合并为同一条论坛发言。

### 1.5 Gavin Andresen 与 CIA

公开历史材料显示：

- 2011 年 4 月，Satoshi 将 Bitcoin 网络警报密钥相关权限交给 Gavin Andresen；
- Gavin Andresen 在 2011 年 4 月 27 日的论坛发言中提到受邀介绍 Bitcoin；
- 后续资料将该活动与 CIA 接触联系起来。

材料：

- [Gavin Andresen，2011-04-27 帖子档案](https://www.ic.unicamp.br/~stolfi/bitcoin/projects-bitcoin/bitcointalk/Gavin_Andresen/noquotes/2011-04-27-190026.html)
- [Gavin Andresen，2011-06-20 帖子档案](https://www.ic.unicamp.br/~stolfi/bitcoin/projects-bitcoin/bitcointalk/Gavin_Andresen/split/2011-06-20-184841.html)

需要继续获取邀请邮件、演讲议程、演讲稿和参与人员等一手材料。

### 1.6 Snowden 文件与 NSA 对 Bitcoin 的追踪

2018 年报道的 Snowden 文件显示，NSA 至少在 2013 年积极研究和追踪 Bitcoin 用户。报道提到 OAKSTAR 和 MONKEYROCKET 等名称，并称 Bitcoin 是高优先级目标。

材料：

- [The Intercept：NSA 追踪 Bitcoin 用户的 Snowden 文件](https://www.intercept.com.br/2018/03/22/nsa-bitcoin-snowden/)
- [CyberScoop：NSA has been tracking bitcoin users since 2013](https://cyberscoop.com/nsa-bitcoin-oakstar-monkey-rocket/)
- [Investopedia：NSA worked to track down Bitcoin users](https://www.investopedia.com/news/nsa-worked-track-down-bitcoin-users-snowden-papers-reveal/)

仍需核对 Snowden 文件原始页码、项目名称、任务范围和日期。

### 1.7 Bitcoin 与 Tor 隐藏服务的去匿名化研究

学术研究表明，公开社交媒体信息、论坛信息和 Bitcoin 交易图可以被结合起来，用于关联 Tor 隐藏服务用户与 Bitcoin 活动。

材料：

- [When A Small Leak Sinks A Great Ship](https://arxiv.org/html/1801.07501v2)
- [Computers & Security 期刊版本](https://www.sciencedirect.com/science/article/abs/pii/S0167404818309908)
- [Deanonymizing Tor hidden service users through Bitcoin transactions analysis](https://dlnext.acm.org/doi/10.1016/j.cose.2019.101684)

“125 用户、20 个隐藏服务、46 个 WikiLeaks、22 个 Silk Road”等具体数字需要从论文正文和表格逐项核对，不能只依赖二手文章。

### 1.8 2020 年 Silk Road 相关 Bitcoin 没收

2020 年 11 月，美国司法部宣布提起民事没收行动，涉及约 69,370 BTC，价值当时超过 10 亿美元，资金与 Silk Road 相关。

材料：

- [美国司法部：没收价值超过 10 亿美元的加密货币](https://www.justice.gov/usao-ndca/pr/united-states-files-civil-action-forfeit-cryptocurrency-valued-over-one-billion-us)

从 2012 年相关交易到 2020 年约 8 年；从 Bitcoin 2009 年启动到 2020 年约 11 年。“15 年后”不是这组时间线的准确描述。涉及“54 笔交易”的具体说法需要对应原始起诉书、宣誓书或法庭附件。

## 2. 当前只保留的事实性结论

- 1996 年确有匿名电子现金研究报告，且末尾讨论了 privacy 与 anonymity 的区别；
- Bitcoin 的地址模型使交易不直接实名，但交易历史公开且可分析；
- Satoshi 的公开邮件中确有弱化 Bitcoin “匿名”宣传的表述；
- Satoshi 曾在 WikiLeaks 事件后发表 “hornet’s nest” 相关言论；
- Gavin Andresen 曾在 2011 年公开提到受邀介绍 Bitcoin，后续材料将其与 CIA 联系起来；
- Snowden 文件报道显示 NSA 至少在 2013 年以后关注 Bitcoin 用户识别；
- 学术研究证明 Bitcoin 交易图可以结合公开信息用于去匿名化；
- 美国司法机关在 2020 年追踪并没收了与 Silk Road 相关的大量 Bitcoin。

## 3. 尚未写入结论的待核查事项

以下事项不能仅凭上述事实确认：

- 1996 年报告是否直接影响 Bitcoin 设计；
- Satoshi 是否读过该报告；
- NSA 或 CIA 是否在 2008 年前接触、指导或资助 Bitcoin 开发；
- Satoshi 是否是美国情报人员；
- Gavin 的 CIA 活动是否导致 Satoshi 减少公开活动；
- Bitcoin 的追踪价值是否属于最初设计目的。
