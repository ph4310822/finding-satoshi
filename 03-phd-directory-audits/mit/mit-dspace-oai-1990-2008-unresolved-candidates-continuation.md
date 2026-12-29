# MIT DSpace 官方实体页/OAI：1990–2008 安全、密码、隐私、分布式/P2P 未决候选续核（全文去重）

## 严格口径

继续检查 MIT DSpace 官方实体页与新 OAI-PMH 入口（`https://dspace.mit.edu/server/oai/request`）。时间窗为 **1990–2008（含）**；只纳入官方记录直接闭合的四项：完整作者、完整题名、年份、明确博士属性（`Thesis (Ph.D.)` / `Thesis (Ph. D.)` / 等价 Ph.D. 字段）。主题须直接属于密码学、安全、隐私、分布式系统或技术性 P2P/网络系统。候选再与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` **全文**按规范化作者+完整题名去重；搜索结果、普通论文、M.Eng./S.M. 或缺博士字段均不升级。

## 本轮核查结果：严格新增 0 条

| 未决/新检索候选 | 官方入口 | 严格处置 |
|---|---|---|
| *Mostly-static decentralized information flow control* | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/16693d4e-72bd-4651-87a9-887917863a01) | 题名方向相关，但本轮公开可读结果未同时闭合主文件未收录的完整作者、1990–2008 年份与 Ph.D. 字段；不升级。 |
| *User authentication and remote execution across administrative domains* | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/fc75a492-7c93-4074-a521-6783620a08e6) | 安全/认证方向相关，但在未取得稳定官方四字段组合前保持待核；不以题名或搜索摘要推断博士属性。 |
| *Low power ad-hoc network for ground to air communication* | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/0639d197-7c39-480a-84c7-89c720991239) | 网络方向相关；本轮未闭合完整作者、年份、Ph.D. 字段及主文件去重键，不新增。 |
| *Distributed control of coded networks* | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/1aee2211-c2fc-4d38-95c4-6b15d32c86c1) | 分布式/网络方向命中，但当前证据不足以同时确认四个硬字段；不升级。 |
| *Secure Computation in Decentralized Systems* | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/4de5ec4b-7c79-47f4-9a88-a4b00b21e725) | 安全/去中心化方向相关；未取得官方直接博士字段和完整窗口字段组合，保持待核。 |
| *Decentralized information flow control for databases* | [MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/8f2be7dc-e0ee-4452-8a2b-25dae289e5f0) | 信息流安全/数据库方向相关，但不能仅由实体页标题升级为 Ph.D. 新记录。 |

## 与主文件及既有轮次的去重结论

- 主文件已经覆盖此前闭合的 MIT 博士记录，包括 Foner、Kevin Edward Fu、George J. Lee、Emil Sit、Thomas A. Lasko、Maxwell N. Krohn、Stanisław Jarecki、Tingting Mao 等；本轮不重复返回。
- 既有轮次已明确排除的 P2P 题名（Goyal、Schmidt、Youll）仍分别是 M.Eng./M.Eng./S.M.，不因再次检索升级。
- 本轮新命中/未决实体页均没有在当前可稳定读取的官方证据中同时闭合“作者+完整题名+1990–2008 年份+明确 Ph.D.”；因此不写入主文件，也不把题名相关性当作学位事实。

## 结论

**MIT DSpace/OAI 本轮严格新增：0 条；返回空白。**

保留的结构性待核空白是：上述实体页若要继续，必须逐条取得 MIT OAI `GetRecord` 或实体页完整元数据中的 `dc.creator`、`dc.title`、年份及 `dc.description`/degree 博士字段；在四字段和全文去重同时闭合前，不进入新增表。
