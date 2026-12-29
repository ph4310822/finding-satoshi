# Jed McCaleb / eDonkey2000 复核

## 新增一手/同期报道：Los Angeles Times 2005

[The Los Angeles Times, “The Piracy Arms Race”, 2005-10-02](https://www.latimes.com/archives/la-xpm-2005-oct-02-fi-piracytwo2-story.html)提供了目前最强的 McCaleb 早期角色证据：

- 文章称 McCaleb 是 MetaMachine 的 **lead programmer**，该公司负责 eDonkey 文件共享软件；
- MetaMachine 只有少数员工，McCaleb 与编程团队在 Lower Manhattan、West 21st Street 一间小办公室工作；
- 文章称他和团队设计 eDonkey，使用户能够寻找和下载文件，并尽量避开 bogus/broken files；
- 文章引述他对 Napster 的看法：真正吸引他的是把大量用户硬盘组合成一个巨大的共享资源，而非单纯免费音乐；
- 文章称他是 Arkansas 人，曾在 UC Berkeley 学物理约一年，1994 年退学；随后在 San Francisco 做 coding mercenary，写 Apple Macintosh shareware 游戏；
- 2000 年左右，他因 Napster/P2P 概念而离职，回到 San Francisco 公寓开发自己的文件共享系统。

这份同期长篇报道比后来的 Wikipedia 资料更可靠地确认了：McCaleb 不是单纯创始人或 CTO，而是**实际 lead programmer**；也确认了他在 2000 年前后的美国地点和 Apple Macintosh 编程经历。

## 技术表述

报道描述 eDonkey 的技术特征：

- 文件按 segment 下载；
- 每个 segment 会被验证；
- 对文件名与实际内容不一致有内置保护；
- 团队持续处理搜索污染和 bogus files。

这些内容是记者对产品功能的总结，不能直接归为 McCaleb 的代码，但说明他长期参与 P2P 搜索、完整性验证和抗污染问题。

## 画像对照更新

| 维度 | 结果 | 判断 |
|---|---|---|
| P2P 经验 | 2000 起开发 eDonkey，2005 仍是 lead programmer | **极强匹配** |
| 生年 | 1975-06-08；2005 报道称 30 岁，基本一致 | 强匹配 |
| 地点/时区 | Arkansas→Berkeley→San Francisco；2005 Lower Manhattan | 北美匹配；2000 年可能 UTC-8，后来 UTC-5 |
| 个人编程 | 1990s Apple Macintosh shareware 游戏，2000 后独立开发 P2P | 强匹配 |
| C++/Windows | 原始 MetaMachine 软件为闭源 C++/Windows；但报道提到早期 Mac shareware | 项目匹配，个人早期平台复杂 |
| 密码学 | 同期报道未直接提密码学；后期资料提 Berkeley P2P/crypto 接触 | 仅方向性支持 |
| 低曝光 | 2005 仍小团队、安静的 lead programmer | 匹配 |
| 源码 | 原始源码仍不可得 | 关键缺口 |
| 文字指纹 | 有少量访谈引语，远不足以量化 | 无法评分 |

## 结论

McCaleb 现在是档案层面最强的 P2P 代码候选之一：同期报道直接称其为 lead programmer，并描述他从 Apple Macintosh shareware 到 eDonkey 的个人开发连续性。相比 Hearn，McCaleb 的实际代码作者身份和 C++ 项目证据更明确；相比 Marshall，他没有可比对的源码。仍不能把他识别为 Satoshi，因为原始 MetaMachine 源码缺失，且早期 Macintosh 经历不能直接映射到 Bitcoin v0.1 的 wxWidgets/Win32 风格。