# Cornell eCommons 未决候选复核（Herbivore / Privacy）

复核日期：2026-02-05  
范围：Cornell eCommons 官方 `entities/publication/.../full` 页面及其官方 Handle；严格要求完整作者、完整题名、1990–2008 年份、以及明确博士字段（`Ph.D.` / `PhD` / `doctoral dissertation`）。结果先与工作区主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者+完整题名去重。**主文件未修改。**

## 结论

- **严格新增：0 条。**
- **明确排除：1 条**（Herbivore，官方类型明确为 `technical report`）。
- **保留空白/待核：1 条**（Machanavajjhala，官方页面明确是 `dissertation or thesis` 并称摘要中的 “This dissertation”，但公开元数据没有独立 `Ph.D.` / `degree` 字段）。
- 两个作者+完整题名均已在工作区既有 Cornell 续审/主文件未决材料中出现；没有形成“官方四字段闭合且主文件未收录”的新增。

## 1. Herbivore

**Herbivore: A Scalable and Efficient Protocol for Anonymous Communication**

- 官方 entity/full：<https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full>
- 官方 Handle（页面 `citation_abstract_html_url`）：<https://hdl.handle.net/1813/5606>
- 官方完整作者：**Sharad Goel；Mark Robson；Milo Polte；Emin Sirer**（HTML `citation_author` 四项；页面展示为 `Goel, Sharad`、`Robson, Mark`、`Polte, Milo`、`Sirer, Emin`）。
- 官方日期：**2003-01-28**（`citation_publication_date`）。
- 主题证据：官方摘要明确写为 peer-to-peer、anonymity/privacy communication system。
- 学位/类型证据：官方 `dc.type = technical report`；`citation_keywords` 也包含 `technical report`；结构化数据类型为 `Report`。官方页面未出现 `Ph.D.`、`PhD` 或 `doctoral`。
- **判定：明确排除，不是博士候选。** 题名的匿名通信/P2P 相关性不能抵消官方类型为技术报告这一事实。与主文件及既有续审按作者+完整题名核对后，不产生新增。

## 2. Defining and Enforcing Privacy in Data Sharing

**Defining and Enforcing Privacy in Data Sharing**

- 官方 entity/full：<https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full>
- 官方 Handle：<https://hdl.handle.net/1813/11192>
- 官方完整作者：**Ashwin Kumar VenkataNaga Machanavajjhala**（HTML `citation_author`：`Machanavajjhala, Ashwin Kumar VenkataNaga`；页面 `cris.virtual.author` 同样给出该姓名）。
- 官方完整题名：上述 `citation_title`。
- 官方日期：**2008-07-31**（`citation_publication_date = 2008-07-31T21:19:44Z`）。
- 主题证据：官方关键词为 `Privacy; Databases; K-Anonymity; L-Diversity; Access Control; Anonymous Data Publishing`；摘要明确写 “This dissertation presents...” 并讨论匿名数据发布、隐私定义与访问控制。
- 论文性质证据：官方 `dc.type = dissertation or thesis`，且归入 `Cornell Theses and Dissertations`。
- 学位字段缺口：该公开 entity/full HTML 中未找到独立 `Ph.D.`、`PhD`、`degree` 或 `doctoral` 字段；`dissertation or thesis` 是宽泛论文类型，不能在本项目严格口径下自动等同于 Ph.D.。当前也没有可直接引用的官方论文扉页 Ph.D. 文字。
- **判定：高价值待核空白，不新增。** 作者、题名、年份、方向和论文性质已闭合，但明确博士字段仍未闭合；且作者+完整题名已在主文件/工作区续审材料中出现，不能重复写入。下一步仅应寻找 Cornell 官方 PDF 扉页或 Cornell 官方学历记录中明确的 `Ph.D.`/授予字段。

## 去重说明

已检索主文件全文及工作区 Cornell 续审报告。`Defining and Enforcing Privacy in Data Sharing` 已在主文件未决/续审材料中出现；`Herbivore` 也已在官方库审计和 Cornell 续核材料中出现。故本报告只返回核验结果与字段边界，不向主文件追加重复条目。

## 最终返回

| 候选 | 官方四字段状态 | 去重后结果 |
|---|---|---|
| Herbivore | 作者、题名、日期齐全；官方类型为 `technical report`，无 Ph.D. 字段 | 明确排除，0 新增 |
| Defining and Enforcing Privacy in Data Sharing | 作者、题名、2008、`dissertation or thesis` 齐全；无独立 Ph.D./degree 字段 | 待核空白，0 新增 |

**本轮严格新增：0；主文件未修改。**
