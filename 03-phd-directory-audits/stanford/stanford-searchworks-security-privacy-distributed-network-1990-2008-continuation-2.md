# Stanford SearchWorks 官方续核（第 2 轮）：1990–2008 安全、隐私、分布式、网络博士目录

## 口径与去重

继续只接受 Stanford SearchWorks/PURL/Stanford Digital Repository 官方记录可直接闭合的字段：完整作者、完整题名、1990–2008（含）年份、明确 Ph.D./doctoral dissertation 属性；主题须是安全、隐私、密码学、分布式系统、P2P 或网络系统。与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者+完整题名去重。搜索结果、普通论文、Tech Report、硕士论文和外部目录不替代博士字段。

## 本轮复核结果

### 1. 新发现的 SearchWorks/PURL 命中均不在时间窗

- *Low-latency and robust peer-to-peer video streaming* — Stanford PURL [sp047bn0313](https://purl.stanford.edu/sp047bn0313)。官方 MODS 直接给出作者 **JeongHun Noh**、题名、`Thesis type: Ph.D. Stanford University 2011`，`dateIssued: 2010, c2011`。主题虽为 P2P 视频流，但年份超出 1990–2008，排除。
- *Peer-to-peer video streaming with interactive region-of-interest* — Stanford PURL [dj419jq8315](https://purl.stanford.edu/dj419jq8315)。官方 MODS 直接给出作者 **Aditya Atul Mavlankar**、`Thesis (Ph. D.)--Stanford University, 2010`，年份超窗，排除。
- *Graph algorithms for systems design* — Stanford PURL [sz057dp7669](https://purl.stanford.edu/sz057dp7669/version/1)。官方 MODS 显示 **Alexandra Marie Porter**、`Thesis Ph.D. Stanford University 2022`，年份超窗，且非本轮历史窗口，排除。

### 2. 既有命中与主文件去重/排除状态保持不变

- *Design and analysis of privacy policies*（Adam Barth）、*Improving SSL's Performance in Software*（Hovav Shacham）和 *Security from Location*（Di Qiu）已在主文件，不新增。
- *PeerMix – A Peer-To-Peer Anonymous Network* 已由官方 PURL/MODS 核验为 **Robert McGrew 的 Data/Dataset、Undergraduate Theses**，无博士属性，排除。
- *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS*（Austin Che）为 Stanford **M.S.**，排除。
- *Application-driven design of distributed smart camera networks*（SearchWorks [7950625](https://searchworks.stanford.edu/view/7950625)）仍未取得可直接闭合的作者+1990–2008年份+Ph.D.字段组合，不升级。
- *Secure distributed time for secure distributed protocols*（SearchWorks [4636382](https://searchworks.stanford.edu/view/4636382)）不能由馆藏记录证明 Stanford Ph.D.，且主文件已有 Sean W. Smith 核验对象，不重复。

## 严格结论

**新增：0 条。空白。** 本轮没有发现同时满足官方四字段、1990–2008时间窗、目标主题且经主文件全文去重后仍可安全写入的新 Stanford 博士记录。这里的“空白”仅表示本轮严格增量为空，不表示 Stanford 1990–2008 相关博士全集在数学意义上已穷尽；主文件未修改。
