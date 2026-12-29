# MIT DSpace/OAI 1990–2008 续审：安全、隐私、密码与分布式/P2P

## 检索与去重口径

- 时间窗：1990–2008（含）。
- 只保留 MIT DSpace 官方实体页能直接读出作者、完整题名、年份及 `Thesis (Ph.D.)`/博士属性的记录。
- 主题限于安全、隐私、密码/受保护通信、分布式系统或 P2P；不把一般 AI、网络或硕士记录升级为目标记录。
- 将作者+题名规范化后，与工作区 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` **全文**比对；全文主文件去重，不仅查已有表格。

## 严格新增

| 作者 | 年份 | 官方完整题名 | 主题判定 | MIT 官方记录 |
|---|---:|---|---|---|
| **Whay Sing Lee** | **1999** | *Mechanisms for efficient, protected messaging* | **直接：受保护消息/安全通信机制**。题名明确指向 protected messaging，属于安全通信；不将其夸大为密码学专论。 | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/ee9f7850-5247-4d47-8e2e-e421b1330978)；官方页字段显示 `citation_author=Lee, Whay Sing, 1967-`、`citation_publication_date=1999`，且学位说明为 `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 1999.` |
| **Roberto De Prisco** | **2000** | *On building blocks for distributed systems* | **直接：分布式系统基础构件**。属于分布式系统基础研究；题名本身不证明 P2P、隐私或密码学。 | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/c8325c1e-beea-4589-8c32-e800e533e21c)；[MIT 官方详情页](https://dspace.mit.edu/handle/1721.1/149909?show=full)；官方页字段显示 `citation_author=De Prisco, Roberto`、`dateCreated=2000`，且学位说明为 `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, February 2000.` |

### 去重核验

- 主文件全文未发现 **Whay Sing Lee + *Mechanisms for efficient, protected messaging*** 的作者+题名组合；故为新增。
- 主文件全文未发现 **Roberto De Prisco + *On building blocks for distributed systems*** 的作者+题名组合；故为新增。
- 两条均不是把搜索摘要或 DBLP 单独当作博士证据；判定以 MIT DSpace 官方实体页的作者、年份和 `Thesis (Ph.D.)` 字段为主。

## 命中但不是新增

| 条目 | 结果 |
|---|---|
| Leonard Newton Foner, 1999, *Political artifacts and personal privacy: the Yenta multi-agent distributed matchmaking system* | **重复**。主文件第 1359 行已有 MIT DSpace 记录；官方实体页为 [Foner/Yenta](https://dspace.mit.edu/entities/publication/cb46a4cf-3ba0-447b-bf12-c0ddb3a22a9f)。 |
| Andrew C. Myers, 1999, *Mostly-static decentralized information flow control* | **重复**。主文件第 1528 行已有记录；官方实体页为 [Myers](https://dspace.mit.edu/entities/publication/16693d4e-72bd-4651-87a9-887917863a01)。 |
| Emil Sit, 2008, *Storing and Managing Data in a Distributed Hash Table* | **重复**。此前 MIT 续审已记录；官方入口：[MIT DSpace](https://dspace.mit.edu/handle/1721.1/44711?show=full)。 |
| Thomas A. Lasko, *Spectral anonymization of data* | **重复**。此前主文件已有隐私记录；官方入口：[MIT DSpace](https://dspace.mit.edu/handle/1721.1/42055?show=full)。 |

## 本轮空白与边界

1. MIT DSpace 的博士集合入口可作为继续扫描的官方总入口：[Theses by Department](https://dspace.mit.edu/handle/1721.1/131022)。
2. 题名命中不能替代学位字段：S.M./M.Eng.、技术报告、会议论文及仅有 MIT 研究关联的记录继续排除。
3. 本轮未发现可在官方四字段和全文去重条件下安全新增的明确 P2P/匿名网络博士条目；新增集中在**受保护通信**与**分布式系统基础**。
4. “全文主文件去重”结果：本轮严格新增 **2 条**；明确重复 **4 条**；没有把缺字段候选计入新增。

## 结论

MIT DSpace/OAI 1990–2008 本轮新增 **2 条**：Whay Sing Lee（1999，受保护通信）与 Roberto De Prisco（2000，分布式系统）。这两条补足了此前“Lee 年份/学位未完整确认、De Prisco 仅有 DBLP 博士记录”的空白；Foner、Myers、Sit、Lasko 均已在主文件或既有续审中，排除重复。
