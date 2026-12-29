# Stanford SearchWorks 官方续核（第 4 轮）：智能相机与网络分布式安全（1990–2008）

## 严格口径

只接受 Stanford SearchWorks/PURL/Stanford Digital Repository 官方记录直接闭合的字段：完整作者、完整题名、1990–2008（含）年份、明确 `Ph.D.`/doctoral dissertation 属性；主题须直接属于智能相机/相机网络、网络安全、隐私、密码学、分布式系统、P2P 或网络系统。随后与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 按规范化“作者 + 完整题名”全文去重。搜索结果、普通馆藏、Tech Report、硕士论文、外部目录或仅凭题名相关性均不能替代博士字段。

## 本轮官方字段核验

### 1. Multi-camera vision for smart environments：官方闭合但超窗

- **作者**：Chen Wu。
- **完整题名**：*Multi-camera vision for smart environments*。
- **官方记录**：[Stanford SearchWorks 8931846](https://searchworks.stanford.edu/view/8931846)；官方 PURL/论文文件入口可由 [Stanford stacks 记录](https://stacks.stanford.edu/file/druid:cj622yy8009/thesis_ChenWu-augmented.pdf)核对。
- **官方 MODS 字段**：`note type="thesis"` 明确为 `Ph.D. Stanford University 2011`；摘要明确涉及 smart-camera architecture、distributed processing at each camera node、camera-network information sharing。
- **处置**：主题高度匹配，但博士年份为 **2011**，超出 1990–2008 窗口；确认排除，不进入新增，不改写为 2008。

### 2. Exploiting geometric information in camera networks：官方闭合但超窗

- **作者**：Zixuan Wang。
- **完整题名**：*Exploiting geometric information in camera networks*。
- **官方记录**：[Stanford PURL dq647zk0913](https://purl.stanford.edu/dq647zk0913)；SearchWorks 检索入口：[记录](https://searchworks.stanford.edu/view/10530934)。
- **官方 MODS 字段**：`note type="thesis"` 为 `Thesis (Ph.D.)--Stanford University, 2014`，`dateIssued` 为 2014；摘要明确为 camera networks/smart environments。
- **处置**：主题相关且字段闭合，但年份 **2014** 超窗；排除，不新增。

### 3. Application-driven design of distributed smart camera networks：仍待核

- **官方入口**：[Stanford SearchWorks 7950625](https://searchworks.stanford.edu/view/7950625)。
- 该入口目前能稳定确认题名及分布式智能相机主题；本轮未从 Stanford 官方可读字段取得同时闭合的作者、1990–2008 年份和 `Ph.D.` 属性组合。
- 工作区旧有 Stephan Hengstler/2009 线索此前已撤回为非 Stanford 官方字段结论，不能在本报告重新当作已确认排除依据。
- **处置**：**待核，不新增**。不得仅凭题名或外部记录写入主文件。

### 4. 网络分布式安全边界候选

- *Secure distributed time for secure distributed protocols*：[SearchWorks 4636382](https://searchworks.stanford.edu/view/4636382)。题名高度相关，但不能由该馆藏页直接闭合 Stanford Ph.D. 字段；公开论文材料呈 Dartmouth/DTIC 背景，且主文件已有 Sean W. Smith 核验对象，故不新增。
- *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS*：[SearchWorks bc865wh0982](https://searchworks.stanford.edu/view/bc865wh0982)。已有官方论文材料确认 Austin Che 的 Stanford M.S.，排除，不得升级为 Ph.D.。
- *PeerMix – A Peer-To-Peer Anonymous Network*：[Stanford PURL mp512fy0405](https://purl.stanford.edu/mp512fy0405/version/1)。官方 MODS/PURL 已标为 Robert McGrew 的 Data/Dataset，host 为 Undergraduate Theses, School of Engineering，无 Ph.D. 属性；明确排除。
- *Topics in systems reliability: storage, execution, and security*：[SearchWorks 12136863](https://searchworks.stanford.edu/view/12136863) / [PURL](https://purl.stanford.edu/pm201fc5284)。对应 Ali R. Mashtizadeh 的 2017 年博士论文，超窗排除。

## 主文件去重

本轮没有出现同时满足官方四字段、1990–2008 时间窗、目标主题且主文件不存在的记录。Adam Barth、Hovav Shacham、Di Qiu 等既有 Stanford 条目继续按规范化作者+完整题名去重，不重复返回。

## 严格结论

- **新增：0 条。**
- **待核：1 条**——*Application-driven design of distributed smart camera networks*（SearchWorks 7950625），缺官方可直接闭合的作者/窗口年份/Ph.D. 组合。
- **确认但超窗：2 条**——Chen Wu（2011）与 Zixuan Wang（2014），均为官方博士且主题相关，但不属于 1990–2008。
- 主文件未修改；没有任何候选可安全写入新增博士表。
