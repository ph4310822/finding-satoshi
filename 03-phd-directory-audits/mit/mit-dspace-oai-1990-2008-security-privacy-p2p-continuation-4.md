# MIT DSpace/OAI 1990–2008：未决候选续核（官方四字段闭合／主题安全隐私分布式P2P／主文件去重）

## 严格口径

- 时间窗：论文年份 1990–2008（含）；不以归档日期替代论文年份。
- 只接受 MIT DSpace 官方详情页/实体页可直接闭合的四字段：完整作者、完整题名、年份、明确博士属性（页面 `Thesis (Ph. D.)` / `Thesis (Ph.D.)`）。
- 主题限安全、隐私、分布式系统、网络系统或技术性 P2P；仅凭题名相关性不升级。
- 与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者+完整题名去重。

## 新增（1 条）

| 作者 | 年份 | 完整题名 | 官方四字段与主题证据 | 去重结论 |
|---|---:|---|---|---|
| **Ajay A. Deshpande** | **2008** | *Coverage problems in mobile sensing* | MIT 官方详情页：[handle 1721.1/46485](https://dspace.mit.edu/handle/1721.1/46485?show=full)；页面 `citation_author` 为 `Deshpande, Ajay A`，`citation_title` 为完整题名，`citation_publication_date` 为 `2008`，正文学位字段为 `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Mechanical Engineering, 2008.`。官方摘要直接描述 sensor networks 中跨网络的 measurement、communication、motion、computation 协调，以及 coverage/optimization 问题，属于分布式传感网络主题。 | 以规范化作者+完整题名检索主文件未命中；**去重后新增**。 |

## 已闭合但重复／排除

- **Minkyu Kim**，2008，*Evolutionary approaches toward practical network coding*：[MIT handle](https://dspace.mit.edu/handle/1721.1/45876?show=full)。官方页面闭合作者、题名、2008 和 `Thesis (Ph. D.)`；但主文件已经收录（同一 handle，主文件第 1390 行），**重复，不新增**。
- **Ji Li**，2008，*Agent organization in the knowledge plane*：[MIT handle](https://dspace.mit.edu/handle/1721.1/44414?show=full)。官方页面闭合作者、题名、2008 和 `Thesis (Ph. D.)`；主文件已有同作者同题名记录（主文件第 1393 行），**重复，不新增**。
- **Robert E. Beverly**，2008，*Statistical learning in network architecture*：[MIT handle](https://dspace.mit.edu/handle/1721.1/44210?show=full)。官方页面闭合四字段；主文件已有同作者同题名记录（第 911、991 行），**重复，不新增**。
- **You Zhou**，2008，*Computing network coordinates in the presence of Byzantine faults*：[MIT handle](https://dspace.mit.edu/handle/1721.1/46365?show=full)。官方作者字段显示 `Zhou, You, M. Eng.`，且该记录为 M.Eng.，不是 Ph.D.，**排除**。

## 结果

本轮 MIT DSpace/OAI 严格审计：**新增 1 条（Ajay A. Deshpande）；空白 0 条**。其余命中按主文件去重或因 M.Eng. 学位排除。该结果不宣称 MIT 1990–2008 全部博士论文已穷尽。
