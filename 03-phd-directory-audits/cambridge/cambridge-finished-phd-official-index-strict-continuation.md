# Cambridge finished-PhD 官方索引继续核查（1990–2008）：严格窄主题增量

## 结论

本轮重新抓取 Cambridge Department of Computer Science and Technology 官方 [List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)，按 `submitted` 年份筛选 1990–2008，并以主文件全文的规范化作者+题名去重。确认 **11 条可纳入的新增记录**；另列 3 条边界记录，不升级为严格主表。官方索引只证明作者、题名和日期字段（证据等级 B），不证明论文全文、Bitcoin/P2P 实现经历或身份关联。

## 新增（主文件全文未找到同作者+同题名）

| submitted | author | official title | 严格相关性 | 官方来源 |
|---|---|---|---|---|
| 2007-10-01 | Derek Murray | *A distributed execution engine supporting data-dependent control flow* | 分布式执行引擎、系统软件 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-04-17 | Nishanth Sastry | *Social network support for data delivery infrastructures* | 社交网络与数据传递基础设施 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-01-05 | Aisha Elsafty | *A naming and trust approach for seamless handover in multiple-interface mobile devices* | 命名、信任与移动网络切换 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2006-10-01 | John Miller | *Distributed virtual environment scalability and security* | 分布式系统可扩展性与安全 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-10-01 | Robert Watson | *New approaches to operating system security extensibility* | 操作系统安全 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-10-01 | John Billings | *Specifying and compiling Internet routing protocols* | Internet 路由协议与软件工具链 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-10-01 | Grzegorz Milos | *Efficient and effective sharing of memory in virtual machine monitors* | 虚拟机监控器与共享内存系统 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-02-01 | Peter Pietzuch | *Hermes: a scalable event-based middleware* | 可扩展事件中间件、分布式系统 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-01-01 | Jean Martina | *Verification of security protocols based on multicase communication* | 安全协议验证与通信 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 2003-10-01 | Theo Markettos | *Active electromagnetic attacks on secure hardware* | 安全硬件攻击 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |
| 1996-04-01 | Richard JB Hayton | *An open architecture for secure interworking services* | 安全互操作服务架构 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/) |

## 边界记录（主文件未收录，但不纳入严格窄主题主表）

| submitted | author | title | 排除理由 |
|---|---|---|---|
| 2008-10-01 | Jonathan Anderson | *Privacy engineering for social networks.* | 题名相关，但页面提交日期为 2008-10-01；需确认是否属于目标时间口径的完成记录及主文件是否已有同题名变体。 |
| 2000-10-01 | Reuben R Thomas | *Mite: a basis for ubiquitous virtual machines* | 虚拟机系统邻接，未直接指向分布式、安全、隐私或 P2P。 |
| 1999-10-01 | Arasnath Kimis | *Generic event services middleware* | 中间件题名过于宽泛，不能仅据题名确认分布式/P2P主题。 |

## 去重与空白

- 这 11 条在 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文未检出规范化的同作者+同题名组合；此前 Cambridge 报告也未列出这组记录。
- 本轮没有发现题名直接包含 Bitcoin，也没有官方字段能证明任何作者与 Bitcoin、P2P 实现或特定身份的关联。
- Cambridge 页面还会列出 `started`、`submitted`、`approved` 等日期；本报告只使用 `submitted` 字段，不把 approved 另算成博士记录。当前索引可由官方页面直接复核：[finished PhD index](https://www.cl.cam.ac.uk/lists/phd/)。
