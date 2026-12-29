# 原始 Nullsoft Gnutella 源码可得性

## 新增同期来源：Wired，2000-03-15

[WIRED《Open-Source 'Napster' Shut Down》](https://www.wired.com/2000/03/open-source-napster-shut-down/)直接写明：

- Justin Frankel 和 Tom Pepper 是 Nullsoft/Winamp 的创始人，并开发 Gnutella 文件共享工具；
- Gnutella 项目在公开发布数小时后被关闭；
- AOL 发言人 Josh Felser 称其为“unauthorized freelance project”，并表示提供下载的网站已被撤下；
- Slashdot 传播后，数千次下载导致 beta 页面关闭；
- 页面在撤下前说计划建立约 1,000 人的 closed beta group，测试网络稳定性，目标是 1.0 release；
- 文章称作者不能进一步评论，且 AOL 员工可能无法继续开发。

## 新增同期来源：Slashdot，2000-03-14

[Slashdot 原始故事的 Arquivo.pt 快照](https://arquivo.pt/wayback/20190923093551mp_/https://slashdot.org/story/00/03/14/0949234/open-source-napster-gnutella)保存了当时的公告和评论。公告写明：

- Gnutella 当时为 version 0.48；
- 现有版本是 Windows-only；
- 计划到 version 1 发布 source 和其他操作系统客户端；
- source 当时“not currently available”；
- 发布页面因 Slashdot effect 导致下载停止。

评论中还出现了“primary host”“servants”“连接其他节点”等对当时客户端启动/发现机制的用户观察。这些是用户评论，不应当当作原作者技术文档；但它们与项目随后被关闭的时间线一致。

该快照直接支持：原始 Nullsoft Gnutella 计划公开源码，但在 0.48/Windows-only 阶段源码尚未公开，随后下载站被关闭。因此后续 clone 源码不能自动归给 Frankel/Pepper。

## 代码结论

截至目前仍没有取得原始 Nullsoft `gnutella.exe` 以外的可验证源码快照。Wayback `gnutella.nullsoft.com` CDX 当前返回空结果；直接原始文件请求没有获得 PE。后续 Gnutella clone 源码必须与原始 Nullsoft 项目分开。

Tom Pepper 的个人语言、编译器和代码风格仍未知。