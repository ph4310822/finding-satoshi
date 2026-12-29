# Jordan Ritter / Napster 复核

## 身份和角色

[Jordan Ritter 资料](https://en.m.wikipedia.org/wiki/Jordan_Ritter)记录：

- 1978-02-01 生于 Northridge, California；
- 1998 年离开 Lehigh University，搬到 Boston；
- Napster 早期负责协议和 backend 软件，1999 年 6 月接手 server 开发；
- 负责负载均衡、MySQL/Oracle 数据库整合、full-mesh server linking、部署、网络安全和基础设施；
- 1999 年 9 月随 Napster 搬到 Silicon Valley。

这些个人资料主要引用 Joseph Menn 的 Napster 书籍和相关采访/回顾，部分 Wikipedia 页面仍是二手整理；但角色描述与早期 Napster 历史资料相互一致。

## 同时代网络文字

2000 年 2 月 [vuln-dev 邮件存档](https://marc.info/?l=vuln-dev&m=95015235501179&q=mbox)保留了 Ritter 关于 Napster 安全/协议讨论的引用。邮件上下文显示他参与 Napster 协议与安全问题的公开讨论，而不是普通用户。这是少量、技术性但非完整的个人文字样本。

## 源码和代码 provenance

本轮没有取得 Napster 原始 server/client 源码。Ritter 的后续开源项目链接存在，但 GitHub API 当前返回 403，且没有把后续代码直接回溯到 1999 年 Napster server 的可靠链路。

Napster 与 Bitcoin v0.1 的主要差异不是简单的语言差异，而是架构和产品层级：Ritter 主要负责中心化服务端、数据库、负载均衡和安全基础设施，不是 Windows GUI 客户端作者。即使其后端使用 C/C++，也不能据此对照 Bitcoin 的 wxWidgets/Win32 GUI 风格。

## 画像对照

- P2P：强，Napster protocol/backend 核心；
- 年代：1999–2000；
- 生年：1978，接近窗口上沿；
- 地点：California、Boston、Silicon Valley，北美；具体 2000 时区从 Boston/California 迁移，不能简单固定；
- 语言：后端语言未从个人源码独立核实；
- Windows 桌面：弱，主要为服务端/后端架构；
- 低曝光：早期技术核心但后来创业公开度增加；
- 源码：Napster 原始代码缺失；
- 代码指纹：无法统计。

## 结论

Ritter 是真实的早期 P2P 核心架构工程师，但更准确的标签是**中心化 Napster 后端/协议架构负责人**，而非 Bitcoin 风格的 Windows 桌面 C++ 客户端作者。其年龄和北美背景匹配，平台和架构证据则明显偏离当前画像。