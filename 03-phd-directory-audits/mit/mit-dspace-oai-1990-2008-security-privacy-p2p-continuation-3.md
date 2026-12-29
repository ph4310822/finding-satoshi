# MIT DSpace/OAI 1990–2008：未决候选复核（Efficient threshold cryptosystems / RFID）

## 严格口径

- 时间窗：1990–2008（含）。
- 必须由 MIT 官方 DSpace/OAI 同时确认四字段：完整作者、完整题名、论文年份、博士属性（`Thesis (Ph.D.)` / `Thesis (Ph. D.)`）。
- 与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文去重；同一作者/题名已有记录时不重复返回。
- 使用 MIT 新 OAI-PMH 端点：<https://dspace.mit.edu/server/oai/request>。

## 官方四字段复核

| 候选 | 作者 | 完整题名 | 论文年份 | 博士字段 | 官方记录 | 去重结果 |
|---|---|---|---:|---|---|---|
| Efficient threshold cryptosystems | Stanisław Jarecki（OAI `dc:creator` 为 `Jarecki, Stanisław (Stanisław Michal), 1971-`） | *Efficient threshold cryptosystems* | 2001 | OAI `dc:description`: `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science, 2001.`；另有 `Ph.D.` | [MIT DSpace handle 1721.1/8370](https://dspace.mit.edu/handle/1721.1/8370)；[MIT OAI GetRecord](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F8370) | **重复**：主文件已有 Stanisław Jarecki、2001、该题名及同一 handle（第 492、1404 节等）。 |
| Interoperable internet-scale security framework for RFID networks | Tingting Mao | *Interoperable internet-scale security framework for RFID networks*（OAI 同时给出 Radio Frequency Identification 全称变体） | 2008 | OAI `dc:description`: `Thesis (Ph. D.)--Massachusetts Institute of Technology, Dept. of Civil and Environmental Engineering, 2008.`；另有 `Ph.D.` | [MIT DSpace handle 1721.1/47741](https://dspace.mit.edu/handle/1721.1/47741?show=full)；[MIT实体页](https://dspace.mit.edu/entities/publication/c8950506-36e7-413a-b54f-c28617fb0c11)；[MIT OAI GetRecord](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F47741) | **重复**：主文件已有 Tingting Mao、2008、该题名及同一 handle（第 910、990、1605 节等）。 |

## 结论

**本轮严格新增：0 条；返回空白。**

两条此前“未决/待另行核验”的候选现在均已由 MIT 官方 OAI 四字段确认，但都已经存在主文件，因此只能作为去重后的重复复核，不能再次作为新增返回。特别注意 RFID 记录的 OAI `dc:date` 还包含 2009-10-01 的归档时间，但论文描述明确年份为 2008；按论文年份纳入窗口，且主文件已收录。
