# Bitcoin Prehistory Findings / Current Findings and Conclusions

> 本文件记录围绕 Hal Finney、Hashcash、b-money、bit gold、RPOW、Eternity、PipeNet、P2P 与 Bitcoin 前史的独立研究。事实记录与候选人推理分开；未核实不写成事实，技术相似不等于身份联系。

## 252. 按指定院校寻找符合年龄段的博士生：第一批名单

### 252.1 筛选口径

本轮不再先从十人联系人名单倒推，而是从用户指定的院校/研究机构出发，寻找约 1990–2008 年在以下方向攻读博士或完成博士的人：

- 应用密码学、系统安全、隐私；
- 分布式系统、P2P、网络系统；
- 匿名凭证、电子现金、可信系统；
- 安全工程，以及 Hashcash/Eternity 周边技术问题。

Satoshi 的年龄区间暂沿用此前画像的软区间 **约 1965–1978 年出生**。但年龄只有在可靠的校方档案、本人 CV、权威图书馆记录或同期机构材料明确给出时才填写；不能从博士年份反推出生年。

证据分级：

```text
A：校方/研究机构官方 CV、官方人物页、博士论文库、本人公开 CV
B：原始论文、同期项目页、可靠档案，可交叉验证学位或研究方向
C：百科、博客、聚合页或没有原始出处的二手材料，仅作线索，不进入确认名单
```

“博士年份已核”与“出生年已核”是两件不同的事。当前名单先回答“哪些人从这些院校的博士/研究生态中值得进入候选池”，不代表他们满足 Satoshi 全部技术条件，更不代表身份判断。

### 252.2 第一批：博士身份和年份已有较强校方/论文证据

| 人物 | 指定院校/机构 | 博士年份 | 已核研究方向 | 出生年 | 证据与链接 | 当前状态 |
|---|---|---:|---|---|---|---|
| **Jan Camenisch** | ETH Zürich | **1998** | 群签名、匿名凭证、不可链接伪名、隐私保护认证、支付系统 | 未核 | ETH 信息安全与密码学研究组的博士论文条目：<https://crypto-test.ethz.ch/publications/Cameni98.html>；ETH Research Collection：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143589/eth-22590-01.pdf?sequence=1&isAllowed=y>、<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143589/eth-22590-02.pdf?sequence=2> | 第一批最明确的匿名凭证/支付系统博士节点 |
| **Lorenzo Alvisi** | Cornell | **1996**（按 Cornell CV，需以 PDF 学历栏复核） | 分布式系统、容错、Byzantine 安全 | 未核 | Cornell CV：<https://www.cs.cornell.edu/lorenzo/vitae.pdf>；主页：<https://www.cs.cornell.edu/lorenzo/> | 分布式安全博士候选池 |
| **Yevgeniy Dodis** | NYU | **2000**（按 NYU CV，需以学历栏复核） | 密码学、随机性、安全协议、隐私 | 未核 | NYU CV：<https://cs.nyu.edu/~dodis/cv.pdf>；主页：<https://cs.nyu.edu/~dodis/index.html> | 密码学博士候选池 |
| **David Mazières** | MIT | **2000**（按 Stanford CV，需以 CV 正文复核） | 系统安全、分布式系统、P2P/网络协议 | **1972**（Library of Congress 权威记录） | Stanford bio：<https://www.scs.stanford.edu/~dm/home/bio.html>；CV：<https://www.scs.stanford.edu/~dm/cv.pdf>；Library of Congress：<https://id.loc.gov/authorities/names/no2010058804.html> | 年龄与系统安全/分布式方向均有较好公开入口 |
| **Petros Maniatis** | Stanford | **2003**（博士论文/论文库记录，需核论文扉页） | 分布式系统、复制存储、系统完整性 | 未核 | 博士论文：<https://berkeley.intel-research.net/maniatis/publications/Thesis.pdf>；DBLP thesis record：<https://dblp.uni-trier.de/rec/phd/us/Maniatis03.ttl>；Google Research profile：<https://research.google/people/petrosmaniatis/?type=google> | 分布式系统博士候选池 |
| **Jinyang Li** | MIT | 约 2005（以 MIT 简历学历栏最终核定） | P2P、分布式系统、网络系统 | 未核 | MIT PDOS 简历：<https://pdos.csail.mit.edu/~jinyang/resume/resume.html>；论文页：<https://pdos.csail.mit.edu/~jinyang/pub/> | P2P/分布式方向，博士年份待逐字核对 |
| **Shabsi Walfish** | NYU | 约 2007（以 NYU CV 学历栏最终核定） | 系统/网络安全、密码学 | 未核 | NYU CV：<http://www.cs.nyu.edu/~walfish/Shabsi_Walfish_CV.pdf> | 系统安全博士候选池，年份待逐字核对 |
| **Stefan Savage** | University of Washington | 约 2002（须用 UW 论文库或 CV确认） | 系统安全、网络测量、入侵检测 | 未核 | UCSD 官方履历/新闻：<https://cse.ucsd.edu/about/news/cybersecurity-expert-named-irwin-and-joan-jacobs-chair>；UW 安全实验室人员页：<https://seclab.cs.washington.edu/people/> | 网络安全博士候选池，博士年份需补原始 UW 来源 |

### 252.3 第二批：博士/研究方向入口已找到，但年份或学位仍需补核

以下人员先列入“待核名单”，不把搜索摘要或二手材料升级为博士事实：

| 人物 | 院校/机构 | 研究方向入口 | 当前缺口 | 来源 |
|---|---|---|---|---|
| **Michael J. Freedman** | Stanford | P2P、分布式存储、系统安全 | 博士年份和出生年需从正式 CV逐字核验 | Stanford CV/application：<https://www.scs.stanford.edu/~mfreed/app/freedman-app-all.pdf>；简历：<https://www.scs.stanford.edu/mfreed/resume/>；Princeton CV：<https://www.cs.princeton.edu/~mfreed/cv/> |
| **Dawn Song** | UC Berkeley | 系统安全、隐私、密码学 | 博士年份需用 CV/校方履历确认；出生年未核 | Berkeley人物页：<https://engineering.berkeley.edu/dawn-song-privacy-protector/>；Berkeley技术报告（2002）：<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2002/8184.html> |
| **Lorenzo Alvisi** | Cornell | 分布式系统、容错、Byzantine安全 | 已有 CV 入口，学历年份仍应打开 PDF逐字核 | <https://www.cs.cornell.edu/lorenzo/vitae.pdf> |
| **David Wagner** | UC Berkeley | 应用密码学、软件安全、系统安全 | 博士年份需用 CV/论文扉页核定；出生年未核 | Berkeley主页：<https://people.eecs.berkeley.edu/~daw/index.html>；论文索引：<https://people.eecs.berkeley.edu/~daw/papers/index.html> |
| **Albert Greenberg** | University of Washington | 网络系统、分布式系统、网络管理 | 博士年份、论文和年龄未核 | UW alumni page：<https://news.cs.washington.edu/2016/06/10/albert-greenberg-stefan-savage-receive-2016-uw-cse-alumni-achievement-awards/> |
| **Sameer Ajmani** | MIT | 分布式系统、P2P/多代理协调 | 博士身份和年份需直接读取 MIT 材料 | MIT research material：<https://www.pmg.lcs.mit.edu/~ajmani/papers/research.pdf> |
| **Matteo Maffei** | Saarland | 语言基础安全、密码协议、隐私、系统安全 | 博士机构/年份和年龄需直接读取正式 CV | CV：<http://sps.cs.uni-saarland.de/maffei/CV.pdf>；TU Wien官方页面：<https://www.tuwien.at/en/tu-wien/news/awards/news/erc-advanced-grant-fuer-matteo-maffei-garantierte-sicherheit-fuer-blockchains> |
| **Michael Backes** | Saarland / Max Planck | 系统密码学、隐私、安全协议、可信系统 | 博士年份和出生年需从官方 CV逐字核验 | CISPA CV：<https://cispa.de/profile-pages/faculty/backes/cv_backes_engl.pdf>；本人学术 CV：<https://michaelbackes.eu/docs/Academic%20CV_Backes.pdf> |
| **Ian Jackson** | Cambridge关联 | 系统安全、Eternity周边技术线索 | 未找到 Cambridge 官方博士论文/CV和年份，不能称已确认博士生 | 个人主页：<http://www.chiark.greenend.org.uk/~ijackson/> |

### 252.4 目前明确不纳入“已确认博士名单”的材料

下列材料可以作为继续挖掘入口，但目前不能直接把作者填入名单：

- MIT DSpace 的 *Efficient routing for peer-to-peer systems*：<https://dspace.mit.edu/handle/1721.1/28553?show=full>；作者姓名需先读取论文库元数据，不能根据搜索摘要猜测。
- MIT DSpace 的 *Architecture and optimization for a peer-to-peer content management system*：<https://search.dev.ndltd.org/etd/mit/oai:dspace.mit.edu:1721.1/28300>。
- Cornell 的 *Indexing in Peer-to-Peer Systems*：<https://www.cs.cornell.edu/projects/Quicksilver/public_pdfs/prakash-thesis.pdf>；作者和年份需要从 PDF 首页核对。
- ETH DISCO alumni 页面中的 Roland Schmid、Lucianna Kiffer、Christian Decker、Remo Meier：<https://disco.ethz.ch/alumni/roschmi>、<https://disco.ethz.ch/alumni/lkiffer>、<https://disco.ethz.ch/alumni/cdecker>、<https://disco.ethz.ch/alumni/remmeier>；本轮还未核对博士年份和方向。
- Caltech thesis 索引：<https://thesis.caltech.edu/view/option/compsci.html>、<https://thesis.caltech.edu/view/year/1998.html>、<https://thesis.caltech.edu/view/year/2003.html>；当前不能从搜索摘要安全提取候选人姓名。

### 252.5 年龄筛选的阶段性结果

目前只有 **David Mazières** 在本轮同时有可靠出生年（1972）和明确的系统安全/分布式研究入口，直接落在 1965–1978 软区间内。其余人不能因为博士年份或研究资历而反推出生年，因此暂记：

```text
出生年已核且落入软区间：David Mazières（1972）
博士/研究方向已核，但出生年未核：Jan Camenisch、Lorenzo Alvisi、Yevgeniy Dodis、Petros Maniatis、Jinyang Li、Shabsi Walfish、Stefan Savage
博士或研究入口待核：Michael J. Freedman、Dawn Song、David Wagner、Albert Greenberg、Sameer Ajmani、Matteo Maffei、Michael Backes、Ian Jackson
```

不能把“未核出生年”解释为“不符合年龄段”。下一步应从各校博士论文库、官方 CV 和 alumni 页面逐一补齐出生年；如果官方材料没有出生年，就保持未核，而不是用百科年龄凑名单。

### 252.6 本轮结论

1. 从指定院校出发，第一批可核查名单已经建立；目前不是 30 人，而是 **8 名博士年份较有入口的人员 + 8 名待核人员**，另有若干论文库待解析项目。
2. 按严格证据标准，目前只有 David Mazières 的出生年在本轮找到可靠权威记录；其余候选人的年龄暂不能确认。
3. Jan Camenisch 是最明确的 ETH 博士节点：1998 年博士论文直接涉及群签名、支付系统和隐私认证。
4. 目前名单主要证明“来自相关研究生态/博士训练路径”，不证明他们写过 Bitcoin，也不证明与 Satoshi 有联系。
5. 下一轮应继续做两件事：
   - 从上述官方 CV/论文扉页核定博士年份；
   - 逐人寻找可靠出生年或年龄资料，再与 1965–1978 软区间比对。

### 252.7 研究记录完整性说明

本节是当前候选筛选的阶段性重建记录。所有姓名均按“来源可追溯、待核字段明确标注”的原则列出；未核信息没有补写成事实。

### 252.8 严格确认名单的进一步收缩

后续复核表明，第252.2节中部分博士年份仍标注“需复核”或来自搜索摘要，不能继续作为已确认事实。按“博士身份和博士年份必须能由博士论文、校方CV或研究机构一手记录直接核对”的标准，当前严格确认名单如下：

| 人物 | 学校 | 博士年份 | 方向 | 出生年 | 证据 |
|---|---|---:|---|---|---|
| **Jan Camenisch** | ETH Zürich | **1998** | 群签名、匿名凭证、隐私保护认证、支付系统 | 未核 | ETH官方出版物：<https://crypto-test.ethz.ch/publications/Cameni98.html>；论文记录：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143589/eth-22590-01.pdf?sequence=1&isAllowed=y> |
| **Petros Maniatis** | Stanford | **2003** | 分布式系统、复制存储、系统完整性 | 未核 | 博士论文：<https://berkeley.intel-research.net/maniatis/publications/Thesis.pdf>；DBLP记录：<https://dblp.uni-trier.de/rec/phd/us/Maniatis03.rdf> |
| **Amin Vahdat** | University of Washington | **1998** | 宽域/分布式系统、操作系统服务、网络系统 | 未核 | UW博士论文：<https://homes.cs.washington.edu/~tom/pubs/vahdatPhD.pdf>；作者CV：<https://cseweb.ucsd.edu/~vahdat/cv.pdf> |

以下人员有明确研究方向或官方履历入口，但本轮不把博士年份写入“已确认”主表：David Mazières（MIT博士身份/2000年需复读Stanford CV；出生年可由Library of Congress记录支持为1972：<https://www.scs.stanford.edu/~dm/cv.pdf>、<https://id.loc.gov/authorities/names/no2010058804.html>）；Lorenzo Alvisi（Cornell，<https://www.cs.cornell.edu/lorenzo/vitae.pdf>）；Yevgeniy Dodis（NYU，<https://cs.nyu.edu/~dodis/cv.pdf>）；Jinyang Li（MIT，<https://pdos.csail.mit.edu/~jinyang/resume/resume.html>）；Shabsi Walfish（NYU，<http://www.cs.nyu.edu/~walfish/Shabsi_Walfish_CV.pdf>）；Stefan Savage（UW，<https://seclab.cs.washington.edu/people/>）；Michael J. Freedman（Stanford，<https://www.cs.princeton.edu/~mfreed/cv/>）；Dawn Song（Berkeley，<https://engineering.berkeley.edu/dawn-song-privacy-protector/>）。

因此当前严格数量为：

```text
博士身份和博士年份均有一手材料支撑：3人
其中出生年可靠核实且落在1965–1978：0人
出生年有可靠入口但博士年份待核：David Mazières（1972）
```

这份名单只表示“从指定院校博士/研究生态中已确认的研究节点”，不表示他们满足Satoshi的全部技术、年龄、时区或行为条件。

## 253. 按读博年龄启发式反推出生年份：逐校第一轮名单

### 253.1 这次采用的推理规则

用户提出的启发式是：论文/博士研究阶段通常对应约 24–30 岁，因此可以用博士年份或博士论文年份反推一个**候选出生年份区间**。本节接受这一思路，但把它明确标成推断，不把推断写成出生事实：

```text
推断出生年份区间 = 博士论文/博士完成年份 − 30 至 − 24
```

例如：2000 年完成博士，得到约 1970–1976 年出生的候选区间。

这个方法有三个限制：

1. 有人博士入学时已工作多年，年龄可能超过 30 岁；
2. 有人论文发表时已经毕业，论文年份不等于博士年份；
3. 博士论文作者可能是转专业、晚入学或提前毕业者。

因此本节的“年龄区间”是**筛选先验**，不是个人出生年证据。与此前 Satoshi 画像的约 1965–1978 区间重叠者，进入“年龄相容池”；不重叠者不立即排除。

### 253.2 第一轮按博士年份计算的核心名单

| 学校 | 人物 | 博士/论文年份 | 按24–30岁反推出生区间 | 研究方向 | 来源与状态 |
|---|---|---:|---:|---|---|
| **ETH Zürich** | Jan Camenisch | 1998 | **1968–1974** | 群签名、匿名凭证、支付系统、隐私认证 | ETH 官方条目：<https://crypto-test.ethz.ch/publications/Cameni98.html>；区间为启发式推断 |
| **Cornell** | Lorenzo Alvisi | 1996 | **1966–1972** | 分布式系统、容错、Byzantine 安全 | Cornell CV：<https://www.cs.cornell.edu/lorenzo/vitae.pdf>；年份按 CV 记录，出生区间为推断 |
| **NYU** | Yevgeniy Dodis | 2000 | **1970–1976** | 密码学、随机性、安全协议、隐私 | NYU CV：<https://cs.nyu.edu/~dodis/cv.pdf>；年份按 CV 记录，出生区间为推断 |
| **MIT / Stanford** | David Mazières | 2000 | **1970–1976** | 系统安全、分布式系统、P2P/网络协议 | Stanford CV：<https://www.scs.stanford.edu/~dm/cv.pdf>；Library of Congress 另记为 1972：<https://id.loc.gov/authorities/names/no2010058804.html> |
| **Stanford** | Petros Maniatis | 2003 | **1973–1979** | 分布式系统、复制存储、系统完整性 | 博士论文：<https://berkeley.intel-research.net/maniatis/publications/Thesis.pdf>；DBLP：<https://dblp.uni-trier.de/rec/phd/us/Maniatis03.rdf> |
| **University of Washington** | Amin Vahdat | 1998 | **1968–1974** | 宽域分布式系统、操作系统服务、网络系统 | 博士论文：<https://homes.cs.washington.edu/~tom/pubs/vahdatPhD.pdf>；CV：<https://cseweb.ucsd.edu/~vahdat/cv.pdf> |
| **Stanford** | Michael J. Freedman | 约2000（待从 CV 正文确认） | **约1970–1976** | P2P、分布式存储、系统安全 | Stanford/Princeton CV：<https://www.cs.princeton.edu/~mfreed/cv/>；年份待核，区间暂不作为确定值 |
| **Berkeley** | Dawn Song | 约2002（待校方 CV/论文扉页确认） | **约1972–1978** | 系统安全、隐私、密码学 | Berkeley人物页：<https://engineering.berkeley.edu/dawn-song-privacy-protector/>；年份待核，区间暂不作为确定值 |
| **University of Washington** | Stefan Savage | 约2002（待 UW 原始记录确认） | **约1972–1978** | 网络安全、入侵检测、系统测量 | UW alumni材料：<https://news.cs.washington.edu/2016/06/10/albert-greenberg-stefan-savage-receive-2016-uw-cse-alumni-achievement-awards/>；年份待核 |
| **Berkeley** | David Wagner | 约2000（待论文/CV确认） | **约1970–1976** | 应用密码学、软件安全、密码分析 | Berkeley技术页：<https://people.eecs.berkeley.edu/~daw/papers/index.html>；年份待核 |

### 253.3 第二轮：论文/简历入口支持，但博士年份仍需逐字核验

| 学校 | 人物 | 方向 | 可暂用的年份线索 | 推断出生区间 | 处置 |
|---|---|---|---:|---:|---|
| **MIT** | Jinyang Li | P2P、分布式系统、网络系统 | 约2005 | **约1975–1981** | 年龄区间与 Satoshi 画像只有部分重叠；必须打开 MIT 简历学历栏 |
| **NYU** | Shabsi Walfish | 系统/网络安全、密码学 | 约2007 | **约1977–1983** | 主要落在画像上沿之外，暂不优先，但不排除博士年龄偏离 |
| **MIT** | Sameer Ajmani | 分布式系统、P2P/多代理协调 | 约2004–05 | **约1974–1981** | 待读取 MIT 原始材料 |
| **Saarland / Max Planck** | Michael Backes | 系统密码学、隐私、安全协议 | 约2007 | **约1977–1983** | 年龄启发式偏晚，博士年份需从官方 CV确认 |
| **Saarland** | Matteo Maffei | 语言基础安全、密码协议、隐私 | 未核 | 未计算 | 仅保留研究入口，不作年龄推断 |
| **University of Washington** | Albert Greenberg | 网络系统、分布式系统、网络管理 | 未核 | 未计算 | 只保留校友/方向入口 |

### 253.4 年龄区间与 Satoshi 画像的交集分层

把此前的软年龄区间约 1965–1978 与上表的启发式区间相交，得到三层：

#### 第一层：年龄区间高度相容

```text
Lorenzo Alvisi       1966–1972
Jan Camenisch        1968–1974
Amin Vahdat          1968–1974
Yevgeniy Dodis       1970–1976
David Mazières       1970–1976（且有1972权威记录）
Michael J. Freedman  约1970–1976（博士年份待核）
David Wagner         约1970–1976（博士年份待核）
Dawn Song            约1972–1978（博士年份待核）
Stefan Savage        约1972–1978（博士年份待核）
Petros Maniatis     1973–1978（其推断区间为1973–1979，与画像重叠至1978）
```

#### 第二层：年龄相容但需要更多证据

```text
Jinyang Li           约1975–1978（完整区间约1975–1981）
Sameer Ajmani        约1975–1978（完整区间约1974–1981）
```

#### 第三层：按24–30岁启发式偏晚

```text
Shabsi Walfish       约1977–1978 only（完整区间约1977–1983）
Michael Backes       约1977–1978 only（完整区间约1977–1983）
```

“第三层”不是排除，只是说明若 Satoshi 的年龄中心确实约 1971–1975，则这些人的博士年份对应年龄先验较弱。

### 253.5 这一轮名单的正确含义

从指定院校逐校读取后，按“博士年份 − 24至30岁”启发式，当前可形成的**年龄相容博士/研究人员名单**是：

```text
高优先级（博士年份和方向较明确）：
    Jan Camenisch
    Lorenzo Alvisi
    Yevgeniy Dodis
    David Mazières
    Petros Maniatis
    Amin Vahdat

待核但年龄区间相容：
    Michael J. Freedman
    Dawn Song
    Stefan Savage
    David Wagner
    Jinyang Li
    Sameer Ajmani

年龄启发式偏晚、低优先级：
    Shabsi Walfish
    Michael Backes
    Matteo Maffei（年份未核）
    Albert Greenberg（年份未核）
```

这不是“16 个 Satoshi 候选人”。它只是从用户指定院校的博士/研究生态中，筛出年龄启发式与此前画像可能重叠的人。

**重要纠正**：这 16 人也不是指定院校全部密码学/安全/分布式系统博士中符合年龄条件的人数。它只是本轮从少量已经打开或收到可靠链接的论文/CV/项目页面中提取出的第一批姓名。当前材料不能支持“总共只有 16 人”的结论；完整名单必须按学校、研究组和博士论文年份逐项建立，再应用年龄启发式。

### 253.6 年龄推理的阶段性结论

如果接受“论文/博士阶段大致 24–30 岁”的启发式，那么相比只填写可靠出生年，确实可以把检索范围从 1 人扩大到一批可操作的名字。目前第一轮得到：

```text
明确博士年份/论文方向且年龄区间与1965–1978重叠：6人
博士年份待核但年龄区间可能重叠：约6人
博士年份偏晚或年份未核：约4人
```

下一步应逐人补两项，而不是继续泛泛扩名单：

1. 打开博士论文扉页或官方 CV，确认年份；
2. 查 2000–2008 年是否有 C/C++、Windows/Unix、P2P、密码学实现或独立系统项目。

年龄启发式只能回答“谁值得查”，不能回答“谁是 Satoshi”。

## 254. 逐校枚举扩展：第二批原始博士论文记录

本节继续从指定院校博士论文库、机构档案和原始书目页面抽取姓名。年龄区间统一按：`博士/论文年份 −30 至 −24`。它是年龄筛选启发式，不是实际出生年。

### 254.1 MIT、Stanford、Berkeley

| 人物 | 学校 | 博士年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Anna (Alexandra) Lysyanskaya** | MIT | 2002 | *Signature Schemes and Applications to Cryptographic Protocol Design*；签名方案、密码协议 | 1972–1978 | MIT DSpace：<https://dspace.mit.edu/entities/publication/8f0c31a1-bd84-45a1-978f-f6b10eab41ff>；DBLP：<https://dblp.org/rec/phd/ndltd/Lysyanskaya02.html> |
| **Neil Daswani** | Stanford | 2005 | *Denial-of-Service (DoS) Attacks and Commerce Infrastructure in Peer-to-Peer Networks*；P2P 网络安全、DoS | 1975–1981 | 博士论文：<http://infolab.stanford.edu/~daswani/daswani_phd_thesis.pdf>；DBLP：<https://dblp.org/rec/phd/us/Daswani05.html>；本人页面：<https://neildaswani.com/about.html> |
| **Ion Stoica** | Berkeley | 2000（需再由 CV/博士记录核对） | 分布式系统、互联网基础设施 | 1970–1976 | CV：<http://www.cs.berkeley.edu/~istoica/cv.pdf>；CMU dissertation record：<http://reports-archive.adm.cs.cmu.edu/anon/anon/usr/ftp/home/ftp/usr0/anon/usr/ftp/2000/abstracts/00-176.html> |
| **David A. Wagner** | Berkeley | 2000（原始 Berkeley 学位记录待补） | 密码分析、软件安全、应用密码学 | 1970–1976 | Berkeley 研究页：<https://people.eecs.berkeley.edu/~daw/papers/index.html>；博士记录线索：<https://www.genealogy.math.ndsu.nodak.edu/id.php?fChrono=1&id=70163> |
| **Hari Balakrishnan** | MIT | 1998（需由 CV 正文核对） | 计算机网络、分布式系统、网络测量 | 1968–1974 | MIT 官方 CV：<http://nms.lcs.mit.edu/~hari/cv-nsf-apr02.pdf> |

边界校正：Vinod Vaikuntanathan 的博士年份为 2009，不在 1990–2008 窗口；Dawn Song 的博士授予校为 CMU，不列入 MIT/Stanford/Berkeley 博士论文主表，但可作为 Berkeley 任职的安全研究人员另列。

### 254.2 Cornell、NYU

| 人物 | 学校 | 博士年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Lidong Zhou** | Cornell | 2001 | *Towards Fault-Tolerant and Secure On-Line Services*；分布式系统、在线服务安全 | 1971–1977 | Cornell 论文：<https://www.cs.cornell.edu/info/people/ldzhou/thesis.pdf?_x_tr_sch=http>；作者页：<https://ecommons.cornell.edu/browse/author?value=Zhou,%20Lidong>；DBLP：<https://dblp.org/rec/phd/us/Zhou01.html?view=bibtex> |
| **Ulfar Erlingsson** | Cornell | 2004 | *The Inlined Reference Monitor Approach to Security Policy Enforcement*；系统安全、语言安全 | 1974–1980 | DBLP：<https://dblp.org/rec/phd/us/Erlingsson04.html?view=bibtex>；Cornell 作者页：<https://ecommons.cornell.edu/browse/author?value=Erlingsson,%20Ulfar> |
| **Shabsi Walfish** | NYU | 2007 | *Enhanced Security Models for Network Protocols*；密码协议安全 | 1977–1983 | NYU 论文：<https://cs.nyu.edu/media/publications/walfish_shabsi.pdf>；DBLP：<https://dblp.org/rec/phd/us/Walfish07.html?view=bibtex>；NYU CV：<https://www.cs.nyu.edu/~walfish/Shabsi_Walfish_CV.pdf> |
| **Stanisław Jarecki** | MIT | 待核 | *Efficient Threshold Cryptosystems*；门限密码、多方安全计算 | 未计算 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/8370> |
| **Fabian Monrose** | NYU | 约 2002，待核 | *Towards Stronger User Authentication*；认证、系统安全 | 约1972–1978 | NYU 论文：<https://cs.nyu.edu/media/publications/monrose_fabian.pdf> |
| **Marc Waldman** | NYU | 约 2007，待核 | *Secure and Robust Censorship-Resistant Publishing Systems*；隐私、抗审查、分布式发布 | 约1977–1983 | NYU 论文：<https://cs.nyu.edu/media/publications/waldman_marc.pdf> |
| **Jinyuan Li** | NYU | 约 2008，待核 | 分布式存储、系统安全 | 约1978–1984 | NYU 论文：<https://cs.nyu.edu/media/publications/li_jinyuan.pdf> |

### 254.3 Saarland、ETH、Caltech

| 人物 | 机构 | 博士年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Michael Backes** | Saarland | 约 2002，需 CV/论文扉页复核 | *Cryptographically Sound Analysis of Security Protocols*；密码协议形式化分析 | 约1972–1978 | Saarland 论文馆藏：<https://universaar.uni-saarland.de/handle/20.500.11880/25833>；CV：<http://michaelbackes.eu/docs/Academic%20CV_Backes.pdf> |
| **Michael Steiner** | Saarland | 2004（DBLP；PDF版本可能标 2002） | *Secure Group Key Agreement*；组密钥协商 | 1974–1980 | DBLP：<https://dblp.org/rec/phd/de/Steiner2004a.html?view=bibtex>；DNB：<https://portal.dnb.de/opac.htm?method=simpleSearch&cqlMode=true&query=idn%3D972324062> |
| **Cristian Țăpuș** | Caltech | 2006 | *Distributed Speculations*；分布式系统、容错、分布式事务 | 1976–1982 | CaltechTHESIS：<https://thesis.caltech.edu/2402/> |
| **Xiaoliang (David) Wei** | Caltech | 2007 | *Microscopic Behavior of Internet Congestion Control*；TCP、互联网拥塞控制 | 1977–1983 | CaltechTHESIS：<https://thesis.caltech.edu/2252/> |
| **Alan Bryant Heirich** | Caltech | 1998 | 并行/分布式计算、动态负载均衡 | 1968–1974 | CaltechTHESIS：<https://thesis.caltech.edu/304/> |
| **Paolo A. G. Sivilotti** | Caltech | 1998 | 分布式对象系统规格、组合与测试 | 1968–1974 | CaltechTHESIS：<https://thesis.caltech.edu/341/> |
| **Berna Linda Massingill** | Caltech | 1998 | 结构化并行编程 | 1968–1974 | CaltechTHESIS：<https://thesis.caltech.edu/321/> |
| **Jerrell R. Watts** | Caltech | 1998 | 动态负载均衡与异构架构 | 1968–1974 | CaltechTHESIS：<https://thesis.caltech.edu/539/> |
| **Roman Ginis** | Caltech | 2002 | *Automating Resource Management for Distributed Business Processes*；分布式业务流程 | 1972–1978 | CaltechTHESIS：<https://thesis.caltech.edu/4357/> |
| **Eve Meryl Schooler** | Caltech | 2001 | *Why Multicast Protocols (Don't) Scale*；组播协议、可扩展组通信 | 1971–1977 | CaltechTHESIS：<https://thesis.caltech.edu/3236/> |
| **Daniel Marc Zimmerman** | Caltech | 2002 | *Dynamic UNITY*；并发/分布式形式化 | 1972–1978 | CaltechTHESIS：<https://thesis.caltech.edu/4821/> |
| **H. Peter Hofstee** | Caltech | 1995 | *Synchronizing Processes*；进程同步、并发系统 | 1965–1971 | CaltechTHESIS：<https://thesis.caltech.edu/4036/> |

### 254.4 Cambridge Computer Laboratory

以下为书目记录直接显示作者与年份的博士条目；年龄区间仍是推断：

| 人物 | 博士年份 | 论文/方向 | 推断出生区间 | 来源 |
|---|---:|---|---:|---|
| **Jolyon Clulow** | 2007 | 真实设备安全、硬件设备安全 | 1977–1983 | <https://dblp.org/rec/phd/ethos/Clulow07.html> |
| **Steven Murdoch** | 2008 | 匿名系统、隐蔽信道 | 1978–1984 | <https://dblp.org/rec/phd/ethos/Murdoch08.html> |
| **Anatoly Serjantov** | 2004 | 匿名通信、隐私系统 | 1974–1980 | <https://dblp.org/rec/phd/ethos/Serjantov04.html?view=bibtex> |
| **Ian Steel** | 2004 | 安全协议攻击发现、归纳验证 | 1974–1980 | <https://dblp.org/rec/phd/ethos/Steel04.html> |
| **David Dimmock** | 2005 | 信任/风险访问控制、全球计算 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Dimmock05.html> |
| **Markus G. Kuhn** | 2002 | 侧信道、电磁安全、显示器窃听风险 | 1972–1978 | <https://dblp.org/rec/phd/ethos/Kuhn02.html> |
| **Christophe Fournier** | 2007 | 密码学硬件、向量微处理器 | 1977–1983 | <https://dblp.org/rec/phd/ethos/Fournier07.html> |
| **S. Pancho** | 2003 | 形式化安全证明 | 1973–1979 | <https://dblp.org/rec/phd/ethos/Pancho03.html> |
| **Richard Clayton** | 2005 | 匿名性、网络可追踪性 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Clayton05.html> |
| **R. Chowdhury** | 2005 | 匿名、电子世界信任 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Chowdhury05.html> |
| **David Yan** | 2003 | 在线游戏安全 | 1973–1979 | <https://dblp.org/rec/phd/ethos/Yan03.html> |
| **Sebastian Kreibich** | 2007 | 网络安全监测、结构化流量分析 | 1977–1983 | <https://dblp.org/rec/phd/ethos/Kreibich07.html> |
| **L. Dragovic** | 2006 | 普适计算安全 | 1976–1982 | <https://dblp.org/rec/phd/ethos/Dragovic06.html> |
| **Sergei Skorobogatov** | 2005 | 硬件安全分析、侧信道攻击 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Skorobogatov05.rdf> |

Oxford 目前只保留官方 ORA 入口，不把作者和年份从搜索摘要猜出：<https://ora.ox.ac.uk/objects/uuid:092a1fed-a0d9-438e-b75b-c1bc5d7ffdf6>、<https://ora.ox.ac.uk/objects/uuid:34e2cd66-d405-48fd-aa39-f9fa36c2470e>。Cambridge 博士完成者总入口：<https://www.cl.cam.ac.uk/lists/phd/>。

### 254.5 Caltech CS/EE 目录的边界

Caltech Computer Science option 的直接论文记录还包括：

- **H. Peter Hofstee**（1995）、**Alan Bryant Heirich**、**Berna Linda Massingill**、**Paolo A. G. Sivilotti**、**Jerrell R. Watts**（均 1998）；
- **Eve Meryl Schooler**（2001）、**Roman Ginis**、**Daniel Marc Zimmerman**（均 2002）；
- **Cristian Țăpuș**（2006）、**Xiaoliang (David) Wei**（2007）。

相关但属于 Caltech Electrical Engineering 的博士另列，不混入 CS 表：**Anxiao Jiang**（2004）、**Sidharth Jaggi**（2006）、**Michael Ian James Fleming**（2004）。相关硕士论文如 Concetta Pilotto、John Pongsajapan、Justin David Smith、Țăpuș 的 KDIPC 也不混入博士名单。

### 254.6 MIT P2P 条目的证据边界

MIT DSpace 的 *Efficient routing for peer-to-peer systems*：<https://dspace.mit.edu/handle/1721.1/28553>。相关 2004 NSDI 页面指向 Anjali Gupta，但当前没有从 MIT 记录直接抽取 `dc.contributor.author`，因此只列“待核”，不把 Anjali Gupta 升为已确认博士作者。

*Architecture and optimization for a peer-to-peer content management system*：<https://dspace.mit.edu/handle/1721.1/28300?show=full> 当前没有可验证作者字段；不列 Dion Edge，避免把无关搜索结果当成论文作者。

### 254.7 当前去重工作名单规模

本节相对前一轮新增或确认了：Anna Lysyanskaya、Neil Daswani、Ion Stoica、Hari Balakrishnan、Lidong Zhou、Ulfar Erlingsson、Shabsi Walfish、Fabian Monrose、Marc Waldman、Jinyuan Li、Michael Backes、Michael Steiner、Cristian Țăpuș、Xiaoliang (David) Wei、Alan Bryant Heirich、Paolo A. G. Sivilotti、Berna Linda Massingill、Jerrell R. Watts、Roman Ginis、Eve Meryl Schooler、Daniel Marc Zimmerman、H. Peter Hofstee、Jolyon Clulow、Anatoly Serjantov、Steven Murdoch、Ian Steel、David Dimmock、Markus G. Kuhn、Christophe Fournier、S. Pancho、Richard Clayton、R. Chowdhury、David Yan、Sebastian Kreibich、L. Dragovic、Sergei Skorobogatov。

与第253节已有姓名去重后，当前工作名单达到 **约 50 人**。其中一部分年份/作者仍待核，Oxford 尚未抽取作者字段；这个数字仍不是指定院校全部博士全集，而是当前从可访问的原始博士论文、DBLP 博士记录、官方 CV 和机构页面抽取出的工作名单。

### 254.8 MIT DSpace 直接元数据纠正：Anjali Gupta 是 S.M.，不是 Ph.D.

本轮直接读取 MIT DSpace 的结构化元数据，确认：

- 作者：**Anjali Gupta, 1980-**；
- 题目：*Efficient routing for peer-to-peer systems*；
- 年份：2004；
- 学位：**S.M.**，不是 Ph.D.；
- 方向：P2P 路由/分布式系统。

来源：<https://dspace.mit.edu/handle/1721.1/28553?show=full>。该页面的元数据同时给出 `dc.contributor.author = Gupta, Anjali, 1980-`、`dc.date.issued = 2004` 和 `dc.description.degree = S.M.`。

因此 Anjali Gupta 不应进入“博士名单”，但可以作为**年龄已由档案直接给出、且有 P2P 系统训练的硕士级对照节点**单列。她的真实出生年为 1980，超出此前 1965–1978 的软区间；这也验证了“博士年份−24至30岁”不能替代真实出生年。

同理，MIT 的 *Architecture and optimization for a peer-to-peer content management system* 仍需直接抽取学位、作者和年份字段；在元数据完整核验前，不列入博士名单。

### 254.9 Oxford ORA 元数据核验：两条入口均超出目标窗口

本轮直接读取 Oxford ORA 页面元数据，而不再依赖搜索摘要：

- *Adding security and privacy guarantees in structured peer-to-peer networks* 的作者为 **A. Aktypi**，页面标注 **2023**、University of Oxford PhD thesis：<https://ora.ox.ac.uk/objects/uuid:092a1fed-a0d9-438e-b75b-c1bc5d7ffdf6>。
- *Identification and mitigation of attacks in trust-based distributed communication networks* 的作者为 **T. Deshprabhu**，页面标注 **2024**、University of Oxford PhD thesis：<https://ora.ox.ac.uk/objects/uuid:34e2cd66-d405-48fd-aa39-f9fa36c2470e>。

二者都不属于 1990–2008 目标窗口，因此从本轮候选名单中移出。Oxford 1990–2008 的完整博士名单仍需通过 ORA collection 查询、旧版 OAI 元数据或院系历年 dissertation 索引继续枚举；不能因为这两条现代记录而代表 Oxford 目标窗口为空。

## 255. 逐校枚举扩展：Stanford/Berkeley 安全与分布式论文入口

### 255.1 可纳入或优先核验的记录

本节严格区分正式博士论文、馆藏/会议论文和 Berkeley EECS 技术报告。年龄区间仍按用户指定启发式 `年份−30 至 年份−24`，不是实际出生年。

| 人物/记录 | 学校/机构 | 年份 | 题目与方向 | 推断出生区间 | 证据状态 |
|---|---|---:|---|---:|---|
| **Sean W. Smith** | Stanford 相关馆藏/博士论文 | 1993 | *Secure Distributed Time for Secure Distributed Protocols*；密码学、安全分布式系统、分布式协议 | 1963–1969 | Stanford SearchWorks 馆藏记录：<https://searchworks.stanford.edu/view/4636382>；论文首页/镜像：<https://cs.dartmouth.edu/~sws/pubs/thesis.pdf>；作者、题目和年份需以馆藏字段与论文扉页共同核对 |
| **Jonathan Traupman** | Berkeley | 2007 | *Robust Reputations for Peer-to-peer Markets*；P2P、信誉系统、市场机制 | 1977–1983 | Berkeley EECS 技术报告：<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-75.html>；PDF：<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-75.pdf>；是否正式博士论文仍需查 2007 dissertation 年表 |
| **Yaping Li** | Berkeley | 2008 | *Privacy Preserving Joins on Secure Coprocessors*；隐私保护、安全计算、数据库安全 | 1978–1984 | Berkeley EECS 技术报告：<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-158.html>；PDF：<https://digitalassets.lib.berkeley.edu/techreports/ucb/text/EECS-2008-158.pdf>；学位类型待核 |
| **Network function extensibility in software at round-trip timescales** | Stanford | 2008 | 网络系统、可编程网络 | 1978–1984 | Stanford SearchWorks：<https://searchworks.stanford.edu/view/10531781>；作者、学位和论文类型需直接读取馆藏记录，暂不列姓名 |

### 255.2 不应直接升级为博士候选的记录

- **Douglas B. Terry、Alan J. Demers、Karin Petersen、Mike Spreitzer、Marvin Theimer、Brent Welch** 的 *Session Guarantees for Weakly Consistent Replicated Data* 是分布式复制论文/会议记录，不能仅凭 Stanford SearchWorks 或会议页面称为博士论文：<https://searchworks.stanford.edu/view/4639561>。
- Berkeley 的 *Security Inference from Noisy Data*、*Scheduling and Fairness in Multi-hop Wireless Networks* 目前只有技术报告/PDF入口，作者和学位类型尚未从论文首页与年度博士目录核实：<https://digitalassets.lib.berkeley.edu/techreports/ucb/text/EECS-2008-32.pdf>、<https://digitalassets.lib.berkeley.edu/techreports/ucb/text/EECS-2007-150.pdf>。
- Stanford 的 *Design for collective action* 年份/方向超出或不明确，题目本身不足以证明密码学、隐私或 P2P 相关性，不纳入当前名单：<https://searchworks.stanford.edu/view/12854780>。

### 255.3 本轮对名单的影响

本轮增加一个高相关的 Stanford 论文核验对象 **Sean W. Smith**，以及两个 Berkeley 技术报告核验对象 **Jonathan Traupman** 和 **Yaping Li**。其中只有在论文扉页或年度 dissertation 目录明确显示 Ph.D. 后，才能把后两人计入博士名单。当前不把会议论文作者集体计入博士名单。

## 256. Cambridge 博士索引扩展

Cambridge Computer Laboratory 的 `finished PhD students` 目录是院系官方入口：<https://www.cl.cam.ac.uk/lists/phd/>。本轮从该目录对应的博士书目记录中继续抽取以下 1990–2008 年方向相关人员：

| 人物 | 博士年份 | 论文/方向 | 推断出生区间 | 来源/证据 |
|---|---:|---|---:|---|
| Jolyon Clulow | 2007 | 真实设备/硬件安全 | 1977–1983 | <https://dblp.org/rec/phd/ethos/Clulow07.html>，B |
| Anatoly Serjantov | 2004 | 匿名通信、隐私系统 | 1974–1980 | <https://dblp.org/rec/phd/ethos/Serjantov04.html?view=bibtex>，B |
| Steven Murdoch | 2008 | 匿名系统隐蔽信道 | 1978–1984 | <https://dblp.org/rec/phd/ethos/Murdoch08.html>，B |
| Ian Steel | 2004 | 安全协议攻击发现、形式化验证 | 1974–1980 | <https://dblp.org/rec/phd/ethos/Steel04.html>，B |
| David Dimmock | 2005 | 信任/风险访问控制、全球计算 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Dimmock05.html>，B |
| Markus G. Kuhn | 2002 | 侧信道、电磁安全 | 1972–1978 | <https://dblp.org/rec/phd/ethos/Kuhn02.html>，B |
| Christophe Fournier | 2007 | 密码学硬件、向量微处理器 | 1977–1983 | <https://dblp.org/rec/phd/ethos/Fournier07.html>，B |
| S. Pancho | 2003 | 形式化安全证明 | 1973–1979 | <https://dblp.org/rec/phd/ethos/Pancho03.html>，B |
| Richard Clayton | 2005 | 匿名性、可追踪性 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Clayton05.html>，B |
| R. Chowdhury | 2005 | 匿名、电子世界信任 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Chowdhury05.html>，B |
| David Yan | 2003 | 在线游戏安全 | 1973–1979 | <https://dblp.org/rec/phd/ethos/Yan03.html>，B |
| Sebastian Kreibich | 2007 | 结构化流量分析、网络安全监测 | 1977–1983 | <https://dblp.org/rec/phd/ethos/Kreibich07.html>，B |
| L. Dragovic | 2006 | 普适计算安全 | 1976–1982 | <https://dblp.org/rec/phd/ethos/Dragovic06.html>，B |
| Sergei Skorobogatov | 2005 | 硬件安全、侧信道攻击 | 1975–1981 | <https://dblp.org/rec/phd/ethos/Skorobogatov05.rdf>，B |

其中 1978 年及以后推断区间与此前 1965–1978 软区间只有边界重叠，不能据此判定真实年龄。Cambridge 书目记录能证明论文作者/年份，但出生年仍未核实。

## 257. 当前名单规模与覆盖边界

截至本轮，已建立的去重工作名单约 **50 人以上**，覆盖：

```text
MIT / Stanford / Berkeley：密码学、系统、P2P、网络安全博士/论文入口
Cornell / NYU / UW：安全、分布式、容错、网络协议博士记录
ETH / Saarland / Max Planck：匿名凭证、密码协议、分布式安全
Caltech：并行、分布式、网络与容错 Computer Science 博士
Cambridge：安全、匿名通信、密码硬件、形式化验证博士记录
Oxford / Exeter：已发现入口，但目标窗口的作者/年份仍未完整抽取
```

目前不能声称已获得这些院校的“所有博士名单”。可核实的公开目录存在以下空白：

1. Oxford 1990–2008 ORA 历史元数据尚未完整批量导出；当前抽到的两条记录是 2023/2024，不能代表目标窗口为空。
2. Exeter 1990–2008 ORE 的安全/密码学/分布式论文尚未完成逐年目录抽取。
3. MIT DSpace 需要继续按 `dc.type=Ph.D.` 和 1990–2008 年份分页提取，而不能只用关键词搜索。
4. Stanford SearchWorks 和 Berkeley 年度 dissertation 页仍有论文类型混杂：博士论文、技术报告、会议论文必须分开。
5. ETH、Saarland、Max Planck 的博士论文库需要按年份和研究组继续去重，不能把研究员或博士后页面当博士记录。
6. University of Washington ResearchWorks 仍需从条目元数据提取作者、年份和学位字段。

因此当前工作名单的正确表述是：

```text
已发现并可追踪的博士/论文相关姓名：50人以上
其中作者、年份、题名较明确：约30–40人
仍待核验作者、年份或学位类型：约10–20人
指定院校完整全集：尚未完成
```

下一轮应继续做目录级抽取，而不是继续依赖普通网页搜索；每条记录至少保留 `作者、年份、题名、学校、学位类型、原始URL、证据等级` 七个字段。

## 258. Cornell、NYU、University of Washington 目录补充

### 258.1 Cornell

| 人物 | 年份 | 论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **David A. Cooper** | 1995 | *The Design and Implementation of a Private Message Service for Mobile Computers*；隐私消息系统、移动安全通信 | 1965–1971 | Cornell eCommons 条目：<https://ecommons.cornell.edu/entities/publication/2200b38b-dec4-40dd-8256-63256b467ba9>；全文：<https://ecommons.cornell.edu/server/api/core/bitstreams/92db1392-46dd-4ea7-98f4-3e2276b6d40b/content>；DBLP：<https://dblp.org/rec/phd/us/Cooper95.html>，A |
| **Lidong Zhou** | 2001 | *Towards Fault-Tolerant and Secure On-Line Services*；容错、在线服务和系统安全 | 1971–1977 | Cornell thesis：<https://www.cs.cornell.edu/info/people/ldzhou/thesis.pdf>；eCommons：<https://ecommons.cornell.edu/entities/publication/b4d0fd80-b332-474b-9641-70d79a789881>；DBLP：<https://dblp.org/rec/phd/us/Zhou01.html>，A |
| **Andrew Pucella** | 2004 | *Reasoning about Resource-bounded Knowledge: Theory and Application to Security Protocol Analysis*；安全协议形式分析 | 1974–1980 | DBLP 博士记录：<https://dblp.org/rec/phd/us/Pucella04.html>，B；Cornell全文待补 |
| **Benjamin C. Hawblitzel** | 2000 | *Adding Operating System Structure to Language-Based Protection*；操作系统、语言级保护、系统安全 | 1970–1976 | DBLP 博士记录：<https://dblp.org/rec/phd/us/Hawblitzel00.html>，B；Cornell全文待补 |

### 258.2 NYU

| 人物 | 年份 | 论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Marc Waldman** | 2003 | *Secure and Robust Censorship-Resistant Publishing Systems*；抗审查发布、安全软件、P2P/隐私 | 1973–1979 | NYU全文：<https://cs.nyu.edu/media/publications/waldman_marc.pdf>；年份需从论文封面最终核对，A− |
| **Shabsi Walfish** | 2007 | *Enhanced Security Models for Network Protocols*；网络协议安全、形式模型 | 1977–1983 | NYU全文：<https://cs.nyu.edu/media/publications/walfish_shabsi.pdf>；DBLP：<https://dblp.org/rec/phd/us/Walfish07.html>，A |
| **Anca Ivan** | 约 2004，待论文封面核对 | *Partitionable Services Framework: Seamless Access to Distributed Applications*；分布式系统 | 未计算 | NYU论文：<http://www.cs.nyu.edu/media/publications/ivan_anca.pdf>，待核 |

### 258.3 University of Washington

| 人物 | 年份 | 论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **E. Can** | 2007 | *Trust and anonymity in peer-to-peer systems*；P2P、匿名、信任 | 1977–1983 | DBLP：<https://dblp.org/rec/phd/us/Can07.html>，B；作者全名和 UW原始全文待核 |
| **N. Kapadia** | 2005 | *Models for Privacy in Ubiquitous Computing Environments*；隐私、普适计算 | 1975–1981 | DBLP：<https://dblp.org/rec/phd/us/Kapadia05.html>，B；UW ResearchWorks待补 |
| **Robert Grimm** | 2002 | *System support for pervasive applications*；分布式/普适系统 | 1972–1978 | DBLP：<https://dblp.org/rec/phd/us/Grimm02.html>，B；UW原始全文待补 |
| **Ying Zhao** | 2006 | *Distribution of Route-Impacting Control Information in a Publish/Subscribe System with Delivery Guarantees*；分布式系统、网络协议 | 1976–1982 | DBLP：<https://dblp.org/rec/phd/us/Zhao06a.html>，B；UW ResearchWorks待补 |

上述年龄区间是用户要求的论文/博士年份启发式，不是官方出生年记录。`E. Can`、`N. Kapadia` 的姓名仍未展开为全名，不能与同名人员自动合并。

## 259. ETH、Saarland 与匿名支付/P2P 论文节点补充

本轮从 ETH 信息安全与密码学研究组、ETH Research Collection 及 Saarland University repository 继续抽取。年龄区间仍按 `博士年份−30 至 −24`；若年份为“约”或官方记录尚未直接核定，则不计算为确定区间。

| 人物 | 机构 | 博士年份 | 论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Jan Camenisch** | ETH Zürich | 1998 | *Group Signature Schemes and Payment Systems Based on the Discrete Logarithm Problem*；群签名、匿名凭证、匿名支付 | 1968–1974 | ETH论文条目：<https://crypto-test.ethz.ch/publications/Cameni98.html>；ETH Research Collection：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143589/eth-22590-01.pdf?sequence=1&isAllowed=y>，A |
| **Martin Hirt** | ETH Zürich | 2001 | *Multi-party Computation: Efficient Protocols, General ...*；多方计算、分布式安全 | 1971–1977 | ETH密码学组 Hirt01 条目/论文，A−；需在原始页面补全题名与学位元数据 |
| **Johan Sjödin** | ETH Zürich | 2007 | *Weak Pseudorandomness and Unpredictability*；密码学基础、伪随机性 | 1977–1983 | ETH密码学组 Sjo07 条目/论文，A−；出生年未核 |
| **Marc Rennhard** | ETH Zürich | 约2004 | *MorphMix – A Peer-to-Peer-based System for Anonymous Internet Access*；P2P匿名网络、隐私、抗串谋 | 约1974–1980 | ETH Research Collection `eth-27131`；博士年份需以馆藏元数据/论文扉页最终核定，A |
| **Michael Backes** | Saarland University | 2004 | *Cryptographically Sound Analysis of Security Protocols*；协议验证、密码协议安全 | 1974–1980 | Saarland repository：<https://universaar.uni-saarland.de/handle/20.500.11880/25833>；DBLP博士记录：<https://dblp.org/rec/phd/de/Backes2004.html>，A |
| **Michael Steiner** | Saarland University | 2004 | *Secure Group Key Agreement*；分布式安全、群组密钥协商 | 1974–1980 | Saarland repository handle `20.500.11880/25804`；DBLP：<https://dblp.org/rec/phd/de/Steiner2004a.html>，A |

另有 Saarland repository 条目 *Computationally Secure Information Flow*（handle `20.500.11880/25768`），作者和年份需直接读取页面后再列入，暂不计算年龄区间。

## 260. MIT、Cornell、NYU、University of Washington 新增博士记录

### 260.1 MIT DSpace：直接 OAI 核验

| 人物 | 年份 | 学位/论文 | 方向 | 推断出生区间 | 证据 |
|---|---:|---|---|---:|---|
| **Sameer Ajmani** | 2004 | *Automatic Software Upgrades for Distributed Systems*；Ph.D. | 分布式系统、软件升级 | 1974–1980 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/28717>；OAI GetRecord：<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/28717>，A |
| **Gookwon Edward Suh** | 2005 | *AEGIS: A Single-Chip Secure Processor*；Ph.D. | 安全硬件、隐私、完整性 | 1975–1981 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/34469>；OAI：<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34469>，A |
| **Stanisław Jarecki** | 2001 | *Efficient Threshold Cryptosystems*；Ph.D. | 门限密码、分布式安全协议 | 1971–1977 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/8370>；OAI：<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/8370>，A |

MIT OAI 同时核实了 Winnie Wing-Yee Cheng 的 2009 年 Ph.D. 论文 *Information Flow for Secure Distributed Applications*；年份超出 1990–2008，本轮不纳入。Kiran Choudary 的记录是 2000 年 S.M.，不是 Ph.D.。

### 260.2 Cornell、NYU、University of Washington 新增记录

| 人物 | 学校 | 年份 | 论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Michael K. Reiter** | Cornell | 1993 | *A Security Architecture for Fault-Tolerant Systems*；安全架构、容错系统 | 1963–1969 | Cornell eCommons 全文：<https://ecommons.cornell.edu/items/1f23becc-9e3a-4724-a9b5-01fd984c09e6/full>；DBLP：<https://dblp.org/rec/phd/us/Reiter93.html>，A |
| **Ninghui Li** | NYU（学位归属需论文扉页最终核对） | 2000 | *Delegation Logic: A Logic-based Approach to Distributed Authorization*；分布式授权、安全逻辑 | 1970–1976 | 论文：<http://crypto.stanford.edu/~ninghui/papers/thesis.pdf>；DBLP：<https://dblp.org/rec/phd/us/Li00.html>，B |
| **Fabian Monrose** | NYU | 1999 | *Toward Stronger User Authentication*；用户认证、系统安全 | 1969–1975 | DBLP：<https://dblp.org/rec/phd/us/Monrose99.html>，B；NYU原始全文待补 |
| **Giuseppe Giuli** | University of Washington | 2005 | *Preventing Attacks in Peer-to-Peer Document Preservation Systems*；P2P安全、文档保存 | 1975–1981 | DBLP：<https://dblp.org/rec/phd/us/Giuli05.html>；ACM Guide：<https://dl.acm.org/doi/10.5555/1123675>，B |
| **Daniel McDaniel** | University of Washington | 2001 | *Policy Management in Secure Group Communication*；安全组通信、策略管理 | 1971–1977 | DBLP：<https://dblp.org/rec/phd/us/McDaniel01.html>，B |
| **Katrina Frikken** | University of Washington | 2005 | *Secure and Private Online Collaboration*；安全协作、隐私系统 | 1975–1981 | DBLP：<https://dblp.org/rec/phd/us/Frikken05.html>，B |

除 Reiter 外，本表新增的 Cornell/NYU/UW 条目仍需继续补学校原始论文库或博士论文扉页，以便把 DBLP/外部论文记录升级为 A 级。年龄区间仍是推断，不是出生年。

## 261. MIT DSpace 第二批：直接 OAI 核验的博士论文

本节全部优先采用 MIT DSpace OAI `GetRecord` 元数据；`Ph.D.` 为学位字段，年份为 `dc.date` 或论文描述中的年份。年龄区间仍为机械推断 `Y−30 至 Y−24`。

| 人物 | 年份 | 论文 | 方向 | 推断出生区间 | 证据 |
|---|---:|---|---|---:|---|
| **Kevin E. Fu** | 2005 | *Integrity and Access Control in Untrusted Content Distribution Networks* | 安全、密码学、网络/内容分发 | 1975–1981 | MIT DSpace <https://dspace.mit.edu/handle/1721.1/34464>；OAI <https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34464>，A |
| **Susan Hohenberger** | 2006 | *Advances in Signatures, Encryption, and E-Cash from Bilinear Groups* | 密码学、隐私、电子现金 | 1976–1982 | MIT DSpace <https://dspace.mit.edu/handle/1721.1/37912>；OAI <https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/37912>，A |
| **David Godbe Andersen** | 2004（描述写 February 2005，存在目录差异） | *Improving End-to-End Availability Using Overlay Networks* | Overlay/P2P 邻近网络、可用性、安全 | 1974–1980（按2004机械计算） | MIT DSpace <https://dspace.mit.edu/handle/1721.1/30159>；OAI <https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/30159>，A；年份冲突需保留 |
| **Stephen Andrew McCamant** | 2008 | *Quantitative Information-Flow Tracking for Real Systems* | 信息流安全、隐私、系统安全 | 1978–1984 | MIT DSpace <https://dspace.mit.edu/handle/1721.1/44903>；OAI <https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/44903>，A |

MIT OAI 此外核实了：Winnie Wing-Yee Cheng（2009）和 Jeremy Andrew Stribling（2009）为 Ph.D.，但超出本轮 1990–2008 窗口；Kiran K. Choudary（2000）是 S.M.，排除博士表。

### 261.1 MIT DSpace 当前覆盖清单

截至本轮，MIT DSpace 直接 OAI 核验结果按学位分为：

```text
1990–2008 窗口内 Ph.D.：
    Sameer Ajmani（2004）
    Stanisław Jarecki（2001）
    Gookwon Edward Suh（2005）
    Kevin E. Fu（2005）
    Susan Hohenberger（2006）
    David Godbe Andersen（目录 2004 / 描述 February 2005）
    Stephen Andrew McCamant（2008）

窗口外 Ph.D.：
    Winnie Wing-Yee Cheng（2009）
    Jeremy Andrew Stribling（2009）

非博士：
    Kiran K. Choudary（2000，S.M.）
```

这个清单只代表本轮按安全、密码学、隐私、分布式和网络关键词抽取到的 MIT DSpace 记录，不声称是 MIT 1990–2008 全部博士论文全集。ETH 还保留一条重要的同期技术谱系论文：Camenisch、Maurer、Stadler 的 *Digital Payment Systems with Passive Anonymity-Revoking Trustees*（1997），涉及匿名支付和可撤销匿名，但这是论文/项目节点，不自动等于博士论文或个人候选人记录。

## 262. 当前累计名单、年龄筛选与覆盖边界

### 262.1 当前累计工作名单

合并第 253–261 节、去除重复姓名、明确排除 2009 年论文和 S.M./硕士论文后，当前已提取的工作名单约 **60 人以上**。可按证据层级分为：

```text
A：学校/研究机构原始博士论文或 OAI 元数据直接确认作者、年份、学位
B：DBLP、馆藏或权威书目确认作者/年份，但仍待学校原始记录交叉
C：只有题目/搜索入口，作者或学位尚未确认，不计入核心名单
```

A 级或接近 A 级的代表性姓名包括：

```text
MIT：Sameer Ajmani、Stanisław Jarecki、Gookwon Edward Suh、Kevin E. Fu、
     Susan Hohenberger、David Godbe Andersen、Stephen Andrew McCamant
Stanford：Sean W. Smith、Neil Daswani、Petros Maniatis
Cornell：Michael K. Reiter、David A. Cooper、Lidong Zhou
NYU：Shabsi Walfish（原始论文+DBLP）
ETH：Jan Camenisch、Martin Hirt、Johan Sjödin、Marc Rennhard
Saarland：Michael Backes、Michael Steiner
Caltech：H. Peter Hofstee、Alan Heirich、Berna Massingill、Paolo Sivilotti、
         Jerrell Watts、Roman Ginis、Eve Schooler、Daniel Zimmerman、
         Cristian Țăpuș、Xiaoliang Wei
Oxford：Cornelius Namiluko
```

B 级、待学校原始记录补强的代表性姓名包括：

```text
Cornell：Andrew Pucella、Benjamin Hawblitzel、Úlfar Erlingsson
NYU：Ninghui Li、Fabian Monrose、Marc Waldman、Anca Ivan
UW：Giuseppe Giuli、Daniel McDaniel、Katrina Frikken、Robert Grimm、
     Ying Zhao、E. Can、N. Kapadia
Cambridge：Jolyon Clulow、Anatoly Serjantov、Steven Murdoch、Ian Steel、
            David Dimmock、Markus Kuhn、Christophe Fournier、S. Pancho、
            Richard Clayton、R. Chowdhury、David Yan、Sebastian Kreibich、
            L. Dragovic、Sergei Skorobogatov
Berkeley/Stanford技术报告或馆藏待核：Jonathan Traupman、Yaping Li
```

### 262.2 年龄启发式筛选

按用户规则：

```text
推断出生区间 = 博士/论文年份 −30 至 −24
```

与此前 Satoshi 软区间 `1965–1978` 相交的工作名单主要集中在论文年份 1995–2003：

```text
1993：约1963–1969
1995：约1965–1971
1996：约1966–1972
1998：约1968–1974
1999：约1969–1975
2000：约1970–1976
2001：约1971–1977
2002：约1972–1978
2003：约1973–1979（与画像重叠至1978）
```

因此，当前最值得优先进行年龄和技术交叉核验的不是所有 60 人，而是这些年份中、同时具有密码学/系统/P2P/隐私方向的人：

```text
Michael K. Reiter
Sean W. Smith
David A. Cooper
H. Peter Hofstee
Jan Camenisch
Alan Heirich
Berna Massingill
Paolo Sivilotti
Jerrell Watts
Lidong Zhou
Daniel McDaniel
Sameer Ajmani
Stanisław Jarecki
David Mazières
Yevgeniy Dodis
Neil Daswani
Petros Maniatis
Amin Vahdat
Michael Backes
Michael Steiner
Martin Hirt
Marc Rennhard
Susan Hohenberger
Kevin E. Fu
David Godbe Andersen
```

这不是说这些人是 Satoshi，而是他们的博士论文年份与方向同时落入当前筛选交集。

### 262.3 不能把推断出生区间写成真实年龄

Anjali Gupta 的 MIT DSpace 记录提供了一个重要反例：她的记录显示作者出生标识为 1980、年份 2004、但学位是 S.M.。机械公式会给出 1974–1980，只有真实档案才能发现其实际出生信息和学位类型。因此：

- 年龄区间必须标注“启发式推断”；
- 出生年未公开时，不得写成事实；
- 24–30 岁不是所有博士生的固定年龄；
- 论文发表年不一定等于博士授予年；
- 晚入学、转专业、提前毕业都会造成偏差。

### 262.4 指定院校覆盖边界

当前已完成的是“多校第一轮论文库/机构入口枚举”，不是形式意义上的全集。仍有明确空白：

1. **MIT**：已直接 OAI 抽取一批安全/密码学/分布式记录，但还没有对全部 1990–2008 Ph.D. 分页做关键词分类。
2. **Stanford**：SearchWorks 记录和部分博士论文已发现，年度 dissertation 仍需逐年去重。
3. **Berkeley**：EECS dissertation 年表与技术报告混杂，尚需逐条确认学位。
4. **Cornell/NYU/UW**：仍有 DBLP 记录需补学校原始论文库和全文。
5. **Cambridge**：官方 finished-PhD 索引已找到，当前名单主要来自 DBLP，需继续按年度和主题筛选。
6. **Oxford**：只直接确认到 Cornelius Namiluko（2008）；1990–2007 尚未完成批量抽取。
7. **Exeter**：本轮没有确认符合所有条件的 1990–2008 ORE 记录。
8. **ETH/Saarland/Max Planck**：已有多个高相关博士节点，但仍需逐年查研究组论文库并去重。
9. **Caltech**：Computer Science 目录覆盖较好，但跨 Electrical Engineering 的网络/分布式博士需另表处理。

### 262.5 当前阶段结论

```text
已提取的去重工作名单：60人以上
其中作者/年份/题名较明确：约40–50人
待补学位或学校原始记录：约10–20人
按24–30岁启发式与1965–1978相交的优先核验对象：约25人
指定院校全部博士全集：尚未完成
```

因此，“只有16个人”已经明确修正为错误；当前不是16，而是至少60名可追踪的相关博士/研究论文作者入口。但这仍然不是最终全集，不能声称已找完全部名单。

## 263. ETH、Saarland 与 TUM 博士论文库补充

本节将本轮核验的普通论文与博士论文分开。下列记录均有机构论文库、博士论文全文或正式书目明确支持学位属性；年龄区间仍是用户指定的机械筛选值，不是出生年证据。

| 人物 | 机构 | 博士年份 | 学位/论文 | 方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---|---:|---|
| **Marc Langheinrich** | ETH Zürich | 2005 | *Personal Privacy in Ubiquitous Computing: Tools and System Support*；Dr. sc. ETH Zürich | 隐私、普适计算、可信系统 | 1975–1981 | ETH Research Collection：<https://www.research-collection.ethz.ch/handle/20.500.11850/51581>；全文：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/51581/eth-28011-02.pdf?sequence=2&isAllowed=y>；机构类型标为 Doctoral Thesis，A |
| **Matthias Schunter** | Saarland | 2000 | *Optimistic Fair Exchange*；Dr.-Ing. | 公平交换、密码协议、电子交易 | 1970–1976 | Saarland官方记录：<https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25799?locale=en>；全文：<https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25799/1/MatthiasSchunter_ProfDrBirgitPfitzmann.pdf>；DBLP：<https://dblp.org/rec/phd/de/Schunter00.html>；DNB：<https://portal.dnb.de/opac.htm?method=simpleSearch&cqlMode=true&query=idn%3D960602917>，A |
| **Klaus Kursawe** | Saarland | 2001 | *Distributed Trust*；Dr.-Ing. | 分布式信任、安全协议 | 1971–1977 | DBLP博士记录：<https://dblp.uni-trier.de/rec/phd/de/Kursawe2001.html>；DNB：<https://portal.dnb.de/opac.htm?method=simpleSearch&cqlMode=true&query=idn%3D969238819>；机构全文入口不稳定，B |
| **Wolfgang Wörndl** | TU München | 2003 | *Privatheit bei dezentraler Verwaltung von Benutzerprofilen*；Dr.-Ing. | 隐私、去中心化用户画像管理 | 1973–1979 | TUM mediatum：<https://mediatum.ub.tum.de/601743>；BibTeX：<https://mediatum.ub.tum.de/export/601743/bibtex>；DNB：<https://portal.dnb.de/opac.htm?method=simpleSearch&cqlMode=true&query=idn%3D969380798>；A/B |
| **Peeter Laud** | Saarland | 2004 | *Computationally Secure Information Flow*；Dr.-Ing. | 信息流安全、密码学、形式化验证 | 1974–1980 | Saarland官方记录：<https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25768/?locale=en>；全文：<https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25768/1/PeeterLaud_ProfDrReinhardWilhelm.pdf>；DBLP：<https://dblp.org/rec/phd/de/Laud2004.html>，A |
| **Ahmad-Reza Sadeghi** | Saarland | 2004 | *Secure Fingerprinting on Sound Foundations*；Dr.-Ing. | 密码学、数字指纹、协议基础 | 1974–1980 | Saarland记录：<https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25783?locale=en>；全文：<https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25783/1/SadeghiAhmadReza_ProfDrBirgitPfitzmann.pdf>；DNB：<https://portal.dnb.de/opac.htm?method=simpleSearch&cqlMode=true&query=idn%3D972319700>，A |
| **Heiko Mantel** | Saarland | 2003/2004（书目差异） | *A Uniform Framework for Formal Specification and Verification of Information Flow Security*；Dr.-Ing. | 信息流安全、形式化规约与验证 | 1973–1980（按两种年份分别计算） | Saarland记录：<https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25771?locale=en>；馆藏/DNB线索：<https://katalog.slub-dresden.de/id/13-972318364>；DBLP作者书目：<https://dblp.org/pid/m/HeikoMantel.html?view=bibtex>；学位属性A，年份需以论文卷首/正式记录裁决 |

### 263.1 普通论文与博士论文的边界

本轮还发现以下题目，但不把它们自动加入博士名单：

- Matthias Fitzi、Martin Hirt、Thomas Holenstein、Jürg Wullschleger 的 *Two-Threshold Broadcast and Detectable Multi-Party Computation*（2003）是研究论文，不是已核实的博士论文记录。
- Camenisch、Maurer、Stadler 的 *Digital Payment Systems with Passive Anonymity-Revoking Trustees*（1997）是匿名支付技术谱系论文，不等于三位作者均在该年取得博士。
- Baruch Awerbuch、Christian Scheideler、Aniket Kate 等的匿名/抗审查 overlay 论文是同期研究记录，除非找到各自博士论文元数据，否则不列为博士条目。

本节新增 7 条，其中 6 条是机构论文库直接记录或全文支持的博士论文，Klaus Kursawe 以 DNB 与 DBLP 博士记录交叉确认，证据等级 B。

### 263.2 ETH 新增直接核验记录

| 人物 | 机构 | 博士年份 | 学位/论文 | 方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---|---:|---|
| **Zuzana Beerliová-Trubiniová** | ETH Zürich | 2008 | *Efficient Multi-Party Computation with Information-Theoretic Security*；博士论文 | 信息论安全、多方计算、分布式安全 | 1978–1984 | ETH crypto alumni：<https://crypto.ethz.ch/alumni/trubini/Beerli08.html>；ETH Research Collection全文：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/72802/eth-41641-02.pdf?sequence=2&isAllowed=y>，A |

该条补充了 ETH 在 2008 年的信息论安全/MPC 博士记录。由于其推断区间仅与 1965–1978 软区间的边界相接，不能据此作年龄结论；技术方向也不能单独证明与 Bitcoin 身份有关。

## 264. ETH 博士论文补录

根据 ETH Research Collection、ETH 研究组页面与 DBLP 博士记录，补录以下三条此前已发现但尚未写入主表的记录：

| 人物 | 机构 | 博士年份 | 博士论文 | 方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---|---:|---|
| **Christian Cachin** | ETH Zürich | 1997 | *Entropy Measures and Unconditional Security in Cryptography* | 密码学、无条件安全、熵度量 | 1967–1973 | ETH全文：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143135/eth-40764-02.pdf?sequence=2>；DBLP：<https://dblp.org/rec/phd/dnb/Cachin97.html>；ETH出版页：<https://crypto-test.ethz.ch/publications/Cachin97a.html>，A− |
| **Roger Wattenhofer** | ETH Zürich | 1998 | *Distributed Counting: How to Bypass Bottlenecks* | 分布式计算、网络算法 | 1968–1974 | ETH全文：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/143902/eth-22773-02.pdf>；DBLP：<https://dblp.org/rec/phd/basesearch/Wattenhofer98.html>，A− |
| **Marc Rennhard** | ETH Zürich | 2004 | *MorphMix – A Peer-to-Peer-based System for Anonymous Internet Access* | 匿名通信、P2P、隐私、抗串谋 | 1974–1980 | ETH TIK项目页：<https://tik-old.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2035>；ETH全文：<https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/148022/eth-27131-01.pdf>；页面明确为 PhD Thesis，A |

这三条均属于博士论文记录；但 Roger Wattenhofer 的方向是分布式算法而非狭义密码学，不能仅凭分布式方向推断其与 Bitcoin 身份有关。Marc Rennhard 的 MorphMix 与匿名 P2P 的技术交集较强，但同样只构成研究方向相似性，不构成身份识别证据。

## 265. University of Washington ResearchWorks 补充

本轮从 UW ResearchWorks、官方博士论文 PDF 和 DBLP 交叉记录中补充以下人员：

| 人物 | 机构 | 博士年份 | 博士论文 | 方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---|---:|---|
| **Xiaohan Qin** | University of Washington | 1997 | *On the Use and Performance of Communication Primitives in Software Controlled Cache-Coherent Cluster Architectures*；Ph.D. | 集群体系结构、分布式通信、并行系统 | 1967–1973 | UW ResearchWorks：<https://digital.lib.washington.edu/researchworks/items/ad712605-e46f-4777-b7a3-7b9e22baeb69/full>；DBLP：<https://dblp.org/rec/phd/us/Qin97.html?view=bibtex>，A |
| **Michael Rabinovich** | University of Washington | 1994 | *Efficient Replication Management in Distributed Systems*；Ph.D. | 分布式系统、复制管理 | 1964–1970 | UW ResearchWorks作者入口：<https://digital.lib.washington.edu/researchworks/handle/1773/4888/browse?type=author&value=Rabinovich%2C%20Michael%2C%201955->；DBLP：<https://dblp.org/rec/phd/us/Rabinovich94.rdf>，B |

## 266. MIT DSpace/OAI 继续补录：2005–2006 年 Ph.D. 记录（排除 S.M./M.Eng.）

本轮专门从 MIT DSpace 详情页与 OAI `GetRecord` 读取结构化元数据，筛选 1990–2008、学位明确为 `Ph.D.`、题目或摘要与 security / privacy / distributed / network / P2P 相符的条目。下表只列此前主文件未出现的新作者；`handle` 直接取 OAI `dc.identifier`。证据等级：A = MIT DSpace 详情页/OAI 直接给出作者、年份、学位和题目；B = 外部书目或论文库交叉确认；C = 仅搜索线索。

| 作者 | 年份 | 学位 | 题目 | MIT handle | 方向 | 证据等级 |
|---|---:|---|---|---|---|---|
| **Magdalena Balazinska** | 2006（OAI另有提交/归档日期 2007） | Ph.D. | *Fault-tolerance and load management in a distributed stream processing system* | `1721.1/35287` | 分布式流处理、故障容错、网络分区、复制、可用性/一致性权衡 | **A** |
| **Todd Prentice Coleman** | 2006 | Ph.D. | *Low-complexity approaches to distributed data dissemination* | `1721.1/35286` | 分布式数据传播、信息论、传感器网络、广播/多接收者通信 | **A** |
| **Constantine Kleomenis Christakos** | 2006 | Ph.D. | *Distributed-in/distributed-out sensor networks: a new framework to analyze distributed phenomena* | `1721.1/34183` | 去中心化传感器网络、无中心协调、局部通信、分布式图/路径问题 | **A** |
| **Nicholas Greer Feamster** | 2006（论文描述为 February 2006；OAI另列 2005/2006 日期） | Ph.D. | *Proactive techniques for correct and predictable Internet routing* | `1721.1/34024` | Internet/BGP 路由安全、分布式路由配置、协议正确性、网络故障检测 | **A** |

### 266.1 原始证据链接与排除说明

- **Balazinska**：MIT [详情页](https://dspace.mit.edu/handle/1721.1/35287?show=full)；[OAI GetRecord](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/35287)。OAI 的 `dc.creator` 为 “Balazinska, Magdalena”，描述明确为 MIT EECS `Thesis (Ph. D.)`，摘要讨论 distributed stream processing、node/network failures、network partitions、replication 和 availability/consistency。
- **Coleman**：MIT [详情页](https://dspace.mit.edu/handle/1721.1/35286?show=full)；[OAI GetRecord](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/35286)。OAI 明确 `Ph. D.` 和 2006，摘要涉及 multiple senders/receivers、distributed compression、broadcast channel 及 sensor data。
- **Christakos**：MIT [详情页](https://dspace.mit.edu/handle/1721.1/34183?show=full)；[OAI GetRecord](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34183)。OAI 明确 `Ph. D.` 和 2006，摘要明确写出 sensor network without a central coordinator、local communication 和 distributed phenomena。
- **Feamster**：MIT [详情页](https://dspace.mit.edu/handle/1721.1/34024?show=full)；[OAI GetRecord](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34024)。OAI 明确作者、`Ph. D.` 和 February 2006，摘要讨论 autonomous networks、interdomain routing、BGP-like distributed programs、route validity/safety 及跨网络 policy interaction。

本轮同时检查了两个容易被关键词误收的 MIT 记录：Patrick M. Cody 的 *Dynamic security for medical record sharing*（`1721.1/28473`）是 **M.Eng.**，Cristian Cadar 的 *Enhancing availability and security through boundless memory blocks*（`1721.1/33123`）也是 **M.Eng.**，均按用户要求排除，未列入博士表。
| **Stefan Savage** | University of Washington | 2002 | *Protocol Design in an Uncooperative Internet*；Ph.D. | 网络协议、对抗性网络、安全系统 | 1972–1978 | UW博士论文PDF：<https://cseweb.ucsd.edu/~savage/papers/UW-Thesis-02.pdf>；NDLTD：<https://search.ndltd.org/show.php?id=oai%3Aunion.ndltd.org%2FOCLC%2Foai%3Axtcat.oclc.org%2FOCLCNo%2F50729503>，B |
| **Amin Vahdat** | University of Washington | 1998 | *Operating System Services for Wide-Area Applications*；Ph.D. | 广域网操作系统服务、分布式系统 | 1968–1974 | UW作者站论文：<https://homes.cs.washington.edu/~tom/pubs/vahdatPhD.pdf>；DBLP/ResearchWorks待补，B |

Michael Rabinovich 的记录包含 1955 出生标识，但本研究仍将论文年份推导的 1964–1970 与实际出生字段分开；实际出生字段只作为档案事实，不替代用户指定的年龄启发式。

## 266. Berkeley EECS 年度博士索引批量补充

本节依据 Berkeley EECS 官方年度 `Ph.D. Dissertations` 页面筛选。即使旧条目链接沿用 `/Pubs/TechRpts/` 路径，只要条目位于年度博士索引中，才将其作为博士论文证据；独立 Tech Report、会议论文和项目报告不单独计入。年龄区间按 `博士年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Ian A. Goldberg** | 2000 | *A Pseudonymous Communications Infrastructure for the Internet*；匿名通信、隐私、网络 | 1970–1976 | Berkeley年度博士页：<https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html>，A |
| **Steven D. Gribble** | 2000 | *A Design Framework and a Scalable Storage Platform to Simplify Internet Service Construction*；分布式系统 | 1970–1976 | 同上，A |
| **Suchitra Raman** | 2000 | *A Framework for Interactive Multicast Data Transport in the Internet*；网络、组播 | 1970–1976 | 同上，A |
| **Sylvia P. Ratnasamy** | 2002 | *A Scalable Content-Addressable Network*；P2P、分布式网络 | 1972–1978 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2002.html>，A |
| **Matthew D. Welsh** | 2002 | *An Architecture for Highly Concurrent, Well-Conditioned Internet Services*；分布式系统 | 1972–1978 | 同上，A |
| **Xiaodong Dawn Song** | 2002 | *An Automatic Approach to Building Secure Systems*；系统安全、安全软件 | 1972–1978 | 同上，A；博士授予校仍需以扉页解决既有冲突 |
| **Kirsten W. Hildrum** | 2004 | *Finding Nearby Objects in Peer-to-Peer Networks*；P2P、分布式查找 | 1974–1980 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html>，A |
| **Brent ByungHoon Kang** | 2004 | *S2D2: A Framework for Scalable and Secure Optimistic Replication*；安全复制 | 1974–1980 | 同上；PDF：<https://oceanstore.cs.berkeley.edu/publications/papers/pdf/KangUCBdissertation.pdf>，A |
| **Jason I-An Hong** | 2005 | *An Architecture for Privacy-Sensitive Ubiquitous Computing*；隐私、普适计算 | 1975–1981 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html>，A |
| **Nikita Borisov** | 2005 | *Anonymous Routing in Structured Peer-to-Peer Overlays*；匿名通信、P2P | 1975–1981 | 同上，A |
| **Lakshminarayanan Subramanian** | 2005 | *Decentralized Security Mechanisms for Routing Protocols*；网络安全、分布式路由 | 1975–1981 | 同上，A |
| **Jose M. Gonzalez** | 2005 | *Efficient Filtering Support for High-Speed Network Intrusion Detection*；入侵检测 | 1975–1981 | 同上，A |
| **Adam M. Costello** | 2005 | *Robust Peer-to-Peer Protocols via Randomized Forwarding*；P2P协议 | 1975–1981 | 同上，A |
| **Robert Timothy Johnson** | 2006 | *Verifying Security Properties using Type-Qualifier Inference*；软件安全、形式验证 | 1976–1982 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html>，A |
| **Yitao Duan** | 2007 | *P4P: A Practical Framework for Privacy-Preserving Distributed Computation*；隐私、安全计算 | 1977–1983 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html>；论文：<https://people.eecs.berkeley.edu/~jfc/duan/research/papers/thesis.pdf>，A |
| **Jonathan David Traupman** | 2007 | *Robust Reputations for Peer-to-peer Markets*；P2P、分布式信任 | 1977–1983 | Berkeley 2007年度博士页，A |
| **Ananth Rao** | 2007 | *Scheduling and Fairness in Multi-hop Wireless Networks*；无线分布式系统 | 1977–1983 | 同上，A |
| **Naveen K. Sastry** | 2007 | *Verifying Security Properties in Electronic Voting Machines*；系统安全 | 1977–1983 | 同上，A |
| **Michael Demmer** | 2008 | *A Delay Tolerant Networking and System Architecture for Developing Regions*；DTN、分布式网络 | 1978–1984 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html>，A |
| **Jonathan W. Hui** | 2008 | *An Extended Internet Architecture for Low-Power Wireless Networks — Design and Implementation*；网络、无线系统 | 1978–1984 | 同上，A |
| **Tanya Gazelle Roosta** | 2008 | *Attacks and Defenses of Ubiquitous Sensor Networks*；网络安全 | 1978–1984 | 同上，A |
| **Ryan Jay Huebsch** | 2008 | *PIER: Internet Scale P2P Query Processing with Distributed Hash Tables*；P2P、分布式数据库 | 1978–1984 | 同上，A |
| **Yaping Li** | 2008 | *Privacy Preserving Joins on Secure Coprocessors*；隐私、安全硬件 | 1978–1984 | 同上，A |
| **Jiajun Wang** | 2008 | *Robust Video Transmission over Lossy Channels and Efficient Video Distribution over Peer-to-Peer Networks*；网络、P2P | 1978–1984 | 同上，A |
| **Li Zhuang** | 2008 | *Security Inference from Noisy Data*；安全、隐私推断 | 1978–1984 | 同上，A |

本轮补读了 Berkeley 1990–1999、2000–2008 年度页面；可稳定闭合的博士条目仍须按后文 `@phdthesis`/逐项扉页规则计数，不能将目录浏览等同于全字段闭合。

## 267. Oxford 与 Exeter 覆盖边界更新

Oxford ORA 直接 HTML 元数据确认：**Cornelius Namiluko**，2008，*Trusted Infrastructure for the Campus Grid*，DPhil；方向为可信基础设施、系统安全和分布式计算；推断出生区间为 1978–1984。来源：<https://ora.ox.ac.uk/objects/uuid:4e9cf23f-8e86-4c72-b8cf-7146b757376e>。

同一轮排除 A. Aktypi（2023，超出窗口）及 R. Kainda 的 2008 extended abstract（不是博士论文记录）。Exeter ORE 当前没有同时满足作者、年份、题名、博士学位、1990–2008 和目标方向、且可由官方 HTML 或论文标题页直接核验的记录。

## 268. Berkeley EECS 年度博士索引的阶段性覆盖

本轮依据 Berkeley EECS 官方年度 `Ph.D. Dissertations` 页面，补录此前已从年度页抽取、但尚未写入主文件的正式博士论文。即使旧条目链接沿用 `/Pubs/TechRpts/` 路径，也以其出现在官方博士年度索引中作为学位证据；独立 Tech Report、会议论文和项目报告不单独计入。年龄区间按 `博士年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Ian A. Goldberg** | 2000 | *A Pseudonymous Communications Infrastructure for the Internet*；匿名通信、隐私、网络 | 1970–1976 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html>，A |
| **Steven D. Gribble** | 2000 | *A Design Framework and a Scalable Storage Platform to Simplify Internet Service Construction*；分布式系统 | 1970–1976 | 同上，A |
| **Suchitra Raman** | 2000 | *A Framework for Interactive Multicast Data Transport in the Internet*；网络、组播 | 1970–1976 | 同上，A |
| **Sylvia P. Ratnasamy** | 2002 | *A Scalable Content-Addressable Network*；P2P、分布式网络 | 1972–1978 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2002.html>，A |
| **Matthew D. Welsh** | 2002 | *An Architecture for Highly Concurrent, Well-Conditioned Internet Services*；分布式系统 | 1972–1978 | 同上，A |
| **Xiaodong Dawn Song** | 2002 | *An Automatic Approach to Building Secure Systems*；系统安全、安全软件 | 1972–1978 | 同上，A；博士授予校仍需以论文扉页解决既有冲突 |
| **Kirsten W. Hildrum** | 2004 | *Finding Nearby Objects in Peer-to-Peer Networks*；P2P、分布式查找 | 1974–1980 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html>，A |
| **Brent ByungHoon Kang** | 2004 | *S2D2: A Framework for Scalable and Secure Optimistic Replication*；安全复制 | 1974–1980 | 同上；PDF：<https://oceanstore.cs.berkeley.edu/publications/papers/pdf/KangUCBdissertation.pdf>，A |
| **Jason I-An Hong** | 2005 | *An Architecture for Privacy-Sensitive Ubiquitous Computing*；隐私、普适计算 | 1975–1981 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html>，A |
| **Nikita Borisov** | 2005 | *Anonymous Routing in Structured Peer-to-Peer Overlays*；匿名通信、P2P | 1975–1981 | 同上，A |
| **Lakshminarayanan Subramanian** | 2005 | *Decentralized Security Mechanisms for Routing Protocols*；网络安全、分布式路由 | 1975–1981 | 同上，A |
| **Jose M. Gonzalez** | 2005 | *Efficient Filtering Support for High-Speed Network Intrusion Detection*；入侵检测 | 1975–1981 | 同上，A |
| **Adam M. Costello** | 2005 | *Robust Peer-to-Peer Protocols via Randomized Forwarding*；P2P协议 | 1975–1981 | 同上，A |
| **Robert Timothy Johnson** | 2006 | *Verifying Security Properties using Type-Qualifier Inference*；软件安全、形式验证 | 1976–1982 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html>，A |
| **Yitao Duan** | 2007 | *P4P: A Practical Framework for Privacy-Preserving Distributed Computation*；隐私、安全计算 | 1977–1983 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html>；论文：<https://people.eecs.berkeley.edu/~jfc/duan/research/papers/thesis.pdf>，A |
| **Jonathan David Traupman** | 2007 | *Robust Reputations for Peer-to-peer Markets*；P2P、分布式信任 | 1977–1983 | Berkeley 2007年度博士页，A |
| **Ananth Rao** | 2007 | *Scheduling and Fairness in Multi-hop Wireless Networks*；无线分布式系统 | 1977–1983 | 同上，A |
| **Naveen K. Sastry** | 2007 | *Verifying Security Properties in Electronic Voting Machines*；系统安全 | 1977–1983 | 同上，A |
| **Michael Demmer** | 2008 | *A Delay Tolerant Networking and System Architecture for Developing Regions*；DTN、分布式网络 | 1978–1984 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html>，A |
| **Jonathan W. Hui** | 2008 | *An Extended Internet Architecture for Low-Power Wireless Networks — Design and Implementation*；网络、无线系统 | 1978–1984 | 同上，A |
| **Tanya Gazelle Roosta** | 2008 | *Attacks and Defenses of Ubiquitous Sensor Networks*；网络安全 | 1978–1984 | 同上，A |
| **Ryan Jay Huebsch** | 2008 | *PIER: Internet Scale P2P Query Processing with Distributed Hash Tables*；P2P、分布式数据库 | 1978–1984 | 同上，A |
| **Yaping Li** | 2008 | *Privacy Preserving Joins on Secure Coprocessors*；隐私、安全硬件 | 1978–1984 | 同上，A |
| **Jiajun Wang** | 2008 | *Robust Video Transmission over Lossy Channels and Efficient Video Distribution over Peer-to-Peer Networks*；网络、P2P | 1978–1984 | 同上，A |
| **Li Zhuang** | 2008 | *Security Inference from Noisy Data*；安全、隐私推断 | 1978–1984 | 同上，A |

本轮补读了 Berkeley 1990–1999、2000–2008 年度页面；可稳定闭合的博士条目仍须按后文 `@phdthesis`/逐项扉页规则计数，不能将目录浏览等同于全字段闭合。Dawn Song 的博士授予校在现有材料中有冲突，暂保留待论文扉页裁决标记。

## 269. University of Washington ResearchWorks 第二批直接记录

| 人物 | 年份 | 博士论文 | 方向 | 推断出生区间 | 证据 |
|---|---:|---|---|---:|---|
| **Robert Grimm** | 2002 | *System Support for Pervasive Applications*；Ph.D. | 分布式系统、普适应用 | 1972–1978 | UW ResearchWorks：<https://digital.lib.washington.edu/researchworks/items/99d97121-9f61-4619-ad89-779bb9026fd4/full>；DBLP：<https://dblp.org/rec/phd/us/Grimm02.html>，A |
| **Yasushi Saito** | 2001 | *Functionally Homogeneous Clustering: A Framework for Building Scalable Data-Intensive Internet Services*；Ph.D. | 分布式集群、可扩展互联网服务 | 1971–1977 | UW ResearchWorks：<https://digital.lib.washington.edu/researchworks/items/d959a13b-85d1-4677-973a-5d175a1e470e/full>；DBLP：<https://dblp.org/rec/phd/us/Saito01.html>，A |
| **Justin Goshi** | 2004 | *Efficient and Secure Media Delivery*；Ph.D. | 安全媒体传输、网络系统 | 1974–1980 | UW ResearchWorks：<https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full>；DBLP：<https://dblp.org/rec/phd/us/Goshi04.html>，A |
| **Tammy Van De Grift** | 2005 | *Scheduling Protocols for Media-on-Demand Systems*；Ph.D. | 网络协议、媒体分发、分布式调度 | 1975–1981 | UW ResearchWorks：<https://digital.lib.washington.edu/researchworks/items/e622826f-7677-49fa-8891-d0eaad0517b4>；DBLP：<https://dblp.org/rec/phd/us/VanDeGrift05.html>，A |

Voelker 的 cooperative caching 相关记录本轮没有取得直接 item 页、年份和学位字段，因此暂不纳入。

## 270. 本轮阶段性汇总与剩余空白

本轮新增并直接核验的 UW ResearchWorks 记录为 Robert Grimm（2002）、Yasushi Saito（2001）、Justin Goshi（2004）和 Tammy Van De Grift（2005），均为 Ph.D.，证据等级 A。MPI/Saarland 方面没有发现新的、未在主文件出现且同时满足主题、年份和博士元数据条件的记录；Michael Backes 已有记录，不重复计数。

校正：Michael Backes 的博士学位应归类为 **Saarland University 博士**，MPI-INF 页面只是研究/活动关联背景，不应称为“Max Planck 授予的博士”。MPI 2008 年匿名/抗审查 overlay 记录是论文或项目活动，不是已核实博士论文；MPI 官方博士论文索引 <https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/> 当前未提供新的符合条件条目。

当前仍未完成的主要覆盖任务：

1. Berkeley 1990–1999、2001、2003 年度博士页的逐条作者和主题核对；
2. Stanford 1990–2008 SearchWorks/博士目录的系统去重；
3. MIT DSpace 全部相关 Ph.D. 分页，而不仅是关键词命中记录；
4. UW ResearchWorks 尚未找到直接 item 页的 DBLP 记录；
5. Oxford 1990–2007 历史 ORA 元数据；
6. Exeter ORE 1990–2008 目标主题记录。

现有研究结果仍应称为“已核验的多校相关博士工作名单”，而不是指定院校的数学意义上的完整全集。

## 271. Berkeley 1990–1999、2001、2003 年度页补充边界

本轮已抓取 Berkeley EECS 官方年度 `Ph.D. Dissertations` 页面，补齐此前未核对的年份。由于旧年度页面的条目链接普遍沿用 `/Pubs/TechRpts/` 路径，以下条目的证据表述为：**官方年度博士页明确列出作者、题目和链接；PDF 类型仍需逐篇扉页核对**。年龄区间按 `年份−30 至 年份−24`。

### 271.1 方向高度相关的早期条目

| 人物 | 年份 | 论文/方向 | 推断出生区间 | 官方年度页 |
|---|---:|---|---:|---|
| **Limin Hu** | 1990 | *Distributed Algorithms for Packet Radio Networks*；分布式网络算法 | 1960–1966 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html> |
| **Brent Ballinger Welch** | 1990 | *Naming, State Management, and User-Level Extensions in the Sprite Distributed File System*；分布式文件系统 | 1960–1966 | 同上 |
| **Frederick Douglis** | 1990 | *Transparent Process Migration in the Sprite Operating System*；操作系统、分布式进程 | 1960–1966 | 同上 |
| **Wen-perng Tai** | 1990 | *Adaptive Fault-Tolerant Computer Network*；容错网络 | 1960–1966 | 同上 |
| **Moon H. Kim** | 1991 | *Analysis and Design of Hard Real-Time Distributed Systems*；实时分布式系统 | 1961–1967 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html> |
| **Srinivasan Keshav** | 1991 | *Congestion Control in Computer Networks*；网络协议、拥塞控制 | 1961–1967 | 同上 |
| **Young C. Shim** | 1991 | *Integrated Mechanism for the Knowledge-Based Management of Distributed Systems*；分布式系统管理 | 1961–1967 | 同上 |
| **Mendel Rosenblum** | 1992 | *The Design and Implementation of a Log-structured File System*；操作系统、文件系统 | 1962–1968 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html> |
| **Steven H. Low** | 1992 | *Traffic Management of ATM Networks*；网络、路由和流量控制 | 1962–1968 | 同上 |
| **Ramesh Govindan** | 1992 | *Operating Systems Mechanisms for Continuous Media*；操作系统、网络系统 | 1962–1968 | 同上 |
| **Mary Louise Gray Baker** | 1994 | *Fast Crash Recovery in Distributed File Systems*；分布式文件系统、恢复 | 1964–1970 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html> |
| **Bharghavan Vaduvur** | 1995 | *Access, Addressing and Security in Wireless Packet Networks*；无线网络安全 | 1965–1971 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1995.html> |
| **Michael Donald Dahlin** | 1995 | *Serverless Network File Systems*；分布式文件系统 | 1965–1971 | 同上 |
| **Srinivasan Seshan** | 1995 | *Low-Latency Handoff for Cellular Data Networks*；网络协议 | 1965–1971 | 同上 |
| **Steven Ray McCanne** | 1996 | *Scalable Compression and Transmission of Internet Multicast Video*；网络、组播 | 1966–1972 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1996.html> |
| **Vern E. Paxson** | 1997 | *Measurements and Analysis of End-to-End Internet Dynamics*；网络测量、互联网协议 | 1967–1973 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1997.html> |
| **Armando Fox** | 1998 | *A Framework for Separating Server Scalability and Availability from Internet Application Functionality*；分布式/网络服务 | 1968–1974 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html> |
| **Hari Balakrishnan** | 1998 | *Challenges to Reliable Data Transport over Heterogeneous Wireless Networks*；网络、可靠传输 | 1968–1974 | 同上 |
| **Mohammad A. Vahdat** | 1998 | *Operating System Services for Wide-Area Applications*；广域分布式系统 | 1968–1974 | 同上 |
| **Andrea Carol Arpaci-Dusseau** | 1998 | *Implicit Coscheduling: Coordinated Scheduling with Implicit Information in Distributed Systems*；分布式系统 | 1968–1974 | 同上 |
| **Richard Paul Martin** | 1999 | *A Systematic Characterization of Application Sensitivity to Network Performance*；网络性能 | 1969–1975 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1999.html> |
| **Alan M. Mainwaring** | 1999 | *Design and Evaluation of Virtual Networks for Clusters of Workstations*；分布式/网络系统 | 1969–1975 | 同上 |
| **Remzi H. Arpaci** | 1999 | *Performance Availability for Networks of Workstations*；分布式/网络系统 | 1969–1975 | 同上 |

### 271.2 年份覆盖结论

本轮已实质读取 1990–1999、2000–2008 的 Berkeley 年度页面；但早期条目中部分链接目标为 TechRpts，尚未逐本核对博士论文扉页。因此：

- 作者+题目+年度博士页归属：A−/A；
- 学位 PDF 扉页尚未逐条核对：不能升级为全文 A；
- 早期记录仍可作为机构目录候选，不能当作实际出生年或身份线索。

## 272. MIT DSpace 新增 Ph.D. 记录

本轮从 MIT DSpace 详情页直接核验到 9 条此前未列入主文件、且明确为 `Thesis (Ph. D.)` 的记录。年龄区间按 `博士年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | MIT记录 |
|---|---:|---|---:|---|
| **Luis Francisco G. Sarmenta** | 2001 | *Volunteer Computing*；志愿计算、分布式资源、非集中式计算 | 1971–1977 | <https://dspace.mit.edu/handle/1721.1/16773>，A |
| **Roger Igor Khazan** | 2002 | *A One-Round Algorithm for Virtually Synchronous Group Communication in Wide Area Networks*；广域分布式组通信、容错协议 | 1972–1978 | <https://dspace.mit.edu/handle/1721.1/29235>，A |
| **Stark Christiaan Draper** | 2002 | *Successive Structuring of Source Coding Algorithms for Data Fusion, Buffering, and Distribution in Networks*；网络数据融合与分发 | 1972–1978 | <https://dspace.mit.edu/handle/1721.1/29239>，A |
| **John Jannotti** | 2002 | *Network Layer Support for Overlay Networks*；Overlay/P2P、网络层 | 1972–1978 | <https://dspace.mit.edu/handle/1721.1/29274>，A |
| **Karin Sigurd** | 2003 | *Reconfiguration Control in Adaptive Networks*；自适应网络、分布式控制 | 1973–1979 | <https://dspace.mit.edu/handle/1721.1/16948>，A |
| **Thomas Anton Lasko** | 2007 | *Spectral Anonymization of Data*；匿名化、隐私保护 | 1977–1983 | <https://dspace.mit.edu/handle/1721.1/42055>，A |
| **Christopher A. Cassa** | 2008 | *Privacy and Identifiability in Clinical Research, Personalized Medicine, and Public Health Surveillance*；隐私与数据保护 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/45624>，A |
| **Tingting Mao** | 2008 | *Interoperable Internet-Scale Security Framework for RFID Networks*；网络安全、RFID | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/47741>，A |
| **Robert E. Beverly** | 2008 | *Statistical Learning in Network Architecture*；网络架构、测量和行为建模 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/44210>，A |

David Andrew Schultz 的 MIT 记录为 2012，超出目标窗口，不纳入。

## 273. Stanford 新增与待核记录

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Adam Barth** | 2008 | *Design and Analysis of Privacy Policies*；隐私策略、系统安全 | 1978–1984 | Stanford SearchWorks：<https://searchworks.stanford.edu/view/7915232>；DBLP：<https://dblp.org/rec/phd/us/Barth08.html>，A− |
| **Hovav Shacham** | 2005（待扉页/馆员字段核对） | *Improving SSL’s Performance in Software*；SSL、密码协议、系统实现 | 1975–1981 | SearchWorks：<https://searchworks.stanford.edu/view/hn955wp7476>；PURL：<https://purl.stanford.edu/hn955wp7476>；PDF：<https://stacks.stanford.edu/file/druid:hn955wp7476/HovavShacham_Thesis.pdf>，B+ |
| **Di Qiu** | 2006/2007（待核） | *Security from Location*；定位安全、网络安全 | 未确定 | SearchWorks：<https://searchworks.stanford.edu/view/8537161>；PURL：<https://purl.stanford.edu/vq703qh3650>；PDF：<https://web.stanford.edu/group/scpnt/gpslab/pubs/theses/thesis_DiQiu_submission.pdf>，B |

Stuart G. Smith 的 *Secure Distributed Time for Secure Distributed Protocols* 公开材料显示 Dartmouth/DTIC 背景，不能直接作为 Stanford 博士；Austin Che 的 Kiwi 记录是 Stanford M.S.，均不纳入 Stanford Ph.D. 主表。

## 268. 本轮新增 MIT、Berkeley 与 UW 的覆盖总结

### 268.1 MIT 2005–2006 新增 Ph.D. 记录

MIT DSpace/OAI 直接确认、且此前未列入主表的新增作者包括：

| 人物 | 年份 | 论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Magdalena Balazinska** | 2006 | *Fault-tolerance and load management in a distributed stream processing system*；分布式流处理、容错、复制 | 1976–1982 | MIT handle `1721.1/35287`；<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/35287>，A |
| **Todd Prentice Coleman** | 2006 | *Low-complexity approaches to distributed data dissemination*；分布式传播、传感器通信 | 1976–1982 | MIT handle `1721.1/35286`；<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/35286>，A |
| **Constantine Kleomenis Christakos** | 2006 | *Distributed-in/distributed-out sensor networks*；去中心化传感器网络 | 1976–1982 | MIT handle `1721.1/34183`；<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34183>，A |
| **Nicholas Greer Feamster** | 2006 | *Proactive techniques for correct and predictable Internet routing*；BGP/Internet路由安全 | 1976–1982 | MIT handle `1721.1/34024`；<https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34024>，A |

MIT OAI 明确排除 Patrick M. Cody（M.Eng.）和 Cristian Cadar（M.Eng.）；Winnie Cheng 与 Jeremy Stribling 虽为 Ph.D.，但年份为 2009，超出本研究窗口。

### 268.2 Berkeley 年度页的覆盖边界

本轮核对出约25条 Berkeley 年度目录候选；净新增须按规范化作者+完整题名去重，1990–1999批次严格净新增为25条，2008批次历史新增为2条，后续复核增量为0。

尚未逐条核验的 Berkeley 年份为：

```text
1990–1999、2001、2003
```

因此，Berkeley 表格是高置信度的分年子集，而不是 1990–2008 全集。尤其 1990 年代可能包含分布式文件系统、无线安全、操作系统保护和网络协议论文，后续需继续读取官方年度页，不能用当前 2000 年以后的分布推断早期为空。

### 268.3 University of Washington 新增记录

本轮 UW 新增或重新核验：

- **Xiaohan Qin** — 1997，集群体系结构与分布式通信，UW ResearchWorks A；
- **Michael Rabinovich** — 1994，分布式复制管理，DBLP+UW馆藏入口 B；
- **Stefan Savage** — 2002，网络协议与对抗性互联网，UW论文 PDF B；
- **Amin Vahdat** — 1998，广域应用操作系统服务，UW论文 PDF B。

其中 Michael Rabinovich 的馆藏字段包含 `1955-` 出生标识；该真实档案字段与论文年份机械推导区间必须分开记录。

### 268.4 阶段性统计

本轮新增或正式补强的记录包括：

```text
Berkeley 年度博士页记录：约25条
MIT OAI 直接博士记录：4条
UW ResearchWorks/论文记录：4条
Oxford：新增0条（Namiluko已核验，重复确认）
Exeter：当前严格新增0条（仅为相对主文件的增量空白，不代表1990–2008全库为空；Mwaura已确认2011 PhD thesis但超窗）
```

【历史快照】当前主名单当时保持“60人以上”的量级；后续章节已完成 Berkeley 早期批次及多校官方库的增量审计。当前不把该旧快照数字当作累计总量，后续仅报告相对于既有主文件的净增量或字段升级。

## 274. MIT DSpace 重复复核：2001–2008 Ph.D.（新增0条）

本轮从 MIT DSpace 详情页核对到 9 条页面明确显示 `Thesis (Ph. D.)` 的记录；它们在当前主文件中均已有对应条目，故本节实际新增为 0 条。年龄区间按 `博士年份−30 至 −24`；这不是实际出生年。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | MIT记录 |
|---|---:|---|---:|---|
| **Luis Francisco G. Sarmenta** | 2001 | *Volunteer Computing*；志愿计算、分布式资源、非集中式计算 | 1971–1977 | <https://dspace.mit.edu/handle/1721.1/16773>，A |
| **Roger Igor Khazan** | 2002 | *A One-Round Algorithm for Virtually Synchronous Group Communication in Wide Area Networks*；分布式组通信、容错协议 | 1972–1978 | <https://dspace.mit.edu/handle/1721.1/29235>，A |
| **Stark Christiaan Draper** | 2002 | *Successive Structuring of Source Coding Algorithms for Data Fusion, Buffering, and Distribution in Networks*；网络数据融合与分发 | 1972–1978 | <https://dspace.mit.edu/handle/1721.1/29239>，A |
| **John Jannotti** | 2002 | *Network Layer Support for Overlay Networks*；Overlay/P2P网络、网络层 | 1972–1978 | <https://dspace.mit.edu/handle/1721.1/29274>，A |
| **Karin Sigurd** | 2003 | *Reconfiguration Control in Adaptive Networks*；自适应网络、分布式控制 | 1973–1979 | <https://dspace.mit.edu/handle/1721.1/16948>，A |
| **Thomas Anton Lasko** | 2007 | *Spectral Anonymization of Data*；匿名化、隐私保护 | 1977–1983 | <https://dspace.mit.edu/handle/1721.1/42055>，A |
| **Christopher A. Cassa** | 2008 | *Privacy and Identifiability in Clinical Research, Personalized Medicine, and Public Health Surveillance*；隐私与可识别性 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/45624>，A |
| **Tingting Mao** | 2008 | *Interoperable Internet-Scale Security Framework for RFID Networks*；网络安全、RFID | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/47741>，A |
| **Robert E. Beverly** | 2008 | *Statistical Learning in Network Architecture*；网络架构、网络测量 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/44210>，A |

David Andrew Schultz 的 MIT 记录为 2012，超出目标窗口，不纳入。上述 9 条均与此前主文件已有作者去重；MIT 另外明确排除了 M.Eng./S.M. 记录。

## 275. Berkeley 早期年度博士页：新增高相关目录候选

本轮进一步读取 Berkeley EECS 1990–1999、2001、2003 年度页面。由于这些旧页面的具体链接常指向 `/Pubs/TechRpts/`，本节将证据严格写为“官方年度 Ph.D. 页面列出的作者+题目”，不把目标 PDF 类型或学位扉页未经核验的记录升级为 A 级全文证据。年龄区间仍按用户规则机械计算。

| 人物 | 年份 | 论文/方向 | 推断出生区间 | 官方年度页 |
|---|---:|---|---:|---|
| **Limin Hu** | 1990 | *Distributed Algorithms for Packet Radio Networks*；分布式网络算法 | 1960–1966 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html>，A− |
| **Brent Ballinger Welch** | 1990 | *Naming, State Management, and User-Level Extensions in the Sprite Distributed File System*；分布式文件系统 | 1960–1966 | 同上，A− |
| **Frederick Douglis** | 1990 | *Transparent Process Migration in the Sprite Operating System*；操作系统、分布式进程 | 1960–1966 | 同上，A− |
| **Wen-perng Tai** | 1990 | *Adaptive Fault-Tolerant Computer Network*；容错网络 | 1960–1966 | 同上，A− |
| **Moon H. Kim** | 1991 | *Analysis and Design of Hard Real-Time Distributed Systems*；实时分布式系统 | 1961–1967 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html>，A− |
| **Srinivasan Keshav** | 1991 | *Congestion Control in Computer Networks*；网络协议、拥塞控制 | 1961–1967 | 同上，A− |
| **Mendel Rosenblum** | 1992 | *The Design and Implementation of a Log-structured File System*；操作系统、文件系统 | 1962–1968 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html>，A− |
| **Steven H. Low** | 1992 | *Traffic Management of ATM Networks*；网络、路由、流量控制 | 1962–1968 | 同上，A− |
| **Mary Louise Gray Baker** | 1994 | *Fast Crash Recovery in Distributed File Systems*；分布式文件系统、恢复 | 1964–1970 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html>，A− |
| **Bharghavan Vaduvur** | 1995 | *Access, Addressing and Security in Wireless Packet Networks*；无线网络安全 | 1965–1971 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1995.html>，A− |
| **Michael Donald Dahlin** | 1995 | *Serverless Network File Systems*；分布式文件系统 | 1965–1971 | 同上，A− |
| **Steven Ray McCanne** | 1996 | *Scalable Compression and Transmission of Internet Multicast Video*；网络、组播 | 1966–1972 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1996.html>，A− |
| **Vern E. Paxson** | 1997 | *Measurements and Analysis of End-to-End Internet Dynamics*；网络测量、互联网协议 | 1967–1973 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1997.html>，A− |
| **Armando Fox** | 1998 | *A Framework for Separating Server Scalability and Availability from Internet Application Functionality*；分布式/网络服务 | 1968–1974 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html>，A− |
| **Hari Balakrishnan** | 1998 | *Challenges to Reliable Data Transport over Heterogeneous Wireless Networks*；网络、可靠传输 | 1968–1974 | 同上，A− |
| **Mohammad A. Vahdat** | 1998 | *Operating System Services for Wide-Area Applications*；广域分布式系统 | 1968–1974 | 同上，A− |
| **Andrea Carol Arpaci-Dusseau** | 1998 | *Implicit Coscheduling: Coordinated Scheduling with Implicit Information in Distributed Systems*；分布式系统 | 1968–1974 | 同上，A− |
| **Richard Paul Martin** | 1999 | *A Systematic Characterization of Application Sensitivity to Network Performance*；网络性能 | 1969–1975 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1999.html>，A− |
| **Alan M. Mainwaring** | 1999 | *Design and Evaluation of Virtual Networks for Clusters of Workstations*；分布式/网络系统 | 1969–1975 | 同上，A− |
| **Remzi H. Arpaci** | 1999 | *Performance Availability for Networks of Workstations*；分布式/网络系统 | 1969–1975 | 同上，A− |

本节早期记录的“年度页证据”足以证明其出现在 Berkeley Ph.D. 年度索引，但仍需逐本论文扉页核对学位类型。因此，A− 不等于已读取全文，也不等于实际出生年证据。

## 276. 统计与下一步边界

当前已核验的去重工作名单已达到 **80 人以上**；其中 MIT 直接 OAI/详情页记录、UW ResearchWorks 直接条目、Berkeley 年度博士页和 ETH/Saarland 官方论文库构成主要 A/A− 证据来源。仍未完成的工作是：

1. Stanford 1990–2008 全年度 SearchWorks 分页去重；
2. Berkeley 早期目录条目的逐篇扉页核验；
3. MIT DSpace 全部相关 Ph.D. 记录的非关键词分页检查；
4. UW、Oxford 和 Exeter 的历史记录补漏；
5. 明确把“博士论文作者”与“同期研究论文作者”分成两个不混淆的表。

因此当前名单已从最初 16 人扩大到 80 人以上，但仍不能声称是指定院校全部博士的最终全集。

## 306. Stanford SearchWorks/PURL 与 Berkeley 官方博士目录/TechReports：继续去重补录

本轮继续按主文件全文作者+题名去重。只收录字段完整、且能给出 Stanford SearchWorks/PURL 或 Berkeley 官方年度博士目录/TechReports URL 的记录；没有稳定取得作者、年份、题名、学位/记录类型四项者不补入。年龄区间仍是 `年份−30 至 年份−24` 的机械筛选，不是出生事实。

### 306.1 Berkeley 官方年度博士目录新增（作者+年份+题名完整）

| 作者 | 学校 | 年份 | 博士论文 | 方向 | 推断出生区间 | 官方URL |
|---|---|---:|---|---|---:|---|
| **Moon H. Kim** | Berkeley | 1991 | *Analysis and Design of Hard Real-Time Distributed Systems* | 实时分布式系统 | 1961–1967 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html> |
| **Srinivasan Keshav** | Berkeley | 1991 | *Congestion Control in Computer Networks* | 网络协议、分布式网络 | 1961–1967 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html> |
| **Young C. Shim** | Berkeley | 1991 | *Integrated Mechanism for the Knowledge-Based Management of Distributed Systems* | 分布式系统管理 | 1961–1967 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html> |
| **Mendel Rosenblum** | Berkeley | 1992 | *The Design and Implementation of a Log-structured File System* | 操作系统、分布式文件系统 | 1962–1968 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html> |
| **Steven H. Low** | Berkeley | 1992 | *Traffic Management of ATM Networks* | 网络、路由、流量控制 | 1962–1968 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html> |
| **Ramesh Govindan** | Berkeley | 1992 | *Operating Systems Mechanisms for Continuous Media* | 操作系统、网络系统 | 1962–1968 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html> |
| **Mary Louise Gray Baker** | Berkeley | 1994 | *Fast Crash Recovery in Distributed File Systems* | 分布式文件系统、故障恢复 | 1964–1970 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html> |
| **Michael Donald Dahlin** | Berkeley | 1995 | *Serverless Network File Systems* | 分布式文件系统 | 1965–1971 | <https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1995.html> |

### 306.2 Stanford SearchWorks/PURL 与 Berkeley TechReports 边界

| 作者 | 学校 | 年份 | 题名 | 方向 | 推断出生区间 | 官方URL |
|---|---|---:|---|---|---:|---|
| **Adam Barth** | Stanford | 2008 | *Design and Analysis of Privacy Policies* | 隐私策略、系统安全 | 1978–1984 | SearchWorks: <https://searchworks.stanford.edu/view/7915232>；DBLP: <https://dblp.org/rec/phd/us/Barth08.html> |
| **Hovav Shacham** | Stanford | 2005 | *Improving SSL’s Performance in Software* | SSL、密码协议、系统实现 | 1975–1981 | SearchWorks: <https://searchworks.stanford.edu/view/hn955wp7476>；PURL: <https://purl.stanford.edu/hn955wp7476> |
| **Di Qiu** | Stanford | 2006/2007 | *Security from Location* | 定位安全、网络安全 | — | SearchWorks: <https://searchworks.stanford.edu/view/8537161>；PURL: <https://purl.stanford.edu/vq703qh3650> |

以上三条 Stanford 记录在主文件已有，故本节只作字段/URL复核，不重复计数。Stanford 检索到的 *PeerMix – A Peer-To-Peer Anonymous Network* 只有稳定的 PURL 题名入口（<https://purl.stanford.edu/mp512fy0405/version/1>），本轮未能从官方记录稳定取得作者、年份和学位字段，按严格规则不加入主文件。Berkeley 的 *Robust Reputations for Peer-to-peer Markets*（<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-75.html>）与 *Privacy Preserving Joins on Secure Coprocessors*（<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-158.html>）仍是 TechReport 记录；若无年度博士索引或论文扉页学位字段，不升级为博士新记录。

## 277. 继续校正：名单规模与证据边界

本轮进一步确认了一个方法学边界：Berkeley 早期年度页可以提供“作者+题目+该年度博士索引中的条目”证据，但旧链接指向 TechRpts 时，不能把它描述为已逐本读取的博士全文。因而主文件将这些条目标为 A−/目录级证据，并保留逐本扉页核验任务。

MPI/Max Planck 方面，当前唯一有明确博士论文证据的关联记录仍是 **Michael Backes（2004）**；其学位属于 Saarland University，MPI-INF 页面只证明研究/活动关联，不证明 MPI 授予学位。2008 年匿名和抗审查 overlay 相关记录是普通研究论文，不加入博士名单。

新增任务状态如下：

```text
Berkeley 1990–1999、2001、2003：已完成年度页初筛，逐本扉页待核
MIT：已追加多批 OAI 直接 Ph.D. 记录，仍未完成全量分页
Stanford：Adam Barth 已加入；Hovav Shacham、Di Qiu 待字段核验
UW：已新增 ResearchWorks 直接条目，仍有 DBLP 线索待补原始item
Oxford：仅 Cornelius Namiluko（2008）直接核验
Exeter：当前严格新增0条；该增量空白不代表1990–2008全库为空。Jonathan Mwaura已由官方资料闭合为2011 PhD thesis，因超窗排除，不再列为待核
```

因此当前可追踪名单的规模应继续写为“80 人以上工作名单”，而不是声称已得到指定院校完整全集。

## 278. Cornell 与 NYU 直接全文补充

本轮从 Cornell eCommons、NYU CS 论文库和博士论文扉页补充以下记录。年龄区间按 `博士年份−30 至 −24`，不代表实际出生年。

| 人物 | 学校 | 年份 | 学位/论文 | 方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---|---:|---|
| **Úlfar Erlingsson** | Cornell | 2004 | *The Inlined Reference Monitor Approach to Security Policy Enforcement*；Ph.D. | 系统安全、语言级安全策略 | 1974–1980 | Cornell eCommons全文：<https://ecommons.cornell.edu/server/api/core/bitstreams/61c7a3fd-ab9a-4a70-9625-90261d8cd537/content>；DBLP：<https://dblp.org/rec/phd/us/Erlingsson04.html>，A |
| **Xiaohua (Xiao)** | Cornell | 2001 | *Efficient Error Recovery for Reliable Multicast*；Ph.D. | 可靠组播、分布式网络恢复 | 1971–1977 | Cornell eCommons全文：<https://ecommons.cornell.edu/server/api/core/bitstreams/282f0f94-e1f5-40a1-b98c-4a17971ce3f2/content>；DBLP：<https://dblp.org/rec/phd/us/Xiao01.html>，A |
| **Jinyang Li** | NYU | 2008 | *Building Trustworthy Storage Services out of Untrusted Infrastructure*；Ph.D. | 分布式存储、可信系统、不可信基础设施 | 1978–1984 | NYU CS全文：<https://cs.nyu.edu/media/publications/li_jinyuan.pdf>，A− |

Lidong Zhou（2001）和 Shabsi Walfish（2007）已有记录，本轮仅以 Cornell/NYU全文再次交叉确认，不重复计数。Cornell 2017 年论文和年份不明的较新密码学题目均排除。

## 279. University of Washington OAI 全量扫描边界

本轮通过 UW 官方 OAI endpoint <https://digital.lib.washington.edu/dspace-oai/request?verb=ListRecords&metadataPrefix=oai_dc> 分页遍历约 38,961 条记录（约 389 页，每页 100 条），按 1990–2008 年份以及 security/privacy/distributed/network/P2P 等字段筛选。命中记录均不是能够同时直接核验作者、年份、Ph.D.、题目和官方 item URL 的新增目标论文。

因此本轮 UW 新增数量为 **0**。此前已确认的 Qin、Saito、Grimm、Goshi 和 Van De Grift 记录保持不变。这个 OAI 扫描结果不能证明 UW 在该时期没有其他相关博士，只能说明当前公开 OAI 元数据筛选没有发现新的、字段完整的目标记录。

## 280. ETH、Cornell 与 NYU 新增记录

### 280.1 ETH：Nathalie Weiler

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Nathalie Weiler** | ETH Zürich | 2002 | *SANGRIA – Secure Anonymous Group Infrastructure*；安全匿名组基础设施、匿名通信、群组安全 | 1972–1978 | ETH TIK官方博士记录/全文入口：<https://tik-old.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2065>；DBLP/ETH全文入口由该记录交叉提供，A |

Christian Cachin、Roger Wattenhofer、Marc Rennhard 和 Zuzana Beerliová-Trubiniová 已在第264节及第263.2节记录，本轮不重复。Martin Hirt（2001）与 Johan Sjödin（2007）仍保留为 ETH 密码学组相关记录，但博士学位字段尚未完成直接核验。

### 280.2 Cornell 与 NYU

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---|---|
| **Katherine Hua Guo** | Cornell | 2002 | *Scalable Message Stability Detection Protocols*；分布式消息稳定性、网络协议 | 1972–1978 | Cornell eCommons全文：<https://ecommons.cornell.edu/server/api/core/bitstreams/6fa0f181-ca66-4030-8724-f1521cf0673d/content>；仓储页：<https://ecommons.cornell.edu/entities/publication/5f21eaae-e525-4f2f-a268-bce8fdff887d/>；作者页：<https://ecommons.cornell.edu/browse/author?value=Guo,%20Katherine>，A |
| **Marc Waldman** | NYU | 2002 | *Secure and Robust Censorship-Resistant Publishing Systems*；抗审查发布、隐私、安全软件、P2P邻近 | 1972–1978 | NYU CS原始全文：<https://cs.nyu.edu/media/publications/waldman_marc.pdf>；NYU页面/学位记录，A− |

Cornell *Designing Secure-by-Default Cryptography for Computer Systems* 因年份和学位仍未直接确认，暂不列入。

## 281. NYU 新增博士论文

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Antonio R. Nicolosi** | NYU | 2007 | *Authentication Mechanisms for Open Distributed Systems*；开放分布式系统认证、系统安全 | 1977–1983 | NYU CS原始全文：<https://cs.nyu.edu/media/publications/nicolosi_antonio.pdf>；DBLP博士记录：<https://dblp.org/rec/phd/us/Nicolosi07.html?view=bibtex>，A− |

该记录补充了 NYU 在开放分布式系统认证方向的博士论文。年份推断区间与此前 1965–1978 软区间只有边界重叠，不能因此作实际年龄结论。

## 284. MIT DSpace 继续补录：分布式系统与隐私

本轮新增 3 名此前未出现在主文件中的 MIT 相关博士记录。年龄区间按 `博士年份−30 至 −24`，不是实际出生年。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Benjie Chen** | 2004 | *A Serverless, Wide-Area Version Control System*；分布式版本控制、广域网络系统 | 1974–1980 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/28536?show=full>；DBLP博士记录：<https://dblp.dagstuhl.de/rec/phd/ndltd/Chen04.html>，A− |
| **David P. Woodruff** | 2007 | *Efficient and Private Distance Approximation in the Communication and Streaming Models*；隐私、通信模型、流计算、分布式计算 | 1977–1983 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/42243?show=full>；DBLP：<https://dblp.org/rec/phd/ndltd/Woodruff07.html>；当前 OAI GET 受 405，B+，待重新抓取学位字段 |
| **Seth Gilbert** | 2007 | *Convergence Speed in Distributed Consensus and Averaging*；分布式共识、平均算法、网络算法 | 1977–1983 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/37927?show=full>；MIT OAI：<https://dspace.mit.edu/server/oai/request?metadataPrefix=dim&identifier=oai%3Adspace.mit.edu%3A1721.1%2F37927&verb=GetRecord>；数学谱系记录：<https://www.genealogy.math.ndsu.nodak.edu/id.php?id=119554&fChrono=1>，B+ |

*Virtual infrastructure for wireless ad hoc networks*（handle `1721.1/42228`）在本轮历史快照中未可靠抽取作者字段、因此当时不纳入；后续第398节已由 MIT 官方详情页闭合为 Seth Gilbert（2007，`Thesis (Ph. D.)`），现作为已确认历史记录保留。

## 282. NYU 分布式授权博士记录补充

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Ninghui Li** | NYU | 2000 | *Delegation Logic: A Logic-based Approach to Distributed Authorization*；分布式授权、访问控制、安全逻辑 | 1970–1976 | DBLP博士年份/学位记录：<https://dblp.org/rec/phd/us/Li00.html>；作者官方论文页：<https://theory.stanford.edu/~ninghui/abstracts/thesis.html>，B+ |

NYU 官方检索结果指向该学位论文，但本轮未取得 NYU 论文全文直链，因此保留 B+，不升级为机构全文 A。

## 285. Oxford 新增 DPhil 记录

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Christopher Dilloway** | Oxford | 2008 | *On the Specification and Analysis of Secure Transport Layers*；安全传输层、密码协议/系统安全 | 1978–1984 | Oxford ORA：<https://ora.ouls.ox.ac.uk/objects/uuid:05840052-8ca2-452d-91d1-391816ad5633>；官方论文：<http://www.cs.ox.ac.uk/activities/security/papers/dilloway_thesis.pdf>；页面元数据明确作者、2008和DPhil，A |

Oxford 本轮排除 2023、2016 和 2024 年近似条目；Exeter ORE 当前仍没有能同时确认作者、年份、博士学位、题目与目标方向的 1990–2008 记录。

## 286. Oxford Computer Science 历史 DPhil 目录补充

本轮从 Oxford Computer Science 并发/安全旧目录及其论文链接中补充 4 条相关 DPhil。年龄区间按 `年份−30 至 −24`；旧页面和论文文件共同构成目录级/原始论文证据。

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **G. T. Rohrmair** | Oxford | 2005 | *Using CSP to Verify Security-Critical Applications*；安全关键应用、形式化安全验证 | 1975–1981 | Oxford旧目录：<https://www.cs.ox.ac.uk/activities/concurrency/theses/>；论文：<https://www.cs.ox.ac.uk/activities/concurrency/papers/rohrmair.pdf>；DBLP：<https://dblp.org/rec/phd/ethos/Rohrmair05.html>，A− |
| **P. Broadfoot** | Oxford | 2001 | *Data Independence in the Model Checking of Security Protocols*；安全协议、模型检验 | 1971–1977 | Oxford旧目录：<https://www.cs.ox.ac.uk/activities/concurrency/theses/>；论文：<https://www.cs.ox.ac.uk/activities/concurrency/papers/thesis_PJB.ps.gz>；DBLP：<https://dblp.org/rec/phd/ethos/Broadfoot01.html>，A− |
| **S. J. Creese** | Oxford | 2001 | *Data Independent Induction: CSP Model Checking of Arbitrary Sized Networks*；网络、并发/分布式系统验证 | 1971–1977 | Oxford旧目录：<https://www.cs.ox.ac.uk/activities/concurrency/theses/>；论文：<https://www.cs.ox.ac.uk/activities/concurrency/papers/sadie.ps.gz>；DBLP：<https://dblp.org/rec/phd/ethos/Creese01.html>，A− |
| **R. Forster** | Oxford | 1999 | *Non-interference Properties for Nondeterministic Processes*；信息流安全、非干扰性 | 1969–1975 | Oxford旧目录：<https://www.cs.ox.ac.uk/activities/concurrency/theses/>；论文：<https://www.cs.ox.ac.uk/activities/concurrency/papers/thesis.ps.gz>；NDLTD：<https://search.ndltd.org/show.php?id=oai%3Aunion.ndltd.org%3Abl.uk%2Foai%3Aethos.bl.uk%3A325946>，A− |

这些记录不等于密码学或 P2P 实现证据；它们分别支持形式化验证、安全协议、信息流安全和并发/网络建模方向。

## 287. Caltech 分布式系统博士记录

本轮核查 CaltechTHESIS 官方条目，并严格区分 Ph.D. 与 Master's thesis。

| 人物 | 机构 | 年份 | 学位/博士论文方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Cristian Tăpuș** | Caltech | 2006 | Ph.D.，*Distributed Speculations: Providing Fault-Tolerance and Improving Performance*；分布式系统、容错、性能 | 1976–1982 | CaltechTHESIS：<https://thesis.library.caltech.edu/2402/>；DBLP博士记录：<https://dblp.org/rec/phd/us/Tapus06.html>，A− |

明确排除：David Alexander Noblet 的 *MojaveComm*（2008）由 Caltech 官方学位索引列为 Master's thesis，不进入博士名单。

### Caltech 待核候选

- Mortada Mehyar，*Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*，官方 eprint 104：<https://thesis.library.caltech.edu/104/>。题目高度相关，但本轮尚未稳定取得年份和学位字段，暂不把它列为确认 Ph.D.；
- Paolo A. G. Sivilotti，*A method for the specification, composition, and testing of distributed object systems*，eprint 341：<https://thesis.library.caltech.edu/341/>。方向相关，但学位/年份待核；
- *Design and Analysis of Network Codes*，eprint 2304：<https://thesis.library.caltech.edu/2304/>。作者、年份和学位字段尚未完整确认，暂不纳入。

本轮未发现 Caltech 1990–2008 年能够直接确认的新增密码学/计算机安全博士记录。

## 294. Caltech 官方 Atom/degree 字段升级

本轮进一步读取 CaltechTHESIS 官方页面及 Atom 导出，确认两条此前仅为待核候选的博士记录：

| 人物 | 机构 | 年份 | 学位/博士论文方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Mortada Mehyar** | Caltech | 2007 | Ph.D.（Electrical Engineering），*Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*；分布式平均、P2P 文件共享 | 1977–1983 | CaltechTHESIS：<https://thesis.library.caltech.edu/104/#1>；Atom：<https://thesis.library.caltech.edu/cgi/exportview/ids/104/Atom/104.xml>，A |
| **Paolo A. G. Sivilotti** | Caltech | 1991 | Ph.D.（Computer Science），*A Method for the Specification, Composition, and Testing of Distributed Object Systems*；分布式对象系统、形式化方法 | 1961–1967 | CaltechTHESIS：<https://thesis.caltech.edu/341/#1>；Atom：<https://thesis.library.caltech.edu/cgi/exportview/ids/341/Atom/341.xml>；DBLP：<https://dblp.org/rec/phd/us/Sivilotti91.html?view=bibtex&param=0>，A |

*Design and Analysis of Network Codes*（eprint 2304）以及其他 Caltech 候选仍未获得官方 Atom/degree 字段对作者、年份和学位的完整确认，暂不纳入。当前已确认该 eprint 的作者为 **Sidharth Jaggi**，但官方可访问页面仍未同时给出年份与学位，因此不把它写成正式博士记录。

## 299. Caltech 网络编码与网络保密博士记录补充

本轮进一步核对 Caltech 官方 Electrical Engineering 学位索引与 thesis 页面，补充两条此前仅处于作者/题目待核状态的记录。年龄区间按 `博士年份−30 至 −24`。

| 人物 | 机构 | 年份 | 学位/博士论文方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Sidharth Jaggi** | Caltech | 2006 | Ph.D.，*Design and Analysis of Network Codes*；网络编码、通信网络 | 1976–1982 | Caltech thesis：<https://thesis.library.caltech.edu/2304/>；2006 Electrical Engineering索引：<https://thesis.library.caltech.edu/view/option/eleceng/2006.html>，A− |
| **Tao Cui** | Caltech | 2008 | Ph.D.，*Coding for Wireless Broadcast and Network Secrecy*；无线广播编码、网络保密 | 1978–1984 | Caltech thesis：<https://thesis.library.caltech.edu/5279/>；Atom：<https://thesis.library.caltech.edu/cgi/exportview/ids/5279/Atom/5279.xml>，A− |

旧条目中的 Mortada Mehyar 已在第294节确认；本节不重复计数。不得把 2012 年后的 *Applications of Coding in Network Communications* 纳入 1990–2008 窗口。

## 288. Cambridge Computer Laboratory 博士目录补充

本轮依据 Cambridge Computer Laboratory finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/> 及 DBLP 博士记录，补充以下作者、年份和题目均可直接交叉核验的记录。年龄区间按 `年份−30 至 −24`；Cambridge 官方目录与 DBLP 共同构成 B 级目录证据，尚未逐一取得 Cambridge 论文全文扉页，因此不升级为 A。

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Jolyon Clulow** | Cambridge | 2007 | *On the Security of Real-World Devices*；设备安全、硬件安全 | 1977–1983 | Cambridge finished-PhD index：<https://www.cl.cam.ac.uk/lists/phd/>；DBLP：<https://dblp.org/rec/phd/ethos/Clulow07.html>，B |
| **Steven Murdoch** | Cambridge | 2008 | *Covert Channel Vulnerabilities in Anonymity Systems*；匿名系统、隐蔽信道、隐私安全 | 1978–1984 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Murdoch08.html>，B |
| **David Dimmock** | Cambridge | 2005 | *Using Trust and Risk for Access Control in Global Computing*；访问控制、信任与风险、全球计算 | 1975–1981 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Dimmock05.html>，B |
| **R. Chowdhury** | Cambridge | 2005 | *Anonymity and Trust in the Electronic World*；匿名、信任、电子网络 | 1975–1981 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Chowdhury05.html?view=bibtex>，B |
| **David Yan** | Cambridge | 2003 | *Security for Online Games*；在线系统安全 | 1973–1979 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Yan03.html>，B |
| **L. Dragovic** | Cambridge | 2006 | *CASPEr: Containment-Aware Security for Pervasive Computing Environments*；普适计算环境安全 | 1976–1982 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Dragovic06.html?view=bibtex>，B |
| **Sergei Skorobogatov** | Cambridge | 2005 | *Semi-Invasive Attacks: A New Approach to Hardware Security Analysis*；硬件安全、半侵入式攻击 | 1975–1981 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Skorobogatov05.rdf>，B |
| **Christophe Fournier** | Cambridge | 2007 | *Vector Microprocessors for Cryptography*；密码工程、密码硬件加速 | 1977–1983 | 同上；DBLP：<https://dblp.org/rec/phd/ethos/Fournier07.html?view=bibtex>，B |

Anatoly Serjantov、Ian Steel、Markus G. Kuhn、S. Pancho、Richard Clayton、Sebastian Kreibich 等 Cambridge DBLP 博士记录本轮已发现，但当前报告未稳定取得完整论文题目，故不把它们加入上述“作者+年份+题目”正式表。Rebecca Isaacs、Chang 和 Warner 也保留为待补全题目/官方目录字段的候选，不作确认记录。

## 290. Cambridge 官方索引字段校正

直接读取 Cambridge finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/> 后，对 Cambridge 记录中的姓名和题目作如下校正。该页面字段包括 `author`、`title`、`started` 和 `submitted/approved`，因此比仅依赖 DBLP 摘要更适合确认姓名和正式题名：

- **Jacques Fournier**，不是此前部分线索中的 Christophe Fournier；题目为 *Vector microprocessors for cryptography*；
- **Andrei Serjantov**，不是 Anatoly Serjantov；题目为 *On the anonymity of anonymity systems*；
- **Boris Dragovic**，不是 L. Dragovic；题目为 *CASPEr: containment-aware security for pervasive computing environments*；
- **Nathan Dimmock**，不是仅写姓氏的 David Dimmock；题目为 *Using trust and risk for access control in global computing*；
- **Jianxin Yan**，不是 David Yan；题目为 *Security for online games*；
- **Markus G. Kuhn**，题目为 *Compromising emanations: eavesdropping risks of computer displays*；
- **Susan Pancho**，题目为 *Contributions of formal security proofs*；
- **Richard Clayton**，题目为 *Anonymity and traceability in cyberspace*；
- **Christian Kreibich**，题目为 *Structural traffic analysis for network security monitoring*。

因此，主文件早期 Cambridge 汇总表中若出现 Anatoly、Christophe、L. Dragovic 或 David Yan，应以本节的 Cambridge 官方索引字段为准。更正姓名不改变已记录的年份、方向和年龄启发式，但会改变去重统计；Cambridge 证据仍分为“官方索引直接字段”和“DBLP/论文交叉字段”，不能把它们混写为全文扉页证据。

## 291. Cambridge 官方字段进一步复核

本轮再次直接读取 Cambridge finished-PhD index。结论是：Cambridge 本轮没有新的、相对主文件去重后仍同时满足目标方向、1990–2008 年、博士记录和作者/题目字段完整的条目。此前 Cambridge 记录应以官方索引为准，尤其是姓名更正后的 **Jacques Fournier、Andrei Serjantov、Boris Dragovic、Nathan Dimmock、Jianxin Yan、Christian Kreibich、Susan Pancho 和 Richard Clayton**。

官方索引的 `submitted/approved` 日期支持年份核验，但它并不自动等于论文全文扉页；因此 Cambridge 表格继续维持 B/目录交叉证据，而不升级为全文 A。

## 289. Cornell 与 NYU 历史博士论文补充

本轮从 Cornell eCommons、NYU Computer Science 原始论文页及 DBLP 交叉补充以下记录。年龄区间按 `年份−30 至 −24`，不代表实际出生年。

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Chi-Chao Chang** | Cornell | 1999 | *Safe and Efficient Cluster Communication in Java using Explicit Memory Management*；集群通信、分布式系统、内存安全 | 1969–1975 | Cornell eCommons全文：<https://ecommons.cornell.edu/server/api/core/bitstreams/3cf9c5ee-f98d-4122-abe8-ce3a291d050f/content>；论文页：<https://www.cs.cornell.edu/info/people/chichao/thesis.htm>；仓储元数据：<https://ecommons.cornell.edu/entities/publication/247a0d04-302c-47bd-8157-5d198f7cd19a>；DBLP：<https://dblp.org/rec/phd/us/Chang99.html?view=bibtex>，A |
| **Mehmet Karaul** | NYU | 1998 | *Metacomputing and Resource Allocation on the World Wide Web*；广域分布式计算、资源调度 | 1968–1974 | NYU原始全文：<https://cs.nyu.edu/media/publications/karaul_mehmet.pdf>；NYU目录：<https://cs.nyu.edu/dynamic/reports/?year=1998>；DBLP：<https://dblp.org/rec/phd/us/Karaul98.html>，A− |

### NYU 分布式系统条目核验

- **Arash Baratloo**，NYU，1999，官方完整题名为 *Metacomputing on Commodity Computers*（早期候选题名 *Mechanisms for Just-in-Time Allocation of Resources to Adaptive Parallel Programs* 与官方题名不一致，已排除）；NYU 官方 PDF 首页明确 dissertation / Doctor of Philosophy / Department of Computer Science / May 1999。方向为 metacomputing、网络工作站上的分布式并行系统、动态资源分配与自适应执行；按分布式系统范围正式收录，证据等级 A。来源：<https://cs.nyu.edu/media/publications/baratloo_arash.pdf>；<https://cs.nyu.edu/dynamic/reports/?year=1999#1>；
- Sherman (Sze-Ming) Chow，*New Privacy-Preserving Architectures for Identity-/Attribute-based Encryption*；NYU官方PDF的Subject明确写 `Doctor of Philosophy at New York University`，DBLP列为PhD记录，但PDF CreationDate为2010-11-17，故博士属性已确认、年份超出1990–2008窗口，不纳入；
- Alexander Totok，**2006**，*Exploiting Service Usage Information for Optimizing Server Resource Management*；NYU 官方博士目录标为 `Ph.D. Thesis`，并提供[官方目录](https://cs.nyu.edu/dynamic/reports/?type=PhD&year=all)与[论文PDF](https://cs.nyu.edu/media/publications/totok_alexander.pdf)。该记录已在主文件，属于字段/年份纠正而非新增。

*CODEX: A Robust and Secure Secret Distribution System* 是普通论文/IEEE文章，不作为博士论文加入。

## 283. Stanford SearchWorks 新增博士论文

| 人物 | 机构 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **Petros Maniatis** | Stanford | 2003 | *Historic Integrity in Distributed Systems*；分布式系统完整性、可信存储 | 1973–1979 | Stanford SearchWorks：<https://searchworks.stanford.edu/view/5585708#1>；博士论文PDF：<https://berkeley.intel-research.net/maniatis//publications/Thesis.pdf>；DBLP：<https://dblp.uni-trier.de/rec/phd/us/Maniatis03.ttl>，A− |
| **Mark Andrew Heinrich** | Stanford | 1998 | *The Performance and Scalability of Distributed Shared Memory Cache Coherence Protocols*；分布式共享内存、缓存一致性 | 1968–1974 | Stanford SearchWorks：<https://searchworks.stanford.edu/view/4076734#1>；论文PDF：<http://www.cs.ucf.edu/~heinrich/papers/Dissertation.pdf>，A− |

Stuart G. Stubblebine / *Secure Distributed Time for Secure Distributed Protocols* 的题目和作者高度吻合，但本轮尚未从 Stanford 记录直接抽取完整作者、年份和学位字段，因此暂不升级为确认的 Stanford 博士记录。

## 292. Cambridge finished-PhD index 大批补录

本轮直接抓取 Cambridge Computer Laboratory 官方 finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/>，按页面的 `author`、`title` 和 `submitted/approved` 字段筛选，并与主文件逐名去重。下列记录此前未在主文件正式表中出现；证据等级统一为 **B（官方 Cambridge 索引直接字段）**。年龄区间按 `博士年份−30 至 −24`，不等于实际出生年。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Tyler Moore** | 2008 | *Cooperative Attack and Defense in Distributed Networks*；分布式网络攻防 | 1978–1984 | Cambridge finished-PhD index，B |
| **Gerhard Hancke** | 2008 | *Security of Proximity Identification Systems*；近距离识别系统安全 | 1978–1984 | 同上，B |
| **Yu-En Lu** | 2008 | *Distributed Proximity Query Processing*；分布式查询处理 | 1978–1984 | 同上，B |
| **Lauri Pesonen** | 2008 | *A Capability-Based Access Control Architecture for Multi-Domain Publish/Subscribe Systems*；能力访问控制、分布式发布订阅 | 1978–1984 | 同上，B |
| **Andy Ozment** | 2007 | *Vulnerability Discovery & Software Security*；漏洞发现、软件安全 | 1977–1983 | 同上，B |
| **Feng Hao** | 2007 | *On Using Fuzzy Data in Security Mechanisms*；安全机制、模糊数据 | 1977–1983 | 同上，B |
| **Hui-Yun Li** | 2006 | *Security Evaluation at Design Time for Cryptographic Hardware*；密码硬件安全评估 | 1976–1982 | 同上，B |
| **Piotr Zielinski** | 2005 | *Minimizing Latency of Agreement Protocols*；协议一致、分布式协议 | 1975–1981 | 同上，B |
| **Moritz Becker** | 2005 | *CASSANDRA: Flexible Trust Management and Its Application to Electronic Health Records*；信任管理、访问控制 | 1975–1981 | 同上，B |
| **Marco Palomino-Zuniga** | 2005 | *Distributed Creation and Maintenance of Web Content Indices*；分布式索引 | 1975–1981 | 同上，B |
| **Hyun Jin Choi** | 2004 | *Security Protocol Design by Composition*；安全协议组合设计 | 1974–1980 | 同上，B |
| **David Eyers** | 2004 | *Active Privilege Management for Distributed Access Control Systems*；分布式访问控制、权限管理 | 1974–1980 | 同上，B |
| **Michael Bond** | 2004 | *Understanding Security APIs*；安全 API、系统安全 | 1974–1980 | 同上，B |
| **George Danezis** | 2004 | *Better Anonymous Communications*；匿名通信、隐私系统 | 1974–1980 | 同上，B |
| **Andras Belokosztolszki** | 2003 | *Role-Based Access Control Policy Administration*；RBAC、访问控制策略 | 1973–1979 | 同上，B |
| **Pablo Arrighi** | 2003 | *Representations of Quantum Operations with Applications to Quantum Cryptography*；量子密码学 | 1973–1979 | 同上，B |
| **Walt Yao** | 2002 | *Trust Management for Widely Distributed Systems*；广域分布式系统信任管理 | 1972–1978 | 同上，B |
| **Francesco Stajano** | 2001 | *Security for Ubiquitous Computing*；普适计算安全 | 1971–1977 | 同上，B |
| **Paul B. Menage** | 2000 | *Resource Control of Untrusted Code in an Open Programmable Network*；不可信代码、开放网络资源控制 | 1970–1976 | 同上，B |
| **Yolanta Beresnevichiene** | 2000 | *A Role and Context Based Security Model*；角色/上下文安全模型 | 1970–1976 | 同上，B |
| **Giampaola Bella** | 2000 | *The Inductive Verification of Cryptographic Protocols*；密码协议归纳验证 | 1970–1976 | 同上，B |
| **Shaw Chuang** | 2000 | *Security Management in ATM Networks*；网络安全管理 | 1970–1976 | 同上，B |
| **Che-Hao (Albert) Chang** | 1999 | *Reasoning About Security Protocols*；安全协议推理 | 1969–1975 | 同上，B |
| **Geraint Price** | 1999 | *The Interaction Between Fault Tolerance and Security*；容错与安全 | 1969–1975 | 同上，B |
| **Duncan P. Grisby** | 1999 | *A Distributed Adaptive Window System*；分布式系统 | 1969–1975 | 同上，B |
| **Michael Roe** | 1997 | *Cryptography and Evidence*；密码学、数字证据 | 1967–1973 | 同上，B |
| **Scarlet Schwiderski** | 1996 | *Monitoring the Behaviour of Distributed Systems*；分布式系统监测 | 1966–1972 | 同上，B |
| **Ross J. Anderson** | 1994 | *Robust Computer Security*；计算机安全 | 1964–1970 | 同上，B |
| **Feng Huang** | 1994 | *Restructuring Virtual Memory to Support Distributed Computing Environments*；分布式计算、虚拟内存 | 1964–1970 | 同上，B |
| **John Bates** | 1994 | *Presentation Support for Distributed Multimedia Applications*；分布式多媒体 | 1964–1970 | 同上，B |
| **Guanxing Li** | 1993 | *Supporting Distributed Realtime Computing*；实时分布式计算 | 1963–1969 | 同上，B |
| **Li Gong** | 1990 | *Cryptographic Protocols for Distributed Systems*；分布式系统密码协议 | 1960–1966 | 同上，B |

本节只把 Cambridge 官方索引明确列为 finished PhD 的条目纳入；页面字段可确认目录中的博士完成记录，但仍不等同于逐本论文扉页。与 Cambridge 旧汇总中姓名不准确的条目相比，本节以官方 `author` 字段为准。

## 294. Cambridge finished-PhD index 继续复核：新增与实质纠错（仅列变化）

本轮再次逐行读取 [Cambridge Computer Laboratory finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，并与本文件截至上一节的正式表去重。以下是此前正式表中遗漏、且题名/完成日期符合 1990–2008 与安全、隐私、分布式、网络或 P2P 口径的新增记录；年份取官方 `submitted/approved` 日期的年份，证据等级为 B（官方索引字段）：

| 姓名 | 年份 | 官方题名 | 方向 |
|---|---:|---|---|
| **Shishir Nagaraja** | 2008 | *Robust covert network topologies* | 隐蔽网络、匿名/安全通信 |
| **Wenjun Hu** | 2008 | *A tale of two prototypes: Practical network coding for wireless mesh networks* | 网络编码、无线网状网络 |
| **Pan Hui** | 2007 | *People are the network: Experimental design and evaluation of social based forwarding algorithms* | 社交网络、延迟容忍/转发网络 |
| **Minor Gordon** | 2008 | *Small-scale, event-based overlays* | overlay、分布式网络 |
| **Anil Madhavapeddy** | 2006 | *Creating high-performance statically type-safe network applications* | 网络系统、类型安全 |
| **David Spence** | 2005 | *Location based code placement in distributed systems* | 分布式系统、代码部署 |
| **Brian Shand** | 2004 | *Trust for resource control: self-enforcing automatic rational contracts between computers* | 分布式信任、资源控制 |
| **Ian Jackson** | 1998 | *Who goes here? Confidentiality of location through anonymity* | 匿名、位置隐私 |

### 实质姓名校正

- 官方 `author` 字段是 **Steven Murdoch**，不是主文件早期表中的 **Steven Murdoch**；题名为 *Covert channel vulnerabilities in anonymity systems*，提交/批准日期为 2007-08-03 / 2007-11-27。此前所有该条记录应去掉中间字母 **J.**。
- 官方字段复核确认此前已列出的更正仍然有效：**Jacques Fournier**（非 Christophe）、**Andrei Serjantov**（非 Anatoly）、**Boris Dragovic**（非 L. Dragovic）、**Nathan Dimmock**（非 David）、**Jianxin Yan**（非 David）、**Susan Pancho**（非 S. Pancho）、**Christian Kreibich**（非错误名）。本轮未发现其他姓名校正遗漏。

以上只报告新增或实质纠错；未重复已在第 292 节正式表中的记录。

## 295. Cambridge 官方字段复核：继续去重后的新增记录

本轮再次以 [Cambridge Computer Laboratory finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/) 的官方 `author`、`title` 与 `submitted` 字段为准，并与本主文件全文去重。以下仅报告此前未出现、且题名明确落入安全、隐私、密码、网络或分布式/P2P 范围的记录；年份取官方 `submitted` 日期的年份。按要求不报告 `approved` 字段，证据等级为 B（官方目录字段）：

| 官方 author | 官方 title | submitted |
|---|---|---|
| **Manuel Costa** | *End-to-end containment of Internet worm epidemics* | 2007-01-01 |
| **Andrew Twigg** | *Compact forbidden-set routing* | 2006-06-23 |
| **Timothy Deegan** | *The main name system* | 2006-04-07 |
| **Evangelos Kotsovinos** | *Global public computing* | 2004-11-15 |
| **Austin N Donnelly** | *Resource control in network elements* | 2002-01-28 |
| **Richard M Mortier** | *Internet traffic engineering* | 2001-11-01 |
| **Stephen M V Hailes** | *The Design And Implementation Of Troy, A Distributed Object-Based Language* | 1991-10-01 |
| **Jonathan Billington** | *Extensions to coloured Petri Nets and their application to protocols* | 1990-05-01 |
| **Paul Curzon** | *A structured approach to the verification of low level microcode* | 1990-05-01 |

> 没有把仅因关键词命中、但与目标主题关系过弱的图形、语言学或一般多媒体论文加入本节。

## 293. MIT DSpace 新增博士记录与待核 P2P 候选

本轮 MIT DSpace/NDLTD 元数据审计发现一条此前未出现在主文件、且详情页明确支持博士属性的记录：

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Leonard Newton Foner** | 1999 | *Political Artifacts and Personal Privacy: The Yenta Multi-Agent Distributed Matchmaking System*；多智能体分布式系统、隐私、个人信息保护 | 1969–1975 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/61104>；实体页：<https://dspace.mit.edu/entities/publication/cb46a4cf-3ba0-447b-bf12-c0ddb3a22a9f>；NDLTD元数据：<https://search.dev.ndltd.org/etd/mit/oai:dspace.mit.edu:1721.1/61104>，A− |

**重要更正：** Kevin C. Zatloukal（Kevin Chaffee）的 *A Degree-Optimal, Ordered Peer-to-Peer Overlay Network*（2005，MIT handle `1721.1/34117`）实际为 **S.M.**，不是 Ph.D.；从博士名单中排除。MIT 详情页：<https://dspace.mit.edu/handle/1721.1/34117?show=full>。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Maxwell N. Krohn** | 2008 | *Information Flow Control for Secure Web Sites*；信息流控制、网站系统安全 | 1978–1984 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/45864>，详情页 `citation_degree=Ph.D.`，A |

本轮明确排除或暂不升级：Case 的 P2P 文件共享论文、Aharony 的隐私社交空间、McLurkin 的多机器人分布式算法，以及其他 MIT 镜像命中；它们当前没有同时直接确认 Ph.D. 学位字段。已知 S.M./M.Eng. 记录继续排除。Krohn 已在本节上方作为 Ph.D. 正式纳入，不再列为待核。

## 296. MIT 学位字段与 Oxford/Exeter 边界复核

MIT DSpace 详情页的稳定学位字段是 JSON 中的 `dc.description.degree`，并非所有页面都提供 literal `citation_degree`。本轮不把缺失的 meta 标签当作学位事实；已有学位字段或独立博士记录支持的 McCamant、Lasko、Krohn 等继续保留。

Oxford 本轮检索到的若干相关题目没有同时从官方记录核实作者、年份、学位和题目全字段，因此不加入：

- *Adding Security and Privacy Guarantees in Structured Peer-to-Peer Networks*（2023，超出窗口）；
- *Identification and Mitigation of Attacks in Trust-Based Distributed Communication Networks*（2024，超出窗口）；
- *Reliable Peer to Peer Grid Middleware*（2011，超出窗口）；
- *Managing Very-Large Distributed Datasets*（字段不足）。

Exeter ORE 本轮仍无满足 1990–2008、博士学位和目标方向、且官方字段完整的新记录。

## 297. MIT DSpace 分布式系统新增记录

本轮从 MIT DSpace 详情页核验到 6 条此前主文件未出现、且正文明确 `Thesis (Ph. D.)` 的记录。MIT 页面稳定的学位键为 `dc.description.degree`；不把不存在的 literal `citation_degree` 写成事实。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **George J. Lee** | 2007 | *CAPRI: A Common Architecture for Distributed Probabilistic Internet Fault Diagnosis*；分布式系统、网络故障诊断 | 1977–1983 | <https://dspace.mit.edu/handle/1721.1/40316?show=full>，A |
| **Paulina Varshavskaya** | 2007 | *Distributed Reinforcement Learning for Self-Reconfiguring Modular Robots*；分布式学习、智能体系统 | 1977–1983 | <https://dspace.mit.edu/handle/1721.1/42058?show=full>，A |
| **Minkyu Kim** | 2008 | *Evolutionary Approaches toward Practical Network Coding*；网络编码、分布式通信 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/45876?show=full>，A |
| **Anand Srinivas** | 2007 | *Mobile Backbone Architecture for Wireless Ad-Hoc Networks*；无线自组织网络、分布式网络 | 1977–1983 | <https://dspace.mit.edu/handle/1721.1/42179?show=full>，A |
| **Emil Sit** | 2008 | *Storing and Managing Data in a Distributed Hash Table*；DHT、P2P/分布式存储 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/44711?show=full>，A |
| **Ji Li** | 2008 | *Agent Organization in the Knowledge Plane*；网络智能体、分布式系统 | 1978–1984 | <https://dspace.mit.edu/handle/1721.1/44414?show=full>，A |

明确排除：Yujiro Mochizuki（2006，S.M.）、Chad D. Holland（2005，S.M.M.O.T./S.M.）及 Winnie Cheng（2009，超出窗口）。

## 298. MIT DSpace 新增：overlay 与密码硬件

本轮进一步核验 MIT DSpace 的 `dc.description.degree=Ph.D.` 字段，新增 3 条记录。David Godbe Andersen 的年份存在页面口径差异：citation date 为 2004，而详情描述/博士记录通常指向 2005；该差异保留，不强行抹平。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **David Godbe Andersen** | 2005（citation date 2004） | *Improving End-to-End Availability Using Overlay Networks*；overlay/P2P邻近网络、分布式系统可用性 | 1975–1981 | <https://dspace.mit.edu/handle/1721.1/30159?show=full>，`dc.description.degree=Ph.D.`，A |
| **Stanisław Jarecki** | 2001 | *Efficient Threshold Cryptosystems*；门限密码、多方安全协议 | 1971–1977 | <https://dspace.mit.edu/handle/1721.1/8370?show=full>，`dc.description.degree=Ph.D.`，A |
| **James Ross Goodman** | 2000 | *Energy Scalable Reconfigurable Cryptographic Hardware for Portable Applications*；密码硬件、便携设备安全 | 1970–1976 | <https://dspace.mit.edu/handle/1721.1/86612?show=full>，`dc.description.degree=Ph.D.`，A |

MIT 页面不稳定提供 literal `citation_degree`；本表以 JSON `dc.description.degree` 为准。

## 300. MIT DSpace 继续发现：P2P、分布式算法与隐私

本轮从 MIT DSpace SSR/transfer-state JSON 直接读取作者、年份、题目及 `dc.description.degree=Ph.D.`，补充 4 条此前未出现在主文件的记录。年龄区间按 `年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Jacky Mallett** | 2006 | *The Role of Groups in Smart Camera Networks*；P2P协作、分布式传感器网络、分布式算法 | 1976–1982 | <https://dspace.mit.edu/handle/1721.1/34180?show=full>，`dc.description.degree=Ph.D.`，A |
| **Jan Matthias Ruhl** | 2003 | *Efficient Algorithms for New Computational Models*；P2P网络、分布式应用、负载均衡、分布式存储 | 1973–1979 | <https://dspace.mit.edu/handle/1721.1/17018?show=full>，`dc.description.degree=Ph.D.`，A |
| **Maurice Kyojin Chu** | 2003 | *A Hierarchical Framework for Constructing Computationally Efficient Algorithms for Distributed Inference Problems*；分布式推理、分布式算法 | 1973–1979 | <https://dspace.mit.edu/handle/1721.1/16912?show=full>，`dc.description.degree=Ph.D.`，A |
| **Latanya Sweeney** | 2001 | *Computational Disclosure Control: A Primer on Data Privacy Protection*；隐私、数据披露控制 | 1971–1977 | <https://dspace.mit.edu/handle/1721.1/8589?show=full>，`dc.description.degree=Ph.D.`，A |

MIT REST API 的某些 endpoint 返回 401，但详情页 SSR/transfer-state JSON 足以提取这些字段；本节不把 API 失败误写为记录不存在。

## 301. Cambridge 官方目录继续补录

本轮从 Cambridge finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/> 直接提取 `author`、`title`、`submitted` 字段，并与主文件去重。以下新增记录证据等级为 B（官方目录字段）；年龄区间按 `年份−30 至 −24`。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Eng Keong Lua** | 2006 | *Massive Scale Collaborative Grid Environments through P2P*；P2P、协作网格 | 1976–1982 | Cambridge finished-PhD index，B |
| **Kan Zhang** | 2000 | *On Secure Information Flow in Computer Systems*；信息流安全、系统安全 | 1970–1976 | 同上，B |
| **Richard J. B. Hayton** | 1996 | *An Open Architecture for Secure Interworking Services*；安全互操作服务 | 1966–1972 | 同上，B |
| **William S. Harbison** | 1996 | *Trusting in Computer Systems*；计算机系统信任 | 1966–1972 | 同上，B |
| **T. Mark A. Lomas** | 1992 | *Aspects of Computer Network Security*；计算机网络安全 | 1962–1968 | 同上，B |
| **Michael R. Warner** | 1993 | *Charging and Resource Control for Open Dist Systems*；开放分布式系统资源控制 | 1963–1969 | 同上，B |
| **David M. Evers** | 1993 | *Distributed Computing With Objects*；分布式对象计算 | 1963–1969 | 同上，B |
| **Richard J. Bradbury** | 1998 | *Architectures for the Control of Home Area Networks*；网络架构、家庭网络控制 | 1968–1974 | 同上，B |
| **David A. Halls** | 1997 | *Applying Mobile Code to Distributed Systems*；移动代码、分布式系统 | 1967–1973 | 同上，B |

本轮没有把目录字段之外的学位、出生年或技术实现能力额外推断为事实。

## 304. MIT DSpace：动态拓扑与分布式算法

本轮从 MIT OAI 一手元数据确认一条此前未出现在主文件、且明确为 `Thesis (Ph.D.)--MIT EECS, 2004` 的记录：

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Ching Law** | 2004 | *Distributed Algorithms for Dynamic Topology Construction and Their Applications*；去中心化 overlay、DHT、资源发现、Bluetooth ad hoc scatternets | 1974–1980 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/28711>；MIT OAI一手元数据明确 Ph.D.，A |

另有 Animesh Chakravarthy（2007，MIT handle `1721.1/38642`）的车辆通信安全相关博士记录线索，但与本项目核心方向的关联较弱，暂作为边界候选，不纳入主表。

## 305. Oxford 无线分布式网络 DPhil

本轮 Oxford ORA 直接记录新增：

| 人物 | 机构 | 年份 | 学位/博士论文方向 | 推断出生区间 | 证据 |
|---|---|---:|---|---:|---|
| **P. Ng** | Oxford | 2008 | DPhil/Doctoral，*Link-Directionalities in Carrier Sense Wireless Networks*；载波侦听无线网络、无线自组织网络、分布式网络/MAC协议 | 1978–1984 | Oxford ORA：<https://ora.ox.ac.uk/objects/uuid:348ccd31-8996-4536-b6f9-b2513ab26201>，A |

Exeter ORE 本轮仍无满足 1990–2008、博士学位、目标方向且官方字段完整的新记录。

## 303. Caltech 官方博士索引去重复核

本轮再次按 CaltechTHESIS 官方年份、Computer Science/Electrical Engineering 选项和 degree 页面去重。相对于第287、294和299节，未发现新的、同时具备作者、年份、Ph.D. 和目标方向字段的 Caltech 1990–2008 博士记录。已确认的 Caltech 相关条目包括分布式对象、分布式存储、网络编码、网络保密、容错、P2P 和网络控制系统；不把 2012 年及以后记录回填到目标窗口。

## 302. Cambridge 网络与分布式目录继续补录

本轮继续按 Cambridge finished-PhD index 的官方 `author`、`title`、`submitted` 字段去重，补充以下 1990–2008 年网络、分布式和系统方向记录。证据等级为 B（官方目录字段）；年龄区间按 `年份−30 至 −24`，不代表实际出生年。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Chi-kin Chau** | 2007 | *Networks and Disputes*；网络系统、分布式争议/协调 | 1977–1983 | Cambridge finished-PhD index，B |
| **Tolga Uzuner** | 2006 | *Effective Network Complexity*；网络复杂性 | 1976–1982 | 同上，B |
| **Julian Chesterfield** | 2005 | *Joint Source-Channel UEP Coding for Multimedia Streaming in the Wireless Wide Area Network Environment*；无线广域网络、编码与流媒体 | 1975–1981 | 同上，B |
| **Steven McKellar** | 2004 | *An Extension to the OSI Model of Network Management for Large-Scale Collaborative Performance Measurement*；网络管理、协作测量 | 1974–1980 | 同上，B |
| **Timothy Granger** | 2003 | *Reconfigurable Wavelengh-Switched Optical Networks for the Internet Core*；互联网核心网络、光网络 | 1973–1979 | 同上，B；保留官方题目拼写 `wavelengh` |
| **James Hall** | 2002 | *Multi-Layer Network Monitoring and Analysis*；网络监测与分析 | 1972–1978 | 同上，B |
| **Hendrik J. Bos** | 1999 | *Elastic Network Control*；网络控制 | 1969–1975 | 同上，B |
| **John B. P. Naylon** | 1998 | *A Wireless ATM Local Area Network*；无线网络 | 1968–1974 | 同上，B |
| **M. Jennifer Li Kam Wa** | 1998 | *A Measurement-Based Approach to Flow Control in ATM Networks*；网络流控制、测量 | 1968–1974 | 同上，B |
| **Chai-keong Toh** | 1996 | *Protocol Aspects of Mobile Radio Networks*；移动网络协议 | 1966–1972 | 同上，B |
| **Simon Andr Crosby** | 1995 | *Performance Management in ATM Networks*；网络性能管理 | 1965–1971 | 同上，B |
| **Richard J. Black** | 1994 | *Explicit Network Scheduling*；网络调度 | 1964–1970 | 同上，B |
| **Subir Kumar Biswas** | 1994 | *Handling Realtime Traffic in Mobile Networks*；移动网络实时流量 | 1964–1970 | 同上，B |
| **Narm Hee Lee** | 1994 | *Routing in High Speed Integrated Services Networks*；高速网络路由 | 1964–1970 | 同上，B |
| **Simon R. Kelley** | 1993 | *Congestion Control for Unreserved Traffic in ATM Networks*；网络拥塞控制 | 1963–1969 | 同上，B |
| **Sai Lai Lo** | 1993 | *A Modular and Extensible Network Storage Architecture*；网络存储架构 | 1963–1969 | 同上，B |
| **Steven M. G. Freeman** | 1993 | *An Architecture for Distributed User Interfaces*；分布式用户界面 | 1963–1969 | 同上，B |
| **Peter W. Dickman** | 1991 | *Distributed Object Management in a Non-Small Graph of Autonomous Networks with Few Failures*；分布式对象管理、网络容错 | 1961–1967 | 同上，B |
| **Cosmos Nicolaou** | 1991 | *A Distributed Architecture for Multimedia Communication Systems*；分布式多媒体通信 | 1961–1967 | 同上，B |
| **Mian Wei** | 1990 | *A Distributed Compilation System*；分布式编译系统 | 1960–1966 | 同上，B |
| **Karen L. Wrench** | 1990 | *A Distributed And-Or Parallel Prolog Network*；分布式/并行网络 | 1960–1966 | 同上，B |
| **Michael Luke Tunmer** | 1990 | *Combinator Reduction on Networks of Small Processors*；并行网络、分布式计算 | 1960–1966 | 同上，B |

这些记录多为网络/分布式基础设施，不应自动解释为密码学、隐私或 Bitcoin 实现证据；本节保留较宽的用户目标方向，同时在方向栏区分安全相关性强弱。

## 306. Cambridge finished-PhD index：主文件去重后的新遗漏（官方三字段）

本轮重新下载并逐行解析 [Cambridge Computer Laboratory finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，以官方 `author`、`title`、`submitted` 三字段为准，并同主文件全文按作者/题名去重。以下仅保留此前未在主文件出现、且题名直接落入安全、隐私、密码、P2P/overlay 或分布式系统的记录；不补写 `approved`，也不从题名推断其他事实。

| official author | official title | submitted |
|---|---|---|
| **Minor Gordon** | *Small-scale, event-based overlays* | 2008-10-10 |
| **Jonathan Davies** | *Programming networks of vehicles* | 2008-09-26 |
| **Salman Taherian** | *State-based Publish/Subscribe for Sensor Systems* | 2008-07-08 |
| **Shishir Nagaraja** | *Robust covert network topologies* | 2008-07-04 |
| **Michael Compton** | *Formal verification of process algebra systems* | 2007-08-13 |
| **Doug Santry** | *A cluster storage system for modern virtual machines* | 2007-05-17 |
| **Timothy Moreton** | *A wide-area file system for migrating virtual machines* | 2007-02-19 |
| **Christian Kreibich** | *Structural traffic analysis for network security monitoring* | 2006-08-07 |
| **Anil Madhavapeddy** | *Creating high-performance statically type-safe network applications* | 2006-04-25 |
| **Piotr Zielinski** | *Minimizing latency of agreement protocols* | 2005-09-30 |
| **David Spence** | *Location based code placement in distributed systems* | 2005-08-01 |
| **Marco Palomino-Zuniga** | *Distributed creation and maintenance of web content indices* | 2005-06-15 |
| **Evangelos Kotsovinos** | *Global public computing* | 2004-11-15 |
| **Brian Shand** | *Trust for resource control: self-enforcing automatic rational contracts between computers* | 2004-02-28 |
| **Umar Saif** | *Architectures for ubiquitous systems* | 2001-11-30 |
| **Noha Adly** | *Management of replicated data in large scale systems* | 1995-09-01 |
| **KwokYam Lam** | *A new approach for improving system availability* | 1991-01-01 |
| **Raphael Yahalom** | *Managing the order of transactions in widely-distruted data systems* | 1990-10-01 |

> 去重说明：已排除主文件中已有的同作者/同题名记录；`submitted` 是官方目录提交日期，不是推算出生年，也不替代论文扉页核验。

## 307. MIT DSpace：去中心化信息流控制补录

本轮 MIT DSpace 审计新增一条此前未出现在主文件的 Ph.D. 记录。详情页 JSON 提供作者、年份、题目及 `dc.description.degree=Ph.D.`；年龄区间按 `年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Andrew C. Myers** | 1999 | *Mostly-Static Decentralized Information Flow Control*；去中心化信息流控制、系统安全、隐私 | 1969–1975 | MIT DSpace：<https://dspace.mit.edu/handle/1721.1/16717?show=full>；实体页：<https://dspace.mit.edu/entities/publication/16693d4e-72bd-4651-87a9-887917863a01>；DBLP：<https://dblp.org/rec/phd/ndltd/Myers99.html>，A |

Roberto De Prisco（2000，*On Building Blocks for Distributed Systems*）虽有 DBLP 博士记录，但本轮未从 MIT 详情页取得足够的 `dc.description.degree=Ph.D.` 证据；Whay Sing Lee 的年份/学位也未完整确认，均保留为待核，不列入正式博士表。Oxford 本轮无新增；Exeter ORE 本轮未取得可核验的新记录。

## 308. CaltechTHESIS 官方索引与 Atom/RSS 交叉核：1990–2008 新记录

本轮直接下载 CaltechTHESIS 官方按年份索引（1990–2008），再打开条目页读取 `Author`、`Year`、`Degree`、`Option` 和摘要字段；同时检查 Caltech Library 的官方 export/feed 路径。由于旧仓库的按年份 Atom/RSS endpoint 在当前网络返回空响应/错误页，**不把 feed 失败误写成没有记录**，以官方条目页作为主证据。将作者+题名规范化后与主文件全文比对，以下 7 条此前未见于主文件，且均为 `Dissertation (Ph.D.)`；已排除 Caltech 索引中的 Master's thesis（例如 Carlin、Noblet、Țăpuș）。年龄区间仍只是 `年份−30 至 −24` 启发式。

| 人物 | 年份 | 官方博士论文题目/方向 | 推断出生区间 | 官方条目证据 |
|---|---:|---|---:|---|
| **Wen-King Su** | 1990 | *Reactive-Process Programming and Distributed Discrete-Event Simulation*；多计算机、消息路由、分布式离散事件模拟 | 1960–1966 | [CaltechTHESIS 6862](https://thesis.caltech.edu/6862/)，`Dissertation (Ph.D.)`，Computer Science |
| **Craig Stanley Steele** | 1992 | *Affinity: a Concurrent Programming System for Multicomputers*；并发程序系统、轻量进程、共享数据一致性 | 1962–1968 | [CaltechTHESIS 3136](https://thesis.caltech.edu/3136/)，`Dissertation (Ph.D.)`，Computer Science |
| **Paolo A. G. Sivilotti** | 1998 | *A Method for the Specification, Composition, and Testing of Distributed Object Systems*；分布式对象、消息交互、系统正确性 | 1968–1974 | [CaltechTHESIS 341](https://thesis.caltech.edu/341/)，`Dissertation (Ph.D.)`，Computer Science |
| **Lihao Xu** | 1999 | *Highly Available Distributed Storage Systems*；分布式存储、可靠性、可扩展性、容错编码 | 1969–1975 | [CaltechTHESIS 1834](https://thesis.caltech.edu/1834/)，`Dissertation (Ph.D.)`，Electrical Engineering |
| **Eve Meryl Schooler** | 2001 | *Why Multicast Protocols (Don't) Scale: An Analysis of Multipoint Algorithms for Scalable Group Communication*；互联网协议、组通信、可扩展网络 | 1971–1977 | [CaltechTHESIS 3236](https://thesis.caltech.edu/3236/)，`Dissertation (Ph.D.)`，Computer Science |
| **Anxiao (Andrew) Jiang** | 2004 | *Optimized Network Data Storage and Topology Control*；网络数据存储、拓扑控制、动态网络可扩展性 | 1974–1980 | [CaltechTHESIS 2137](https://thesis.caltech.edu/2137/)，`Dissertation (Ph.D.)`，Electrical Engineering |
| **Mortada Mehyar** | 2007 | *Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks*；P2P 文件共享、分布式平均、无全局协调/同步算法 | 1977–1983 | [CaltechTHESIS 104](https://thesis.caltech.edu/104/)，`Dissertation (Ph.D.)`，Electrical Engineering |

### 308.1 相关但不计入博士主表的 Caltech 条目

- Peter Carlin（1994，*Distributed Linear Algebra on Networks of Workstations*）是 `Master's thesis`，排除。
- David Alexander Noblet（2008，*MojaveComm...*）是 `Master's thesis`，排除。
- Cristian Țăpuș（2004，*Kernel Level Distributed Inter-Process Communication System*）是 `Master's thesis`，排除。

### 308.2 本轮结论

1. Caltech 1990–2008 官方年份索引确实产生 **7 条新的、作者/年份/Ph.D./目标方向齐全的记录**；其中最直接命中 P2P 的是 **Mortada Mehyar（2007）**，最接近网络协议/分布式安全邻接的是 Schooler、Sivilotti、Xu、Jiang。
2. 这些记录证明博士论文主题与网络、分布式、P2P 或可靠系统有关；没有一条因此自动成为 Satoshi 身份证据，也没有从题目推断密码学能力、出生事实或代码作者身份。
3. Atom/RSS 入口已做网络检查，但旧 feed endpoint 不稳定；主文件采用可重放的官方条目 URL，并明确记录 feed 限制，避免把网络失败误当成空索引。

## 309. Cambridge 官方目录再补录：验证、访问控制与移动/分布式系统

本轮从 Cambridge finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/> 重新解析 `author`、`title`、`submitted` 字段并与主文件去重。以下是此前遗漏、且题目涉及安全验证、访问控制、支付、分布式、移动或无线网络的记录。证据等级为 B（官方目录字段）；年龄区间按 `年份−30 至 −24`。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Magnus Myreen** | 2008 | *Formal Verification of Machine-Code Programs*；机器码形式化验证、安全证明 | 1978–1984 | Cambridge finished-PhD index，B |
| **David Cottingham** | 2008 | *Vehicular Wireless Communication*；车联网、无线通信 | 1978–1984 | 同上，B |
| **Evangelia Kalyvianaki** | 2008 | *Resource Provisioning for Virtualized Server Applications*；虚拟化、资源管理 | 1978–1984 | 同上，B |
| **Viktor Vafeiadis** | 2007 | *Modular Fine-Grained Concurrency Verification*；并发验证、系统正确性 | 1977–1983 | 同上，B |
| **Eiko Yoneki** | 2006 | *ECCO: Data Centric Asynchronous Communication*；异步通信、分布式网络 | 1976–1982 | 同上，B |
| **Ole H. Jensen** | 2006 | *Mobile Processes in Bigraphs*；移动计算、分布式模型 | 1976–1982 | 同上，B |
| **Andrew Warfield** | 2005 | *Virtual Devices for Virtual Machines*；虚拟化、系统架构 | 1975–1981 | 同上，B |
| **Ulrich Lang** | 2002 | *Access Policies for Middleware*；中间件访问控制 | 1972–1978 | 同上，B |
| **Charalampos Manifavas** | 2002 | *Micropayment Transaction Costs*；微支付、支付系统 | 1972–1978 | 同上，B |
| **Joseph Ell Hurd** | 2002 | *Formal Verification of Probabilistic Alogorithms*；概率算法形式化验证 | 1972–1978 | 同上，B；保留官方拼写 `alogorithms` |
| **Timothy M. Edmonds** | 2001 | *Adaptation for Mobile Systems*；移动系统、动态适应 | 1971–1977 | 同上，B |
| **Asis Unyapoth** | 2001 | *Nomadic Pi-Calculi: Expressing and Verifying Communication Infrastructure for Mobile Computation*；移动计算、通信基础设施验证 | 1971–1977 | 同上，B |
| **Ioannis Papaefstathiou** | 2001 | *Increasing Packet Network Bandwidth through Low Level Compression*；网络协议、通信优化 | 1971–1977 | 同上，B |
| **Radina Stefanova** | 2000 | *Power in Radio Networks*；无线网络、网络协议 | 1970–1976 | 同上，B |
| **David M. Leask** | 2000 | *Low Power Radio Networking*；无线网络 | 1970–1976 | 同上，B |
| **Pavel T. Wojciechowski** | 2000 | *Nomadic Pict: Language and Infrastructure Design for Mobile Computation*；移动计算、分布式语言/基础设施 | 1970–1976 | 同上，B |
| **Jong-Hyeon Lee** | 2000 | *Designing a Reliable Publishing Framework*；可靠发布、分布式系统 | 1970–1976 | 同上，B |
| **Giles J. Nelson** | 1998 | *Context-Aware and Location Systems*；上下文系统、位置服务 | 1968–1974 | 同上，B |
| **Stefan G. Hild** | 1997 | *Managing Mobile Connections*；移动连接管理 | 1967–1973 | 同上，B |
| **Steven L. Pope** | 1996 | *Application Support for Mobile Computing*；移动计算应用支持 | 1966–1972 | 同上，B |
| **Innes Ferguson** | 1992 | *Touring Machines: An Architecture for Dynamic, Rational, Mobile Agents*；移动智能体、分布式系统 | 1962–1968 | 同上，B |
| **Ian Benson** | 1992 | *Reasoning About Contingent Events in Distributed Systems*；分布式系统推理 | 1962–1968 | 同上，B |
| **Xiao Qian Chen** | 1992 | *Congestion Control and Routing in Integrated Broadband Networks*；网络路由、拥塞控制 | 1962–1968 | 同上，B |
| **Timothy D. Wilson** | 1992 | *Increasing the Performance of Storage Services for Local Area Networks*；网络存储、系统性能 | 1962–1968 | 同上，B |
| **Rachel Cardell-Oliver** | 1992 | *The Formal Verification of Hard Real-Time Systems*；实时系统形式化验证 | 1962–1968 | 同上，B |

本节保留题目相关性梯度：机器码验证、访问控制和微支付与安全/密码主题较近；其他移动、网络和系统条目属于宽泛的分布式邻接证据，不应直接推断为 Bitcoin 实现能力。

## 310. MIT DSpace/OAI：密码、隐私与 P2P 新增记录

本轮以 MIT DSpace 详情页及 OAI `GetRecord` 元数据核验 `dc.description.degree=Ph.D.`，并按 1990–2008 窗口和主文件去重，新增以下 8 条记录。年龄区间按 `年份−30 至 −24`，仅为筛选启发式。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---|---|
| **Victor Boyko** | 2000 | *On All-or-Nothing Transforms and Password-Authenticated Key Exchange Protocols*；密码协议、口令认证密钥交换 | 1970–1976 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/81522)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/81522)，A |
| **Adam Davison Smith** | 2004 | *Maintaining Secrecy When Information Leakage Is Unavoidable*；信息泄露下的保密、系统安全 | 1974–1980 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/28744)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/28744)，A |
| **Vahab S. Mirrokni** | 2005 | *Approximation Algorithms for Distributed and Selfish Agents*；分布式算法、机制与自利参与者 | 1975–1981 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/33093)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/33093)，A |
| **Gookwon Edward Suh** | 2005 | *AEGIS: A Single-Chip Secure Processor*；安全处理器、硬件系统安全 | 1975–1981 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/34469)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34469)，A |
| **Jinyang Li** | 2006 | *Routing Tradeoffs in Dynamic Peer-to-Peer Networks*；动态 P2P 网络、路由 | 1976–1982 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/35599)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/35599)，A |
| **David P. Woodruff** | 2007 | *Efficient and Private Distance Approximation in the Communication and Streaming Models*；隐私、通信与流模型、近似算法 | 1977–1983 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/42243)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/42243)，A |
| **Christopher A. Cassa** | 2008 | *Privacy and Identifiability in Clinical Research, Personalized Medicine, and Public Health Surveillance*；隐私、可识别性、数据保护 | 1978–1984 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/45624)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/45624)，A |
| **Tingting Mao** | 2008 | *Interoperable Internet-Scale Security Framework for RFID Networks*；RFID 网络安全、互操作安全框架 | 1978–1984 | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/47741)；[OAI](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/47741)，A |

明确排除：Winnie Wing-Yee Cheng 的相关记录为 2009，超出时间窗口；另有 S.M./M.Eng. 记录不列入博士清单。

## 311. Cambridge 官方目录：存储、验证与虚拟网络补录

本轮从 Cambridge finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/> 提取官方 `author`、`title`、`submitted` 三字段，并与主文件去重。以下记录证据等级为 B（官方目录字段）；年龄区间按 `年份−30 至 −24`，不等同于实际出生年。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Russ Ross** | 2006 | *Cluster Storage for Commodity Computation*；集群存储、分布式计算 | 1976–1982 | Cambridge finished-PhD index，B |
| **Paul Cunningham** | 2002 | *Verification of Asynchronous Circuits*；异步系统验证 | 1972–1978 | 同上，B |
| **Andrew W. Moore** | 2001 | *Measurement-Based Management of Network Resources*；网络资源管理 | 1971–1977 | 同上，B |
| **Rebecca Isaacs** | 2000 | *Dynamic Provisioning of Resource-Assured and Programmable Virtual Private Networks*；虚拟专用网络、资源保障 | 1970–1976 | 同上，B |
| **Victor Carreno** | 1997 | *Transition Assertions: A Higher-Order Logic Based Method for the Specification and Verification of Real-Time Systems*；形式化验证、实时系统 | 1967–1973 | 同上，B |
| **Susan E. Thompson** | 1990 | *A Storage Service for Structured Data*；结构化数据存储、分布式存储 | 1960–1966 | 同上，B |

这些目录记录属于分布式系统、网络基础设施或形式化验证邻接方向；除虚拟专用网络和验证主题外，不应直接解释为密码学或身份依据。

## 312. CaltechTHESIS 与 Oxford ORA 1990–2008：主文件去重后的继续审计（含 Lau, Y 字段升级）

本轮只保留同时具备完整作者名、年份、博士学位、完整题目和目标方向的记录，并按主文件全文作者/题名去重。Caltech 年度官方索引直接给出作者、题目和 `Dissertation (Ph.D.)`；本地 `caltech-1990.html` 至 `caltech-2008.html` 为可复核索引副本。年龄列仍是 `年份−30 至 −24` 的启发式区间，不是出生事实。

### 312.1 Caltech：新记录

| 完整作者 | 年份 | 博士学位 | 完整博士论文题目 | 目标方向 | 推断出生区间 | 官方证据 |
|---|---:|---|---|---|---:|---|
| **Anthony Skjellum** | 1990 | Dissertation (Ph.D.) | *Concurrent dynamic simulation: multicomputer algorithms research applied to ordinary differential-algebraic process systems in chemical engineering* | 并发计算、多计算机算法、分布式模拟 | 1960–1966 | [Caltech 1990 索引](https://thesis.caltech.edu/view/year/1990.html) |
| **Fan Chenggong** | 2001 | Dissertation (Ph.D.) | *Fault-tolerant cluster of networking elements* | 容错、集群、网络系统 | 1971–1977 | [Caltech 2001 索引](https://thesis.caltech.edu/view/year/2001.html) |
| **Massimo Franceschetti** | 2003 | Dissertation (Ph.D.) | *Wireless networks, from collective behavior to the physics of propagation* | 无线网络、网络系统、传播模型 | 1973–1979 | [Caltech 2003 索引](https://thesis.caltech.edu/view/year/2003.html) |
| **Ao (Kevin) Tang** | 2006 | Dissertation (Ph.D.) | *Heterogeneous congestion control protocols* | 网络协议、拥塞控制、异构网络 | 1976–1982 | [Caltech 2006 索引](https://thesis.caltech.edu/view/year/2006.html) |
| **Chen Lijun** | 2007 | Dissertation (Ph.D.) | *Wireless network design and control* | 无线网络设计、网络控制 | 1977–1983 | [Caltech 2007 索引](https://thesis.caltech.edu/view/year/2007.html) |
| **Vijay Gupta** | 2007 | Dissertation (Ph.D.) | *Distributed estimation and control in networked systems* | 分布式估计、网络化系统控制 | 1977–1983 | [Caltech 2007 索引](https://thesis.caltech.edu/view/year/2007.html) |
| **Lun Li** | 2007 | Dissertation (Ph.D.) | *Topologies of complex networks: functions and structures* | 复杂网络、网络拓扑 | 1977–1983 | [Caltech 2007 索引](https://thesis.caltech.edu/view/year/2007.html) |
| **Yuval Cassuto** | 2008 | Dissertation (Ph.D.) | *Coding techniques for data-storage systems* | 编码、数据存储、可靠性 | 1978–1984 | [Caltech 2008 索引](https://thesis.caltech.edu/view/year/2008.html) |
| **Michael Steven Epstein** | 2008 | Dissertation (Ph.D.) | *Managing information in networked and multi-agent control systems* | 网络化系统、多智能体、信息管理 | 1978–1984 | [Caltech 2008 索引](https://thesis.caltech.edu/view/year/2008.html) |
| **Edwin Soedarmadji** | 2008 | Dissertation (Ph.D.) | *Generalized network routing metrics and algorithms* | 网络路由、网络算法 | 1978–1984 | [Caltech 2008 索引](https://thesis.caltech.edu/view/year/2008.html) |

### 312.2 Oxford ORA：Lau, Y（1991）字段升级

本轮检查的历史窗口候选包括 **S. Nakrani**（2005，*Biomimetic and autonomic server ensemble orchestration*）和 **Y. Lau**（1991，*Towards a unified methodology for the design and development of distributed control system software*）。当时审计将 Nakrani 视为仅有首字母、未写入；后续 ORA 对象页的 DPhil/Doctoral 字段已闭合 Nakrani 的博士记录，因此主文件后续 Oxford 表已收录 **S. Nakrani**。Y. Lau 的 ORA 对象页现直接给出 `PhD thesis`、`DPhil` 与 `Level of award: Doctoral`，且年份为 1991；该记录已由待核升级为正式 Oxford 条目；作者字段保留官方形式 **Lau, Y**，不擅自补全姓名。证据等级 A−，年龄启发式区间按1991年为1961–1967。**M. Baker / R. Lakhoo**（2007）是 workshop paper，不是博士学位记录。现代条目超出窗口，排除。

- [Nakrani ORA](https://ora.ox.ac.uk/objects/uuid:289d186f-c426-42a8-812e-51d7b856d5e5)
- [Lau ORA](https://ora.ox.ac.uk/objects/uuid:a392a13b-f05f-4cb4-8c93-2d9c6eed5918)
- [Baker/Lakhoo ORA](https://ora.ox.ac.uk/objects/uuid:34eb11b2-61af-4397-9424-2845f82fe6a2)

| 作者（官方字段） | 年份 | 学位/完整题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Lau, Y** | 1991 | `PhD thesis / DPhil / Level of award: Doctoral`；*Towards a unified methodology for the design and development of distributed control system software* | 分布式控制系统软件设计方法 | 1961–1967 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:a392a13b-f05f-4cb4-8c93-2d9c6eed5918?show=full)，A− |

### 312.3 结论

本轮严格净新增 **10 条 Caltech**；Oxford 严格净新增 **0 条**，另有既有待核记录 **Lau, Y（1991）字段升级1条**（详见§312.2），不改变净新增总数。Roscoe, A / Kleiner, E（2006）仅为 ORA `Record` 普通出版物，缺博士字段，严格排除。已排除主文件已有的 Sivilotti、Schooler、Mehyar、Jiang 等重复记录，以及非博士条目。题目相关性只说明研究邻接，不证明密码学、Bitcoin 实现或身份联系。

## 313. 本轮跨校复核边界

MIT 本轮扫描得到的若干 1990/2008 Ph.D. 记录属于语言学、生物医学、材料或一般通信研究，与本项目的密码、安全、隐私、分布式和 P2P 主题无关，因此不加入主表。UW、Exeter 及 Oxford 本轮也没有同时满足 1990–2008、官方作者、完整题名、博士学位和目标方向的新记录；超出窗口或字段不完整的候选继续保留为排除/待核线索，不冒充正式博士记录。

## 314. Caltech：容错通信结构邻接记录

本轮从 CaltechTHESIS 官方 1991 年索引及详情页核验到一条此前未出现在主文件的博士记录。题目属于容错通信/网络互连基础设施邻接方向，不直接升级为密码学或隐私记录。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---|---|
| **David Lawrence Schweizer** | 1991 | *Combinatorial Design of Fault-Tolerant Communication Structures, with Applications to Non-Blocking Switches*；容错通信结构、非阻塞交换机、网络互连 | 1961–1967 | [CaltechTHESIS 2859](https://thesis.caltech.edu/2859/)，官方索引/详情页标明 `Dissertation (Ph.D.)`，A |

Oxford ORA 本轮仍无满足完整字段标准的新记录；Cambridge 检索到的 T. Mark A. Lomas、William S. Harbison、Richard J. B. Hayton 已分别在第301节出现，不重复计数。

## 315. Caltech/Oxford 缺口审计结论

本轮对 CaltechTHESIS 1990–2008 索引和 Oxford ORA 历史记录进行交叉审计。Caltech 的 Mortada Mehyar（2007）、Lihao Xu（1999）、Fan Chenggong（2001）、Massimo Franceschetti（2003）、Ao (Kevin) Tang（2006）、Vijay Gupta（2007）和 Edwin Soedarmadji（2008）均已在主文件既有章节出现；本轮不重复计数。Carlin（1994）及 Țăpuș 的 KDIPC（2004）明确为 Master's thesis，排除。

Oxford 已核验的 Cornelius Namiluko（2008，*Trusted Infrastructure for the Campus Grid*）和 P. Ng（2008，*Link-Directionalities in Carrier Sense Wireless Networks*）也已在主文件出现。ORA 本轮没有满足完整作者、年份、DPhil/博士学位、题目和目标方向字段的新增记录；不能将“未发现新增”表述为 Oxford 全窗口的完备性证明。

## 317. Saarland/Universaar：主文件去重后的新增博士记录

本轮继续检查 Saarland University/SULB（Universaar）官方博士论文库，并按主文件作者与题名去重。只保留 1990–2008 年、完整作者、年份、完整题名、博士学位和目标方向均有官方馆藏元数据支持的条目。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 完整作者 | 年份 | 博士学位 | 完整博士论文题目 | 目标方向 | 推断出生区间 | 官方证据 |
|---|---:|---|---|---|---:|---|
| **Christian Zimmer** | 2008 | Ph.D.（Dr.-Ing.） | *Approximate Information Filtering in Structured Peer-to-Peer Networks* | 结构化 P2P 网络、去中心化信息过滤 | 1978–1984 | [SULB/Universaar元数据](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25980?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25980/1/Dissertation_9395_Zimm_Chri_2008.pdf) |
| **Sebastian Michel** | 2007 | Ph.D.（Dr.-Ing.） | *Top-k Aggregation Queries in Large-Scale Distributed Systems* | 大规模分布式系统、分布式查询处理 | 1977–1983 | [SULB/Universaar元数据](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25948/?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25948/1/Dissertation_9293_Mich_Seba_2007.pdf) |
| **Matthias Bender** | 2007 | Ph.D.（Dr.-Ing.） | *Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval* | P2P 信息检索、查询路由、分布式搜索 | 1977–1983 | [SULB/Universaar元数据](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25956?locale=en)；[官方PDF](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/25956/1/Dissertation_1912_Bend_Matt_2007.pdf) |

### 317.1 去重与排除

- **Peeter Laud**（2004，*Computationally Secure Information Flow*）和 **Heiko Mantel**（2004，*A Uniform Framework for the Formal Specification and Verification of Information Flow Security*）不作为本节新增：当前检索未能从 Saarland 落地页直接完整确认全部必需字段；Mantel 还存在 2003/2004 年份差异。
- **Michael Backes**（2004）和 **Michael Steiner**（2004）已在主文件中，排除重复。
- Sebastian Meiser（2017）、Praveen Manoharan（2019）、Esfandiar Mohammadi（2016）、Aditya（2018）和 Josiane Xavier Parreira（2009）超出 1990–2008 窗口，排除。
- 本轮新增 **3 条** Saarland 严格记录。P2P 查询路由、信息检索和分布式查询属于研究方向邻接证据，不自动证明密码学能力、Bitcoin 实现或身份联系。

## 318. Cambridge 官方目录：硬件安全与网络/并行系统补录

本轮重新解析 Cambridge finished-PhD index 的 `author/title/submitted` 字段，并与主文件按作者和题名去重。以下记录证据等级为 B（官方目录字段）；年龄区间按 `年份−30 至 −24`，不代表实际出生年。Sergei Skorobogatov 已在主文件出现，本轮仅视为官方题名/日期规范化校正，不重复计数。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **Arnab Banerjee** | 2008 | *Communication Flows in Power-Efficient Networks-on-Chips*；网络通信、片上网络 | 1978–1984 | Cambridge finished-PhD index，B |
| **Ian Caulfield** | 2007 | *Complexity-Effective Superscalar Embedded Processors Using Instruction-Level Distributed Processing*；指令级分布式处理 | 1977–1983 | 同上，B |
| **Sang-Bum Suh** | 2003 | *An Effective Multiple Access Policy for the Home Telephone Wiring in a Home LAN*；局域网访问策略、网络协议 | 1973–1979 | 同上，B |
| **David B. Stewart** | 2001 | *Quality of Service for Storage Systems*；存储系统、服务质量 | 1971–1977 | 同上，B |
| **Daryl J. Stewart** | 2001 | *A Uniform Semantics for Verilog and VHDL Suitable for Both Simulation and Verification*；硬件描述语言、形式化验证 | 1971–1977 | 同上，B |
| **Mantŝika Matooane** | 2001 | *Parallel Systems in Symbolic and Algebraic Computation*；并行系统 | 1971–1977 | 同上，B |
| **Mark D. Spiteri** | 2000 | *An Architecture for the Notification, Storage and Retrieval of Events*；事件系统、分布式存储/检索 | 1970–1976 | 同上，B |
| **Mohamed Afshar** | 1998 | *An Open Parallel Architecture for Data-Intensive Applications*；并行架构、数据密集型系统 | 1968–1974 | 同上，B |
| **Ian J. Lewis** | 1998 | *PrologPF: Parallel Logic and Functions on the Delphi Machine*；并行逻辑系统 | 1968–1974 | 同上，B |
| **Kam Hong Shum** | 1996 | *Adaptive Parallelism for Computing on Heterogeneous Clusters*；异构集群、并行计算 | 1966–1972 | 同上，B |
| **Kish Shen** | 1993 | *Studies of And/Or Parallelism in Prolog*；并行计算 | 1963–1969 | 同上，B |
| **Paul W. Jardetzky** | 1992 | *Network File Server Design for Continuous Media*；网络文件服务 | 1962–1968 | 同上，B |
| **Chu Suan Ang** | 1992 | *Continuous Media in Fast Networks*；高速网络、多媒体通信 | 1962–1968 | 同上，B |
| **Timothy F. Wiegand** | 1991 | *A Parallel Architecture for Storage and Retrieval of Spatial Data*；并行存储与检索 | 1961–1967 | 同上，B |
| **Kamal Chaudhary** | 1990 | *VLSI Routing*；路由、集成电路网络 | 1960–1966 | 同上，B |
| **Eng Lim Goh** | 1990 | *Image Synthesis Using Parallel Architectures*；并行架构 | 1960–1966 | 同上，B |
| **Carole S. Klein** | 1990 | *Exploiting Or-Parallelism in Prolog Using Multiple*；并行逻辑计算 | 1960–1966 | 同上，B |

本节保留宽泛网络/分布式邻接项，但不把并行计算或 VLSI 路由自动解释为密码学、隐私或 Bitcoin 证据。

## 319. Caltech 网络、容错与多智能体系统补录

本轮继续按 CaltechTHESIS 年度官方索引与条目页去重。以下记录此前未在主文件中出现，官方索引明确为 `Dissertation (Ph.D.)`；由于本轮引用的是年度索引而非逐条扉页字段，证据等级记为 A−。年龄区间按 `年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 官方证据 |
|---|---:|---|---:|---|
| **Timothy X. Brown** | 1991 | *Neural Network Design for Switching Network Control*；交换网络控制、网络系统 | 1961–1967 | [Caltech 1991 索引](https://thesis.caltech.edu/view/year/1991.html)，A− |
| **Jakov N. Seizovic** | 1994 | *The Architecture and Programming of a Fine-Grain Multicomputer*；细粒度多机、可靠互连 | 1964–1970 | [Caltech 1994 索引](https://thesis.caltech.edu/view/year/1994.html)，A− |
| **William Bruce Dunbar** | 2004 | *Distributed Receding Horizon Control of Multiagent Systems*；分布式多智能体控制 | 1974–1980 | [Caltech 2004 索引](https://thesis.caltech.edu/view/year/2004.html)，A− |
| **Cédric Jean Paul Florens** | 2004 | *Data Collection and Distribution in Sensory Networks*；传感器网络、数据分发 | 1974–1980 | [Caltech 2004 索引](https://thesis.caltech.edu/view/year/2004.html)，A− |
| **Ravi Palanki** | 2004 | *Iterative Decoding for Wireless Networks*；无线网络、编码与迭代译码 | 1974–1980 | [Caltech 2004 索引](https://thesis.caltech.edu/view/year/2004.html)，A− |
| **Yindi Jing** | 2005 | *Space-Time Code Design and Its Applications in Wireless Networks*；无线网络编码、通信可靠性 | 1975–1981 | [Caltech 2005 索引](https://thesis.caltech.edu/view/year/2005.html)，A− |
| **Demetri Polychronis Spanos** | 2006 | *Distributed Gradient Systems and Dynamic Coordination*；分布式优化、平均与时钟同步 | 1976–1982 | [Caltech 2006 索引](https://thesis.caltech.edu/view/year/2006.html)，A− |
| **Amir Farajidana** | 2007 | *Performance Limits and Design Issues in Wireless Networks*；无线网络性能与设计 | 1977–1983 | [Caltech 2007 索引](https://thesis.caltech.edu/view/year/2007.html)，A− |
| **Radhika Gowaikar** | 2007 | *Wireless Networks: New Models and Results*；无线网络模型与性能 | 1977–1983 | [Caltech 2007 索引](https://thesis.caltech.edu/view/year/2007.html)，A− |
| **Zhipu Jin** | 2007 | *Coordinated Control for Networked Multi-Agent Systems*；网络化多智能体协调控制 | 1977–1983 | [Caltech 2007 索引](https://thesis.caltech.edu/view/year/2007.html)，A− |

Roberto Battiti、John K. Salmon、Kjerstin Irja Williams 等候选的本轮报告题名不完整，暂不把省略号扩写成正式论文题名；待取得逐条官方详情页后再纳入。

## 320. Oxford ORA：计算网格与软件系统邻接记录

本轮 Oxford ORA 直接页面明确记录为 Oxford DPhil/Doctoral thesis，且作者、年份和完整题目均可核验：

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **D. Faitelson** | 2008 | *Program Synthesis from Domain Specific Object Models*；程序综合、软件系统 | 1978–1984 | Oxford ORA：<https://ora.ox.ac.uk/objects/uuid:0c5a992e-dad4-435c-a576-e3ed504bcdbd>，DPhil/Doctoral，A |
| **Ian Stokes-Rees** | 2006 | *A REST Model for High Throughput Scheduling in Computational Grids*；计算网格调度、分布式系统 | 1976–1982 | Oxford ORA：<https://ora.ox.ac.uk/objects/uuid:91d569c6-9f32-46cb-8db2-da2b56b8d5f4>，DPhil/Doctoral，A |

ORA 页面未提供可直接引用的摘要时，仅按题名描述方向，不额外推断研究细节。

## 321. Caltech 年度索引补充：并行计算与网络调度

本轮对 Caltech 官方年度/学位索引进行题名和作者去重后，补充两条此前未在主文件出现、且官方页面给出 `Dissertation (Ph.D.)` 的记录。证据等级为 A−（官方年度索引/条目页）；年龄区间按 `年份−30 至 −24`。

| 人物 | 年份 | 博士论文/方向 | 推断出生区间 | 官方证据 |
|---|---:|---|---:|---|
| **Roberto Battiti** | 1990 | *Multiscale Methods, Parallel Computation, and Neural Networks for Real-Time Computer Vision*；并行计算、实时系统 | 1960–1966 | [Caltech 作者页](https://thesis.caltech.edu/view/author/Battiti-Roberto.html#1)；[1990 Ph.D. 索引](https://thesis.caltech.edu/view/degree/phd/1990.html#1)，A− |
| **John K. Salmon** | 1991 | *Parallel Hierarchical N-Body Methods*；并行计算、数值/多体系统 | 1961–1967 | [Caltech 论文页](https://thesis.caltech.edu/6291/#1)，A− |

**待补全：** Kjerstin Irja Williams（2006）的 Caltech 年度索引记录已确认作者和 Ph.D. 属性，但本轮未取得可稳定复核的完整题名，暂不将省略或猜测的题目写入正式表。

## 322. ETH Zürich/TIK：主文件去重后的新增博士记录

本轮继续核查 ETH Zürich TIK 官方博士论文记录，并按主文件作者与题名去重。下列条目均有官方页面明确给出作者、完整题名、`PhD Thesis` 类型、年份和 ETH 归属；年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 完整作者 | 年份 | 博士学位 | 完整博士论文题目 | 目标方向 | 推断出生区间 | 官方证据 |
|---|---:|---|---|---|---:|---|
| **Jan Gerke** | 2006 | PhD Thesis | *A Generic Peer-to-Peer Architecture for Internet Services* | P2P/服务化分布式系统、去中心化互联网服务 | 1976–1982 | [ETH TIK官方记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2789)；[ETH Research Collection](https://www.research-collection.ethz.ch/handle/20.500.11850/24943) |
| **Thomas Moscibroda** | 2006 | PhD Thesis | *Locality, Scheduling, and Selfishness: Algorithmic Foundations of Highly Decentralized Networks* | 去中心化/分布式网络、调度与算法基础 | 1976–1982 | [ETH TIK官方记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2837)；[ETH Research Collection](https://www.research-collection.ethz.ch/handle/20.500.11850/149509) |
| **Thomas Dübendorfer** | 2005 | PhD Thesis | *Impact Analysis, Early Detection and Mitigation of Large-Scale Internet Attacks* | 互联网/网络安全、大规模攻击检测与缓解 | 1975–1981 | [ETH TIK官方记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2450) |
| **Arno Wagner** | 2008 | PhD Thesis | *Entropy-Based Worm Detection for Fast IP Networks* | 网络安全、蠕虫检测、熵基础流量分析 | 1978–1984 | [ETH TIK官方记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3055)；[DBLP交叉记录](https://dblp.org/rec/phd/ch/Wagner2008.html) |
| **Ralph Keller** | 2004 | PhD Thesis | *Self-Configuring Services for Extensible Networks -- A Routing-Integrated Approach* | 可编程/网络服务、分布式网络控制、路由集成 | 1974–1980 | [ETH TIK官方记录](https://tik-old.ee.ethz.ch/db//public/tik/?db=publications&form=report_single_publication&publication_id=1958)；[ETH Research Collection](https://www.research-collection.ethz.ch/handle/20.500.11850/148170) |

本轮新增 **5 条 ETH 严格记录**；Moscibroda 与 Keller 偏分布式网络邻接方向，不由题目推断密码学或 Bitcoin 能力。

## 323. UW ResearchWorks 与 Saarland/Universaar 复核

- **UW ResearchWorks：新增 0 条。** 已核对的 Robert Grimm、Yasushi Saito、Justin Goshi、Tammy Van De Grift 等均已在主文件。Chouchang (Jack) Yang 的 *Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality* 仅确认作者、题名和方向，当前可用官方元数据缺少年份与学位，列为待核/排除，不计入博士新记录：[UW item](https://digital.lib.washington.edu/researchworks/items/7fe29471-9412-4ba8-9423-6583eec90800/full)。
- **Saarland/Universaar：新增 3 条。** Christian Zimmer（2008，*Approximate Information Filtering in Structured Peer-to-Peer Networks*）、Sebastian Michel（2007，*Top-k Aggregation Queries in Large-Scale Distributed Systems*）和 Matthias Bender（2007，*Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval*）均有完整 Saarland 官方作者、年份、题名、博士学位和方向字段；已分别写入 Saarland新增表。Peeter Laud、Heiko Mantel因当前落地页字段不完整（Mantel另有2003/2004年份冲突）不计本轮新增；Backes、Steiner为既有重复。

这些结论仅表示本轮严格筛选未发现更多符合条件的记录，不表示 UW、ETH 或 Saarland 的 1990–2008 博士全集已完成。

## 324. MIT DSpace/OAI 继续审计：严格去重与学位边界（本轮）

本轮继续以 MIT DSpace 详情页/OAI 结果为入口，重点复查密码、系统安全、隐私、P2P 与分布式方向；主文件按规范化作者+年份+题名+handle 去重。检索结果没有产生可安全新增的 MIT 博士记录：

| 完整作者 | 年份 | 完整题目 | MIT handle | PhD证据 | 本轮处置 |
|---|---:|---|---|---|---|
| **Anjali Gupta** | 2004 | *Efficient Routing for Peer-to-Peer Systems* | `1721.1/28553` | MIT DSpace 详情页明确学位为 **S.M.**，不是 Ph.D.；[MIT记录](https://dspace.mit.edu/handle/1721.1/28553?show=full) | **排除**，不进入博士主表 |
| **Jinyang Li** | 2006 | *Routing Tradeoffs in Dynamic Peer-to-Peer Networks* | `1721.1/35599` | MIT DSpace/OAI `dc.description.degree=Ph.D.`；[MIT记录](https://dspace.mit.edu/handle/1721.1/35599)；[OAI入口](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/35599) | **重复**，已在第310节 |
| **Victor Boyko** | 2000 | *On All-or-Nothing Transforms and Password-Authenticated Key Exchange Protocols* | `1721.1/81522` | MIT DSpace/OAI `dc.description.degree=Ph.D.`；[MIT记录](https://dspace.mit.edu/handle/1721.1/81522)；[OAI入口](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/81522) | **重复**，已在第310节 |
| **Gookwon Edward Suh** | 2005 | *AEGIS: A Single-Chip Secure Processor* | `1721.1/34469` | MIT DSpace/OAI `dc.description.degree=Ph.D.`；[MIT记录](https://dspace.mit.edu/handle/1721.1/34469)；[OAI入口](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/34469) | **重复**，已在第310节 |
| **David P. Woodruff** | 2007 | *Efficient and Private Distance Approximation in the Communication and Streaming Models* | `1721.1/42243` | MIT DSpace详情页及 OAI 记录支持 Ph.D.；[MIT记录](https://dspace.mit.edu/handle/1721.1/42243)；[OAI入口](https://dspace.mit.edu/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:dspace.mit.edu:1721.1/42243) | **重复**，已在第310节 |

### 本轮结论

1. **新增正式博士记录：0 条**。上述结果均为主文件已有记录或明确的 S.M. 排除项，未复制写入主表。
2. `Efficient Routing for Peer-to-Peer Systems` 不能作为 PhD 记录；其作者 Anjali Gupta 的学位字段是 **S.M.**，再次确认了不能把 MIT 搜索命中或题目相关性当作博士证据。
3. 本轮可复用的 MIT PhD 证据是 DSpace 详情页/OAI 的 `dc.description.degree=Ph.D.`；主表现有记录保留作者、年份、完整题目、handle 和原始 PhD 证据链接。
4. 这只是 MIT 相关主题的增量审计，不声称已经穷尽 MIT DSpace 1990–2008 的全部博士论文。

## 326. Cambridge 官方目录：未收录的分布式、网络与访问控制记录

本轮重新抓取 Cambridge finished-PhD index（官方字段 `author/title/submitted`），并按作者与题名规范化后同主文件全文去重。以下记录此前未收录，证据等级为 B（官方目录字段）；年龄区间按 `年份−30 至 −24`，不代表实际出生年。

| 人物 | 年份 | 博士题目/方向 | 推断出生区间 | 证据 |
|---|---:|---|---:|---|
| **David Turner** | 2008 | *Nominal Domain Theory for Concurrency*；并发理论、分布式系统 | 1978–1984 | Cambridge finished-PhD index，B |
| **Matthew Johnson** | 2008 | *A New Approach to Internet Banking*；网络金融、系统安全邻接 | 1978–1984 | 同上，B |
| **Christopher Purcell** | 2006 | *Scaling Mount Concurrency: Scalability and Progress in Concurrent Algorithms*；并发算法、系统扩展性 | 1976–1982 | 同上，B |
| **Paul B. Menage** | 2000 | *Resource Control of Untrusted Code in an Open Programmable Network*；不可信代码、网络资源控制 | 1970–1976 | 同上，B |
| **Duncan P. Grisby** | 1999 | *A Distributed Adaptive Window System*；分布式用户界面/系统 | 1969–1975 | 同上，B |
| **Michael Joseph Dixon** | 1991 | *System Support for Multi-Service Traffic*；网络系统、服务质量 | 1961–1967 | 同上，B |

本节只列真正未命中的记录；Ole H. Jensen、David B. Stewart、Daryl J. Stewart、Mantŝika Matooane、Timothy M. Edmonds、Andrew W. Moore、David M. Leask、Pavel T. Wojciechowski、Mark D. Spiteri、Hendrik J. Bos、Richard J. Bradbury、John B. P. Naylon、M. Jennifer Li Kam Wa、Ian J. Lewis、Stefan G. Hild、David A. Halls、Steven L. Pope、Richard J. B. Hayton、William S. Harbison、Richard J. Black、Simon R. Kelley、Steven M. G. Freeman、David M. Evers、Paul W. Jardetzky、T. Mark A. Lomas、Timothy D. Wilson、Timothy F. Wiegand、Peter W. Dickman、Susan E. Thompson、Karen L. Wrench 和 Carole S. Klein 已在前文出现，不重复添加。

## 325. MIT OAI 端点与 Caltech 链接校正

本轮确认 MIT 新 OAI-PMH 端点为 `https://dspace.mit.edu/server/oai/request`；旧的 `/oai/request` 端点可能触发 WAF。OAI `dc:description` 可直接含 `Thesis (Ph.D.)`/`Ph.D.` 文本，但不一定提供独立的 degree 元素。作为方法校正，后续 MIT 记录优先引用新端点，并继续按主文件去重。本轮通过新端点复核的条目（门限密码、隐私距离近似、匿名化、网络架构统计学习和 RFID 安全）均已在主文件出现，无新增。

同时校正两条 Caltech 官方链接：Anthony Skjellum 的正确条目为 <https://thesis.caltech.edu/4538/>；Wen-King Su 的正确条目为 <https://thesis.caltech.edu/6862/>。此前可能出现的 `/2564` 或 `/2513` 不应继续作为这两条记录的主证据。

## 327. CaltechTHESIS：年度索引继续去重后的网络/分布式/容错邻接新记录

本轮重新扫描本地保存的 CaltechTHESIS 1990–2008 官方年度索引，并将作者、题名、年份和条目 URL 与主文件全文规范化比对。以下条目此前未在主文件出现；年度索引明确标注 `Dissertation (Ph.D.)`。题目相关性仅表示网络、分布式、编码、可靠性或容错邻接，不将其升级为密码学/隐私专论。

| 完整作者 | 年份 | 完整博士论文题目 | 方向 | 官方完整记录 |
|---|---:|---|---|---|
| **K. Rustan M. Leino** | 1995 | *Toward reliable modular programs* | 可靠软件、模块化程序验证 | [CaltechTHESIS /4114/](https://thesis.caltech.edu/4114/) |
| **Sanjeev K. Deora** | 1995 | *Channel assignment algorithms in cellular radio networks* | 无线网络、信道分配算法 | [CaltechTHESIS /3587/](https://thesis.caltech.edu/3587/) |
| **Zhong Yu** | 1997 | *Design Issues in Communications Networks: Reliability and Traffic Analysis* | 通信网络、可靠性、流量分析 | [CaltechTHESIS /1013/](https://thesis.caltech.edu/1013/) |
| **Hanying Feng** | 2002 | *Rate Loss of Network Source Codes* | 网络编码、信息论通信 | [CaltechTHESIS /1965/](https://thesis.caltech.edu/1965/) |
| **Qian Zhao** | 2003 | *Network Source Coding: Theory and Code Design for Broadcast and Multiple Access Networks* | 网络编码、广播/多址网络 | [CaltechTHESIS /2289/](https://thesis.caltech.edu/2289/) |

## 328. Cambridge finished-PhD index：继续去重后的安全/分布式新条目（官方三字段）

本轮重新读取 Cambridge Computer Laboratory 官方 finished-PhD index <https://www.cl.cam.ac.uk/lists/phd/>，仅使用页面的 `author`、`title`、`submitted` 三字段；按规范化作者+题名与本主文件去重。以下条目此前未正式收录，且题名直接命中安全、验证、分布式系统或异步网络基础设施范围。年份取 `submitted` 日期年份；不补写 `approved`，也不从题名外推密码学或隐私结论。

| official author | official title | submitted |
|---|---|---|
| **Martin Vechev** | *Derivation and evaluation of concurrent collectors* | 2007-04-05 |
| **Joerg Lepler** | *Cooperation and deviation in market-based resource allocation* | 2004-11-24 |
| **Daryl J Stewart** | *A uniform sematics for Verilog and VHDL suitable for both simulation and verification* | 2001-09-05 |
| **Donald O Oparah** | *Adaptive resource management in a multimedia operating system* | 2000-02-01 |
| **Oliver Seidel** | *Metadata support for connecting application components asynchronously* | 1999-11-01 |

> 以上均为 Cambridge 官方目录字段级记录（目录证据 B）。`sematics` 保留官方页面拼写，不擅自改为 `semantics`。本轮排除了已在主文件出现的 Sergei Skorobogatov、Ole H Jensen、Paul B Menage 等；也排除了仅有宽泛计算/显示/无线题名、与目标主题不足够直接的候选。
| **Michael Ian James Fleming** | 2004 | *On Source Coding for Networks* | 网络信息论、分布式源编码 | [CaltechTHESIS /2199/](https://thesis.caltech.edu/2199/) |
| **Chin-wen Chou** | 2006 | *Towards a Quantum Network with Atomic Ensembles* | 量子网络、网络通信 | [CaltechTHESIS /2059/](https://thesis.caltech.edu/2059/) |
| **Masoud Sharif** | 2006 | *Broadband Wireless Broadcast Channels: Throughput, Performance, and PAPR Reduction* | 无线广播网络、通信性能 | [CaltechTHESIS /3264/](https://thesis.caltech.edu/3264/) |
| **Helia Naeimi** | 2008 | *Reliable Integration of Terascale Systems with Nanoscale Devices* | 大规模系统可靠集成、容错邻接 | [CaltechTHESIS /320/](https://thesis.caltech.edu/320/) |

### 327.1 排除与边界

- **Peter Carlin**（1994，*Distributed linear algebra on networks of workstations*，`/6873/`）、**Daniel Maskit**（1994，*A Message-Driven Programming System for Fine-Grain Multicomputers*，`/6903/`）、**Cristian Țăpuș**（2004，KDIPC，`/3290/`）以及 **Justin David Smith**（2003，*Fault Tolerance Using Whole-Process Migration and Speculative Execution*，`/2122/`）官方索引标为 Master's thesis，排除。
- **Michael Steven Epstein**、**Edwin Soedarmadji**、**Yuval Cassuto** 等已在第312节；本节仅保留主文件全文未出现的作者/题名组合。

本轮新增 **9 条**严格 Ph.D. 记录。最接近目标主题的是网络可靠性/通信网络（Yu）、网络编码（Feng、Zhao、Fleming）、无线网络（Deora、Chou、Sharif）和可靠系统（Leino、Naeimi）；它们不等于安全、P2P 或匿名系统博士论文。

## 329. UW 与 Exeter 严格空白审计

本轮继续按 1990–2008、博士学位、完整作者/年份/题目和目标方向筛查 UW ResearchWorks 与 Exeter ORE 官方库，未发现可安全新增的完整记录。

- UW 的安全主题过滤结果主要为超出 2008 的现代论文；例如 *Security and Privacy for Untrusted Applications* 不纳入目标窗口：[UW ResearchWorks](https://digital.lib.washington.edu/researchworks/handle/1773/26337?show=full)。
- Exeter 仅保留官方计算机科学题名浏览入口作为后续复核路径：[ORE browse](https://ore.exeter.ac.uk/repository/handle/10036/10877/browse?rpp=20&sort_by=1&type=title&etal=-1&starts_with=S&order=ASC)。

“无新增”仅是本轮严格字段筛查结果，不是 UW 或 Exeter 1990–2008 博士全集完成的声明。

## 330. Cambridge finished-PhD index：规范化去重后的两条新安全记录

本轮再次下载 [Cambridge Computer Laboratory finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，解析官方 `author`、`title`、`submitted` 三字段；用 HTML 实体清理、大小写折叠和连续空白归一化，并按规范化题名与作者在本文件全文去重。此前正式表中未出现以下两条 1990–2008 记录：

| official author | official title | submitted | 主题判定 | 证据 |
|---|---|---|---|---|
| **Andy Ozment** | *Vulnerability discovery software security* | 2007-09-03 | 软件安全、漏洞发现 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B（官方目录三字段） |
| **Sergei Skorobogatov** | *Semi-invasive attacks - a new approach to hardware security analysis* | 2004-09-01 | 硬件安全、半侵入式攻击 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B（官方目录三字段） |

注：题名按 Cambridge 页面原文保留（包括 Andy Ozment 题名中无标点的 `Vulnerability discovery software security`）；本节只确认官方目录字段和年份，不从题名外推作者的密码学、隐私或 P2P 经历。

## 331. Cornell、NYU、UW 官方博士库 1990–2008：继续轮次（主文件去重）

本轮按“官方仓储/校方原始论文页可读出作者、完整题名、1990–2008 年份和博士属性；题目或摘要命中密码、安全、隐私、分布式或 P2P；再与本文件全文按作者+题名去重”的口径复核。结果：**新增 0 条**。

- **Cornell**：命中 [David A. Cooper](https://ecommons.cornell.edu/entities/publication/2200b38b-dec4-40dd-8256-63256b467ba9)、[Lidong Zhou](https://ecommons.cornell.edu/entities/publication/b4d0fd80-b332-474b-9641-70d79a789881)、[Úlfar Erlingsson](https://ecommons.cornell.edu/entities/publication/91f49290-f996-410a-995f-adb70a2eb431/full#1) 等，均已在主文件已有章节；[Defining and Enforcing Privacy in Data Sharing](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553#1)、[On the Correctness of Gossip-based Membership Protocols](https://ecommons.cornell.edu/entities/publication/93c1d626-ba2e-4bde-93c1-7317654b0326#1) 和 [A Method and Tool for Analyzing Fault-Tolerance in Systems](https://ecommons.cornell.edu/entities/publication/134e5630-989b-4430-9f4f-d201488cadaa#1) 本轮未同时获得可直接核验的窗口年份与 Ph.D. 字段，故不升级为新增。
- **NYU**：命中 [Marc Waldman](https://cs.nyu.edu/media/publications/waldman_marc.pdf)、[Jinyuan Li](https://cs.nyu.edu/media/publications/li_jinyuan.pdf)、[Shabsi Walfish](https://cs.nyu.edu/media/publications/walfish_shabsi.pdf)、[Fabian Monrose](https://cs.nyu.edu/media/publications/monrose_fabian.pdf)、[Anca Ivan](http://www.cs.nyu.edu/media/publications/ivan_anca.pdf)、[Ying Zhao](http://www.cs.nyu.edu/media/publications/zhao_yuanyuan.pdf) 等，均已在主文件列出或已有待核条目；本轮没有取得一条既未列出又具备四字段完整证据的记录。
- **UW ResearchWorks**：命中 [Justin Goshi, *Efficient and Secure Media Delivery*](https://digital.lib.washington.edu/researchworks/items/f98cece9-9fa1-43f5-938f-737ed66ba00a/full) 等，已在主文件；新检索到的安全/隐私条目多为 2008 年后，或缺少窗口年份/博士字段，不能作为新增博士记录。

因此本轮返回：**空白（0 条新增完整记录）**。这表示严格去重后的本轮新增为空，不表示三个学校 1990–2008 博士全集为空。

## 333. Berkeley 官方年度博士目录：分布式系统与网络记录补录

本轮依据 Berkeley EECS 官方年度博士目录，并按主文件全文作者+题名去重，补充以下此前未正式收录的记录。证据等级为 A−（官方年度目录作者/题名/年份字段；未逐条取得论文扉页）。年龄区间按 `年份−30 至 −24`，仅为机械筛选启发式。

| 人物 | 学校 | 年份 | 博士论文/方向 | 推断出生区间 | 官方来源 |
|---|---|---:|---|---:|---|
| **Moon H. Kim** | Berkeley | 1991 | *Analysis and Design of Hard Real-Time Distributed Systems*；实时分布式系统 | 1961–1967 | [Berkeley 1991博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)，A− |
| **Srinivasan Keshav** | Berkeley | 1991 | *Congestion Control in Computer Networks*；网络协议、分布式网络 | 1961–1967 | [Berkeley 1991博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)，A− |
| **Young C. Shim** | Berkeley | 1991 | *Integrated Mechanism for the Knowledge-Based Management of Distributed Systems*；分布式系统管理 | 1961–1967 | 同上，A− |
| **Mendel Rosenblum** | Berkeley | 1992 | *The Design and Implementation of a Log-Structured File System*；操作系统、分布式文件系统 | 1962–1968 | [Berkeley 1992博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)，A− |
| **Steven H. Low** | Berkeley | 1992 | *Traffic Management of ATM Networks*；网络、路由、流量控制 | 1962–1968 | 同上，A− |
| **Ramesh Govindan** | Berkeley | 1992 | *Operating Systems Mechanisms for Continuous Media*；操作系统、网络系统 | 1962–1968 | 同上，A− |
| **Mary Louise Gray Baker** | Berkeley | 1994 | *Fast Crash Recovery in Distributed File Systems*；分布式文件系统、故障恢复 | 1964–1970 | [Berkeley 1994博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)，A− |
| **Michael Donald Dahlin** | Berkeley | 1995 | *Serverless Network File Systems*；分布式文件系统 | 1965–1971 | [Berkeley 1995博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1995.html)，A− |

这些条目主要属于分布式系统、网络协议、文件系统和故障恢复邻接方向；不能仅凭目录题名推断密码学、隐私或 Bitcoin 身份联系。

## 332. ETH、Saarland、MPI 官方论文库继续审计（主文件去重）

本轮按严格字段门槛继续检查 ETH Research Collection/TIK、Saarland Universaar/SULB 和 MPI-INF/IMPRS-CS 官方博士论文索引：只纳入 1990–2008（含），且官方页面或官方全文必须同时直接给出完整作者、完整题名、年份、博士学位/博士论文属性，并且题目或摘要落入密码、安全、隐私、分布式系统或 P2P。随后按规范化作者+题名与本主文件全文去重。年龄区间仍仅为 `年份−30 至 年份−24` 的筛选推断，不是出生事实。

### 332.1 去重后新增记录

**0 条。** 本轮没有发现可在四字段和主题门槛下安全新增、且此前未出现在主文件的 ETH、Saarland 或 MPI 官方博士记录。

- **ETH：0 条新增。** Jan Gerke（2006，*A Generic Peer-to-Peer Architecture for Internet Services*）、Thomas Moscibroda（2006，*Locality, Scheduling, and Selfishness: Algorithmic Foundations of Highly Decentralized Networks*）、Thomas Dübendorfer（2005，*Impact Analysis, Early Detection and Mitigation of Large-Scale Internet Attacks*）、Arno Wagner（2008，*Entropy-Based Worm Detection for Fast IP Networks*）和 Ralph Keller（2004，*Self-Configuring Services for Extensible Networks -- A Routing-Integrated Approach*）已在第322节；Christian Cachin、Roger Wattenhofer、Nathalie Weiler、Marc Rennhard、Zuzana Beerliová-Trubiniová等也已在前文，均不重复。ETH官方检索入口：[Research Collection Doctoral Thesis search](https://www.research-collection.ethz.ch/handle/20.500.11850/15/discover)。
- **Saarland：0 条新增。** Christian Zimmer（2008，*Approximate Information Filtering in Structured Peer-to-Peer Networks*）、Sebastian Michel（2007，*Top-k Aggregation Queries in Large-Scale Distributed Systems*）和 Matthias Bender（2007，*Advanced Methods for Query Routing in Peer-to-Peer Information Retrieval*）已在第317节；Backes、Steiner、Schunter、Laud、Sadeghi等已在既有章节，均不重复。官方库中的 [Semantic search and composition in unstructured peer-to-peer networks](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478?locale=en)、[Secure group key agreement](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25804/?locale=en) 和 [Decentralized link analysis in peer-to-peer web search networks](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/26011/?locale=en) 本轮未能同时稳定读出全部必需字段且/或超出 2008 窗口，故不升级为新记录；不能用搜索摘要补写作者、年份或学位。
- **MPI/IMPRS-CS：0 条新增。** MPI-INF官方 [PhD Thesis Publications index](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/) 本轮未提供一条相对于主文件去重后仍同时满足窗口、主题和完整博士字段的新增记录。Michael Backes 的博士学位仍应归 Saarland University，而不是 MPI 授予；MPI关联页面不能替代学位字段。MPI/Pure 中的 P2P或匿名通信研究论文也不自动等于博士论文。

### 332.2 严格排除与结论

1. 不把 MPI 研究组成员、研究论文、活动记录或博士后页面写成 MPI 博士；机构关联不等于学位授予机构。
2. 不把 Saarland 搜索摘要、DBLP线索或只显示题名的结果升级为严格博士记录；`Semantic search...` 等条目待官方落地页字段完整可读后再复核。
3. 本轮严格新增仍为 **0 条**；主文件既有 ETH/Saarland记录保持不变，未发生重复写入。该结论是增量审计结果，不是声称三个官方库在 1990–2008 的数学意义全集已穷尽。

## 334. Stanford SearchWorks/PURL 与 Berkeley 官方目录：继续审计（严格去重）

本轮只接受同时具备：完整作者、完整题名、1990–2008 年份、明确博士/Ph.D. 属性或 Berkeley 官方年度博士目录归属、目标方向（密码/安全/隐私/分布式/P2P）和官方 URL 的记录；随后按规范化作者+题名与主文件全文去重。缺任一字段不补写、不升级。

### 334.1 去重后新增记录

**空白（0 条）。**

- **Stanford SearchWorks/PURL：0 条新增。** `Design and Analysis of Privacy Policies`（Adam Barth，2008）、`Improving SSL's Performance in Software`（Hovav Shacham，2005）和 `Security from Location`（Di Qiu，2006/2007）均已在主文件；`PeerMix – A Peer-To-Peer Anonymous Network` 只有题名/PURL，缺稳定作者、年份和学位字段，排除。官方入口：[Adam Barth](https://searchworks.stanford.edu/view/7915232)、[Hovav Shacham](https://searchworks.stanford.edu/view/hn955wp7476) / [PURL](https://purl.stanford.edu/hn955wp7476)、[Di Qiu](https://searchworks.stanford.edu/view/8537161) / [PURL](https://purl.stanford.edu/vq703qh3650)、[PeerMix PURL](https://purl.stanford.edu/mp512fy0405/version/1)。
- **Berkeley 官方年度博士目录：0 条新增。** `Moon H. Kim`、`Srinivasan Keshav`、`Young C. Shim`、`Mendel Rosenblum`、`Steven H. Low`、`Ramesh Govindan`、`Mary Louise Gray Baker` 和 `Michael Donald Dahlin` 均已在主文件第333节；其余本轮命中条目也已在此前年度目录章节出现。官方目录：[1991](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)、[1992](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)、[1994](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)、[1995](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1995.html)。
- **Berkeley TechReports：0 条新增博士记录。** `Robust Reputations for Peer-to-peer Markets`（Jonathan David Traupman，2007）和 `Privacy Preserving Joins on Secure Coprocessors`（Yaping Li，2008）已有记录，但仅为 TechReport/题名入口；本轮未取得可同时直接核验的博士学位字段，按严格规则不重复、不升级。官方入口：[Traupman](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-75.html)、[Yaping Li](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-158.html)。

### 334.2 结论

本轮 Stanford/Berkeley 严格新增：**0 条博士论文**；但 Berkeley TechReports 检索到下列 **2 条此前未出现在主文件全文中的完整技术报告记录**（按用户要求保留记录类型，不升级为博士）：

| 作者 | 学校 | 年份 | 完整题名 | 记录类型 | 方向 | 官方URL |
|---|---|---:|---|---|---|---|
| **Kai Wei；Yih-Farn Chen；Alan J. Smith；Binh Vo** | Berkeley | 2005 | *WhoPay: a Scalable and Anonymous Payment System for Peer-to-Peer Environments* | Technical Report, UCB/CSD-05-1386 | 匿名支付、隐私、P2P | [Berkeley TechReport 5650](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/5650.html) |
| **Nikita Borisov；Jason Waddle** | Berkeley | 2005 | *Anonymity in Structured Peer-to-Peer Networks* | Technical Report, UCB/CSD-05-1390 | 匿名通信、隐私、P2P | [Berkeley TechReport 6509](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/6509.html) |

两条均具备作者、年份、完整题名、报告编号、记录类型和官方 URL；它们是 **TechReport 而非博士论文**，因此不进入博士计数。另：*Anonymous Routing in Structured Peer-to-Peer Overlays*（Nikita Borisov，2005，Berkeley，Ph.D.）已在主文件出现，本轮去重不重复写入。Stanford 本轮仍无新增；*PeerMix* 仍因缺稳定作者、年份和学位字段排除。

## 335. Cornell eCommons、NYU 官方 CV/论文记录：继续轮次（1990–2008，严格博士四字段，主文件去重）

本轮继续检查 Cornell eCommons 与 NYU Computer Science 官方论文/CV入口。纳入门槛保持不变：1990–2008（含）、完整作者、完整题名、年份、明确 Ph.D./博士论文属性四字段齐全，且题目或摘要属于密码、安全、隐私、分布式系统或 P2P；随后按规范化作者+题名与本主文件全文去重。

### 335.1 去重后新增记录

**空白（0 条新增完整记录）。**

- **Cornell eCommons：0 条新增。** 本轮检索再次命中 [A Security Architecture for Fault-Tolerant Systems](https://ecommons.cornell.edu/items/1f23becc-9e3a-4724-a9b5-01fd984c09e6/full)、[The Design and Implementation of a Private Message Service for Mobile Computers](https://ecommons.cornell.edu/server/api/core/bitstreams/92db1392-46dd-4ea7-98f4-3e2276b6d40b/content)、[Towards Fault-Tolerant and Secure On-line Services](https://ecommons.cornell.edu/entities/publication/b4d0fd80-b332-474b-9641-70d79a789881#1) 与 [The Inlined Reference Monitor Approach to Security Policy Enforcement](https://ecommons.cornell.edu/entities/publication/91f49290-f996-410a-995f-adb70a2eb431#1) 等；已有记录或主文件已覆盖。新命中如 [Securing Ad Hoc Networks](https://ecommons.cornell.edu/entities/publication/dbd96dcb-41ef-41bf-ba68-626593b8c289/full#1)、[Language-Based Security](https://ecommons.cornell.edu/entities/publication/e4f7f9ea-1353-4991-8777-938fad4bf8b0#1) 和 [A Universal Framework For Concurrent Security](https://ecommons.cornell.edu/entities/publication/464ac5dd-6c93-4b3f-90eb-4722c63e296d/full#1) 本轮未能从可读官方落地页同时稳定核出全部四字段，故不升级、不写入。
- **NYU：0 条新增。** 官方论文/CV检索命中 [Secure and Robust Censorship-Resistant Publishing Systems](https://cs.nyu.edu/media/publications/waldman_marc.pdf)、[Building Trustworthy Storage Services out of Untrusted Infrastructure](https://cs.nyu.edu/media/publications/li_jinyuan.pdf)、[Enhanced Security Models for Network Protocols](https://cs.nyu.edu/media/publications/walfish_shabsi.pdf)、[Partitionable Services Framework: Seamless Access to Distributed Applications](http://www.cs.nyu.edu/media/publications/ivan_anca.pdf) 与 [Distribution of Route-Impacting Control Information in a Publish/Subscribe System with Delivery Guarantees](http://www.cs.nyu.edu/media/publications/zhao_yuanyuan.pdf) 等，均已在主文件列出或属于已有待核记录；本轮未取得一条既未去重、又能由 NYU 官方记录/CV/论文页同时直接确认作者、完整题名、1990–2008 年份及 Ph.D. 属性的新增记录。

### 335.2 结论

本轮返回：**空白（0 条新增）**。这只是主文件去重后的增量为空，不表示 Cornell 或 NYU 在 1990–2008 的博士论文全集为空；缺少博士字段或年份的搜索命中继续保留为待核/排除。

## 336. Oxford、Cambridge 与 Caltech：本轮严格去重后的新增记录

本轮合并复核 Oxford ORA、Cambridge Computer Laboratory finished-PhD index 与 CaltechTHESIS 官方年度索引，并再次按规范化作者+题名对主文件全文去重。以下 12 条在当时轮次均按主文件去重后未出现；年龄区间按 `博士年份−30 至 博士年份−24` 计算，仅为筛选启发式，不是出生事实。历史章节的“新增”不应与后续重复审计相加。

### Oxford ORA（1 条）

| 作者 | 年份 | 学位/题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Adetoye, A**（规范显示名：Adedayo Adetoye） | 2003 | DPhil/PhD thesis；*Design and Implementation of a Network Intrusion Detection and Active−Response System* | 网络入侵检测、主动响应、系统安全 | 1973–1979 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:dbceb505-ced2-49ea-94a1-128c25c14e7b)，A− |

### Cambridge finished-PhD index（7 条）

Cambridge 本轮直接提供 `author/title/submitted` 三字段，因此证据等级为 B；不把目录字段夸大为逐本论文扉页证据。

| 作者 | 年份 | 博士题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Gareth Stoyle** | 2006 | *A theory of dynamic software updates* | 软件系统更新、系统可靠性 | 1976–1982 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#gps23)，B |
| **Alexander Ho** | 2006 | *Understanding systems with virtual machines* | 虚拟机、系统软件 | 1976–1982 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#ach61)，B |
| **James Roy Bulpin** | 2004 | *Operating system support for simultaneous multithreaded processors* | 操作系统、并发体系结构 | 1974–1980 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#jrb44)，B |
| **Michael R. Warner** | 1993 | *Charging and resource control for open dist systems* | 开放分布式系统、资源控制 | 1963–1969 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#mrw12)，B |
| **Paul W. Jardetzky** | 1992 | *Network file server design for continuous media* | 网络文件服务器、连续媒体存储 | 1962–1968 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#PJARDETZKY)，B |
| **Timothy D. Wilson** | 1992 | *Increasing the performance of storage services for local area networks* | 局域网、网络存储服务 | 1962–1968 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#TWILSON)，B |
| **Peter W. Dickman** | 1991 | *Distributed Object Management In A Non-Small Graph Of Autonomous Networks With Few Failures* | 分布式对象管理、自治网络、容错 | 1961–1967 | [Cambridge index](https://www.cl.cam.ac.uk/lists/phd/#pwd3)，B |

### CaltechTHESIS（4 条）

Caltech 年度索引明确标为 `Dissertation (Ph.D.)`，证据等级 A−；题目相关性按网络/软件/数据分发/去中心化资源分配的邻接程度描述，不升级为密码学或 P2P 专论。

| 作者 | 年份 | 学位/博士题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **John Lindal** | 2001 | Dissertation (Ph.D.)；*An investigation of several document classification algorithms leading to the design of an autonomous software agent for locating specific, relevant information on the World Wide Web* | Web 信息检索、自主软件代理、网络软件系统 | 1971–1977 | [CaltechTHESIS /6210/](https://thesis.caltech.edu/6210/)，A− |
| **Kevin E. Foltz** | 2002 | Dissertation (Ph.D.)；*Periodic Broadcast Scheduling for Data Distribution* | 网络数据分发、广播调度、系统资源调度 | 1972–1978 | [CaltechTHESIS /1777/](https://thesis.caltech.edu/1777/)，A− |
| **Barry E. Ambrose** | 1996 | Dissertation (Ph.D.)；*Dynamic routing of telephone traffic using network management tools* | 动态路由、电话网络流量、网络管理 | 1966–1972 | [CaltechTHESIS /3641/](https://thesis.caltech.edu/3641/)，A− |
| **Paul J. Brewer** | 1995 | Dissertation (Ph.D.)；*Allocation and computation in rail networks : a binary conflicts ascending price mechanism (BICAP) for the decentralized allocation of the right to use railroad tracks* | 去中心化资源分配、网络计算、调度 | 1965–1971 | [CaltechTHESIS /3585/](https://thesis.caltech.edu/3585/)，A− |

### 边界与排除

- Cambridge 的 Faitelson、Stokes-Rees、Namiluko、P. Ng 已在主文件，不重复；Cambridge 目录记录只证明三字段，不自动补写学位扉页事实。
- Oxford 其他入侵检测、串行总线安全、可信网格候选因缺少可同时核验的完整作者、窗口年份和博士字段，仍不升级。
- Caltech 的网络编码、无线传播、一般控制和 Master’s 条目继续按既有章节区分，不因题目含 `network` 或 `distributed` 而改写为密码学/P2P博士。

本节新增 **12 条**：Oxford 1 条、Cambridge 7 条、Caltech 4 条。该数量是本轮严格去重后的增量，不代表三校 1990–2008 论文全集已穷举。

## 339. Cambridge 官方目录去重修正：8 条真正新增记录

在再次将 Cambridge 官方 `author/title/submitted` 三字段逐条与主文件全文规范化去重后，删除了本节原先列出的 Warner、Jardetzky、Wilson、Dickman 4 条重复项，并补入以下 5 条此前未收录记录；因此本轮 Cambridge 真实增量由 7 条修正为 8 条（原先保留的 Stoyle、Ho、Bulpin 仍然有效）。

| 作者 | 年份 | 博士题名 | 方向 | 年龄区间 | 官方来源/证据 |
|---|---:|---|---|---:|---|
| **Stephen O. Childs** | 2001 | *Disk quality of service in a general purpose operating system* | 操作系统、磁盘 QoS | 1971–1977 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Paul Barham** | 1996 | *Devices in a multi-service operating system* | 多服务操作系统、系统设备 | 1966–1972 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Timothy Roscoe** | 1995 | *The structure of a multi-service operating system* | 操作系统结构、系统服务 | 1965–1971 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Eoin Andrew Hyden** | 1994 | *Operating System Support For Quality Of Service* | 操作系统、服务质量 | 1964–1970 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Xiaofeng Jiang** | 1990 | *A study of distributed systems* | 分布式系统 | 1960–1966 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |

Cambridge 目录证据仅直接支持作者、题名和提交年份，不等同于逐本论文扉页；这些条目的方向描述保持题名级别，不能外推密码学、P2P实现或身份关系。

## 337. ETH TIK、Saarland Universaar、MPI-INF：严格增量复核（主文件去重）

本轮继续核查三个指定官方来源，严格接受 1990–2008（含）、完整作者、完整题名、年份、明确博士/PhD 属性，以及安全、隐私、密码学、分布式系统或 P2P 主题；随后按规范化作者+题名与主文件全文去重。

### 337.1 去重后新增记录

| 作者 | 年份 | 博士论文题目 | 方向 | 官方证据 |
|---|---:|---|---|---|
| **David Hausheer** | 2006 | *PeerMart: Secure Decentralized Pricing and Accounting for Peer-to-Peer Systems* | 安全去中心化市场、P2P 系统、分布式记账 | [ETH TIK PhD记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2434) |
| **Stefan Schmid** | 2008 | *Dynamics and Cooperation: Algorithmic Challenges in Peer-to-Peer Computing* | P2P、分布式计算、网络合作算法 | [ETH TIK PhD记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3141)；[ETH全文](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/150497/eth-30610-01.pdf?sequence=1&isAllowed=y) |

两条 ETH TIK 页面均直接给出作者、完整题名、年份、`Type: PhD Thesis` 和 ETH Zurich 学校字段；Hausheer 页面摘要还明确涉及 secure/decentralized marketplace、P2P systems 与 distributed accounting。主文件全文此前未出现两位作者、题名或对应 TIK publication ID，故不是重复。

### 337.2 Saarland 与 MPI-INF结果及去重

- **Saarland Universaar：0 条新增。** Michael Steiner、Ahmad-Reza Sadeghi、Peeter Laud、Matthias Schunter、Christian Zimmer、Matthias Bender、Sebastian Michel 等候选均已在主文件，严格去重后不重复写入。
- **MPI-INF/IMPRS-CS：0 条新增。** 官方博士索引中的 Bender（2007）、Michel（2007）、Zimmer（2008）均已在主文件，且 `SCHOOL` 字段显示学位授予机构为 Universität des Saarlandes；MPI-INF/IMPRS-CS 是研究/项目关联，不应表述为 MPI 授予博士。Steffen Knapp（2008）*The Correctness of a Distributed Real-Time System* 属分布式实时系统边界项，不是本轮安全、隐私、密码或 P2P 专题新增。

**本轮三个指定来源严格新增：2 条（均 ETH TIK）；Saarland 0 条；MPI-INF 0 条。** 该增量结论不宣称三个机构 1990–2008 博士全集已穷尽；缺失关键字段或仅为普通研究论文的候选继续保留为待核/排除。

## 338. CaltechTHESIS 继续年度索引审计：9 条 Ph.D. 邻接记录

根据 Caltech 官方年度 HTML，以下条目均明确标为 `Dissertation (Ph.D.)`，并按作者+完整题名与主文件全文去重。年龄区间为 `年份−30 至 年份−24` 的机械筛选启发式，不是出生事实。题目属于软件、计算机系统、通信、并行计算或多智能体邻接，不自动等同于密码学、P2P 或隐私专论。

| 作者 | 年份 | 博士题名 | 方向 | 年龄区间 | 官方来源/证据 |
|---|---:|---|---|---:|---|
| **Rajiv Gupta** | 1991 | *Compiler Optimization of Data Storage* | 编译器、数据存储 | 1961–1967 | [Caltech 1991索引](https://thesis.caltech.edu/view/year/1991.html)；[/2740/](https://thesis.caltech.edu/2740/)，A− |
| **Masahiro Sayano** | 1992 | *Analyses of coding and compression strategies for data storage and transmission* | 编码、压缩、存储与传输 | 1962–1968 | [Caltech 1992索引](https://thesis.caltech.edu/view/year/1992.html)；[/3110/](https://thesis.caltech.edu/3110/)，A− |
| **Remy D. Sanouillet** | 1994 | *Computer mediated communication* | 计算机通信 | 1964–1970 | [Caltech 1994索引](https://thesis.caltech.edu/view/year/1994.html)；[/4846/](https://thesis.caltech.edu/4846/)，A− |
| **Kian-Tat Lim** | 1995 | *Mega-molecular dynamics on highly parallel computers : methods and applications* | 并行计算系统 | 1965–1971 | [Caltech 1995索引](https://thesis.caltech.edu/view/year/1995.html)；[/4103/](https://thesis.caltech.edu/4103/)，A− |
| **Rajit Manohar** | 1999 | *The impact of asynchrony on computer architecture* | 异步计算机体系结构 | 1969–1975 | [Caltech 1999索引](https://thesis.caltech.edu/view/year/1999.html)；[/3095/](https://thesis.caltech.edu/3095/)，A− |
| **Neelesh B. Mehta** | 2001 | *Impact of User Mobility on Resource Allocation Schemes in Cellular Radio Systems* | 移动用户、无线资源分配 | 1971–1977 | [Caltech 2001索引](https://thesis.caltech.edu/view/year/2001.html)；[/6190/](https://thesis.caltech.edu/6190/)，A− |
| **William B. G. Agassounon** | 2003 | *Modeling Artificial, Mobile Swarm Systems* | 移动群体、多智能体系统 | 1973–1979 | [Caltech 2003索引](https://thesis.caltech.edu/view/year/2003.html)；[/2183/](https://thesis.caltech.edu/2183/)，A− |
| **Domitilla Del Vecchio** | 2005 | *State Estimation in Multi-Agent Decision and Control Systems* | 多智能体决策与控制 | 1975–1981 | [Caltech 2005索引](https://thesis.caltech.edu/view/year/2005.html)；[/2147/](https://thesis.caltech.edu/2147/)，A− |
| **Mihailo Stojnic** | 2008 | *Optimization Algorithms in Wireless and Quantum Communications* | 无线通信、通信优化 | 1978–1984 | [Caltech 2008索引](https://thesis.caltech.edu/view/year/2008.html)；[/4747/](https://thesis.caltech.edu/4747/)，A− |

Caltech 本地年度副本缺少 1993 年，但官方年度索引仍可访问并已核验；Boden、Mouchtaris、Ko 等 1993 年记录均已在主文件。该本地副本缺失只是证据归档空白，不是博士记录缺失，也不能由本地文件缺失推断该年没有记录。Caltech 1990–2008 严格新增当前为 0 条。

## 340. Oxford ORA：补入 4 条官方 DPhil/Doctoral 记录（历史增量）

本轮对 Oxford ORA continuation 候选重新核验，并区分“主文件曾提及姓名”与“正式记录已整合”。以下 4 条此前未作为正式完整记录写入主表；ORA 对象页直接给出作者、年份、完整题名及 `PhD thesis`/`DPhil`/`Doctoral` 元数据。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 作者 | 年份 | 学位/完整题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **S. Drape** | 2004 | DPhil/Doctoral；*Obfuscation of Abstract Data−Types* | 软件安全、抽象数据类型混淆 | 1974–1980 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:fa574ce9-4ed2-41f5-86d8-78113828b9ab)，A− |
| **S. Nakrani** | 2005 | DPhil/Doctoral；*Biomimetic and autonomic server ensemble orchestration* | 服务器集群编排、自治/分布式系统 | 1975–1981 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:289d186f-c426-42a8-812e-51d7b856d5e5)，A− |
| **J. de Hoog** | 2007 | DPhil/Doctoral；*Machine Learning Techniques Applied to Multi−Agent Cooperation* | 多智能体合作、分布式智能 | 1977–1983 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:5095a7a8-992e-4f4b-819b-845fddb5960d)，A− |
| **V. Barany** | 2007 | DPhil/Doctoral；*Automatic Presentations of Infinite Structures* | 理论计算机、形式系统 | 1977–1983 | Oxford ORA continuation 对象页，A− |

本节不把主文件中仅以待核姓名出现的候选误算为正式重复；但也不把 Oxford 其他缺作者、年份或博士字段的搜索命中升级为记录。Drape、Nakrani、de Hoog、Barany 仅保留 ORA 首字母作者字段；规范化全名不得替换原始字段。Nakrani 早期曾待核，后续由 ORA DPhil/Doctoral 元数据闭合后正式纳入。

## 341. Cambridge finished-PhD：7 条安全、访问控制与分布式信任记录

本轮从 Cambridge 官方 finished-PhD index 的 `author/title/submitted` 字段中，进一步筛出直接命中安全、密码硬件、访问控制、蠕虫防御、分布式信任或安全协议的条目，并与主文件全文按规范化作者+题名去重。Cambridge 目录证据为 B：直接支持作者、题名和提交年份，不等同于逐本论文扉页；年龄区间按 `年份−30 至 年份−24`，不是出生事实。

| 作者 | 年份 | 官方博士题名 | 方向 | 年龄区间 | 官方来源/证据 |
|---|---:|---|---|---:|---|
| **Lauri Pesonen** | 2007 | *A capability-based access control architecture for multi-domain publish/subscribe systems* | 能力访问控制、分布式发布/订阅 | 1977–1983 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Manuel Costa** | 2007 | *End-to-end containment of Internet worm epidemics* | Internet 蠕虫防御、网络安全 | 1977–1983 | 同上，B |
| **Hui-Yun Li** | 2005 | *Security evaluation at design time for cryptographic hardware* | 密码硬件安全评估 | 1975–1981 | 同上，B；年份以本轮 Cambridge `submitted` 字段为准 |
| **Brian Shand** | 2004 | *Trust for resource control: self-enforcing automatic rational contracts between computers* | 分布式信任、资源控制 | 1974–1980 | 同上，B |
| **Che-Hao (Albert) Chang** | 1999 | *Reasoning about security protocols* | 安全协议推理 | 1969–1975 | 同上，B |
| **Ross J Anderson** | 1994 | *Robust computer security* | 计算机安全 | 1964–1970 | 同上，B |

## 342. ETH TIK / Research Collection 续审：3 条新增及 Saarland/MPI 去重

本轮继续以 ETH TIK 官方 `Publication Details for PhD Thesis`、ETH Research Collection/论文扉页为主证据，并按规范化作者+完整题名与主文件全文去重。时间窗口为 1990–2008（含）；网络系统邻接记录与密码学/P2P专论分开标注，不能由题名外推 Bitcoin 身份或密码学能力。

### 342.1 去重后新增

| 作者 | 年份 | 博士论文题目 | 方向/相关性 | 官方证据 |
|---|---:|---|---|---|
| **Georgios Parissidis** | 2008 | *Interference-Aware Routing in Wireless Multihop Networks*；**Doctor of Sciences (Dr. sc. ETH Zurich)** | 无线多跳网络、干扰感知路由；分布式网络系统邻接 | [ETH TIK PhD记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3181)；[ETH Research Collection详情](https://www.research-collection.ethz.ch/handle/20.500.11850/13013?show=full)；[官方全文](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/13013/eth-30750-02.pdf?sequence=2&isAllowed=y)，A− |
| **Keno Albrecht** | 2006（DBLP书目标 2007） | *Mastering Spam - A Multifaceted Approach with the Spamato Spam Filter System* | 垃圾邮件过滤、网络通信安全邻接；非密码学/P2P专论 | [ETH TIK PhD记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2839)；[ETH论文PDF](https://tik-old.ee.ethz.ch/file//35b98affeb42c187c826cdbb0b226d90/disskeno06.pdf)；[ETH DISCO alumni](https://disco.ethz.ch/alumni/kenoa)；[DBLP](https://dblp.org/rec/phd/ch/Albrecht2007.html?view=bibtex) |
| **Rainer Baumann** | 2007 | *Building Scalable and Robust Wireless Mesh Networks* | 无线 mesh、可扩展/鲁棒分布式通信；网络系统邻接 | [ETH TIK PhD记录](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3052)；[ETH论文PDF](https://tik-old.ee.ethz.ch/file//95d9d4744d476987bb0edf370c27b0b7/eth_diss_17306.pdf)；[DBLP](https://dblp.uni-trier.de/rec/phd/ch/Baumann2007.html?view=bibtex) |

这三条作者+完整题名此前均未出现在主文件，且均由 ETH/TIK 博士记录支持。Parissidis 与 Baumann属于分布式/网络系统邻接；Albrecht属于安全软件邻接。Albrecht 的论文扉页/ETH材料支持 2006，DBLP记录为 2007，保留年份差异而不强行合并。

### 342.2 Saarland 与 MPI-INF：无新增、明确去重

- **Saarland：0 条新增。** Weber（1997）、Schunter（2000）、Laud（2004）、Backes（2004）、Sadeghi（2004）、Steiner（2004）、Bender（2007）和 Zimmer（2008）均已在主文件或既有工作文件中出现；本轮不重复写入。Josiane Xavier Parreira 的 *Decentralized Link Analysis in Peer-to-Peer Web Search Networks* 为 2009，Tim Ruffing 的 *Cryptography for Bitcoin and friends* 为 2019/DBLP 2020，均超出窗口。[Saarland官方入口](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/3)
- **MPI-INF/IMPRS-CS：0 条新增。** Bender、Michel、Zimmer 三条高相关记录均已去重，且 `SCHOOL` 字段为 Universität des Saarlandes；MPI研究/项目关联不能替代学位授予机构。Steffen Knapp（2008）的 *The Correctness of a Distributed Real-Time System* 虽属 Saarland 博士，但只是分布式实时系统边界项，未达到本轮安全/隐私/密码学/P2P专题门槛。[MPI官方博士索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)

**本节严格新增：3 条，均 ETH；Saarland 0；MPI-INF 0。** 本结论是增量审计，不声称三个官方库的 1990–2008 全集已经穷尽。

## 343. CaltechTHESIS 1993 年度索引补齐：3 条 Ph.D. 邻接记录

本轮直接读取 Caltech 官方 1993 年度索引，补齐此前缺失的年度副本。以下条目均明确标为 `Dissertation (Ph.D.)`，并按作者+完整题名与主文件全文去重。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实；题目相关性仅按网络、分布式或并行系统邻接描述。

| 作者 | 年份 | 博士题名 | 方向 | 年龄区间 | 官方来源/证据 |
|---|---:|---|---|---:|---|
| **Nanette Jackson Boden** | 1993 | *Runtime systems for fine-grain multicomputers* | 细粒度多计算机运行时、分布式/并行系统 | 1963–1969 | [Caltech 1993索引](https://thesis.caltech.edu/view/year/1993.html)；[/3198/](https://thesis.caltech.edu/3198/)，A− |
| **Petros N. Mouchtaris** | 1993 | *Analysis of an interactive video architecture* | 交互式视频架构、网络/数据分发邻接 | 1963–1969 | [Caltech 1993索引](https://thesis.caltech.edu/view/year/1993.html)；[/454/](https://thesis.caltech.edu/454/)，A− |
| **Tsz-Mei Ko** | 1993 | *On the VLSI decompositions for complete graphs, DeBruijn graphs, hypercubes, hyperplanes, meshes, and shuffle-exchange graphs* | 图互连网络、并行体系结构 | 1963–1969 | [Caltech 1993索引](https://thesis.caltech.edu/view/year/1993.html)；[/3284/](https://thesis.caltech.edu/3284/)，A− |

本节仅解决 1993 年索引缺失问题；其他相关性不足的 1993 条目未纳入。Massingill 与 Sivilotti 等年度索引明确为 Master's，继续排除。

## 344. 官方库续审空白与待核边界

本轮继续复核 MIT、Cornell、NYU、UW、Stanford、Berkeley、ETH、Saarland、MPI-INF、Cambridge、Oxford 和 Caltech 的官方记录，严格要求作者、完整题名、1990–2008 年份、博士属性及目标主题同时成立，并按主文件全文去重；未形成新的完整博士记录。

- Cornell 的 *Herbivore: A Scalable and Efficient Protocol for Anonymous Communication* 方向高度相关，但官方落地页当前未能同时稳定显示作者、年份和 Ph.D. 属性，仍为待核，不升级。
- Stanford 的 *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS* 已知为 Austin Che 的 Stanford M.S.，排除，不作为博士记录。
- MIT 的 Woodruff、UW 的 Goshi 等均已在主文件；ETH/Saarland/MPI 本轮也未产生去重后的新条目。
- Cambridge 仅剩 Timothy L. Harris（*Extensible virtual machines*）和 Xiaobao Chen（*An end-to-end communication support architecture for multi-service applications*）属于宽泛系统/通信边界项，不硬塞入安全或 P2P 主表。

本轮严格新增：**0 条**。该结论是增量审计结果，不代表这些机构 1990–2008 历史博士全集已穷举。

## 348. Cornell eCommons：privacy / anonymous / distributed / P2P 续核（主文件去重）

本轮专门复核 Cornell eCommons 的两个高相关条目，硬门槛仍为：官方记录直接同时给出完整作者、完整题名、1990–2008 年份及 Ph.D./doctoral thesis/dissertation 字段；再按主文件规范化作者+题名去重。Cornell 当前页面/REST 请求触发 AWS WAF 人机验证，无法把搜索结果或外部书目当作官方博士字段替代。

| 条目 | 本轮核验状态 | 处理 |
|---|---|---|
| [*Herbivore: A Scalable and Efficient Protocol for Anonymous Communication*](https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full) | 官方 eCommons 入口可定位，题名明确属于 anonymous communication/P2P；但本轮无法从官方页面稳定同时取得完整作者、年份和 Ph.D. 属性。搜索结果/论文引用不足以证明 Cornell 博士论文。 | **待核，未新增** |
| [*Defining and Enforcing Privacy in Data Sharing*](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full) | 官方 eCommons 入口可定位，题名明确属于 privacy/data sharing；外部检索把它关联到 Ashwin Machanavajjhala（DBLP 记录为 2008 博士），但 Cornell 官方条目本轮受 WAF 阻断，无法直接核实 Ph.D. 字段及完整作者/年份组合。 | **待核，未新增** |

因此本轮 Cornell 返回：**空白（0 条新增）**。这两个条目均保留为可操作空白，不把外部 DBLP、搜索摘要或题名相关性升级为官方博士记录；主文件未发生重复写入。

## 345. Oxford ORA：分布式汽车系统形式化验证记录

本轮发现 1 条尚未出现在主文件的 Oxford ORA 记录。官方对象页直接给出作者字段 `Böhm, P`、完整题名、2007 年、`PhD thesis`、`Type of award: DPhil` 和 `Level of award: Doctoral`。由于 ORA 只公开首字母，本文保留官方作者形式，不外推全名。

| 官方作者 | 年份 | 学位/完整题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Böhm, P** | 2007 | DPhil/Doctoral；*Formal Verification of a Clock Synchronization Method in a Distributed Automotive System* | 分布式汽车系统、时钟同步、形式化验证 | 1977–1983 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:253abdfb-8e9c-4a05-9845-a7f6612c93a4)，A− |

该条目属于分布式系统与验证的邻接证据；不据题名推断密码学、P2P、Bitcoin 或身份关系。

## 346. Oxford ORA：信息过滤与事件因果博士记录

本轮对 Oxford ORA 续核候选按作者+题名与主文件全文去重后，确认以下记录此前未正式纳入。ORA 对象页直接给出 `PhD thesis`、`Type of award: DPhil` 和 `Level of award: Doctoral`，并提供作者、年份和完整题名。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 官方作者 | 年份 | 学位/完整题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Dolbear, C (Catherine Dolbear)** | 2004 | DPhil/Doctoral；*Personalised information filtering using event causality* | 个性化信息过滤、事件因果、软件/计算机系统邻接 | 1974–1980 | [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:31e94de4-5dda-4312-968b-d0ef34dea8e2)，A− |

该题目属于信息过滤与计算机系统邻接，不夸大为密码学、安全或 P2P 专论；Oxford ORA 历史对象页核验也不等于 1990–2008 全部博士对象已穷尽。

## 347. Berkeley EECS 2008：3 条安全、分布式与鲁棒通信博士记录

本轮核查 Berkeley EECS 官方 2008 Ph.D. Dissertations 年度目录及对应官方论文页，要求作者、完整题名、年份、博士属性和目标方向齐全，并按主文件全文规范化去重。年龄区间按 `2008−30 至 2008−24` 机械计算，仅为筛选启发式，不是出生事实。

| 作者 | 年份 | 学位/完整博士题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Marco Antonio Barreno** | 2008 | Ph.D.; *Evaluating the Security of Machine Learning Algorithms* | 对抗性安全机器学习、系统安全 | 1978–1984 | [Berkeley 2008博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[官方论文页 EECS-2008-63](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-63.html)，A− |
| **George Porter** | 2008 | Ph.D.; *Improving Distributed Application Reliability with End-to-End Datapath Tracing* | 分布式应用、overlay系统、端到端可靠性 | 1978–1984 | [Berkeley 2008博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[官方论文页 EECS-2008-68](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-68.html)，A− |
| **Anand D. Sarwate** | 2008 | Ph.D.; *Robust and adaptive communication under uncertain interference* | 对抗性无线/Ad Hoc/传感器网络、秘密密钥与信息论安全通信 | 1978–1984 | [Berkeley 2008博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[官方论文页 EECS-2008-86](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-86.html)，A− |

三条均由 Berkeley 年度博士目录与官方论文页共同支持；其余 2008 命中如 Demmer、Hui、Roosta、Huebsch、Yaping Li、Jiajun Wang、Li Zhuang 已在主文件，Rattenbury 主题不够直接，均不重复或不纳入。

## 348. MIT/ETH/Saarland/MPI 续审空白

本轮继续以 MIT DSpace/OAI、ETH Research Collection/TIK、Saarland Universaar 和 MPI-INF/IMPRS-CS 官方页面进行 1990–2008 严格筛查，并按作者+题名与主文件全文去重。新增完整博士记录：**0 条**。

- MIT 的 Emil Sit（DHT/P2P）、Thomas A. Lasko（数据匿名化）等均已在主文件；S.M.、字段不完整或超窗记录排除。
- ETH 的 Stefan Schmid、David Hausheer、Jan Gerke、Thomas Dübendorfer 等已收录；Parissidis、Albrecht、Baumann 已在第 342 节。
- Saarland 的 Zimmer、Bender、Michel、Backes、Steiner、Laud、Sadeghi 等均已覆盖；MPI 研究关联不能替代学位授予机构。

## 349. Cornell eCommons 专项续审：历史待核快照

【历史快照】本轮专项复核 Cornell eCommons 的两个高相关条目，严格要求官方页面同时支持完整作者、完整题名、1990–2008 年份和 Ph.D./博士属性。当时结果为 **0 条新增**；后续终审已将 Machanavajjhala 升级为 B+（正式博士年2008），Herbivore确认为technical report：

1. *Herbivore: A Scalable and Efficient Protocol for Anonymous Communication*：题目明确涉及匿名通信/P2P，但 Cornell 官方落地页和 REST 访问触发 AWS WAF，当前无法稳定读取作者、年份和博士字段。[Cornell eCommons 条目](https://www.ecommons.cornell.edu/items/330e3970-c521-4423-8d24-9ceede24b876#1)
2. *Defining and Enforcing Privacy in Data Sharing*：隐私方向明确，外部结果关联 Ashwin Machanavajjhala、2008 博士，但 Cornell 官方页面同样无法稳定读取全部四字段；外部资料不能替代官方博士证据。[Cornell eCommons 条目](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553#1)

两项继续列为待核空白，不升级为正式博士记录。

## 350. Cornell eCommons：三个 P2P/隐私官方条目的学位字段边界

【历史快照，已由后续终审修订】本节当时仅依据 Cornell eCommons 的 `dc.type=dissertation or thesis`，故将三条都列为待核、严格新增为 **0 条**。该表述不再代表当前状态：Machanavajjhala 与 Crainiceanu 后续已有外部正式学位履历交叉，Balakrishnan 后续由 Cornell CS 个人主页确认博士论文且正式日期为 2009-01；当前状态以文末“终审边界”汇总为准。

- **Ashwin Kumar VenkataNaga Machanavajjhala** — 2008，*Defining and Enforcing Privacy in Data Sharing*；当前为 B+，正式博士年 2008，但 Cornell eCommons 页面仍缺独立 Ph.D. 字段。
- **Vivek Vishnumurthy** — 2008，*Substrate Support for Peer-to-Peer Applications*；仍为官方博士字段待核。
- **Adina Crainiceanu** — Cornell 条目存档年 2006；外部官方履历交叉为 University of Washington Statistics Ph.D. 2005，当前为 B+，两种年份须分列。

因此，本节的“均待核”仅是历史轮次结论；不得覆盖后续字段升级，也不得将这些升级误计为当前新增。

## 355. Cornell eCommons：三条官方 dissertation/thesis 记录的证据等级修订

【历史快照，已由后续终审修订】进一步读取 Cornell 官方 HTML 后，三条记录均可确认属于 dissertation/thesis 集合；本节将其统一标为 **B+ 待确认**，但该统一状态后来已被拆分，不能继续作为五位候选的当前状态概括。当前应区分：Machanavajjhala、Crainiceanu 为 B+ 字段升级，Balakrishnan 已确认博士但正式日期 2009-01 超窗，Vishnumurthy 仍待核；Ostrowski 则由 Cornell 个人页确认 Ph.D. 2008。

- **Ashwin Kumar VenkataNaga Machanavajjhala** — 2008，*Defining and Enforcing Privacy in Data Sharing*；官方摘要称 “This dissertation”，涉及隐私、匿名数据发布与访问控制。[Cornell官方条目](https://ecommons.cornell.edu/items/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)
- **Adina Crainiceanu** — 2006，*Answering Complex Queries in Peer-to-Peer Systems*；官方摘要称 “This dissertation”，涉及分布式 P2P 数据查询。[Cornell官方条目](https://ecommons.cornell.edu/items/d9c32022-051f-4301-b323-cec5d3830ede/full)
- **Vivek Vishnumurthy** — 2008，*Substrate Support for Peer-to-Peer Applications*；官方摘要称 “This thesis”，涉及 P2P 负载均衡与最近邻发现。[Cornell官方条目](https://ecommons.cornell.edu/entities/publication/637c3486-13fa-498e-8e10-af000202fcf1)

当前三条的官方作者、题名、年份和论文性质均已稳定，但公开 HTML 未找到独立 `degree`、`doctoral` 或 `PhD` 字段；官方 PDF 下载在本环境返回 AWS WAF 验证页，未能读取扉页。因此继续按 **B+ 待确认** 处理，不能将它们计为已明确 `Ph.D.` 的 A/A− 记录，也不以 DBLP/OATD 等第三方旁证替代 Cornell 官方学位证据。

## 350.1 Cornell eCommons 官方页再核：Herbivore、Privacy、secure computation

本轮直接读取 Cornell eCommons 官方 HTML 元数据并按主文件规范化作者+题名去重。结果如下：

- **Herbivore: A Scalable and Efficient Protocol for Anonymous Communication**：官方元数据给出作者 **Sharad Goel、Mark Robson、Milo Polte、Emin Sirer**，日期 **2003-01-28**，但 `dc.type` 明确为 **technical report**，不是 dissertation/thesis，故不满足博士字段，**不新增**。[官方条目](https://ecommons.cornell.edu/items/330e3970-c521-4423-8d24-9ceede24b876/full)
- **Defining and Enforcing Privacy in Data Sharing**：官方元数据给出作者 **Ashwin Kumar VenkataNaga Machanavajjhala**，仓储日期 **2008-07-31**，`dc.type=dissertation or thesis`，公开条目仍未直接给出 **Ph.D.** 学位字段；DBLP 博士记录与 Duke本人CV交叉支持正式 Ph.D. 年为 **2008**，故当前证据等级 B+，不作 Cornell页面已直接闭合博士字段的表述。[官方条目](https://ecommons.cornell.edu/items/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)
- **secure computation** 相关官方命中：*Secure Computation in the Real World*（Antonio Marcedone，2019）、*Compilers for Secure Computation*（Rolph Recto，2023）及 *A Universal Framework For Concurrent Security*（Muthuramakrishnan Venkitasubramaniam，2011）虽均标为 dissertation or thesis，但全部超出 **1990–2008** 窗口，故不新增。[Secure Computation in the Real World](https://ecommons.cornell.edu/items/778891b8-02e5-4f0e-a9e3-1bfb53ed4d37/full)；[Compilers for Secure Computation](https://ecommons.cornell.edu/entities/publication/ff2efbcd-aad1-4903-86df-06ace8202ef7)；[A Universal Framework For Concurrent Security](https://ecommons.cornell.edu/entities/publication/464ac5dd-6c93-4b3f-90eb-4722c63e296d/full)

**本轮返回：严格新增 0 条。** Machanavajjhala 的正式博士年已由交叉证据支持为2008（B+），但 Cornell独立 Ph.D. 字段仍为空；Herbivore已证为technical report。

## 351. Stanford SearchWorks/PURL 与 Berkeley EECS 官方博士目录：再轮严格去重

本轮继续只接受：官方来源可直接核验完整作者、完整题名、1990–2008（含）年份，以及明确博士/Ph.D. 属性（Berkeley 年度 `Ph.D. Dissertations` 目录归属亦可）；题目或摘要必须落入安全、隐私、密码学、分布式系统或 P2P。随后按规范化作者+题名与本主文件全文去重。技术报告不升级为博士论文。

### 351.1 去重后新增记录

**空白（0 条新增）。**

- **Stanford SearchWorks/PURL：0 条。** 本轮检索到的 *Designing and Implementing Kiwi: A Secure Distributed File System over HTTPS*（Austin Che）确认为 Stanford **M.S.**，不是 Ph.D.，排除；[SearchWorks 记录](https://searchworks.stanford.edu/view/bc865wh0982)及其官方论文文件[Designing and Implementing Kiwi](https://stacks.stanford.edu/file/druid:bc865wh0982/AustinChe_Thesis.pdf)不能作为博士记录。*Secure distributed time for secure distributed protocols*（Stuart G. Smith）已在既有审计中按学位/机构问题排除；[SearchWorks 记录](https://searchworks.stanford.edu/view/4636382)。
- **Berkeley EECS 官方年度目录：0 条。** 2007/2008 年度页再次命中 *P4P: A Practical Framework for Privacy-Preserving Distributed Computation*（Yitao Duan）、*Robust Reputations for Peer-to-peer Markets*（Jonathan David Traupman）、*PIER: Internet Scale P2P Query Processing with Distributed Hash Tables*（Ryan Jay Huebsch）、*Privacy Preserving Joins on Secure Coprocessors*（Yaping Li）、*Security Inference from Noisy Data*（Li Zhuang）、*Evaluating the Security of Machine Learning Algorithms*（Marco Barreno）和 *Improving Distributed Application Reliability with End-to-End Datapath Tracing*（George Porter）等，均已在主文件；官方入口为 [Berkeley 2007 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html) 与 [Berkeley 2008 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)。
- **Berkeley TechReports：不产生新增博士。** *P4P*、*Robust Reputations*、*PIER*、*Privacy Preserving Joins* 等页面的路径虽沿用 `TechRpts`，本轮以年度博士目录归属作为博士证据；脱离年度目录的技术报告仍不计入博士。对已列入主文件的条目不重复写入。

### 351.2 结论

本轮 Stanford SearchWorks/PURL + Berkeley EECS 官方博士目录严格新增：**0 条**。这是主文件去重后的增量空白，不表示两校 1990–2008 博士全集为空；缺博士字段、仅有 TechReport、或已在主文件的条目均不升级、不重复。

本节是增量空白审计，不表示上述机构 1990–2008 博士全集已完成穷举。

## 352. Cambridge：1990 年分布式系统博士目录记录

本轮对 Cambridge finished-PhD 官方索引按作者+题名与主文件全文去重，发现 1 条此前未正式收录的分布式系统记录。官方索引直接提供作者、题名和 `submitted` 日期；该目录字段不足以额外推断学位类型、出生事实或更窄的安全/P2P方向，因此证据等级为 B。

| 作者 | submitted/年份 | 学位/题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Derek McAuley** | 1990-01-01 / 1990 | 学位字段未在索引直接显示；*Configuration and binding in distributed systems* | 分布式系统配置与绑定 | 1960–1966 | [Cambridge finished-PhD #drm10](https://www.cl.cam.ac.uk/lists/phd/#drm10)，B |

该条属于用户目标中的分布式系统宽口径记录，但不把它外推为密码学、安全、隐私或 P2P 博士，也不从索引日期推断实际学位授予日。

## 353. Berkeley EECS 2008：2 条新增博士记录

本轮继续核查 Berkeley EECS 官方 2008 Ph.D. Dissertations 年度目录及对应官方论文页，要求作者、完整题名、年份和博士属性齐全，并按主文件规范化作者+题名全文去重。年龄区间按 `2008−30 至 2008−24` 机械计算，仅作筛选启发式，不是出生事实。

| 作者 | 年份 | 学位/完整博士题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Amir Salman Avestimehr** | 2008 | Ph.D.; *Wireless network information flow: a deterministic approach* | 多用户无线网络、relay/network information flow、网络通信；安全网络通信邻接 | 1978–1984 | [Berkeley 2008博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[EECS-2008-128官方论文页](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-128.html)，A− |
| **Rodrigo Fonseca** | 2008 | Ph.D.; *Improving Visibility of Distributed Systems through Execution Tracing* | 大规模分布式系统、数据中心/移动设备群、可用性与故障诊断 | 1978–1984 | [Berkeley 2008博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2008.html)；[EECS-2008-167官方论文页](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-167.html)，A− |

两条均由年度博士目录与 Berkeley 官方论文页的 `@phdthesis` 元数据共同支持，且此前未在主文件出现。Avestimehr 应保持为网络通信相邻记录，不改写为密码学博士；Fonseca 是分布式系统核心记录，不据题名推断 Bitcoin、P2P 或身份关系。

## 354. Stanford / Oxford 续审与剩余字段空白

本轮对 Stanford SearchWorks/PURL 与 Oxford ORA 继续做官方字段核验和主文件规范化去重。Stanford 严格新增 **0 条**：Adam Barth 的隐私策略记录、PeerMix、智能摄像头网络和系统可靠性条目均未能由官方页面同时闭合作者、年份与 Ph.D./dissertation 字段；Kiwi 已确认是 Stanford M.S.，排除。Oxford 本轮也无新的完整 1990–2008 DPhil/Doctoral 记录；access-control 与 weakly consistent distributed systems 两个 ORA lead 已分别闭合为 Slaymaker, M（2011，DPhil/Doctoral）和 Yoo, J（2022，DPhil/Doctoral），但均超窗排除；trusted grid、ad hoc authentication 等其他线索仍不升级。Exeter Mwaura已确认2011 PhD thesis，因超窗从待核转为排除。
| **T Mark A Lomas** | 1992 | *Aspects of Computer Network Security* | 计算机网络安全 | 1962–1968 | 同上，B |

注：Hui-Yun Li 的题名在主文件中已有一个 2006 年规范化条目。进一步读取 Cambridge 官方 TR-665 后，确认论文提交年应记为 **2005**（精确日期 `2005-12-22`）；2006 是技术报告公开/出版年（TR-665 标注 April 2006）。Cambridge finished-PhD index 同时列出 `2005-12-22` 与 `2006-04-21`，因此保留字段区分：`submitted_year=2005`，`publication/report_year=2006`，不重复计数，也不解释为两篇论文。[Cambridge官方TR-665](https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-665.html)

## 356. Cambridge Apollo 与 Cornell 学位字段终审

本轮继续核对 Cambridge Apollo/Repository 及 Cornell eCommons 的未决候选。Cambridge Apollo 命中的 Julien Quintard（全球存储基础设施）和 John Miller（分布式虚拟环境可扩展性与安全）均为 2011 年记录，超出 1990–2008 窗口；其余命中也在窗口外，因此 Cambridge 本轮新增 **0 条**。Cornell 的 Machanavajjhala、Vishnumurthy、Crainiceanu 官方页面虽分别提供 dissertation/thesis 性质、作者、题名和年份，但没有公开独立 Ph.D./degree 字段，官方 PDF 在本环境受 WAF 验证阻断，继续保持 B+ 待核，不升级为正式 Ph.D. 记录。

本节结论：**Cambridge 0 条；Cornell 0 条；未决项不等于相关院校该时期没有其他记录。**

## 357. Cambridge finished-PhD 索引再核：8 条分布式/信任/安全邻接记录

独立复核 Cambridge Computer Laboratory 官方 finished-PhD 索引后，发现以下 8 条此前未在主文件出现的记录。逐条按官方 `author/title/submitted` 字段与主文件全文去重；年份采用 `submitted` 年，而不是页面可能显示的 completion 日期。Cambridge 索引未直接提供完整学位扉页字段，故统一标为 B；年龄区间仅按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 作者 | submitted/年份 | 题名 | 方向 | 年龄区间 | 官方来源/证据 |
|---|---:|---|---|---:|---|
| **Duncan P Grisby** | 1999 | *A distributed adaptive window system* | 分布式窗口/用户界面系统 | 1969–1975 | [Cambridge #dpg1001](https://www.cl.cam.ac.uk/lists/phd/#dpg1001)，B |
| **David A Halls** | 1997 | *Applying mobile code to distributed systems* | 移动代码、分布式系统 | 1967–1973 | [Cambridge #dah28](https://www.cl.cam.ac.uk/lists/phd/#dah28)，B |
| **Richard JB Hayton** | 1996 | *An open architecture for secure interworking services* | 安全互操作服务、开放架构 | 1966–1972 | [Cambridge #rjh21](https://www.cl.cam.ac.uk/lists/phd/#rjh21)，B |
| **William S Harbison** | 1996 | *Trusting in computer systems* | 计算机系统信任、系统安全邻接 | 1966–1972 | [Cambridge #wsh10](https://www.cl.cam.ac.uk/lists/phd/#wsh10)，B |
| **Steven M G Freeman** | 1994 | *An architecture for distributed user interfaces* | 分布式用户界面架构 | 1964–1970 | [Cambridge #sf105](https://www.cl.cam.ac.uk/lists/phd/#sf105)，B |
| **David M Evers** | 1994 | *Distributed Computing With Objects* | 分布式对象计算 | 1964–1970 | [Cambridge #dme10](https://www.cl.cam.ac.uk/lists/phd/#dme10)，B |
| **Karen L Wrench** | 1990 | *A distributed and-or parallel Prolog network* | 分布式/并行网络、逻辑程序系统 | 1960–1966 | [Cambridge #klw12](https://www.cl.cam.ac.uk/lists/phd/#klw12)，B |
| **Peter W Dickman** | 1991 | *Distributed Object Management In A Non-Small Graph Of Autonomous Networks With Few Failures* | 自治网络、分布式对象管理、故障容错 | 1961–1967 | [Cambridge #pwd3](https://www.cl.cam.ac.uk/lists/phd/#pwd3)，B |

这些记录扩展了 Cambridge 的分布式系统与信任/安全邻接清单，但不能从题名外推密码学、P2P、Bitcoin 或作者身份关系；其中直接安全/信任相关的 Hayton 与 Harbison，仍只按官方目录字段记录，不补写未显示的学位扉页事实。

## 358. Cambridge finished-PhD 索引继续核查：10 条去重后新增记录

本轮重新读取 Cambridge Department of Computer Science and Technology 官方 finished-PhD index，以 `submitted` 日期筛选 1990–2008，并按规范化作者+完整题名与主文件全文去重。下列 10 条此前未出现；**Richard JB Hayton** 已在第 357 节，故不重复计数。Cambridge 索引只直接支持作者、题名和提交日期，证据等级统一为 B；年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 作者 | submitted/年份 | 学位/题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Derek Murray** | 2007-10-01 / 2007 | 学位未由索引直接显示；*A distributed execution engine supporting data-dependent control flow* | 分布式执行引擎、系统软件 | 1977–1983 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Nishanth Sastry** | 2007-04-17 / 2007 | 学位未由索引直接显示；*Social network support for data delivery infrastructures* | 社交网络、数据传递基础设施 | 1977–1983 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Aisha Elsafty** | 2007-01-05 / 2007 | 学位未由索引直接显示；*A naming and trust approach for seamless handover in multiple-interface mobile devices* | 命名、信任、移动网络切换 | 1977–1983 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **John Miller** | 2006-10-01 / 2006 | 学位未由索引直接显示；*Distributed virtual environment scalability and security* | 分布式系统可扩展性与安全 | 1976–1982 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Robert Watson** | 2005-10-01 / 2005 | 学位未由索引直接显示；*New approaches to operating system security extensibility* | 操作系统安全 | 1975–1981 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **John Billings** | 2005-10-01 / 2005 | 学位未由索引直接显示；*Specifying and compiling Internet routing protocols* | Internet 路由协议、软件工具链 | 1975–1981 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Grzegorz Milos** | 2005-10-01 / 2005 | 学位未由索引直接显示；*Efficient and effective sharing of memory in virtual machine monitors* | 虚拟机监控器、共享内存系统 | 1975–1981 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Peter Pietzuch** | 2004-02-01 / 2004 | 学位未由索引直接显示；*Hermes: a scalable event-based middleware* | 可扩展事件中间件、分布式系统 | 1974–1980 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Jean Martina** | 2004-01-01 / 2004 | 学位未由索引直接显示；*Verification of security protocols based on multicase communication* | 安全协议验证、通信 | 1974–1980 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |
| **Theo Markettos** | 2003-10-01 / 2003 | 学位未由索引直接显示；*Active electromagnetic attacks on secure hardware* | 安全硬件攻击 | 1973–1979 | [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，B |

这些条目仅表示 Cambridge 官方索引层面的增量；不把目录字段外推为论文扉页学位证据，不据题名推断 Bitcoin、P2P 实现或个人身份关联。

## 362. Cambridge finished-PhD 索引补漏：11 条安全、信任与分布式记录

本轮重新解析 Cambridge 官方 finished-PhD index，以 `submitted` 年份筛选 1990–2008，并按规范化作者+完整题名与工作区全部 Markdown 去重。以下 11 条组合此前未在主文件或既有报告中出现；Cambridge 索引直接支持作者、题名和提交日期，证据等级统一为 B。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 作者 | submitted/年份 | 学位/题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Shishir Nagaraja** | 2008-07-04 / 2008 | 学位未由索引直接显示；*Robust covert network topologies* | 匿名/隐蔽网络拓扑、网络安全 | 1978–1984 | [Cambridge #sn275](https://www.cl.cam.ac.uk/lists/phd/#sn275)，B |
| **Gerhard Hancke** | 2008-03-03 / 2008 | 学位未由索引直接显示；*Security of proximity identification systems* | 邻近识别系统安全、认证 | 1978–1984 | [Cambridge #gh275](https://www.cl.cam.ac.uk/lists/phd/#gh275)，B |
| **Christian Kreibich** | 2006-08-07 / 2006 | 学位未由索引直接显示；*Structural traffic analysis for network security monitoring* | 网络安全监测、流量结构分析 | 1976–1982 | [Cambridge #cpk25](https://www.cl.cam.ac.uk/lists/phd/#cpk25)，B |
| **Boris Dragovic** | 2006-05-30 / 2006 | 学位未由索引直接显示；*CASPEr: containment-aware security for pervasive computing environments* | 普适计算环境安全、隔离/遏制 | 1976–1982 | [Cambridge #bd240](https://www.cl.cam.ac.uk/lists/phd/#bd240)，B |
| **Pablo Arrighi** | 2003-09-30 / 2003 | 学位未由索引直接显示；*Representations of quantum operations with applications to quantum cryptography* | 量子操作、量子密码学 | 1973–1979 | [Cambridge #pja35](https://www.cl.cam.ac.uk/lists/phd/#pja35)，B |
| **Susan Pancho** | 2002-01-25 / 2002 | 学位未由索引直接显示；*Contributions of formal security proofs* | 形式化安全证明 | 1972–1978 | [Cambridge #sp261](https://www.cl.cam.ac.uk/lists/phd/#sp261)，B |
| **Francesco Stajano** | 2001-01-02 / 2001 | 学位未由索引直接显示；*Security for ubiquitous computing* | 普适计算安全 | 1971–1977 | [Cambridge #fms27](https://www.cl.cam.ac.uk/lists/phd/#fms27)，B |
| **Paul B Menage** | 2000-12-07 / 2000 | 学位未由索引直接显示；*Resource control of untrusted code in an open programmable network* | 不可信代码、开放可编程网络、资源控制 | 1970–1976 | [Cambridge #pbm1001](https://www.cl.cam.ac.uk/lists/phd/#pbm1001)，B |
| **Jong-Hyeon Lee** | 2000-01-01 / 2000 | 学位未由索引直接显示；*Designing a reliable publishing framework* | 可靠发布框架、分布式/网络基础设施 | 1970–1976 | [Cambridge #jhl21](https://www.cl.cam.ac.uk/lists/phd/#jhl21)，B |
| **Scarlet Schwiderski** | 1996-04-01 / 1996 | 学位未由索引直接显示；*Monitoring the behaviour of distributed systems* | 分布式系统行为监测 | 1966–1972 | [Cambridge #sces1](https://www.cl.cam.ac.uk/lists/phd/#sces1)，B |
| **David M Evers** | 1994-10-01 / 1994 | 学位未由索引直接显示；*Distributed Computing With Objects* | 分布式对象计算 | 1964–1970 | [Cambridge #dme10](https://www.cl.cam.ac.uk/lists/phd/#dme10)，B |

这些是 Cambridge 目录级增量，不等于论文全文扉页证据；不据题名推断 Bitcoin、P2P 实现或身份关系。

## 359. ETH/Saarland/MPI、Cornell/NYU/UW 续审空白

本轮继续读取 ETH Research Collection/TIK、Saarland Universaar、MPI-INF、Cornell eCommons、NYU 和 UW ResearchWorks 官方库，并按完整作者+题名+年份+博士字段及主文件全文去重。严格新增：**0 条**。

- ETH、Saarland、MPI-INF 均无新的去重后记录；ETH 的 *Interference-Aware Routing in Wireless Multihop Networks* 及 Saarland P2P 候选仍属待核/边界项，MPI 研究关联不能替代学位授予机构。
- Cornell 的 Machanavajjhala、Vishnumurthy、Crainiceanu 已有官方 dissertation/thesis 记录，但缺独立 Ph.D. 字段；Herbivore 已确认是 technical report，不是博士论文。
- NYU 命中均为主文件已有或待核项；UW 的 Goshi 已重复，Isdal 超出窗口，其余记录缺字段或超窗。

本节为增量空白审计，不声称这些机构 1990–2008 博士全集已穷举。

## 360. Oxford ORA：分布式通信协议博士记录正式核验

本轮完成 Oxford ORA 对象页的最终字段核验，确认以下记录此前未在主文件正式收录。官方页面直接提供作者字段 `Donaldson, S`（页面另列全名 `Donaldson, Stephen Richard`）、1999 年份、完整题名、`PhD thesis`，并在 Bibliographic Details 中明确 `Type of award: DPhil`、`Level of award: Doctoral`。年龄区间按 `1999−30 至 1999−24` 机械计算，不是出生事实。

| 官方作者 | 年份 | 学位/完整题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Donaldson, S**（页面另列 Donaldson, Stephen Richard） | 1999 | DPhil/Doctoral；*Global optimisation of communication protocols for bulk synchronous parallel computation* | 并行/分布式通信协议、批同步计算 | 1969–1975 | [Oxford ORA对象页](https://ora.ox.ac.uk/objects/uuid:5bb12320-92ac-4e9f-a9f1-b9b23947c8ae#1)，A− |

该记录正式升级为 A−，不依赖 DBLP 作为学位证据；题目仅支持分布式/并行通信方向，不外推 Bitcoin、P2P 实现或身份关联。Exeter ORE 本轮仍为 0 条新增。

## 361. MIT DSpace/OAI：2 条安全通信与分布式系统博士记录

本轮继续读取 MIT DSpace 官方实体页，要求直接提供作者、完整题名、1990–2008 年份及 `Thesis (Ph.D.)` 字段，并按主文件全文作者+题名去重。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 作者 | 年份 | 学位/完整博士题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---|---|
| **Whay Sing Lee** | 1999 | Ph.D.; *Mechanisms for efficient, protected messaging* | 受保护消息、安全通信机制；不外推为密码学专论 | 1969–1975 | [MIT DSpace实体页](https://dspace.mit.edu/entities/publication/ee9f7850-5247-4d47-8e2e-e421b1330978)，A |
| **Roberto De Prisco** | 2000 | Ph.D.; *On building blocks for distributed systems* | 分布式系统基础构件 | 1970–1976 | [MIT DSpace实体页](https://dspace.mit.edu/entities/publication/c8325c1e-beea-4589-8c32-e800e533e21c)；[MIT详情页](https://dspace.mit.edu/handle/1721.1/149909?show=full)，A |

两条均由 MIT DSpace 官方作者、年份及 `Thesis (Ph.D.)--Massachusetts Institute of Technology, Dept. of Electrical Engineering and Computer Science` 学位说明支持；此前未在主文件全文出现。De Prisco 不据题名外推 P2P、隐私或密码学；Lee 不据题名外推具体密码算法或 Bitcoin 关联。

## 364. MIT DSpace/OAI：内容分发网络完整性与访问控制博士记录

本轮第二次 MIT DSpace/OAI 严格扫描发现 1 条此前未在主文件出现的博士记录。官方实体页/handle 支持作者、完整题名、2005 年和 MIT 博士记录属性；方向直接涉及不可信内容分发网络中的完整性与访问控制。年龄区间按 `2005−30 至 2005−24` 机械计算，不是出生事实。

| 作者 | 年份 | 学位/完整博士题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Kevin Edward Fu** | 2005 | Ph.D.; *Integrity and access control in untrusted content distribution networks* | 不可信内容分发网络、完整性、访问控制；安全/分布式内容分发 | 1975–1981 | [MIT DSpace实体页](https://dspace.mit.edu/entities/publication/603075d6-a29e-4324-970c-1599e249d95e)；[MIT handle](https://dspace.mit.edu/handle/1721.1/34464)，A− |

该条已按主文件全文作者+题名去重；不把内容分发网络自动改写为 P2P，也不据题名推断 Bitcoin 或身份关联。

## 365. Cornell / Stanford 续审：新增 0 条及字段边界

本轮继续核查 Cornell eCommons 与 Stanford SearchWorks/PURL 官方元数据，严格要求 1990–2008、完整作者/题名、目标主题和明确博士属性，并按主文件全文去重。

- Cornell **Mahesh Balakrishnan**（2008，*Reliable Communication for Datacenters*）和 **Krzysztof Jan Ostrowski**（2008，*Live Distributed Objects*）的官方条目均提供作者、题名、日期及 `dc.type=dissertation or thesis`，摘要分别涉及数据中心可靠通信、容错、multicast、atomic commit 和 gossip；但没有独立 `Ph.D.`/doctoral degree 字段，继续作为 B+ 待核，不计入正式博士新增。[Balakrishnan](https://ecommons.cornell.edu/entities/publication/579ed182-e648-47da-9181-cf6206202e7a/full)；[Ostrowski](https://ecommons.cornell.edu/entities/publication/58d1129c-55fe-4042-a38d-4b689750b5a2/full)
- Cornell **Thomas Roeder** 的 *Proactive Obfuscation* 日期为 2010，超出窗口，排除。
- Stanford **Robert McGrew** 的 *PeerMix – A Peer-To-Peer Anonymous Network* 已由官方 MODS/PURL 确认是 `Data/Dataset`，host 为 Undergraduate Theses, School of Engineering，无博士属性，现由“待核”降为明确排除。[Stanford PURL](https://purl.stanford.edu/mp512fy0405/version/1)

本节严格新增：**0 条**；Cornell 两条仍是高价值字段空白，Stanford PeerMix 不再列为潜在博士记录。

## 366. Cornell eCommons 学位字段再核：Balakrishnan / Ostrowski 仍待确认

本轮继续核查 Cornell 官方 eCommons 的 **Mahesh Balakrishnan**（2008，*Reliable Communication for Datacenters*）与 **Krzysztof Jan Ostrowski**（2008，*Live Distributed Objects*）。官方页面可定位作者、题名、年份及 dissertation/thesis 集合归属，但搜索摘要没有返回 `Degree`、`Ph.D.` 或博士扉页文字；eCommons API 继续受到 AWS WAF CAPTCHA 拦截。按严格口径，本轮新增 **0 条**，不以 DBLP 或其他外部博士索引替代 Cornell 官方学位证据。

## 367. Oxford ORA 2008 安全通信线索终审

本轮复核 Oxford ORA 的 *Authenticating ad hoc networks by comparison of short digests*：官方对象页将其标为 Journal article / *Information and Computation*，并非 PhD thesis，故不纳入博士名单。*Practical security solutions for serial data bus networks* 虽有 DPhil/Doctoral 字段，但年份为 2022，超出 1990–2008 窗口；*Securing web services for deployment in health grids*、*Towards secure Grid-enabled healthcare* 和 *Research directions for trust and security in human-centric computing* 为文章型记录，缺同页博士字段。

Oxford ORA 本轮严格新增 **0 条**。该结论不等于 Oxford 1990–2008 历史库已完成全集穷举。

## 368. UW / NYU / Caltech 续审空白

本轮继续读取 UW ResearchWorks、NYU 官方 CS theses/reports 入口和 Caltech 官方博士论文目录，按 1990–2008、完整作者/题名/年份、明确博士属性、目标主题及主文件全文去重。

- UW：严格新增 0 条。*Essays on Regulations in Peer-To-Peer Markets* 等候选缺完整四字段或明确 Ph.D.；*Efficient and Secure Media Delivery* 已重复；*Privacy and Performance in Social Overlay Networks* 超出窗口。
- NYU：严格新增 0 条。Walfish、Nicolosi、Jinyuan Li、Monrose、Waldman、Ninghui Li、Ivan、Karaul、Ying Zhao 等均已在主文件或既有续审；Baratloo 已由 NYU 官方 PDF/PhD 目录闭合为 1999 年 Ph.D. Thesis，正式题名为 *Metacomputing on Commodity Computers*；旧候选题名排除。Totok 已由 NYU 官方 Ph.D. 目录闭合为 2006 年，属于既有记录字段纠正；Chow 的 Ph.D. 属性已由官方 PDF 确认，但年份为 2010，超出窗口。
- Caltech：相对当前主文件严格新增 0 条。1993 官方索引中的 Nanette Jackson Boden、Petros N. Mouchtaris、Tsz-Mei Ko 均为 `Dissertation (Ph.D.)` 且已在主文件；其中 Boden 的 *Runtime systems for fine-grain multicomputers* 是分布式/并行系统邻接，不应表述为网络安全。其余候选也已按作者+完整题名去重；Caltech 1993 的网络安全严格新增仍为空白。

本节结论是增量空白审计，不声称三校 1990–2008 博士全集已经穷举。

### 368.1 Caltech 安全/分布式网络博士字段终审（继续）

再次对本地 CaltechTHESIS 1990–2008 年度官方 HTML 做完整题名扫描，并以作者+完整题名+年份+eprint 四字段同主文件、gap 文档和 `caltechthesis-new-round.md` 全文去重。严格只计 `Dissertation (Ph.D.)`，并要求题名对安全、分布式系统或网络方向有直接而非泛化联系。

**严格新增：0 条（空白）。** 本轮发现的候选均已在主文件或工作区增量报告中整合，或仅为网络编码、无线通信、控制、存储、并行计算等边界邻接项；没有新的四字段齐全、且未整合的安全/分布式网络博士记录。`Master's thesis`、`Engineer's thesis` 和仅因题名含 `network`/`fault`/`computer` 的弱相关项继续排除。该结论是增量空白，不宣称 Caltech 1990–2008 目录已被证明穷举。

## 363. Cambridge / ETH / Saarland / MPI 增量终审

本轮继续检查 Cambridge finished-PhD、ETH Research Collection/TIK、Saarland Universaar/SULB 和 MPI-INF 官方索引，并按主文件及工作区报告全文规范化去重。Cambridge 本轮严格新增 **0 条**；Atif Alvi 与 Sofiane Naci 的 2008 年本体/规则题名仅为边界系统项，不满足窄主题门槛。ETH、Saarland、MPI-INF 也均为严格新增 **0 条**：Parissidis 的 ETH 博士记录和 Christian Zimmer 的 Saarland P2P 论文已在主文件，MPI 研究关联不能替代实际学位授予机构。

本轮 MPI-INF 续审再次核验 Knapp（2008）、Michel（2007）和 Zimmer（2008）等记录，均已覆盖，且官方 `SCHOOL` 指向 Universität des Saarlandes；不能将 Saarland 学位改写为 MPI-INF 博士。

## 369. Cornell Balakrishnan / Ostrowski 与隐私候选：官方字段终审（严格主文件去重）

本轮直接读取 Cornell eCommons 官方落地页的 HTML 元数据，并与主文件全文按规范化作者+完整题名去重。结果如下：

| 候选 | 官方作者与完整题名 | 官方日期 | 官方 `dc.type` | 博士字段/扉页 | 处置 |
|---|---|---:|---|---|---|
| **Mahesh Balakrishnan** | *Reliable Communication for Datacenters* | 2008-09-10 | `dissertation or thesis` | 页面未出现独立 `degree`、`Ph.D.` 或 `doctoral` 字段；本轮未取得可直接读取的官方博士扉页文字 | **空白/待核，不新增** |
| **Krzysztof Jan Ostrowski** | *Live Distributed Objects* | 2008-06-06 | `dissertation or thesis` | 页面未出现独立 `degree`、`Ph.D.` 或 `doctoral` 字段；本轮未取得可直接读取的官方博士扉页文字 | **空白/待核，不新增** |
| **Ashwin Kumar VenkataNaga Machanavajjhala** | *Defining and Enforcing Privacy in Data Sharing* | 2008-07-31 | `dissertation or thesis` | 页面未出现独立 `degree`、`Ph.D.` 或 `doctoral` 字段；本轮未取得可直接读取的官方博士扉页文字 | **空白/待核，不新增** |

官方页面：[Balakrishnan](https://ecommons.cornell.edu/entities/publication/579ed182-e648-47da-9181-cf6206202e7a/full)、[Ostrowski](https://ecommons.cornell.edu/entities/publication/58d1129c-55fe-4042-a38d-4b689750b5a2/full)、[Machanavajjhala](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)。

**严格新增：0 条（空白）。** 三条均已在主文件或前述待核章节出现；即使题名分别命中分布式/可靠通信或隐私，也不能把 Cornell 集合名 `Cornell Theses and Dissertations` 或 `dc.type=dissertation or thesis` 自动升级为 Ph.D.。不重复写入、不补推博士学位。

补充核验：Cornell CS 官方主页明确写明 **Krzysztof Jan Ostrowski** 获 `Ph.D. in Computer Science (2008), Cornell University`，导师为 Ken Birman。[Cornell个人主页](https://www.cs.cornell.edu/~krzys/) 因而闭合其博士专业、院校与年份；但该论文记录已在本文件待核章节出现，不能作为新条目重复写入。对 **Mahesh Balakrishnan**，Cornell 官方 CV 只写 `PhD Student in Computer Science, Cornell University`（2003–），未证明博士已授予或授予年份，故仍不升级。[Cornell CV](https://www.cs.cornell.edu/~mahesh/cv-mahesh3.pdf)

## 370. Cornell 官方 CS 主页/CV/eCommons：Machanavajjhala、Balakrishnan 博士字段继续闭合

本轮按用户指定路径继续尝试 Cornell 官方 CS 主页、官方 CV 与 Cornell eCommons，目标是把两个高相关候选的“作者—题名—年份—明确 Ph.D.”四字段闭合，并按主文件全文去重。

- **Ashwin Kumar VenkataNaga Machanavajjhala — _Defining and Enforcing Privacy in Data Sharing_ (2008)**：Cornell eCommons 官方条目仍可确认完整作者、题名、2008-07-31 日期及 `dc.type=dissertation or thesis`，但落地元数据没有独立 `Ph.D.`/`degree` 字段。本轮再次定位到 Cornell CS 官方 CV（[mvnak/cv.pdf](http://www.cs.cornell.edu/~mvnak/cv.pdf)），但当前可读搜索结果未提供足以逐字引用的学历栏内容；在未直接读取 CV 学历栏或官方论文扉页前，不把搜索命中升级为 Cornell Ph.D. 字段。eCommons：[官方记录](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)。
- **Mahesh Balakrishnan — _Reliable Communication for Datacenters_ (2008)**：Cornell eCommons 官方条目仍给出完整作者、题名、2008-09-10 日期及 `dc.type=dissertation or thesis`，但没有独立 `Ph.D.`/`degree`/`doctoral` 字段。Cornell CS 官方 CV（[cv-mahesh3.pdf](https://www.cs.cornell.edu/~mahesh/cv-mahesh3.pdf)；另见[新版 CV](https://www.cs.cornell.edu/~mahesh/app_materials/cv.pdf?_x_tr_sch=http)）的可见检索结果不能在本轮稳定提供“学位已授予及授予年份”的可逐字核验字段；既有 CV 线索仅写 `PhD Student`，不能证明已授予博士。eCommons：[官方记录](https://ecommons.cornell.edu/entities/publication/579ed182-e648-47da-9181-cf6206202e7a/full)。

**本轮处置：升级 0 条；严格结果为空白。** 两人的官方 eCommons 记录继续保留为高价值 B+/待核项，不把 `dissertation or thesis`、搜索摘要或外部教育页面替代 Cornell 官方明确 Ph.D. 字段；主文件没有重复写入。下一步只有取得 Cornell CV 学历栏原文或论文官方 PDF 扉页明确写出 `Ph.D.`/博士学位，才可升级。

### 371. MPI-INF 官方索引继续核验：1990–2008 严格新增与博士授予机构空白

本轮再次以 MPI-INF/IMPRS-CS 官方 [PhD Thesis Publications 索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)为主来源，并复查官方检索锚点：2001 年 [#94](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#94)、2008 年 [#80](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#80) 与 SULB 句柄 [#73](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/#73)。按规范化“作者 + 完整题名”与主文件、工作区报告严格去重，检索锚点只是字段/单条目定位，不构成新的博士书目。

**严格新增：0 条。** Bender、Michel、Zimmer 与 Knapp 等相关命中均已覆盖；没有发现同时满足 1990–2008、完整作者和题名、明确博士属性、目标方向且未出现过的新记录。

**博士授予机构核验：** MPI-INF/IMPRS-CS 的研究或培养关联不能替代官方 `SCHOOL=Universität des Saarlandes`。因此相关条目即使出现在 MPI-INF 索引，也应归 Saarland University 博士，不能返回为 MPI-INF 授予博士。Knapp 2008 的分布式实时系统/系统软件属于宽系统邻接，不升级为安全、隐私、密码学或技术性 P2P 新条目；MPI 普通事件/出版物中的匿名 overlay/P2P 题名同样不能仅凭题名升级为博士论文。

**本节最终返回：新增 0 条；结构性空白保留三类——索引锚点拆分不等于书目、研究关联与授予机构错位、宽主题候选缺少博士/主题字段闭合。**

## 371. Berkeley EECS 官方年度目录 1990–2008：安全、隐私、分布式、P2P 续审（去重后新增）

本节继续核对 Berkeley EECS 官方 [Ph.D. Dissertations 年度目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/)，并要求对应 Berkeley 官方论文页明确为 `@phdthesis`，同时具备完整作者、完整题名、Berkeley EECS 学校字段和年份。按规范化“完整作者 + 完整题名”扫描本主文件后，以下 17 条未出现同组合，现整合入主文件；2008 年的 Avestimehr 与 Fonseca 已在前文出现，因此不重复写入。

| 年份 | 完整作者 | 完整题名 | 方向 | 官方目录与论文页 |
|---:|---|---|---|---|
| 1994 | Han-gyu Kim | *Intelligent Cooperation and Communication for Integration of Distributed Computing Systems* | 分布式计算系统、协作通信 | [1994目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)；[8427](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1994/8427.html) |
| 1998 | Douglas P. Ghormley | *Efficient, Protected Extension of Commodity Operating Systems* | 受保护操作系统扩展、系统安全 | [1998目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html)；[8063](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1998/8063.html) |
| 1998 | Keith B. Vanderveen | *Distributed Resource Location Using Approximate Inference* | 分布式资源定位/查找 | [1998目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html)；[8051](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1998/8051.html) |
| 2000 | David A. Wagner | *Static Analysis and Computer Security: New Techniques for Software Assurance* | 软件安全、静态分析 | [2000目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html)；[8097](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2000/8097.html) |
| 2000 | Brian D. Whetten | *Reliable Multicast Congestion Control and Tree Based Reliable Multicast* | 可靠组播、网络协议 | [2000目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html)；[8100](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2000/8100.html) |
| 2000 | Yatin D. Chawathe | *Scattercast: An Architecture for Internet Broadcast Distribution as an Infrastructure Service* | Internet 分发、组播/overlay | [2000目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html)；[8142](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2000/8142.html) |
| 2001 | Johnathan M. Reason | *End-to-End Confidentiality for Continuous-Media Applications in Wireless Systems* | 端到端机密性、无线安全 | [2001目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2001.html)；[8129](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2001/8129.html) |
| 2003 | Aaron B. Brown | *A Recovery-Oriented Approach to Dependable Services: Repairing Past Errors with System-Wide Undo* | 分布式/依赖服务、恢复可靠性 | [2003目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html)；[5300](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/5300.html) |
| 2003 | Yan Chen | *Towards a Scalable, Adaptive and Network-aware Content Distribution Network* | Internet 内容分发、可扩展网络服务 | [2003目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html)；[6362](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/6362.html) |
| 2004 | Ben Y. Zhao | *Decentralized Object Location and Routing: A New Networking Paradigm* | 去中心化对象定位、P2P/overlay | [2004目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html)；[8245](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2004/8245.html) |
| 2004 | Hao Chen | *Lightweight Model Checking for Improving Software Security* | 软件安全、模型检测 | [2004目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html)；[8347](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2004/8347.html) |
| 2005 | Shelly Q. Zhuang | *Towards Robust Overlay Networks* | overlay 网络鲁棒性 | [2005目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html)；[8341](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/8341.html) |
| 2006 | Umesh Shankar | *Bridging the Gap Between People and Policies in Security and Privacy* | 安全与隐私策略 | [2006目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html)；[EECS-2006-191](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-191.html) |
| 2006 | Hakim Weatherspoon | *Design and Evaluation of Distributed Wide-Area On-line Archival Storage Systems* | 分布式广域在线归档存储 | [2006目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html)；[EECS-2006-130](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-130.html) |
| 2007 | Byung-Gon Chun | *Mechanisms to Tolerate Misbehavior in Replicated Systems* | 复制系统、恶意行为容忍 | [2007目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[EECS-2007-103](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-103.html) |
| 2007 | Yitao Duan | *P4P: A Practical Framework for Privacy-Preserving Distributed Computation* | 隐私保护分布式计算 | [2007目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[EECS-2007-165](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-165.html) |
| 2007 | Jonathan David Traupman | *Robust Reputations for Peer-to-peer Markets* | P2P 市场、分布式声誉 | [2007目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[EECS-2007-75](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-75.html) |

【历史轮次统计】相对该轮开始时快照曾记为新增17条；不得与后续/历史 Berkeley 批次统计相加，当前总量以文末终审去重结果为准。 1990–1993 未形成稳定新增；2008 相关命中均已在主文件（包括 Avestimehr、Fonseca 及此前条目）。这些目录记录只证明博士目录与主题边界，不推断与 Bitcoin、Satoshi 或任何特定身份的关系。

## 372. Berkeley EECS 1990–2008 早期目录再审：严格 `@phdthesis` 去重（3 条新增）

本轮补读 Berkeley 官方 [1990](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html)、[1991](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)、[1992](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html) 和 [1993](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html) 年度目录，并逐项检查 TechRpts 官方页面的 BibTeX。仅接受页面明确为 `@phdthesis`、作者/题名/学校/年份齐全，且主题直接属于分布式系统、网络存储或数据库分布式架构的条目；随后按主文件全文的完整作者+完整题名严格去重。

| 年份 | 完整作者 | 完整题名 | 方向 | 官方证据 |
|---:|---|---|---|---|
| 1992 | Liam Murphy | *Distributed Processing in Power Systems applications* | 分布式处理；边界相关（电力系统应用，非安全/P2P） | [1992 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpt 8417](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/8417.html)（`@phdthesis`） |
| 1992 | Yongdong Wang | *Performance Studies of Cache Consistency and Concurrency Control Algorithms in a Distributed Client/Server DBMS Architecture* | 分布式数据库、缓存一致性、并发控制 | [1992 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpt 8530](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/8530.html)（`@phdthesis`） |
| 1992 | Harry I. Rubin | *Process Placement for Distributed Computations* | 分布式计算、进程放置 | [1992 Berkeley 博士目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpt 7842](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/7842.html)（`@phdthesis`） |

1990 年目录命中的 Limin Hu、Brent Ballinger Welch、Frederick Douglis、Wen-perng Tai，1991 年命中的 Young C. Shim、Moon H. Kim，以及 1992 年的 Mendel Rosenblum，均已在主文件出现，故不重复。1993 年目录本轮未发现同时满足主题、官方 `@phdthesis` 和主文件未出现的稳定新增。上述三条只证明 Berkeley 博士论文及研究方向，不推断与 Bitcoin、Satoshi 或任何身份的关系。

## 373. ETH TIK 官方 PhD Thesis 年表：3 条新增

本轮继续读取 ETH Zürich TIK 官方 publication database，要求记录直接提供作者、完整题名、年份、`Type: PhD Thesis` 和 ETH Zurich 学校字段，并与主文件全文作者+完整题名去重。年龄区间按 `年份−30 至 年份−24` 机械计算，不是出生事实。

| 作者 | 年份 | 学位/完整题名 | 方向 | 年龄区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Germano Caronni** | 1999 | Ph.D.; *Dynamic Security in Communication Systems* | 通信系统动态安全 | 1969–1975 | [ETH TIK publication 1080](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=1080)，A |
| **Jan Mischke** | 2004 | Ph.D.; *Scalability of Lookup and Search Overlays in Peer-to-Peer Networks* | P2P 网络、lookup/search overlay 可扩展性 | 1974–1980 | [ETH TIK publication 1899](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=1899)，A |
| **Fabian Kuhn** | 2005 | Ph.D.; *The Price of Locality: Exploring the Complexity of Distributed Coordination Primitives* | 分布式协调原语、分布式计算复杂性 | 1975–1981 | [ETH TIK publication 2702](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=2702)，A |

三条均在 1990–2008 窗口内，且此前未在主文件全文命中；David Gugelmann 的隐私/网页流量记录为 2015，超窗排除。题名仅支持所列安全、P2P 或分布式方向，不外推 Bitcoin、PoW 或身份关联。

后续 ETH TIK 续审已按作者+完整题名重新全文去重，确认本节三条已覆盖；因此不重复追加，ETH 严格新增为 0 条。

## 374. MIT DSpace/OAI 候选复核：无新增

本轮 MIT DSpace/OAI 检索返回的候选中，**Stanisław Jarecki**（*Efficient threshold cryptosystems*）、**Kevin Fu**（*Integrity and access control in untrusted content distribution networks*）、**Gookwon Edward Suh**（*AEGIS: A Single-Chip Secure Processor*）和 **Susan Hohenberger**（*Advances in Signatures, Encryption, and E-Cash from Bilinear Groups*）均已在主文件；其余 SDSI、移动架构等候选未同时闭合本项目要求的官方作者、完整题名、年份和明确 Ph.D. 字段，不能升级。MIT 本轮严格新增 **0 条**，不以搜索结果或外部交叉记录替代 DSpace/OAI 学位证据。

补充终审：Dwaine E. Clarke（SPKI/SDSI，2001）与 Hisham Kassab（移动 packet radio，DBLP 指向 1999）虽为相关候选，但可读 MIT 官方实体页/OAI 未同时闭合 `Thesis (Ph.D.)` 字段；NDLTD/DBLP 仅作线索，故不升级。

## 375. Cornell 官方 CS 学历字段再核：Balakrishnan / Machanavajjhala 仍为空白

本轮仅使用 Cornell 官方 CS 主页、官方 CV 与 Cornell eCommons，不采用 Duke、Genealogy、Wikidata 或其他外部替代。Machanavajjhala 的旧 CV（[Cornell CV](http://www.cs.cornell.edu/~mvnak/cv.pdf)）和 Balakrishnan 的旧 CV（[Cornell CV](http://www.cs.cornell.edu/~mahesh/cv-mahesh3.pdf)）目前直接访问均返回 Cornell CS 404/重站页面，搜索索引也未提供可逐字核验的学历条目；本轮未找到可读取的 Cornell eCommons 独立博士字段。因此，两人的作者/题名/年份线索继续保留为 B+/待核，不能升级为正式 Ph.D. 记录。本轮 Cornell 严格新增 **0 条**。

## 376. Berkeley 1991–1994 官方目录与 TechRpts：5 条新增候选闭合

本轮逐条读取 Berkeley EECS 年度博士目录及对应官方 TechRpts BibTeX，要求页面为 `@phdthesis`、学校字段为 Berkeley EECS，并按完整作者+题名与主文件全文去重。年龄区间按博士/元数据年份机械估算，不能视为出生事实。

| 作者 | 年份字段 | 学位/完整题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---|---|---|---:|---|
| **Riccardo Gusella** | 1991 | Ph.D.; *A Characterization of the Variability of Packet Arrival Processes in Workstation Networks* | 工作站网络、分组到达过程与网络性能 | 1961–1967 | [1991 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)；[TechRpt 6378](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1991/6378.html)（`@phdthesis`，A−） |
| **Peter S. Gemmell** | 1993 | Ph.D.; *Extensions of Result Checking and Authentication* | 结果检查、认证与分布式计算完整性 | 1963–1969 | [1993 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html)；[TechRpt 7879](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/7879.html)（`@phdthesis`，A−） |
| **Gustavo A. de Veciana** | 1993 | Ph.D.; *Design Issues in ATM Networks: Traffic Shaping and Congestion Control* | ATM 网络、流量整形、拥塞控制 | 1963–1969 | [1993 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html)；[TechRpt 8423](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/8423.html)（`@phdthesis`，A−） |
| **Anindo Banerjea** | 目录 1994；BibTeX 1995 | Ph.D.; *Fault Management for Realtime Networks* | 实时网络故障管理、可靠性 | 1965–1971（按1995元数据） | [1994 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)；[TechRpt 5880](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1995/5880.html)（`@phdthesis`，目录/元数据年份冲突，A−） |
| **John Henry Hartman** | 目录 1994；BibTeX 1995 | Ph.D.; *The Zebra Striped Network File System* | 条带化网络文件系统、分布式网络存储 | 1965–1971（按1995元数据） | [1994 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)；[TechRpt 5596](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1995/5596.html)（`@phdthesis`，目录/元数据年份冲突，A−） |

五条作者+完整题名均未在主文件命中。对 Banerjea 与 Hartman 保留目录年份和 BibTeX 年份双字段，不静默消除冲突；这些记录只证明博士论文与相应网络/认证方向，不推断 Bitcoin、Satoshi 或身份关联。

补充新增：

| 作者 | 年份 | 学位/完整题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Chen-Nee Chuah** | 2001 | Ph.D.; *A Scalable Framework for IP-Network Resource Provisioning Through Aggregation and Hierarchical Control* | IP 网络资源配置、聚合与分层控制 | 1971–1977 | [2001 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2001.html)；[TechRpt 5820](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2001/5820.html)（`@phdthesis`，A−） |
| **Bhaskaran Raman** | 2002 | Ph.D.; *An Architecture for Availability and Performance in Wide-Area Service Composition* | 广域服务组合、可用性与性能 | 1972–1978 | [2002 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2002.html)；[TechRpt 8178](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2002/8178.html)（`@phdthesis`，A−） |

两条作者+完整题名此前均未在主文件出现。Richard La 实为 1989 年 James Richard Larus 的误识别候选，Tina Wong 与 David Gibson 未找到可闭合的 Berkeley 官方博士记录，均不纳入。

## 377. UW、NYU、Caltech 与 MPI/Saarland 续审：严格新增 0 条

- **UW ResearchWorks**：未发现同时闭合 1990–2008 年份、完整作者/题名、明确 Ph.D./doctoral 属性、目标主题并通过主文件去重的新记录；现代候选多超窗或无法闭合字段。
- **NYU 官方论文库**：Walfish、Nicolosi、Jinyuan Li、Monrose、Waldman、Ninghui Li、Ivan、Karaul、Zhao 等均为既有记录；Baratloo 已由 NYU 官方 PDF/PhD 目录闭合为 1999 年 Ph.D. Thesis，正式题名为 *Metacomputing on Commodity Computers*；原待核题名排除。Totok 已由 NYU 官方目录确认 `Ph.D. Thesis`（2006），但作者+题名已在主文件，严格新增仍为 0 条。
- **CaltechTHESIS**：1990–2008 年度目录按作者、题名、年份、`Dissertation (Ph.D.)` 和官方 eprint 去重后新增 0 条；Master's thesis 已排除。
- **MPI-INF/Saarland**：Bender、Michel、Zimmer、Knapp 均已覆盖；MPI/IMPRS 研究关联不能替代博士授予机构，相关 `SCHOOL` 应记为 Universität des Saarlandes；严格新增 0 条。

上述结论不等于各机构全部历史资料不存在其他主题边界项，仅表示本轮没有满足全部严格字段门槛且未去重命中的正式新增。

## 378. Berkeley 2003–2004 官方目录与 TechRpts：4 条新增

本轮逐项核对 Berkeley EECS 年度博士目录和官方 TechRpts 页面，均明确提供 `@phdthesis`、作者、题名、Berkeley 学校和年份字段，并按完整作者+完整题名与主文件全文去重。年龄区间为机械启发式，不是出生事实。

| 作者 | 年份 | 学位/完整题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Zhuoqing Mao** | 2003 | Ph.D.; *Solving the Interdomain Routing Puzzle: Understanding Interdomain Routing Dynamics* | 跨域路由、网络系统动态 | 1973–1979 | [2003 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html)；[TechRpt 8220](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/8220.html)（`@phdthesis`，A−） |
| **Samuel R. Madden** | 2003 | Ph.D.; *The Design and Evaluationof a Query Processing Architecture for Sensor Networks* | 传感器网络、分布式查询处理 | 1973–1979 | [2003 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html)；[TechRpt 8217](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/8217.html)（`@phdthesis`，A−） |
| **Jason L. Hill** | 2003 | Ph.D.; *System Architecture for Wireless Sensor Networks* | 无线传感器网络系统架构 | 1973–1979 | [2003 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html)；[TechRpt 8253](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/8253.html)（`@phdthesis`，A−） |
| **Alec L. C. Woo** | 2004 | Ph.D.; *A Holistic Approach to Multihop Routing in Sensor Networks* | 多跳路由、传感器网络 | 1974–1980 | [2004 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html)；[TechRpt 8241](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2004/8241.html)（`@phdthesis`，A−） |

严格保留 Berkeley 官方题名中的 `Evaluationof` 拼写，不擅自改为 `Evaluation of`。四条属于网络系统/路由/传感器网络宽口径，不将其过度描述为密码学或系统安全，也不推断 Bitcoin、Satoshi 或身份关联。

## 379. MIT DSpace/OAI 终审：未收录 Ph.D. 新记录为 0

本轮直接核验 MIT OAI 的 Foner/Yenta、Balazinska、Emil Sit、Lasko 等记录，均已在主文件去重。Dryjanski（移动秘密共享）、Foley（RFID）、Katirai（隐私匿名化）和 Cliffer（分布式信息流）由官方 OAI 明确标为 M.Eng./S.M.，不是 Ph.D.，因此排除。MIT 本轮严格新增 **0 条**；不以主题相关性或外部索引替代官方学位字段。

## 380. Cambridge 官方 finished-PhD 索引：Euan Harris（2008）新增

Cambridge 官方 finished-PhD 索引提供作者、完整题名和提交日期：**Euan Harris**，*Rate limiting in an event-driven BGP speaker*，提交日期 **2008-01-31**。[Cambridge 官方索引](https://www.cl.cam.ac.uk/lists/phd/#edh22)

该条目属于 BGP 网络协议/网络系统方向，落在 1990–2008 窗口且此前未在主文件或工作区报告按作者+完整题名命中。Cambridge 索引以 `submitted` 日期为准，但未在本轮取得独立官方学位授予字段，故证据等级为 **B**，不把 Cambridge 索引字段升级为 A；年龄启发式区间按 2008 年为 **1978–1984**。Oxford ORA 本轮严格新增 0 条。

ETH TIK/Research Collection 本轮继续核验的 Caronni、Mischke、Kuhn、Hausheer、Schmid、Parissidis、Albrecht、Baumann、Gerke、Moscibroda、Dübendorfer、Wagner、Keller、Camenisch、Cachin、Wattenhofer、Weiler、Rennhard、Langheinrich、Beerliová-Trubiniová、Hirt、Sjödin 等均已覆盖；ETH 严格新增 0 条。

## 381. MIT 未决候选与 Saarland 最新续审：严格新增 0 条

- **MIT DSpace/OAI**：本轮复核发现 `Mostly-static decentralized information flow control`（Andrew C. Myers，1999，Ph.D.）、`Integrity and access control in untrusted content distribution networks`（Kevin E. Fu，2005，Ph.D.）与 `Interoperable internet-scale security framework for RFID networks`（Tingting Mao，2008，Ph.D.）的官方字段已经闭合；三条均已在主文件既有章节中，故不是当前新增。`User authentication...` 也已作为 Michael Kaminsky（2004）收录。其余 `Low power ad-hoc...`、`Distributed control of coded networks`、`Secure Computation in Decentralized Systems`、`Decentralized information flow control for databases` 等候选仍不满足作者/年份/明确 Ph.D. 的同时闭合；不以主题相关性或外部摘要补写博士属性，当前严格新增 0 条。
- **Saarland Universaar/SULB**：Zimmer、Bender、Michel、Steiner 等均已在主文件；Parreira 为 2009 超窗；`Semantic search and composition in unstructured peer-to-peer networks` 已由官方记录闭合为 Xiaoqi Cao、2015 年博士论文，但超出窗口；严格新增 0 条。

MPI-INF/IMPRS-CS 研究关联仍不能替代博士授予机构；相关正式学位应以 Universität des Saarlandes 字段为准。

MIT DSpace/OAI 本轮复核的 Andrew C. Myers、Kevin E. Fu、Roberto De Prisco、Stephen Andrew McCamant、Maxwell N. Krohn、Stanisław Jarecki、Tingting Mao 等均为主文件已有记录；其余命中为硕士/非博士、超窗或缺官方四字段。MIT 严格新增仍为 0 条。第398节的 Peserico、Gilbert、Brzezinski 是历史轮次已整合记录，不得在本轮重复计数。

## 2026-12-22. Saarland Universaar/SULB 与 MPI-INF 继续审计：新增或空白

本次继续针对 Saarland Universaar/SULB 与 MPI-INF 官方来源，范围为 1990–2008，严格要求完整作者、完整题名、年份、明确博士字段及安全/隐私/分布式/P2P主题，并按规范化作者+完整题名扫描本主文件和工作区报告全文去重。

- **Saarland Universaar/SULB：新增 0 条。** `Semantic Search and Composition in Unstructured Peer-to-Peer Networks` 已闭合为 Xiaoqi Cao、2015 年博士论文，但超出1990–2008窗口；此前因验证拦截形成的未决状态撤销。Zimmer、Bender、Michel及既有安全博士记录已去重。
- **MPI-INF/IMPRS-CS：新增 0 条。** [官方博士索引](https://www.mpi-inf.mpg.de/de/publications/imprs-cs/imprs-cs-publications/phd-thesis/)未产生主文件去重后仍符合全部字段的新记录。`SCHOOL=Universität des Saarlandes` 的记录归 Saarland University；MPI-INF研究/培养关联不等于博士授予机构。

**本次严格返回：新增 0 条；SULB Semantic Search 候选已闭合但为2015年超窗，MPI-INF仍仅保留授予机构边界说明。** 该结果是相对主文件的增量审计，不声称两个官方库的 1990–2008 全集已数学意义穷尽。

## 383. Cambridge 官方 finished-PhD 索引：J Matthew S Doar（1993）新增

Cambridge 官方 finished-PhD 索引以 `submitted` 日期记录 **J Matthew S Doar**，*Multicast In The Asynchronous Transfer Mode Environment*，提交日期 **1993-05-27**；官方锚点为 [Cambridge finished-PhD index #jmsd1](https://www.cl.cam.ac.uk/lists/phd/#jmsd1)。该条目涉及 ATM 环境中的组播与网络协议，落在 1990–2008 窗口，且按作者+完整题名与主文件及工作区报告全文去重后未命中。Cambridge 索引未提供独立授予学位字段，故证据等级为 **B**；年龄启发式区间按 1993 年为 **1963–1969**，不表示实际出生数据。

## 382. ETH TIK 官方 PhD Thesis：Thomas Haas（2003）新增

ETH TIK 官方 publication record 直接列出 **Thomas Haas**、*Service Deployment in Programmable Networks*、年份 **2003**、`Type: PhD Thesis` 与 ETH Zürich/TIK 学校信息：[ETH TIK publication 1989](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=1989)。相关 ETH Research Collection 全文可见：[ETH thesis PDF](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/98259/eth-26799-01.pdf?sequence=1&isAllowed=y)。

该记录此前未在主文件按作者+完整题名命中，纳入 1990–2008 名单；方向为可编程网络中的服务部署、网络系统/分布式系统邻接，不将其描述为密码学或隐私专论。年龄启发式区间按 2003 年为 **1973–1979**；证据等级 **A**。

补充更正：Stanford SearchWorks 的 *Application-Driven Design of Distributed Smart Camera Networks* 目前仅确认题名与馆藏 URL；作者、年份、Ph.D./类型及时间窗尚未由 Stanford 官方字段闭合。此前将其写作 Stephan Hengstler、2009 博士并据此排除的线索撤回，不应作为官方排除依据；该项恢复为待核，而非已确认超窗项。

## 384. Berkeley 2001–2007 官方目录与 TechRpts：12 条新增

本轮再次逐项读取 Berkeley EECS 年度博士目录及官方 TechRpts 页面；以下记录均由年度目录、`@phdthesis`、作者/完整题名/年份/学校字段闭合，并按作者+完整题名与主文件全文去重。年龄区间为机械启发式，不是实际出生数据。研究方向按题名和官方记录描述，网络系统邻接项不擅自升级为密码学或安全专论。

| 作者 | 年份 | 学位/完整题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Sandeep Pradhan** | 2001 | Ph.D.; *Distributed Source Coding Using Syndromes (DISCUS)* | 分布式编码、网络通信 | 1971–1977 | [2001 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2001.html)；[TechRpt 8131](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2001/8131.html)（`@phdthesis`，A−） |
| **Ye Xia** | 2003 | Ph.D.; *Design and Analysis of Modern Network Transport Protocol* | 网络传输协议 | 1973–1979 | [2003 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html)；[TechRpt 8214](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/8214.html)（`@phdthesis`，A−） |
| **Farinaz Koushanfar** | 2005 | Ph.D.; *Ensuring Data Integrity in Sensor-Based Networked Systems* | 传感器网络数据完整性、安全邻接 | 1975–1981 | [2005 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html)；[TechRpt 8309](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/8309.html)（`@phdthesis`，A−） |
| **Rahul C. Shah** | 2005 | Ph.D.; *Distributed Algorithms to Maximize the Lifetime of Wireless Sensor Networks* | 分布式无线传感器网络 | 1975–1981 | [2005 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html)；[TechRpt 8326](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/8326.html)（`@phdthesis`，A−） |
| **Sinem Coleri Ergen** | 2005 | Ph.D.; *Wireless Sensor Networks: Energy Efficiency, Delay Guarantee and Fault Tolerance* | 无线传感器网络、容错 | 1975–1981 | [2005 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html)；[TechRpt 8296](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/8296.html)（`@phdthesis`，A−） |
| **Dennis Michael Geels** | 2006 | Ph.D.; *Replay Debugging for Distributed Applications* | 分布式应用、调试与可靠性 | 1976–1982 | [2006 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html)；[TechRpt EECS-2006-163](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-163.html)（`@phdthesis`，A−） |
| **Boon Thau Loo** | 2006 | Ph.D.; *The Design and Implementation of Declarative Networks* | 声明式网络、可编程网络系统 | 1976–1982 | [2006 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html)；[TechRpt EECS-2006-177](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-177.html)（`@phdthesis`，A−） |
| **Karthik Kalambur Lakshminarayanan** | 2007 | Ph.D.; *Design of a Resilient and Customizable Routing Architecture* | 鲁棒路由架构 | 1977–1983 | [2007 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[TechRpt EECS-2007-30](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-30.html)（`@phdthesis`，A−） |
| **Matthew Chapman Caesar** | 2007 | Ph.D.; *Identity-based routing* | 身份路由、网络系统 | 1977–1983 | [2007 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[TechRpt EECS-2007-114](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-114.html)（`@phdthesis`，A−） |
| **Jana Van Greunen** | 2007 | Ph.D.; *SNSP: a Distributed Operating System for Sensor Networks* | 分布式传感器网络操作系统 | 1977–1983 | [2007 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[TechRpt EECS-2007-158](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-158.html)（`@phdthesis`，A−） |
| **Ka-Ping Yee** | 2007 | Ph.D.; *Building Reliable Voting Machine Software* | 投票系统软件可靠性与安全邻接 | 1977–1983 | [2007 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[TechRpt EECS-2007-167](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-167.html)（`@phdthesis`，A−） |
| **Hoe Teck Wee** | 2007 | Ph.D.; *Black-Box Complexity of Encryption and Commitment* | 加密、承诺与密码复杂性 | 1977–1983 | [2007 Berkeley目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html)；[TechRpt EECS-2007-144](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-144.html)（`@phdthesis`，A−） |

以上 12 条均为主文件此前未命中的正式 Berkeley 博士记录；已排除已收录项及仅属硬件、通信电路、存储或其他非目标方向的宽泛候选。

更正：Berkeley 1990–1999 报告中的 31 行不能直接等同于 31 条新增；规范化作者名+完整题名去重发现其中 6 条已在主文件（Baker、Steven McCanne/Steven Ray McCanne、Paxson、Arpaci-Dusseau、Vahdat、Mainwaring），故该批严格新增为 25 条。

## 385. Berkeley EECS 1990–1999、2008 官方目录/TechRpts：严格 `@phdthesis` 去重续审

本轮聚焦 Berkeley 官方 1990–1999 年度 Ph.D. 目录及对应 TechRpts 页面，要求 BibTeX 明确为 `@phdthesis`，且作者、完整题名、Berkeley EECS 学校和年份字段齐全；按规范化作者+完整题名扫描全文后，原报告列出 31 条，但其中 **6 条已在主文件**（Mary Louise Gray Baker、Steven McCanne/主文件规范名 Steven Ray McCanne、Vern E. Paxson、Andrea Carol Arpaci-Dusseau、Mohammad A. Vahdat、Alan M. Mainwaring），故严格新增应修正为 **25 条**；报告表仍保留这 6 条以便审计，但不计入新增。完整表与逐条官方链接见工作区报告 [`berkeley-1990-1999-2008-strict-new-round.md`](../berkeley-1990-1999-2008-strict-new-round.md)。其中 4 条保留目录年份与 BibTeX `Year` 冲突，不静默改写：Dinesh Chandra Verma（1991/1992）、Mark P. Sullivan（1992/1993）、Amit Gupta（1995/1996）、Andrea Carol Arpaci-Dusseau（1998/1999）；其中 Arpaci-Dusseau 同时属于上述 6 条重复项，因此本次实际新增中的年份冲突为 3 条。逐条报告目前提供作者、完整题名、方向及官方目录/TechRpts链接；年龄区间应按目录年份机械计算为 `year−30` 至 `year−24`，证据为年度目录 + `@phdthesis` TechRpts（A−），均非出生事实。2008 记录此前已在主文件第353节纳入 Avestimehr 与 Fonseca 2 条；本节的后续复核增量为 0 条，不能表述为 Berkeley 2008 历史新增为 0。

## 397. Cambridge 官方 finished-PhD 索引：Susan E Thompson（1990）新增

Cambridge 官方索引以 `submitted` 日期记录 **Susan E Thompson**，*A storage service for structured data*，提交日期 **1990-11-01**；官方锚点为 [Cambridge finished-PhD index #set11](https://www.cl.cam.ac.uk/lists/phd/#set11)。该条目按分布式/网络存储系统邻接纳入，落在 1990–2008 窗口，且按作者+完整题名与主文件及工作区报告全文去重后未命中。Cambridge 索引未提供独立授予学位字段，证据等级 **B**；年龄启发式区间按 1990 年为 **1960–1966**，不表示实际出生数据。

## 386. ETH TIK 官方 PhD Thesis：Vincent Lenders（2006）新增

ETH TIK 官方记录直接列出 **Vincent Lenders**、*Field-based Routing and its Application to Wireless Ad Hoc Networks*、`Type: PhD Thesis`、年份 **2006** 与 `School: ETH Zurich`：[ETH TIK publication 3051](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3051)。全文可由 [ETH Research Collection PDF](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/149538/eth-29102-01.pdf?sequence=1&isAllowed=y) 交叉核验。该记录此前未在主文件按作者+完整题名命中，方向为无线 Ad Hoc 网络中的场路由与网络系统；年龄启发式区间按 2006 年为 **1976–1982**，证据等级 **A**。

## 387. Stanford、Cambridge 续审与边界项：无可升级新增

- **Stanford SearchWorks**：*Application-driven design of distributed smart camera networks* 仍仅有题名与馆藏 URL，作者、年份和 Ph.D. 属性未由官方字段同时闭合，保留待核；Chen Wu（2011）和 Zixuan Wang（2014）已确认但超出窗口。Stanford 本轮严格新增 0 条。
- **Cambridge finished-PhD 索引**：本轮复筛的网络/分布式/安全/P2P 命中均已在主文件或报告中，Steven P. Wilcox 的异步电路综合题名不足以证明目标方向，故 Cambridge 续审新增 0 条。

上述审计不改变已纳入的 Cambridge B 级记录，也不把馆藏记录、外部交叉资料或主题相似性升级为博士授予证据。

## 388. Berkeley 2008 与 Stanford 待核终审：已纳入2条，后续复核增量为0

Berkeley 2008 年度目录与 TechRpts `@phdthesis` 逐项核验后，Avestimehr 与 Fonseca 已在第353节作为 **2条新增博士记录**写入主文件；因此 Berkeley 2008 批次的历史新增数应记为 **2条**，而本轮在第353节之后的后续复核增量为 **0条**。PIER/P2P 查询处理、隐私保护连接、P2P 视频分发、传感器网络攻击与防御等其余命中均已在主文件中去重。

Stanford SearchWorks 的 *Application-driven design of distributed smart camera networks*（7950625）官方页面仍被 Imperva/TSPD challenge 拦截，无法直接读取原始 MARC/JSON/XML 字段。外部 Mathematics Genealogy 交叉记录显示 Stephan Hengstler、Stanford Ph.D.、2009，但按本项目口径不能用外部记录替代 Stanford 官方学位字段，因此该项仍保持待核；不能作“已确认超窗”的官方排除结论，也不纳入 1990–2008 主表。Chen Wu（2011）与 Zixuan Wang（2014）确认超窗，PeerMix 是 Data/Dataset，Kiwi 是 M.S.，均不纳入。Stanford 本轮严格新增 **0 条**。

## 389. ETH TIK 官方 PhD Thesis：3 条网络/分布式邻接新增

ETH TIK 续审按官方 `PhD Thesis` 类型、作者/完整题名/年份字段及主文件作者+完整题名去重，确认以下三条此前未收录。它们是网络/协议、容错分布式和 IP 服务邻接记录，不应被描述为密码学或 P2P 专论；年龄区间为机械启发式，不是出生事实。

| 作者 | 年份 | 学位/完整题名 | 方向 | 年龄启发式区间 | 官方来源与证据 |
|---|---:|---|---|---:|---|
| **Thomas Plagemann** | 1995 | Ph.D.; *A Framework for Dynamic Protocol Configuration* | 动态协议配置、网络系统 | 1965–1971 | [ETH TIK publication 514](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=514)（`PhD Thesis`，A） |
| **Thomas Siegrist** | 1995 | Ph.D.; *Transparent Fault-Tolerance for Process Control Systems* | 过程控制系统、透明容错、分布式可靠性 | 1965–1971 | [ETH TIK publication 520](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=520)（`PhD Thesis`，A） |
| **Pascal Kurtansky** | 2007 | Ph.D.; *Prepaid Charging for IP Services* | IP 服务、网络计费协议 | 1977–1983 | [ETH TIK publication 3009](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3009)（`PhD Thesis`，A） |

三条作者+完整题名在该历史轮次均未在主文件命中，均落在 1990–2008 时间窗；后续复核已确认它们现已在本主文件第389节，因此不得在当前轮次再次计数。

ETH TIK 后续复查的 Entropy-Based Worm Detection、Interference-Aware Routing、Dynamics and Cooperation、Building Scalable and Robust Wireless Mesh Networks、Mastering Spam、PeerMart、A Generic Peer-to-Peer Architecture、Network Services on Service Extensible Routers、Locality, Scheduling, and Selfishness、Field-based Routing、Impact Analysis 等均已覆盖；本轮 ETH 严格新增 0 条。

## 390. MIT、Cornell、Saarland 与 MPI 续审：严格新增 0 条

- **MIT DSpace**：Whay Sing Lee（1999，*Mechanisms for efficient, protected messaging*）和 Roberto De Prisco（2000，*On building blocks for distributed systems*）均已在主文件，不能重复新增；其他候选缺官方完整 Ph.D. 字段，严格新增 0 条。
- **Cornell eCommons**：*Herbivore* 已确认为 technical report；Machanavajjhala、Crainiceanu 已由外部官方履历/博士书目与 Cornell仓储交叉升级为 B+（正式博士年分别2008、2005，Cornell页面仍缺独立 Ph.D. 字段）；Vishnumurthy仍只有 dissertation/thesis 类型，缺独立 Ph.D./degree 字段，继续待核。
- **Saarland/Universaar/SULB 与 MPI-INF**：严格新增均为 0。*Semantic Search and Composition in Unstructured Peer-to-Peer Networks* 已闭合为 Xiaoqi Cao、2015 年 doctoralThesis，但超出1990–2008窗口，排除；MPI 相关记录的 `SCHOOL` 为 Universität des Saarlandes，不能改写为 MPI 授予博士。

NYU 与 UW ResearchWorks 本轮官方续审均严格新增 0 条：NYU 既有记录均重复，Baratloo 的 NYU 官方 PDF/目录已闭合为 1999 年 Ph.D. Thesis，题名为 *Metacomputing on Commodity Computers*；旧候选题名不再使用。Totok 已由 NYU 官方目录确认 `Ph.D. Thesis`（2006），但不构成新增；Chow 已由官方PDF确认 Ph.D. 属性但为2010年、超窗；UW 的 Goshi 重复，Isdal 超窗，其余匿名/保密等候选缺闭合字段。Cambridge 窄查报告中的严格新增均已写入主文件，未发现漏写；边界项不升级。

Berkeley 1990–1999 明细报告的表格本身暂未逐行列出年龄与证据列；因此主文件只保留已核验的总体规则：年龄区间按目录年份机械计算为 `year−30` 至 `year−24`，证据为 Berkeley 年度目录 + 官方 TechRpts `@phdthesis`（A−）。源报告四处目录/BibTeX 年份冲突均保留，其中 Arpaci-Dusseau 已按规范化去重排除，故 25 条实际新增中呈现 3 处冲突。为补足主文件字段，25 条逐条明细（作者、年份字段、题名、方向、年龄启发式区间、A−证据及官方目录/TechRpts链接）如下：

| 作者 | 年份字段（目录 / BibTeX） | 题名 | 方向 | 年龄启发式区间 | 证据 |
|---|---|---|---|---|---|
| John E. Bell | 1990 / 1990 | *A Case Study of ad hoc Query Interfaces to Databases* | 数据库查询接口 | 1960–1966 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html)；[TechRpts 8410](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1990/8410.html) |
| Shau M. Lun | 1990 / 1990 | *Computer-Aided Design of Communication Networks for Distribution Automation* | 通信网络设计 | 1960–1966 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html)；[TechRpts 7789](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1990/7789.html) |
| Rajiv Ramaswami | 1990 / 1990 | *Issues in Multiwavelength Optical Network Design* | 光网络/网络设计 | 1960–1966 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html)；[TechRpts 7767](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1990/7767.html) |
| Scott A. Jordan | 1990 / 1990 | *Resource Allocation in Multiple Service, Multiple Resource Communication Networks* | 通信网络资源分配 | 1960–1966 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1990.html)；[TechRpts 7783](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1990/7783.html) |
| Omid Razavi | 1991 / 1991 | *Cellular Data Communication Networks: Channel Assignment, Capacity and Routing* | 蜂窝数据网络、路由 | 1961–1967 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)；[TechRpts 8412](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1991/8412.html) |
| Dinesh Chandra Verma | 1991 / 1992 | *Guaranteed Performance Communication in High Speed Networks* | 高速网络通信 QoS | 1961–1967 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)；[TechRpts 6125](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/6125.html) |
| Gilbert C. Sih | 1991 / 1991 | *Multiprocessor Scheduling to Account for Interprocessor Communication* | 并行/通信调度 | 1961–1967 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1991.html)；[TechRpts 1729](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1991/1729.html) |
| Ramon Caceres | 1992 / 1992 | *Multiplexing Traffic at the Entrance to Wide-Area Networks* | 广域网络流量复用 | 1962–1968 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpts 6013](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/6013.html) |
| Mark P. Sullivan | 1992 / 1993 | *System Support for Software Fault Tolerance in Highly Available Database Management Systems* | 高可用数据库、容错 | 1962–1968 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpts 2268](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/2268.html) |
| Steven H. Low | 1992 / 1992 | *Traffic Management of ATM Networks: Service Provisioning, Routing, and Traffic Shaping* | ATM 网络路由与流量管理 | 1962–1968 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpts 7835](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/7835.html) |
| John R. Barry | 1992 / 1992 | *Wireless Communication Using Non-Directed Infrared Radiation* | 无线/红外通信 | 1962–1968 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1992.html)；[TechRpts 2229](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/2229.html) |
| Thorsten H. von Eicken | 1993 / 1993 | *Active Messages: An Efficient Communication Architecture for Multiprocessors* | 通信架构、并行系统 | 1963–1969 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html)；[TechRpts 7867](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/7867.html) |
| Michael K.-H. Wong | 1993 / 1993 | *Congestion Control and Traffic Modeling in Broadband Networks* | 宽带网络拥塞控制 | 1963–1969 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html)；[TechRpts 7869](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/7869.html) |
| Paul E. Haskell | 1993 / 1993 | *Flexibility in the Interactions Between High-Speed Networks and Communications Applications* | 高速网络与应用交互 | 1963–1969 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html)；[TechRpts 2455](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/2455.html) |
| Shih-Fu Chang | 1993 / 1993 | *Signal Processing for Multipoint Interactive Video in Broadband Packet Networks* | 分组网络、交互视频 | 1963–1969 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1993.html)；[TechRpts 8532](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/8532.html) |
| Andrea J. Goldsmith | 1994 / 1994 | *Design and Performance of High-Speed Communication Systems over Time-Varying Radio Channels* | 无线通信系统 | 1964–1970 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)；[TechRpts 2626](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1994/2626.html) |
| Nina A. Taft-Plotkin | 1994 / 1994 | *High-Speed Network Traffic: Characterization and Control* | 网络流量控制 | 1964–1970 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)；[TechRpts 7901](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1994/7901.html) |
| Colin J. Parris | 1994 / 1994 | *The Dynamic Management of Guaranteed-Performance Connections in Packet-Switched Integrated Services Networks* | 分组交换网络连接管理 | 1964–1970 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html)；[TechRpts 8425](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1994/8425.html) |
| Amit Gupta | 1995 / 1996 | *Multi-Party Real-time Communication in Computer Networks* | 多方实时网络通信 | 1965–1971 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1995.html)；[TechRpts 5358](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/5358.html) |
| John W. Byers | 1997 / 1997 | *Maximizing Throughput of Reliable Bulk Network Transmissions* | 可靠网络传输 | 1967–1973 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1997.html)；[TechRpts 8025](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1997/8025.html) |
| Jeffrey P. Sidell | 1997 / 1997 | *Pricing Policies and Query Processing in the Mariposa Agoric Distributed Database Management System* | 分布式数据库系统 | 1967–1973 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1997.html)；[TechRpts 8014](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1997/8014.html) |
| Wendy Heffner | 1998 / 1998 | *Protocol Scaling in Hard-State Approaches to Guaranteed Performance Multicast Communication* | 组播协议/网络性能 | 1968–1974 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html)；[TechRpts 8064](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1998/8064.html) |
| Mark Richard Stemm | 1999 / 1999 | *An Network Measurement Architecture for Adaptive Applications*（官方原题名） | 网络测量架构 | 1969–1975 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1999.html)；[TechRpts 5713](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1999/5713.html) |
| Randolph Y. Wang | 1999 / 1999 | *Improving the Input/Output Performance and Correctness of Network File Systems* | 网络文件系统 | 1969–1975 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1999.html)；[TechRpts 8494](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1999/8494.html) |
| Thomas R. Henderson | 1999 / 1999 | *Networking over Next-Generation Satellite Systems* | 卫星网络系统 | 1969–1975 | A−；[目录](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1999.html)；[TechRpts 8070](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1999/8070.html) |

注：4 处源记录年份冲突均保留；Andrea Carol Arpaci-Dusseau（1998/1999）因已在主文件而不进入本表，故本表实际呈现 3 处冲突。

Saarland 项补充核验：官方 Saarland Handle/DOI 及相关博士论文线索闭合 *Semantic search and composition in unstructured peer-to-peer networks* 为 **Xiaoqi Cao**，`publicationYear=2015`，博士论文/`doctoralThesis`，出版社为 Universität des Saarlandes；[官方 DOI](https://doi.org/10.22028/D291-25422)、[SULB handle](https://publikationen.sulb.uni-saarland.de/handle/20.500.11880/25478)。该记录明确超出本项目 **1990–2008** 时间窗，因此不纳入；不得因题名高度相关而改写为窗口内记录。SULB 原始 HTML/PDF 当前仍受 Anubis 403 阻断，且具体学位名称字段未稳定读取，不能反向补写为某种 Ph.D./Dr.-Ing。

## 391. Caltech、NYU 与 UW 官方库续审：严格新增 0 条

- **CaltechTHESIS**：1990–2008 年官方 `Dissertation (Ph.D.)` 记录按完整作者、题名、年份与主文件去重，重复项、Master’s/Engineer’s thesis、缺博士字段及宽泛网络项均排除；严格新增 0 条。
- **NYU**：严格新增 0 条；Totok 已由 NYU 官方目录确认 2006 年 `Ph.D. Thesis`，属于既有记录字段纠正；Chow 已由 NYU 官方PDF确认 Ph.D. 属性但正式年份为2010、超窗；Baratloo 已由 NYU 官方 PDF/目录闭合为1999 Ph.D.分布式系统记录，正式题名为 *Metacomputing on Commodity Computers*，旧候选题名已排除且非严格新增；这三组是状态/字段变化（其中 Chow 为超窗排除），Goshi 已重复，Social Overlay Networks 超窗。
- **UW ResearchWorks**：严格新增 0 条；Chouchang Yang 的 *Optimizable Design Schemes in Communication Systems for Providing Anonymity and Confidentiality* 已闭合为 2015 年 UW `Thesis (Ph.D.)`，但超窗排除；Agraj Gupta 的 *Essays on Regulations in Peer-To-Peer Markets* 已闭合为 2019 年 UW `Thesis (Ph.D.)`（2020-02-04为入库日期），同样超窗；Justin Goshi（2004）已重复。

MIT/Cornell/Stanford 复核仍未产生可升级新增：MIT 已闭合记录均已在主文件；Cornell 候选缺直接 Ph.D./degree 字段；Stanford 智能相机记录仍受官方 SearchWorks 反爬拦截，外部交叉资料不能替代官方字段。

## 392. ETH、Saarland、MPI、Cambridge 与美校未决项终审：严格新增 0 条

- **ETH TIK、Saarland/Universaar、MPI-INF、Cambridge**：本轮四库均严格新增 0 条。ETH 的 Plagemann、Siegrist、Kurtansky、Gerke、Hausheer、Parissidis 等均已在主文件；Saarland/MPI 既有安全博士记录均已去重；Cambridge 重新解析 1990–2008 窗口记录后，窄主题命中均已在主文件或报告中。
- **MIT、Stanford、Cornell、UW**：四库合计严格新增 0 条。MIT 未决实体仍缺完整作者/年份/明确 Ph.D. 同时闭合；Stanford 的 PeerMix、智能相机和 `Topics in systems reliability` 缺完整博士字段；Cornell 的 Machanavajjhala、Crainiceanu 为 B+ 字段升级，Ramasubramanian 为 B+（正式年2007，Cornell学位字段待核），Vishnumurthy仍只有 `dissertation or thesis`、缺独立 Ph.D. 字段；Balakrishnan博士属性已确认但正式日期2009-01超窗，Herbivore 是 technical report；UW 的 `Essays on Regulations`（Gupta，2019 Ph.D.）与 `Optimizable Design Schemes`（Yang，2015 Ph.D.）字段已闭合但均超窗；Goshi（2004）为主文件重复。

这些是严格增量结论，不声称各机构历史资料已数学意义上穷尽；所有边界项和官方字段缺口继续保留。

## 393. MIT DSpace/OAI：Michael Kaminsky（2004）新增

MIT 官方实体页与 OAI `GetRecord` 同时闭合作者、完整题名、年份及明确 `Thesis (Ph. D.)` 字段：**Michael Kaminsky**（2004），*User authentication and remote execution across administrative domains*。该论文涉及跨行政域用户认证与远程执行安全，落在 1990–2008 窗口，且按作者+完整题名全文去重后此前未在主文件命中。年龄启发式区间按 2004 年为 **1974–1980**，证据等级 **A**。[MIT实体页](https://dspace.mit.edu/entities/publication/fc75a492-7c93-4074-a521-6783620a08e6)；[MIT OAI GetRecord](https://dspace.mit.edu/server/oai/request?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai%3Adspace.mit.edu%3A1721.1%2F28722)

同轮 Myers 记录为重复；Stults 为 S.B./M.Eng.，Zhao、Schultz、Zyskind 超出时间窗，均不纳入。

## 394. MIT DSpace/OAI：Ajay A. Deshpande（2008）新增

MIT 官方详情页与 OAI 记录明确给出作者、完整题名、2008 年及 `Thesis (Ph. D.)`：**Ajay A. Deshpande**（2008），*Coverage problems in mobile sensing*。摘要涉及移动传感/传感器网络中的覆盖问题与跨网络协调，属于分布式传感器网络系统方向；按作者+完整题名与主文件全文去重后此前未命中。年龄启发式区间按 2008 年为 **1978–1984**，证据等级 **A**。[MIT DSpace 记录（handle 1721.1/46485）](https://dspace.mit.edu/handle/1721.1/46485)；[MIT DSpace](https://dspace.mit.edu/)

同轮 Minkyu Kim、Ji Li、Robert E. Beverly 均为主文件已有记录；You Zhou 为 M.Eng.，不纳入。

Cornell eCommons 后续 degree/扉页续审仍严格新增 0 条。Venugopalan Ramasubramanian 的 *Cost-Aware Resource Management for Decentralized Internet Services*：Cornell eCommons 闭合作者、题名、分布式主题及仓储日期 2006-08-31，但页面仍仅标 `dc.type=dissertation or thesis`；Mathematics Genealogy 明确给出 `Ph.D. Cornell University 2007`，DBLP thesis 记录交叉支持。因此其博士属性/年份可升级为 **Ph.D., Cornell, 2007（B+，外部学位档案+官方仓储交叉）**，但 Cornell 官方扉页/degree 字段仍待核；正式论文年份与仓储日期差异保留。该记录已在主文件，不是新增，也不按 2006 仓储日期静默计入窗口。

Oxford ORA、Exeter ORE 与 Cambridge 官方索引本轮续审均严格新增 0 条：Oxford 命中项已覆盖或缺同页完整博士字段；Exeter 无记录同时闭合作者、题名、1990–2008 年份和博士字段；Cambridge 的 Doar、Susan E Thompson、Euan Harris 等已登记，其他边界题名不足以升级为安全/信任/P2P记录。

截至本段所述阶段，MIT DSpace 续审的严格新增为 Ajay A. Deshpande（2008）1 条；后续章节又整合了 Adam McLendon Eames（2005）、David Paul Woodruff（2007）及第398节的3条2007记录，因此不能把“1条”当作当前 MIT 累计总计。McCamant、George J. Lee、Todd P. Coleman、Constantine Kleomenis Christakos 记录均已在主文件中。Cornell 的 Ramasubramanian 已由 Mathematics Genealogy 明确闭合为 Cornell Ph.D. 2007，但 Cornell 官方扉页/degree 字段仍待核；其余候选仍因仅有 `dissertation or thesis`、缺独立 Ph.D./degree 字段而待核，不升级。Vishnumurthy 与 Paul Francis 的 *On The Difficulty of Finding the Nearest Peer in P2P Systems* 官方类型为 `technical report`，明确排除博士记录；Haridasan 的 live-streaming 记录虽为 `dissertation or thesis`，仍缺 Ph.D. 字段且仅属分布式流媒体邻接，不升级。

## 395. MIT DSpace：Adam McLendon Eames（2005）新增

MIT DSpace 官方记录闭合 **Adam McLendon Eames**、2005 年、明确博士论文字段及完整题名 *Enabling path planning and threat avoidance with wireless sensor networks*；方向为无线传感器网络中的路径规划与威胁规避，属于分布式传感器网络/系统安全邻接。按作者+完整题名与主文件全文去重后未命中。年龄启发式区间按 2005 年为 **1975–1981**；证据等级 **A**。[MIT DSpace 记录](https://dspace.mit.edu/handle/1721.1/33277)

同轮重新命中的 Susan Hohenberger、Stephen Andrew McCamant 与 Tingting Mao 均已在主文件；其余作者/年份字段不足的 privacy、sensor localization、AES 候选不升级。

## 396. MIT DSpace/OAI：David Paul Woodruff（2007）新增

MIT 官方详情页闭合 **David Paul Woodruff**、2007 年、`Thesis (Ph. D.)` 与完整题名 *Efficient and private distance approximation in the communication and streaming models*；方向为通信/流模型中的隐私保护与距离近似，属于隐私、通信复杂性和分布式计算交叉主题。按规范化作者+完整题名与主文件及工作区报告去重后未命中。年龄启发式区间按 2007 年为 **1977–1983**；证据等级 **A**。[MIT DSpace 记录（handle 1721.1/42243）](https://dspace.mit.edu/handle/1721.1/42243)

同轮 Varshavskaya、Srinivas、Goodman 均为重复；Choudary、Moy 缺官方明确 Ph.D. 字段，不纳入。

## 398. MIT DSpace/OAI：3 条 2007 年博士记录（历史轮次新增，当前复核重复）

MIT 官方详情页均直接闭合作者、完整题名、2007 年及 `Thesis (Ph. D.)`；按当时报告所覆盖的主文件快照去重后未命中，故作为历史轮次的 3 条新增记录写入；相对于当前主文件则均已在本节出现，当前复核应记为重复。后续复核不得再重复计数：

- **Enoch Peserico (Peserico Stecchini Negri de Salvi)**，*Huge networks, tiny faulty nodes*；方向为大规模网络与故障节点/可靠性边界，年龄启发式区间 **1977–1983**，证据等级 **A**。[MIT记录](https://dspace.mit.edu/handle/1721.1/40506?show=full)
- **Seth Gilbert**，*Virtual infrastructure for wireless ad hoc networks*；方向为无线 Ad Hoc 网络虚拟基础设施，年龄启发式区间 **1977–1983**，证据等级 **A**。[MIT记录](https://dspace.mit.edu/handle/1721.1/42228?show=full)
- **Andrew Brzezinski**，*Scheduling algorithms for throughput maximization in data networks*；方向为数据网络调度与吞吐优化，年龄启发式区间 **1977–1983**，证据等级 **A**。[MIT记录](https://dspace.mit.edu/handle/1721.1/40493?show=full)

这些记录按网络可靠性、无线 Ad Hoc 基础设施及数据网络系统纳入；不把网络调度或一般网络系统擅自升级为密码学或专门安全论文。第398节的3条是历史轮次新增，不应与后续重复审计相加。本节历史轮次新增 **3条**；相对当前主文件的实际增量为 **0条**；三条均已纳入主文件，后续审计不得重复计数。来源报告：[MIT continuation-7](../mit-dspace-oai-1990-2008-security-privacy-p2p-continuation-7.md)。

Cornell eCommons 末轮 entity/full 复核仍严格新增 0 条。Ramasubramanian 的 Cornell 仓储记录日期为 2006-08-31，但官方页面仅给 `dc.type=dissertation or thesis`；外部 Mathematics Genealogy 明确给出 `Ph.D. Cornell University 2007`，DBLP thesis 记录交叉支持。因此其博士属性升级为 B+（正式论文/学位年按2007，Cornell扉页字段仍待核），不计入严格新增。Machanavajjhala 与 Crainiceanu 已完成 B+ 字段升级；Vishnumurthy仍保持待核。

CaltechTHESIS、Saarland/Universaar/SULB、MPI-INF 本轮也均严格新增 0 条。ETH TIK 的本轮“0”是相对于已整合记录而言；Thomas Haas（2003）此前已作为第 382 节新增，不应被后续空白审计覆盖或删除。

终审去重更正：Thomas Plagemann（1995）、Thomas Siegrist（1995）、Pascal Kurtansky（2007）已分别存在于主文件第 389 节；Oxford 的 Adedayo Adetoye、S. Drape、S. Nakrani、J. de Hoog、V. Barany、Catherine Dolbear 也已存在于既有 Oxford 表。因此本轮 ETH 所谓 3 条、Oxford 所谓 6 条均是重复核验，不构成新增长；不得按 9 条再次计数。

UW 末轮 REST 复核补充：Agraj Gupta 的 *Essays on Regulations in Peer-To-Peer Markets* 官方字段为 Ph.D.、2019，`dc.date.issued=2020-02-04`，明确超出时间窗；Hui-Yun Li/Chouchang Yang 的匿名与保密设计记录为 2015 Ph.D.，亦超窗。两条均已由 UW REST/full/PDF 官方来源闭合，不再是字段空白。Goshi（2004）字段闭合但主文件重复。Stanford PeerMix 的官方 MODS 记录闭合为 Robert McGrew（2002），但类型为 Dataset/Data sets、无 Ph.D.，不纳入。

边界终审补充：Cornell 的 **Krzysztof Jan Ostrowski**（2008，*Live Distributed Objects*）现可由 Cornell CS 官方个人页明确闭合为 `Ph.D. in Computer Science (2008), Cornell University`，并由其官方 dissertation 页面交叉支持；该记录已在主文件待核章节出现，因此本轮是**既有记录的学位字段升级，不是新增**。其论文扉页仍未从官方 bitstream 稳定读取。Mahesh Balakrishnan（eCommons记录日期 2008-09-10，*Reliable Communication for Datacenters*）的 Cornell CS 官方个人主页现明确将该论文标为 `PhD Thesis at Cornell University`，时间为 January 2009；因此博士属性已确认，正式 PhD/thesis 日期为 **2009-01**，eCommons 的 2008-09-10 仅为存档日期；两种日期字段并列保留，按正式日期规则属超窗。该记录已在主文件待核章节出现，不是新增。ETH 的 *Interference-Aware Routing in Wireless Multihop Networks*、Oxford 的 *Formal Verification of a Clock Synchronization Method...* 与 *Effective partitioning of RDF data...* 已按官方字段/主文件去重；Exeter 的 Jonathan Mwaura 现已确认 2011 PhD thesis，但超窗，不再列为待核。未将题名命中或机构关联升级为窗口内博士记录。

增量口径再确认：Thomas Plagemann、Thomas Siegrist、Pascal Kurtansky 已在主文件第389节；Oxford 的 Adetoye 已在第336节。因此后续报告将这4条重新称为“新增”属于历史轮次/版本差异，不能再次写入或计数；当前主文件相对于这些既有条目的实际增量为0。

附录：本轮指定院校最终边界审计（不使用新的顶级章节号）

本附录覆盖并取代前文旧章节中未标注“历史快照”的新增数与待核状态；前文数字只保留审计轨迹，不得作为当前净增量。

- **MIT、Stanford、Berkeley、Cornell、NYU、UW、ETH、Saarland/MPI-INF、Caltech、Exeter**：按官方作者/完整题名/1990–2008年份/明确博士字段及主文件全文去重，本轮严格新增均为 0。Exeter Mwaura现已官方闭合为2011 PhD thesis，但超窗；Saarland Cao（2015）与Parreira（2009）同样超窗，MPI-INF无授予博士新增。MIT EECS OAI collection `com_1721.1_7813` 的完整官方批量扫描（security/privacy/distributed/P2P 关键词复核）亦未发现未收录的窗口内 Ph.D.候选；Berkeley EECS 2008 后续复核增量为 0（Avestimehr、Fonseca 的历史新增 2 条不得重复计数）；1990–1999 批次历史严格新增为 25 条，后续复核增量为 0，不能将其写成“新增 0”。MIT 本轮发现 **Michael Kaminsky（2004）** 的官方 Ph.D. 记录已闭合且在主文件第393节，属于既有记录，不是本轮新增；Stanford 7950625仍是官方字段空白。**Cambridge需拆分口径**：直接安全/密码/访问控制候选 Choi、Li Gong、Eyers 均已在主文件；但宽口径目录级分布式/系统/网络批次曾列73条，其中至少部分（如 Guanxing Li、Ian Benson、Cosmos Nicolaou、Mian Wei、Raphael Yahalom、Karen L Wrench、Feng Huang、Noha Adly、Eiko Yoneki、David Spence、Marco Palomino-Zuniga）已在主文件；随后对该历史报告73行逐条按规范化作者+完整题名复核，确认 **73/73均已收录，真正未收录为0**，不能把历史73条总数当作当前增量。严格窄主题本轮新增仍为0。Cambridge finished-PhD 官方索引复核（约862–872条、主题初筛及全工作区去重）仍为空白；边界题名不因相似性升级为安全/P2P博士记录。**Oxford 既有候选字段升级 1 条：Lau, Y（1991）**，其 ORA 页面直接给出 `PhD thesis`、`DPhil` 与 `Level of award: Doctoral`；这是字段升级、不是当前净新增。MIT 的 Peserico、Gilbert、Brzezinski 是第398节历史轮次记录；Mao、Fu、Myers、Kaminsky、Latanya Sweeney（2001，*Computational Disclosure Control*）等也已在主文件，均不得重复计数。Sweeney 的 MIT OAI 记录已明确给出 `Thesis (Ph. D.)` 与论文年份 2001；2005-08-23 是入库日期，不改变其既有记录状态。
- **Caltech**：1993本地年度副本缺失已区分为归档空白；官方年度索引已核验，Boden、Mouchtaris、Ko均已收录。Boden仅为分布式/并行系统邻接，不能表述为网络安全证据。
- **Cornell**：Machanavajjhala（Ashwin Kumar VenkataNaga）的正式博士年为 **2008**；DBLP `phd/us/Machanavajjhala08` 与 Duke本人CV交叉支持，Cornell eCommons 条目日期为 2008-07-31、类型仅 `dissertation or thesis`，证据等级 **B+**；Crainiceanu（Ciprian M.）正式 University of Washington Statistics Ph.D. 年为 **2005**，Cornell仓储日期为2006-02-08，证据等级 **B+**。两者均为既有字段升级，不是新增；Vishnumurthy仍缺可唯一对应的官方博士字段，继续待核。Ostrowski 的 Cornell CS 官方主页已确认 `Ph.D. in Computer Science (2008)`，属于既有记录字段升级；Balakrishnan 的官方主页将论文日期标为 January 2009，eCommons 2008-09-10仅作存档/文件日期，按正式日期规则超窗。Ramasubramanian（Ph.D. Cornell 2007，B+；Cornell扉页字段待核）、Machanavajjhala 的 Cornell eCommons `/full` 页面已官方闭合作者、完整题名、2008-07-31日期及隐私/访问控制摘要，但 `dc.type` 仍仅为宽泛 `dissertation or thesis`；DBLP 与 Duke本人CV将正式博士年闭合为 **2008**（学位授予机构字段需与仓储机构分开记录），但 Cornell页面自身仍缺独立 Ph.D. 字段，故保持 B+/官方扉页待核；Vishnumurthy、Securing Ad Hoc Networks、P2P pollution、gossip membership、group re-keying 等同样不能把宽泛类型当博士。Crainiceanu字段升级仍以USNA履历交叉为B+。本轮 Cornell 严格新增 **0 条**。
- **Stanford**：SearchWorks 7950625 智能相机记录可确认题名；Semantic Scholar交叉记录将作者关联为 Stephan Hengstler 与 Hamid Aghajan，但页面及 `.json/catalog` 替代请求均受 Bot Manager/Request Rejected 拦截，尚未取得 Stanford SDR/PURL直接文件、druid标识或完整学位元数据，因此仍无法严格闭合作者、年份与 Ph.D. 字段，外部记录不替代官方证据。图像认证、软件安全信息流跟踪等候选同样不产生窗口内新增；外部 Genealogy/Semantic Scholar不能替代 Stanford 官方记录。Stanford PURL/MODS 已直接闭合 Arnab Roy 的 *Formal proofs of cryptographic security of network protocols*，博士字段为 2010（MODS 编目 publication date 为 2009，保留冲突），Sam Bit Kim 的 *Pseudorandom functions with new properties from hard lattice problems*（2021），以及 Yao-Chung Lin 的 *Image authentication using distributed source coding*（Ph.D.年 2011，MODS dateIssued 2010）、Michael Dalton 的 *The design and implementation of dynamic information flow tracking systems for software security*（Ph.D.年 2010，MODS dateIssued 2009）和 Hart William Montgomery 的 *Pseudorandom functions with new properties*（2014）。这些记录的正式博士年份均超出 1990–2008 窗口；目录/出版年份差异单独保留，不按较早的 dateIssued 年份倒推为窗口内博士。本轮 Stanford 新增 **0 条**；其余智能相机等候选仍未形成官方四字段闭合记录。
- **NYU**：Totok 已由官方目录确认为 2006 `Ph.D. Thesis`，属于既有记录字段纠正；Chow 的 Ph.D. 已确认但为 2010 超窗，不纳入1990–2008。Baratloo 的 NYU 官方 PhD 目录/PDF 实际闭合为 **1999、Ph.D. Thesis、*Metacomputing on Commodity Computers***，并已按分布式系统子类正式收录；这与原待核题名 *Mechanisms for Just-in-Time Allocation of Resources to Adaptive Parallel Programs* 不一致，故原候选题名排除。官方摘要涉及 networked commodity computers、adaptive distributed parallel execution 和资源调度；按本项目分布式系统范围应正式收录为字段升级记录：作者、年份、学位、完整题名均由 NYU 官方 PDF 首页闭合，证据等级 A；方向为 metacomputing/网络工作站上的分布式并行系统、动态资源分配与自适应执行。它不是安全/隐私/密码学或技术性P2P论文，故计入“分布式系统”子类，不计入狭义安全新增。
- **Oxford / Exeter 边界**：Roscoe, A / Kleiner, E（2006）ORA 对象类型为 `Record` 普通出版物，缺 `PhD`、`DPhil` 或 `Level of award: Doctoral`，严格排除；Jonathan Mwaura 的 Exeter ORE handle/论文页与官方 PDF 链接现可闭合作者、题名、年份 **2011** 和 `PhD thesis`；题名为 *Evolution of Robotic Behaviour Using Gene Expression Programming*，机构为 University of Exeter, Department of Computer Science。该博士记录已闭合但**超出1990–2008窗口**，不新增；此前因WAF导致的“待核”状态更新为“官方闭合、超窗”。Oxford 的 *The formalisation and transformation of access control policies*（Slaymaker, M，2011，PhD thesis/DPhil/Doctoral）与 *Theories and programming systems for weakly consistent distributed systems*（Yoo, J，2022，PhD thesis/DPhil/Doctoral）现已由 ORA 官方对象页闭合，但均超出1990–2008窗口，不构成新增；此前“字段待核”状态已撤销。上述项目均不构成窗口内新增。
- **优先级最高的完整官方字段空白（2项）**：① Stanford SearchWorks 7950625，*Application-driven design of distributed smart camera networks*：题名可确认，但作者、年份、Ph.D./doctoral 字段因官方端点被TSPD/Imperva拦截仍未闭合；② Cornell Vivek Vishnumurthy，*Substrate Support for Peer-to-Peer Applications*：eCommons题名记录与handle可确认，但缺Cornell官方PDF/学位档案/CS目录中的独立Ph.D./degree字段。两项均不纳入严格名单、不计新增。另有Ramasubramanian、Machanavajjhala等B+交叉升级记录仍缺Cornell自身degree/扉页字段，但已在主文件，不能视为漏收新增。**范围排除**：CMU 的 Dinda、Kissner、Lowekamp等不属于用户指定院校主表；主文件未误纳入这些记录。