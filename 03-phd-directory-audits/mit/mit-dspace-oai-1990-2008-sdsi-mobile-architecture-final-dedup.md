# MIT DSpace/OAI 1990–2008：SDSI、移动架构候选终审（全文去重）

## 严格口径

- 只接受 MIT DSpace 官方实体页或 MIT OAI 可直接读出的完整作者、完整题名、论文年份和明确博士字段（`Thesis (Ph.D.)` / `Thesis (Ph. D.)`）。
- 与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 做全文去重；已有记录不重复返回。
- NDLTD、DBLP、搜索结果只作线索，不能替代 MIT 官方博士字段。

## 候选复核

| 候选 | 可读官方/镜像字段 | 博士字段与去重结论 |
|---|---|---|
| **Dwaine E. (Dwaine Errol) Clarke** | MIT 实体页题名为 *SPKI/SDSI HTTP Server / Certificate Chain Discovery in SPKI/SDSI*：[MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/474d1bce-90bc-416f-87f6-d50a14ba7676)。可读的 NDLTD MIT 镜像给出作者 `Clarke, Dwaine E. (Dwaine Errol)`、年份 2001、MIT 来源和 handle `1721.1/7582`：[NDLTD 镜像](https://search.dev.ndltd.org/etd/mit/oai:dspace.mit.edu:1721.1/72800)。摘要明确描述 SPKI/SDSI、Apache/Netscape 和证书链发现。 | 当前可读字段未直接给出 `Thesis (Ph.D.)`/`Ph. D.`；不能升级为严格博士新增。主文件也未发现同题名可据此重复返回。 |
| **Hisham Kassab** | MIT 实体页题名为 *low-energy mobile packet radio networks : routing, scheduling, and architecture*：[MIT DSpace 实体页](https://dspace.mit.edu/entities/publication/b72bef70-d5d5-4587-9d56-45bb9c9955d9)。DBLP 线索将其列为 1999 博士记录（[DBLP](https://dblp.org/rec/phd/ndltd/Kassab99.html)），但本轮无法从 MIT 可读实体页直接闭合博士字段。 | 缺 MIT 官方可读 `Thesis (Ph.D.)` 字段；不升级。外部 DBLP 不替代 MIT DSpace/OAI 证据。 |

## 去重结论

- 本轮未获得任何同时闭合“官方作者 + 完整题名 + 年份 + 明确 Ph.D. 字段”的新记录。
- **严格新增：0 条；返回空白。**
- 主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 不作修改，避免把未闭合的 SDSI/移动架构候选写入博士主表。
