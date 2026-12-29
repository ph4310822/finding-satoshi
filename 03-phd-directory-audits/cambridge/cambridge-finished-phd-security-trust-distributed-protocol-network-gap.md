# Cambridge finished-PhD 官方索引：安全、信任、分布式、协议、网络记录补漏（1990–2008）

## 结论：发现 11 条新增，另有边界空白

本轮重新下载并解析 Cambridge Department of Computer Science and Technology 官方 [List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)，以 `submitted` 字段的年份筛选 **1990–2008（含）**。随后把作者+完整题名做 HTML 实体解码、大小写折叠、标点/空白归一化，与工作区全部 Markdown 报告（包括 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`、既有 Cambridge 报告）全文去重。不是只查主文件，因此已在任何既有审计报告出现的条目也排除。

严格主题筛选后，以下 11 条在全文中均未找到同作者+同题名组合，故是本轮新增：

| submitted | official author | official title | 主题判定 | 官方记录 |
|---|---|---|---|---|
| 2008-07-04 | **Shishir Nagaraja** | *Robust covert network topologies* | 匿名/隐蔽网络拓扑；安全网络核心命中 | [Cambridge index#sn275](https://www.cl.cam.ac.uk/lists/phd/#sn275) |
| 2008-03-03 | **Gerhard Hancke** | *Security of proximity identification systems* | 邻近识别系统安全；安全/认证方向 | [Cambridge index#gh275](https://www.cl.cam.ac.uk/lists/phd/#gh275) |
| 2006-08-07 | **Christian Kreibich** | *Structural traffic analysis for network security monitoring* | 网络安全监测、流量结构分析 | [Cambridge index#cpk25](https://www.cl.cam.ac.uk/lists/phd/#cpk25) |
| 2006-05-30 | **Boris Dragovic** | *CASPEr: containment-aware security for pervasive computing environments* | 普适计算环境安全、隔离/遏制 | [Cambridge index#bd240](https://www.cl.cam.ac.uk/lists/phd/#bd240) |
| 2003-09-30 | **Pablo Arrighi** | *Representations of quantum operations with applications to quantum cryptography* | 量子操作与量子密码学 | [Cambridge index#pja35](https://www.cl.cam.ac.uk/lists/phd/#pja35) |
| 2002-01-25 | **Susan Pancho** | *Contributions of formal security proofs* | 形式化安全证明 | [Cambridge index#sp261](https://www.cl.cam.ac.uk/lists/phd/#sp261) |
| 2001-01-02 | **Francesco Stajano** | *Security for ubiquitous computing* | 普适计算安全 | [Cambridge index#fms27](https://www.cl.cam.ac.uk/lists/phd/#fms27) |
| 2000-12-07 | **Paul B Menage** | *Resource control of untrusted code in an open programmable network* | 不可信代码、开放可编程网络、资源控制 | [Cambridge index#pbm1001](https://www.cl.cam.ac.uk/lists/phd/#pbm1001) |
| 2000-01-01 | **Jong-Hyeon Lee** | *Designing a reliable publishing framework* | 可靠发布框架；分布式/网络服务基础设施 | [Cambridge index#jhl21](https://www.cl.cam.ac.uk/lists/phd/#jhl21) |
| 1996-04-01 | **Scarlet Schwiderski** | *Monitoring the behaviour of distributed systems* | 分布式系统行为监测 | [Cambridge index#sces1](https://www.cl.cam.ac.uk/lists/phd/#sces1) |
| 1994-10-01 | **David M Evers** | *Distributed Computing With Objects* | 分布式对象计算 | [Cambridge index#dme10](https://www.cl.cam.ac.uk/lists/phd/#dme10) |

## 去重与排除

- 复核对象为官方页面解析出的全部记录（窗口内 `submitted` 行共 381 条；页面包含部分同一作者/题目的后续批准日期）。同一记录不因 `approved` 日期再次计数。
- 先前报告中已出现的 **Paul B Menage**、**David M Evers** 等姓名被重新按完整作者+题名检查；本次表中的组合在工作区全文中没有出现，因此保留。仅姓名出现在旧报告的排除说明里，不等于作者+题名记录已经覆盖。
- 题名命中但主题过宽、或已在既有报告出现的记录不计入新增，例如 *A new approach to Internet banking*、*Networks and disputes*、*Effective network complexity*、*Security for online games*、*Low power radio networking*、*Protocol aspects of mobile radio networks* 等。
- 这 11 条是 Cambridge 目录级增量：官方页直接支持作者、题名和 `submitted` 日期（证据等级 B），不等于论文全文扉页证据，也不证明 Bitcoin 关联、作者身份或具体实现经历。

## 尚未覆盖的安全/信任/分布式/协议/网络空白

严格按“作者+完整题名”全文去重后，本轮**没有再发现可安全新增的强主题条目**；剩余命中主要是边界题名或资料需要论文页/摘要才能判断，不能机械纳入：

- *A new approach to Internet banking*（Matthew Johnson，2008）：网络金融应用，题名不足以证明计算机安全专题；
- *Security for online games*（Jianxin Yan，2004）：安全关键词明确，但目前仅目录题名，需论文摘要确认技术范围；
- *Monitoring the behaviour of distributed systems*（Scarlet Schwiderski，1996）及 *Distributed Computing With Objects*（David M Evers，1994）虽已作为本轮新增目录记录，仍只有目录三字段，需全文/论文页补充技术细节；
- *Extensions to coloured Petri Nets and their application to protocols*（Jonathan Billington，1990）属于形式化协议邻接，但题名未指明网络/安全协议，保留为边界而不计入 11 条核心新增。

因此本轮最终返回：**新增 11 条；严格强主题空白 0 条（边界待核若干）**。
