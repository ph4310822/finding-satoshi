# MIT DSpace 未决候选复核：官方实体页/OAI 四字段闭合与全文去重

## 口径

复核工作区既有报告中的 MIT DSpace 未决候选。只接受 MIT 官方 DSpace 实体页或官方 OAI-PMH `GetRecord` 同时给出完整作者、完整题名、1990–2008（含）论文年份和明确 `Thesis (Ph.D.)`/`Thesis (Ph. D.)` 字段；再与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文（以及既有报告）按规范化作者+题名去重。普通论文、M.Eng./S.M.、超窗记录不升级。

官方 OAI 入口格式：`https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=...`

## 去重后的新增

### Michael Kaminsky — 2004 — *User authentication and remote execution across administrative domains*

- **作者**：MIT OAI `dc:creator`：`Kaminsky, Michael, 1976-`。
- **完整题名**：OAI `dc:title`：`User authentication and remote execution across administrative domains`。
- **年份**：OAI 博士描述明确为 `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2004.`，并有 `dc:date` `2004`。
- **博士字段**：同一条官方 OAI 记录还给出 `dc:description`：`Ph.D.`。
- **主题**：摘要明确是跨行政域用户认证、新型认证服务、远程登录/执行、网络文件系统中的授权与安全，属于网络安全/认证/分布式系统邻接。
- **官方证据**：[MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/fc75a492-7c93-4074-a521-6783620a08e6)；[MIT OAI GetRecord（handle 1721.1/28722）](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F28722)；[MIT handle](https://dspace.mit.edu/handle/1721.1/28722?show=full)。
- **去重结论**：在主文件及工作区既有 MIT 报告全文中未找到 Michael Kaminsky + 该完整题名的记录；因此这是本轮 **1 条严格新增**。仅报告博士事实与技术主题，不推断任何身份关系。

## 已闭合但重复 / 排除项

| 候选 | 官方 OAI 直接字段 | 处置 |
|---|---|---|
| *Mostly-static decentralized information flow control* | [OAI（1721.1/16717）](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F16717)：Andrew C. Myers；`Thesis (Ph.D.)...1999`；`Ph.D.` | 四字段已闭合，但主文件已有 Andrew C. Myers、1999、该题名（主文件约第1528行），**重复，不新增**。 |
| *Low power ad-hoc network for ground to air communication* | [OAI（1721.1/86501）](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F86501)：Joshua J. Stults；`Thesis (S.B. and M.Eng.)...2000`；`M.Eng.` | 年份和作者闭合，但明确是 **M.Eng.，不是 Ph.D.**，排除。实体页：[MIT](https://dspace.mit.edu/entities/publication/0639d197-7c39-480a-84c7-89c720991239)。 |
| *Distributed control of coded networks* | [OAI（1721.1/57776）](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F57776)：Fang Zhao；`Thesis (Ph. D.)...2010` | 明确 Ph.D.，但 **2010 超出 1990–2008 窗口**，排除。实体页：[MIT](https://dspace.mit.edu/entities/publication/1aee2211-c2fc-4d38-95c4-6b15d32c86c1)。 |
| *Decentralized information flow control for databases* | [OAI（1721.1/78363）](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F78363)：David Andrew Schultz；`Thesis (Ph. D.)...2012` | 明确 Ph.D.，但 **2012 超窗**，排除。实体页：[MIT](https://dspace.mit.edu/entities/publication/8f2be7dc-e0ee-4452-8a2b-25dae289e5f0)。 |
| *Secure Computation in Decentralized Systems* | [MIT 实体页](https://dspace.mit.edu/entities/publication/4de5ec4b-7c79-47f4-9a88-a4b00b21e725)；OAI 可见博士字段与日期为 2024 | **2024 超窗**，排除；不能因题名提到 decentralized/secure 计入历史窗口。 |

## 仍未形成新增的明确空白

- 本轮没有把实体页标题本身当作博士证据；对于无法得到窗口内 OAI 四字段组合的候选，不升级。
- 既有报告中的 MIT 严格新增 0 结论需要更新：至少 Michael Kaminsky 应从“待核”改为 **1 条去重后新增**；Andrew C. Myers 改为“已闭合但重复”；Joshua J. Stults 改为 M.Eng. 排除；Fang Zhao、David Andrew Schultz、Guy Zyskind 均因超窗排除。
- 本报告不修改主文件；新增条目仅写入此独立报告，供父代理决定是否纳入主文件。
