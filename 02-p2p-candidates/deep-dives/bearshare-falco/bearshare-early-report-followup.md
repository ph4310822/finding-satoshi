# BearShare 2.2.2 同期产品/安全档案补充

## 2001-04-30 安全报道

[Myce《Security vulnerability in BearShare 2.2.2》](https://myce.wiki/news/Security-vulnerability-in-BearShare-2_2_2____-1707/)日期为 2001-04-30，记录：

- BearShare 是 Free Peers, Inc. 的 Windows 文件共享程序；
- BearShare 2.2.2 及更早版本受影响；
- Windows 95/98/ME、Web Site feature 开启时，远程攻击者可以下载本地磁盘上未列入 shared list 的文件；
- 报道引用 BearShare 新闻中的 2001-04-01 版本提示：旧 BearShare servent 会被丢弃，应下载最新版本；
- 当时产品下载地址为 `bearshare.com/download.htm`。

这份同期报道从运行行为侧面确认 BearShare 2.2.2 的 Windows/Web Site/servent 架构和版本升级机制，也把 2001-04-16 的 `BEAR222.EXE` 历史记录放入实际产品运营时间线。但它不提供源码或 PE，不能用于 Vincent Falco 的个人代码风格统计。

## 作者和平台边界

报道只把产品归给 Free Peers, Inc.，没有出现 Falco 姓名。Falco 的作者归属仍依赖 C++ Alliance 和 2006 年法律报道；`BEAR222.EXE` 本体尚未取得。产品功能/漏洞可以作为 BearShare 项目证据，但不能把具体 Web Site 实现直接归给 Falco。