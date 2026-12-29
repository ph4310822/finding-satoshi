# Saarland Universaar / SULB：1990–2008 P2P、分布式与安全博士扉页续核

## 核验口径

继续从 Saarland University / SULB（Universaar）官方对象页与官方 PDF 入口检查候选。只有官方对象页或论文扉页能够同时确认：完整作者、完整题名、1990–2008（含）年份、明确博士字段（`Dissertation` / `Doktor ...` / `Dr.-Ing.`），且主题属于 P2P、分布式系统、网络、安全、隐私或密码学，才进入增量表。随后与 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` **全文**按规范化作者+完整题名去重；搜索摘要、DBLP、普通论文和项目关联不替代扉页博士字段。

## 结论：严格新增 0 条

本轮没有形成相对主文件的新增记录。返回为空白：**Saarland / Universaar / SULB：新增 0 条**。

### 已逐项复核的 P2P 候选

1. **Matthias Bender — _Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval_（2007）**
   - 官方全文扉页/首页标题为 `Dissertation zur Erlangung des Grades des Doktors der Ingenieurwissenschaften ...`，因此博士字段闭合。
   - 作者、题名、年份已在主文件第317节及后续复核出现；全文去重后不返回。
   - [SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25956?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25956/1/Dissertation_1912_Bend_Matt_2007.pdf)

2. **Christian Zimmer — _Approximate Information Filtering in Structured Peer-to-Peer Networks_（2008）**
   - 官方 dissertation PDF 扉页和对象页均闭合作者、题名、2008 年与博士属性（Dr.-Ing. / dissertation）。
   - 已在主文件第317节、第332节及工作文件中出现；全文去重后不返回。
   - [SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf)

3. **Josiane Xavier Parreira — _Decentralized Link Analysis in Peer-to-Peer Web Search Networks_（2009）**
   - 官方 PDF 虽为 dissertation，但扉页年份为 2009，超出本轮 1990–2008 窗口；不纳入。
   - [SULB官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/26011/1/Dissertation_5993_Parr_Josi_2009.pdf)；[SULB对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/26011/?locale=en)

4. **_Semantic Search and Composition in Unstructured Peer-to-Peer Networks_**
   - 官方对象页可定位题名，但本轮公开落地页/可访问结果没有稳定同时给出可引用的完整作者、年份和扉页博士字段；不以标题或搜索摘要升级为博士记录。
   - [SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478?locale=en)

### 分布式/网络边界候选（不计新增）

- **Marco Lohse — _Network-Integrated Multimedia Middleware, Services, and Applications_（2005）**：SULB 官方 PDF 入口可定位为 dissertation，但题名/摘要属于多媒体中间件与服务系统，未形成本轮要求的明确 P2P、安全、隐私或密码学主题命中；不硬塞入窄主题新增表。见 [SULB官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25898/1/Dissertation_7843_Lohse_Marco_2005.pdf)。
- **_Automatic Generation of Thematically Focused Information Portals from Web Data_**：官方对象页可定位，但主题更接近信息门户/数据处理，未达到本轮 P2P/安全/隐私窄主题门槛；不计新增。见 [SULB官方对象页](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/23823?locale=en)。

## 去重与空白

- Bender、Zimmer 以及 Backes、Steiner、Schunter、Laud、Sadeghi、Michel 等 Saarland 博士记录均已在主文件或既有工作记录中，不能重复返回。
- Parreira 的 P2P 论文是 2009，明确超窗。
- `Semantic search...` 等题名仍缺本轮可稳定引用的全部扉页字段；不能用搜索摘要补写作者、年份或博士属性。
- 本轮最终返回：**新增 0 条；可确认的严格空白 0 条（即没有达到“新且字段齐全”的记录）**。这表示增量审计为空，不声称 SULB 1990–2008 全库已数学意义穷尽。
