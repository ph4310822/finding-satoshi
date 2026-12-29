# MIT DSpace/OAI 1990–2008：SDSI、移动分布式安全与隐私候选续核（PhD字段闭合／主文件去重）

## 严格口径

- 时间窗按论文年份：1990–2008（含），不以 OAI 归档日期替代论文年份。
- 只接受 MIT DSpace 官方实体/handle 或 MIT OAI `GetRecord` 可直接读出的完整作者、完整题名、论文年份和明确博士字段（`Thesis (Ph.D.)` / `Thesis (Ph. D.)`）。
- NDLTD、DBLP、搜索结果仅作线索；不能替代 MIT 官方博士字段。
- 与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 做作者＋题名＋handle 全文去重；主文件已有者不再次返回。

## 本轮官方 OAI 复核

| 候选 | MIT OAI 四字段 | SDSI／移动分布式安全隐私相关性 | 去重/结论 |
|---|---|---|---|
| **Leonard Newton Foner** | *Political artifacts and personal privacy : the Yenta multi-agent distributed matchmaking system*；1999；OAI `dc:creator=Foner, Leonard Newton`；`Thesis (Ph.D.)--MIT, School of Architecture and Planning, Program in Media Arts and Sciences, 1999.`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F61104) | 摘要明确 multi-agent、strong cryptography、decentralization、个人信息隐私与不依赖单点信任。 | **重复**：主文件已有 Foner、1999、同题名及 handle `1721.1/61104`（主文件第1359节）。 |
| **Magdalena Balazinska** | *Fault-tolerance and load management in a distributed stream processing system*；论文年份 2006（OAI 另有 2005/2006 日期）；`Thesis (Ph. D.)--... February 2006`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F35287) | 分布式流处理、节点/网络故障、网络分区、复制、可用性/一致性。 | **重复**：主文件已有 Balazinska、2006、同题名及 `1721.1/35287`（第737、933节）。 |
| **Emil Sit** | *Storing and managing data in a distributed hash table*；2008；`Thesis (Ph. D.)--... 2008`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F44711) | 明确 decentralized DHT、复制维护、网络/机器故障及大规模 P2P 存储。 | **重复**：主文件已有 Sit、2008、同题名及 `1721.1/44711`（第1392节）。 |
| **Thomas A. (Thomas Anton) Lasko** | *Spectral anonymization of data*；2007；`Thesis (Ph. D.)--... 2007`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F42055) | 数据匿名化、重识别/预测披露风险与隐私保护。 | **重复**：主文件已有 Lasko、2007、同题名及 `1721.1/42055`（第908、988节）。 |

## 明确排除（PhD字段未闭合）

| 候选 | 官方 OAI 字段 | 结论 |
|---|---|---|
| David Dryjanski | *Practical Mobile Proactive Secret Sharing*；2008；`Thesis (M. Eng.)--... 2008`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F45993) | 移动主动秘密共享、拜占庭故障和分布式设置高度相关，但明确 **M.Eng.**，不是 PhD。 |
| Joseph Timothy Foley | *Security approaches for Radio Frequency Identification systems*；2007；`Thesis (S.M.)--... 2007`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F38710) | RFID 安全、隐私、认证、秘密管理与访问控制相关，但明确 **S.M.**，排除。 |
| Hooman Katirai | *A theory and toolkit for the mathematics of privacy : methods for anonymizing data while minimizing information loss*；2006；OAI 为两个 `Thesis (S.M.)` 字段；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F34526) | 隐私与匿名化高度相关，但明确 **S.M.**，排除。 |
| Natan Tsvi Cohen Cliffer | *Decentralized information flow control on a cluster*；2007；`Thesis (M. Eng.)--... 2007`；[OAI](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F45985) | 分布式信息流安全相关，但明确 **M.Eng.**，排除。 |

## 主文件去重与结论

- 本轮严格闭合 PhD 字段的记录（Foner、Balazinska、Sit、Lasko）均已在主文件，全部去重。
- 移动/安全隐私方向最贴近的 Dryjanski、Foley、Katirai、Cliffer 均被 MIT 官方字段明确标为 M.Eng./S.M.，不能以题名或摘要升级。
- **严格新增：0 条；主文件不修改。**
- 本轮未发现可同时满足“MIT官方作者＋完整题名＋1990–2008论文年份＋明确 PhD 字段＋主文件未收录”的新 SDSI/移动分布式安全隐私候选。
