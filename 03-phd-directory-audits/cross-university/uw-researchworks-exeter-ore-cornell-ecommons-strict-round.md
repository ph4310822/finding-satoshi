# UW ResearchWorks / Exeter ORE / Cornell eCommons：严格续审（1990–2008）

检索口径：只接受官方仓储记录直接给出完整作者、完整题名、1990–2008（含）年份，以及明确博士属性（Ph.D./PhD thesis/doctoral dissertation）；主题须属于安全、隐私、密码学、分布式系统或 P2P。按主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文以规范化作者+完整题名去重。搜索摘要、普通论文、技术报告、硕士/不明学位记录不升级。

## 结果

**严格新增：0 条；返回：空白。** 主文件不变。

### Cornell eCommons

本轮直接读取 Cornell 官方 eCommons 元数据，发现三个方向高度相关的候选：

- [Ashwin Kumar VenkataNaga Machanavajjhala — *Defining and Enforcing Privacy in Data Sharing*](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)：官方字段给出完整作者、题名、`dc.date.issued=2008-07-31`、`dc.type=dissertation or thesis`，摘要明确隐私、匿名数据发布和访问控制；但公开条目没有直接显示 `Ph.D.`/博士学位授予字段，故按严格口径仍为待核，不新增。该题名已在主文件待核记录中出现，亦不能重复添加。
- [Vivek Vishnumurthy — *Substrate Support for Peer-to-Peer Applications*](https://ecommons.cornell.edu/entities/publication/637c3486-13fa-498c-8e10-af000202fcf1/full)：官方字段给出作者、题名、`dc.date.issued=2008-08-13`、`dc.type=dissertation or thesis`，摘要明确 P2P 负载均衡和最近邻发现；但没有直接 `Ph.D.` 字段，故不升级为完整博士记录。
- [Adina Crainiceanu — *Answering Complex Queries in Peer-to-Peer Systems*](https://ecommons.cornell.edu/entities/publication/d9c32022-051f-4301-b323-cec5d3830ede/full)：官方字段给出作者、题名、`dc.date.issued=2006-02-08`、`dc.type=dissertation or thesis`，摘要明确分布式 P2P 数据查询；但没有直接 `Ph.D.` 字段，故不升级。

上述 Cornell 条目虽在官方集合 “Cornell Theses and Dissertations” 中，严格字段仍是 `dissertation or thesis`，不能把集合名称自动等同于 Ph.D.；因此全部保持“待核/空白”，不写入主表。

### UW ResearchWorks

官方检索继续命中隐私、安全、网络及分布式相关条目，但本轮没有取得一个同时满足：完整作者、完整题名、1990–2008 年份、明确 Ph.D./doctoral dissertation 字段、且主文件未收录。此前命中的 *Efficient and Secure Media Delivery* 已是主文件记录；*Privacy and Performance in Social Overlay Networks* 为 2012–2014，超出窗口。其余结果为后窗、非目标主题、已收录或缺少博士字段，均排除。

官方入口：[ResearchWorks Dissertations and Theses](https://digital.lib.washington.edu/researchworks/handle/1773/4888/discover)；[ResearchWorks 搜索](https://digital.lib.washington.edu/researchworks/search?scope=24db75a0-2e2f-4bd6-bf81-9ae52decdf3d)。

### Exeter ORE

本轮搜索与官方 ORE 入口复核仍未找到同时具备四字段的 1990–2008 安全、隐私、密码学、分布式或技术 P2P 博士记录。命中内容主要是现代（超出窗口）博士条目、法律/版权 P2P 材料、一般社会/政治主题，或缺少直接可读的年份与 PhD 字段；不升级。

官方入口：[ORE repository](https://ore.exeter.ac.uk/repository/handle/10036/105)；[Doctoral Theses 集合](https://ore.exeter.ac.uk/repository/handle/10036/13624)。

## 去重与结论

- Cornell 的 Machanavajjhala 题名已在主文件待核节出现；其余两个 Cornell 题名虽然本轮官方元数据完整度更高，但仍缺显式 Ph.D. 字段，不能新增。
- UW 无新的四字段齐全记录；Exeter 无新的四字段齐全记录。
- **本轮新增 0；空白。** 这表示严格证据门槛下没有可安全写入的增量，不声称三个仓储的 1990–2008 博士全集已穷尽。
