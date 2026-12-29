# Cornell eCommons、NYU、UW ResearchWorks：未决候选续审（1990–2008）

## 检索与去重口径

本轮继续只接受 Cornell eCommons、NYU 官方论文/学位页面或官方仓储、UW ResearchWorks 直接可核验的完整字段：**完整作者、完整题名、1990–2008（含）年份、明确 Ph.D./PhD thesis/doctoral dissertation 属性**。主题限于安全、隐私、密码学、分布式系统或技术性 P2P。先与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者+完整题名去重，再与既有续审文件交叉去重。搜索摘要、DBLP 单独记录、普通论文/技术报告、`dissertation or thesis` 但无明确 Ph.D. 字段的记录，不升级。

## Cornell eCommons

- **Ashwin Kumar VenkataNaga Machanavajjhala — _Defining and Enforcing Privacy in Data Sharing_**（2008）：官方 eCommons 条目直接给出作者、题名、2008-07-31 和 `dc.type=dissertation or thesis`，摘要明确匿名数据发布、隐私和访问控制；但公开官方元数据仍未直接给出 Ph.D./degree 字段，PDF 在本环境无法稳定绕过 WAF。该作者+题名已在主文件未决节出现，**不新增**。[官方条目](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)
- **Vivek Vishnumurthy — _Substrate Support for Peer-to-Peer Applications_**（2008）：官方条目给出作者、题名、2008-08-13 和 `dissertation or thesis`，摘要明确 P2P 负载均衡与最近邻发现；缺少直接 Ph.D. 字段，且主文件已有未决记录，**不新增**。[官方条目](https://ecommons.cornell.edu/entities/publication/637c3486-13fa-498c-8e10-af000202fcf1/full)
- **Adina Crainiceanu — _Answering Complex Queries in Peer-to-Peer Systems_**（2006）：官方条目给出作者、题名、2006-02-08 和 `dissertation or thesis`，摘要明确分布式 P2P 数据查询；缺少直接 Ph.D. 字段，主文件已有未决记录，**不新增**。[官方条目](https://ecommons.cornell.edu/entities/publication/d9c32022-051f-4301-b323-cec5d3830ede/full)
- **Herbivore — _Herbivore: A Scalable and Efficient Protocol for Anonymous Communication_**：官方 eCommons 元数据已核出作者 Sharad Goel、Mark Robson、Milo Polte、Emin Sirer、2003-01-28，但 `dc.type` 为 **technical report**，不是 dissertation/thesis；因此即使主题属于匿名通信/P2P，也不能纳入博士表，**不新增**。[官方条目](https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full)

## NYU 官方记录

本轮按安全、隐私、认证、抗审查发布、分布式授权/存储和 P2P 关键词复核 NYU 官方 CS 论文入口与 NYU 相关仓储检索结果。命中项均为主文件已有记录或既有未决项：Marc Waldman、Jinyuan Li、Shabsi Walfish、Fabian Monrose、Anca Ivan、Ying Zhao、Ninghui Li、Antonio R. Nicolosi、Mehmet Karaul，以及此前列出的 Baratloo/Totok 待核项。未取得一条同时满足四字段、且作者+题名未在主文件全文出现的官方 NYU 博士记录。

- [NYU 官方论文目录入口](https://cs.nyu.edu/media/publications/)
- [Marc Waldman 原始论文](https://cs.nyu.edu/media/publications/waldman_marc.pdf)
- [Jinyuan Li 原始论文](https://cs.nyu.edu/media/publications/li_jinyuan.pdf)
- [Antonio R. Nicolosi 原始论文](https://cs.nyu.edu/media/publications/nicolosi_antonio.pdf)

**NYU：严格新增 0。** NYU Archive 的搜索命中主要是非 CS 博士记录、研究报告或后窗对象，不能替代 NYU CS 官方学位字段；不把这些结果升级。

## UW ResearchWorks

本轮继续检查 UW ResearchWorks 的安全、隐私、匿名/保密通信、overlay/P2P 和分布式系统命中：

- **Justin Goshi — _Efficient and Secure Media Delivery_**：2004 博士记录，作者+题名已在主文件，**重复**。[UW 官方条目](https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full)
- **Tomas Isdal — _Privacy and Performance in Social Overlay Networks_**：题名高度相关，但官方记录为 2012–2014，超出 1990–2008 窗口，**排除**。[UW 官方条目](https://digital.lib.washington.edu/researchworks/items/1ef8c568-f4ff-441e-a5ae-ba9880426efb/full)
- 新的 UW 隐私/安全搜索结果（包括匿名性、密码通信和机器学习隐私）主要为 2008 年后记录，或缺少本轮所需的窗口年份与直接博士字段；不得用搜索结果页替代条目页，**均不新增**。

## 严格结果

| 官方库 | 严格新增 | 未决/可操作空白 | 结论 |
|---|---:|---|---|
| Cornell eCommons | 0 | Machanavajjhala 的官方 Ph.D. 扉页/学位字段；Vishnumurthy、Crainiceanu 同样缺独立 Ph.D. 字段 | 未决，不升级 |
| NYU | 0 | 既有原始 PDF/论文页的学位字段仍需逐页扉页确认；未发现新去重候选 | 空白 |
| UW ResearchWorks | 0 | 需从历史条目页继续枚举，而非依赖现代关键词搜索；本轮无四字段新记录 | 空白 |

**本轮返回：新增 0 条；严格结果为空白。** 主文件未修改。该结论仅表示在本轮的严格字段、主题、时间窗和全文去重条件下没有可安全写入的新条目，不声称 Cornell、NYU 或 UW 的 1990–2008 博士全集已经穷尽。
