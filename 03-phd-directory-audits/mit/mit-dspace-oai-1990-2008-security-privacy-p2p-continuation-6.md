# MIT DSpace/OAI 1990–2008：密码、安全、隐私、分布式、P2P、网络、传感器续扫（官方字段严格闭合／按主文件去重）

## 严格口径

- 时间窗：论文年份 **1990–2008（含）**；不以归档日期替代论文年份。
- 仅接受 MIT DSpace 官方详情页直接闭合：`citation_author`（完整作者）、`citation_title`（完整题名）、`citation_publication_date`（论文年份），以及正文/元数据明确 `Thesis (Ph. D.)` 或 `Thesis (Ph.D.)`。
- 主题限密码学、安全、隐私、分布式系统、技术性 P2P、网络系统或传感器网络；不因普通关键词机械纳入。
- 与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区 Markdown 按规范化作者+完整题名全文去重。

## 严格新增（1 条）

| 作者（官方 `citation_author`） | 完整题名（官方 `citation_title`） | 年份 | 官方博士字段 | 官方记录 | 主题 | 去重结论 |
|---|---|---:|---|---|---|---|
| **David Paul Woodruff**（页面字段：`Woodruff, David Paul, 1980-`） | *Efficient and private distance approximation in the communication and streaming models* | **2007** | `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2007.` | [MIT DSpace handle 1721.1/42243（官方详情页）](https://dspace.mit.edu/handle/1721.1/42243?show=full) | 题名及论文主题直接涉及高效隐私保护距离近似、通信模型与流模型，属于隐私/受保护通信与网络理论方向 | 以规范化作者+完整题名检索主文件及工作区 Markdown 未命中；**去重后新增** |

## 已核验重复／排除

- **Paulina Varshavskaya**，2007，*Distributed reinforcement learning for self-reconfiguring modular robots*：官方页面四字段闭合，但主文件已有同记录（第 1389 行），重复。
- **Anand Srinivas**，2007，*Mobile backbone architecture for wireless ad-hoc networks : algorithms and performance analysis*：官方页面四字段闭合，但主文件已有同记录（第 1391 行），重复。
- **James Ross Goodman**，2000，*Energy scalable reconfigurable cryptographic hardware for portable applications*：官方页面闭合 `Thesis (Ph.D.)`，但主文件已有同记录（第 1405 行），重复。
- **Kiran K. Choudary**，2000，*A web-centric framework for secure and binding electronic transactions*：官方详情页作者、题名、年份可见，但未发现明确 `Thesis (Ph.D.)` 字段；按严格口径不升级（且旧记录为 S.M. 线索）。
- **Melanie Moy**，2004，*A secure architecture for electronic check processing*：官方详情页作者、题名、年份可见，但本次页面未闭合明确 Ph.D. 字段；不升级。

## 结论

**本轮严格新增：1 条（David Paul Woodruff）；空白 0 条。**

其余候选均因主文件去重或缺少官方明确博士字段而不返回。该结论不宣称 MIT 1990–2008 博士全集已数学意义穷尽。
