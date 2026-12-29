# MIT DSpace/OAI 1990–2008：安全、隐私、密码、分布式、P2P、传感器网络续扫（官方字段严格闭合／全文去重）

## 严格口径

- 时间窗：论文年份 **1990–2008（含）**；不以归档日期替代论文年份。
- 仅接受 MIT DSpace 官方详情页的四项同时闭合：`citation_author`（完整作者）、`citation_title`（完整题名）、`citation_publication_date`（论文年份）、正文/元数据中的明确 `Thesis (Ph. D.)` 或 `Thesis (Ph.D.)` 字段。
- 主题限：安全、隐私、密码学/受保护通信、分布式系统、技术性 P2P、网络系统或传感器网络；不因普通 `network`/`system` 关键词机械纳入。
- 与工作区全部 Markdown，尤其 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`，按规范化作者+完整题名全文去重。

## 本轮官方命中与复核

| 作者（官方 `citation_author`） | 完整题名（官方 `citation_title`） | 年份 | 官方博士字段 | 官方记录 | 主题 | 去重结论 |
|---|---|---:|---|---|---|---|
| Stephen McCamant（页面字段） | *Quantitative information-flow tracking for real systems* | 2008 | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2008.` | [MIT DSpace 1721.1/44903](https://dspace.mit.edu/handle/1721.1/44903?show=full) | 信息流安全、秘密输入/公开输出的泄露测量，属于安全/隐私 | **重复**：主文件已有 Stephen Andrew McCamant、2008、同题名（主文件第 518 行等）。作者字段的中间名差异不构成新记录。 |
| George J. Lee（页面字段：`Lee, George J. (George Janbing), 1979-`） | *CAPRI : a common architecture for distributed probabilistic Internet fault diagnosis* | 2007 | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2007.` | [MIT DSpace 1721.1/40316](https://dspace.mit.edu/handle/1721.1/40316?show=full) | 分布式系统、Internet 故障诊断/网络系统 | **重复**：主文件已有 George J. Lee、2007、同题名（主文件第 1388 行）。 |
| Todd P. Coleman（页面字段：`Coleman, Todd P. (Todd Prentice), 1977-`） | *Low-complexity approaches to distributed data dissemination* | 2006 | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2006.` | [MIT DSpace 1721.1/35286](https://dspace.mit.edu/handle/1721.1/35286?show=full) | 分布式数据传播、多发送者/多接收者通信 | **重复**：主文件已有 Todd Prentice Coleman、2006、同题名（主文件第 738、934 行）。 |
| Constantine Kleomenis Christakos（页面字段：`Christakos, Constantine Kleomenis, 1974-`） | *Distributed-in/ distributed-out sensor networks : a new framework to analyze distributed phenomena* | 2006 | `Thesis (Ph. D.)--Massachusetts Institute of Technology, School of Architecture and Planning, Program in Media Arts and Sciences, 2006.` | [MIT DSpace 1721.1/34183](https://dspace.mit.edu/handle/1721.1/34183?show=full) | 去中心化/分布式传感器网络 | **重复**：主文件已有 Constantine Kleomenis Christakos、2006、同题名（主文件第 739、935 行）。 |

## 结论

**本轮严格新增：0 条；返回空白。**

上述四条均由 MIT 官方详情页闭合作者、完整题名、论文年份和 Ph.D. 字段，但全部已在主文件全文出现。未发现可在同一严格字段、主题和全文去重条件下安全返回的新增 MIT DSpace/OAI 博士记录；主文件未修改。本空白不宣称 MIT 1990–2008 博士全集已数学意义上穷尽。