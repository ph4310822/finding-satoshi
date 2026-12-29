# MIT DSpace/OAI 1990–2008：安全、隐私、分布式/P2P 继续扫描（全文去重）

检索范围：MIT DSpace 官方实体页与新 OAI-PMH `https://dspace.mit.edu/server/oai/request`；时间窗 1990–2008（含）。本轮只接受 OAI/官方详情直接给出完整作者、题名、年份和 `Thesis (Ph.D.)`/`Thesis (Ph. D.)` 的记录，并与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文去重。

## 本轮结果：空白（新增 0 条）

| 命中 | 官方核验 | 处置 |
|---|---|---|
| George J. Lee, 2007, *CAPRI: A Common Architecture for Distributed Probabilistic Internet Fault Diagnosis* | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/40316?show=full)；OAI `oai:dspace.mit.edu:1721.1/40316` 直接写明 `Thesis (Ph. D.)`、2007，且摘要描述 distributed diagnostic agents | **重复**：主文件第 1388 行已有该作者+题名+handle |
| Luis Francisco G. Sarmenta, 2001, *Volunteer Computing* | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/16773?show=full)；OAI `oai:dspace.mit.edu:1721.1/16773` 直接写明 `Thesis (Ph. D.)`、2001，摘要涉及 Internet volunteer computing、fault tolerance、scalability | **重复**：主文件第 903/983 行已有该作者+题名+handle |
| Siddhartha Goyal, 2003, *A service discovery framework for a peer-to-peer network* | [MIT 实体页](https://dspace.mit.edu/entities/publication/c01ba7ea-0c27-4e4d-87b6-c84b724e8809)；OAI `1721.1/29666` 明确为 `Thesis (M.Eng.)`，不是 Ph.D. | **排除**，不能进入博士主表 |
| Justin Michael Schmidt, 2003, *A framework for peer-to-peer applications* | [MIT 实体页](https://dspace.mit.edu/entities/publication/6112a6b8-9f20-46cd-ab19-3d8dac44a728)；OAI `1721.1/87886` 明确为 `Thesis (M.Eng.)` | **排除**，不是 Ph.D. |
| James E. Youll, 2001, *Peer to peer transactions in agent-mediated electronic commerce* | [MIT 实体页](https://dspace.mit.edu/entities/publication/9971ee83-a234-478b-9372-f576cf516cf8)；OAI `1721.1/8267` 明确为 `Thesis (S.M.)` | **排除**，不是 Ph.D. |

## 去重结论

- 以作者+完整题名规范化后，对主文件全文检索；Lee 与 Sarmenta 均已存在，未复制写入。
- P2P 题名命中 Goyal、Schmidt、Youll 虽然主题相关，但官方 OAI 学位字段分别是 M.Eng.、M.Eng.、S.M.，故不能升级为博士记录。
- 本轮 MIT DSpace/OAI 严格新增：**0 条；返回空白**。
