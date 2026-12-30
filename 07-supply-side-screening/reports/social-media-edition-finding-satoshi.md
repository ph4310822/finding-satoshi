# 寻找中本聪：一场现实世界的解密游戏

先说一件最重要的事：**我们这轮关于中本聪的系统性调查、全部脚本、概率模型与 19 份候选人全景取证档案，已经在 GitHub 上完全开源：**
👉 **https://github.com/ph4310822/finding-satoshi**
（声明：全部研究严格基于公开合规档案与一手数据，不含任何私人隐私信息，绝不对任何真实个人作出中本聪身份指认。）

## 一、前言

过去十几年，关于“谁是中本聪”，网上主要有两条路。

第一条路，是 X 平台和纪录片最热衷的“名人嫌疑人猜想”。大家反复在二三十位最著名的密码朋克里点名：

- **Adam Back（Hashcash 发明人）**：英国时区作息错位、Unix/C 与 Tab 缩进习惯背离、高曝光公开演讲人格，且多次明确否认；
- **Hal Finney（首位比特币接收者）**：2009 关键时间线（马拉松/邮件交互）与代码习惯存在著名反证，更符合最早测试合作者角色；
- **Nick Szabo（Bit Gold 发明人）**：缺独立 Windows C++98 系统工程实证，严格盲测文风并不稳定压过对照组，本人否认；
- **Wei Dai（b-money 作者）**：2008 年中本聪经由 Adam Back 介绍才首次联系他，且实测其 C++ 代码用 Tab、原文句末双空格率仅 23%（中本聪为 96.1%）；
- **Len Sassaman**：1980 生偏年轻、Unix/C 栈背离，遗孀已公开否认；
- **Peter Todd**：2008 年仅 23 岁，多处时间线与技术履历穿帮；
- **Craig Wright**：2024 年英国高等法院 COPA 案已正式司法认定其伪造关键证据，彻底出局。

这条路线的死穴很简单：**路灯效应**。只要中本聪不是这个小圈子里的公众明星，无论怎么在名单里打分，答案从一开始就不在池子里。

第二条路，是硬核数据派的“公开代码 + 历史邮件全池盲筛”。比如极具代表性的 Zigher Research，用“归档先行”法扫描 2009 年前公开邮件与源码，成功破获了 32 年未解的密码朋克化名 Pr0duct Cypher → Mike Ingle（整理报告：**https://github.com/ph4310822/finding-satoshi/blob/main/06-external-references/zigher-archive-first-pool-methodology-pr0duct-cypher.md** ）。

可当把同一套引擎放大到极限——扫描 20,798 名 2009 年前公开作者、99,426 封 cypherpunks/hashcash 邮件、约 1,007 个 2009 年前开源 C/C++ 代码库（加上本仓库对大量 P2P 开源项目的逐项复核）——去搜中本聪时，结果却是震撼性的：**全线 0 命中（ABSTAIN）**，连比特币源码里的 15 个标志性自定义宏在开源史上都是 0 外源命中（整理报告：**https://github.com/ph4310822/finding-satoshi/blob/main/06-external-references/zigher-finding-satoshi-code-summary.md** ）。

为什么也撞墙了？因为“扫代码”有个致命前提：真实作者必须在 2008 年前用实名公开发布过开源代码或大段邮件。如果中本聪是个常年写闭源软件、在公开列表只看不说的沉默者，在开源池里捞再久，也只是在干涸的池塘里捞鱼。

## 二、换条路：硬约束 × 概率算法，重新框定目标池

既然两条老路都是 Dead End，我们决定调转方向——从最难伪装的底层硬约束出发：

- **生理作息硬约束（人是需要睡觉的）**：539 篇帖子 + 169 次提交 + 公开邮件揭示，中本聪在 05:00–10:59 UTC（广义 05–13 UTC）存在极端稳定的睡眠谷底，基本排除东亚与澳洲，将真实生活时区锁定在欧美（UTC-8 至 UTC+0）。
- **英语母语级表达**：约 8 万词在学术白皮书与工程社区双语域切换自如，几乎零非母语语法瑕疵。
- **极深且跨界的硬核知识底座**：必须同时读懂并独立整合密码学 + 概率论（白皮书直接调用 Feller 1957）+ 货币经济学 + 分布式/系统工程，结合代际特征锁定核心世代约 1965–1978 年。

动手之前，我们写了一套条件概率链 + 费米估算模型，分别用“欧美 8,000 万适龄人口自上而下”和“2008 年 3.5 万电子现金读者/潜水者自下而上”两条独立路径估算：

- 路径 A 中位：**90 人**（宽松口径 270 人）
- 路径 B 中位：**138 人**
- 两条完全独立的算法收敛于**百人量级（100–300 人）**。

更关键的是：只要再叠乘两项实测硬指纹（句号双空格 ≥95% 占比 3.4% × 0% Tab + Allman 大括号占比 12%），理论自然预期立刻缩窄到 **0.4–1.1 人**——而公开代码和邮件库实测又恰恰是 **0 命中**。**这个数学反转强烈提示：中本聪大概率根本不在公开开源池里，或者在代码与文本层面刻意隐藏了真实指纹。**

👉 完整概率估算算法与推导：**https://github.com/ph4310822/finding-satoshi/blob/main/01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md**

## 三、第一次落地：从 5,669 人初筛到 19 份核心档案——筛选、评分过程与结果

既然下游找不到开源代码，我们就直接去上游人才供给侧（Supply-Side Screening）撒网——覆盖全球 13 所顶级高校（MIT 含非博士工程硕本、剑桥、UC Berkeley、Stanford、CMU、ETH Zurich、Cornell、Oxford、UCL、Princeton、Toronto、NYU、UIUC）的 1990–2008 论文库、IACR 密码顶会、Putnam 数学竞赛与工业界 ECC/电子现金专利池。

### 1. 四步漏斗与六维打分筛选过程

我们没有靠主观感觉点名，而是通过可复现脚本把 **5,669 名**独立人物逐层收窄并评分：

- **Stage 1 多通道建池（5,669 人）**：拉取四大跨学科渠道的公开作品与作者并去重合并，重点补齐此前常被忽略的“MIT 非博士工程硕士/本科”与工业界专利盲区。
- **Stage 2–3 六维打分与硬清洗（5,669 → 444 核心优先池 → 36 高信号深审）**：按六项核心维度综合打分分级——① 年代落入 `1965–1978` 核心窗；② 常驻时区兼容欧美 `UTC-8..UTC+0`；③ 密码学 / 概率论 / 电子现金与货币 / P2P 与底层工程四域交叉覆盖度；④ 是否出现“学术消失 / 转向闭源工业界”；⑤ 非博士实干与 C++/Windows 工程实证；⑥ 严控硬排雷与同名清洗（例如核实 MIT 开发者 Josh Cates 已于 2004 年车祸去世、剔除同名撞车样本）。
- **Stage 4 与多轮一手深度取证（36 人一手核验 → 19 份 6 板块双语全景档案 `#01`–`#19`）**：对高分候选逐一拉取原始 PDF、Git 提交时间戳、IETF RFC 修订记录、专利、Wayback 历史个人网页与 RDAP 域名记录，用一手事实重新校准分数，最终分出四大梯队。

### 2. 第一轮评分与一手校准后的核心候选结果

- **Group 1A（初始综合评分全库第一，1 人）**：
  - **Dr. Michael Gregory Szydlo（#01）**：初始模型里四域能力闭环最全（哈佛椭圆曲线博士 + RSA Labs Merkle 树权威 + Aetna Windows GUI/C++ 与 40 亿美元按揭违约模型 + 美东 UTC-5 + 2006–2011 网站冻结），但也正是在对他的一手全语料深挖中撞出了下一节的关键反证。
- **Group 1B 及 1B/2 临界（高契合强保留，4 人）**：
  - **Michael J. Wiener（#11）**：滑铁卢非博士工业界密码架构师（Entrust PKI + Irdeto C/C++ 白盒）、加拿大渥太华 UTC-5；一手实测 **187 条本人实时评论 `05–10 UTC` 仅占 1.1%**，24.2 万词随笔实测 **0 处非语法双词错 + 100% `cannot` + 91.0% 句末双空格 + 天然加拿大英美混拼**；本轮因公开缺 P2P/电子现金记录且 2008–2011 博客高频更新居 Group 1B；
  - **Michael Harkavy（#12）**：CMU → UC Berkeley，四域齐备（匿名原子电子现金 + 机制经济学 + 容错 MPC + 概率界），Wayback 钉死其于 2000–2001 离校后**彻底蒸发 25 年**，是全库极少数零一手负向实锤的纯粹消失节点；
  - **Jeffrey Robert Burstein（#10）**：1975 生，MIT 1998 Ron Rivest 非博士工程硕士，亲手用原生 Win32 `NPMM32.DLL`、Windows 注册表与本地硬盘钱包实现哈希碰撞铸币机 `MicroMint` 后彻底退出学界；
  - **Dr. Bennet S. Yee（#02）**：1996 匿名原子交易 + 密码邮资 + 94%–100% 双空格，但一手抓取 393 条 Google NaCl 提交与 38 篇个人博客双线证实其昼夜作息较中本聪偏晚 4–5 小时，因此从 Group 1 校准至 1B/2 临界。
- **Group 2 及 2/3 临界（高信号消失节点与次级观察，11 人）**：涵括 1997 后进入瑞士闭源加密硬件静默 20 年的 **Dr. Markus Stadler（#13，受限瑞士 UTC+1）**、1995 发完 EUROCRYPT 数字货币论文后在华尔街静默 30 年的 **Stefano D'Amiano（#15）**、*WhoPay* P2P 公钥硬币作者 **Kai Wei（#14，原件检出非母语语法痕迹）**、*What if We Are Stuck with SHA?* 作者 **Dr. Prashant Puniya（#16）**、Twofish 共同设计者 **Dr. Chris Hall（#17）**、`secp256k1` 主编 **Dr. Daniel R. L. Brown（#05，2008–2010 留有 39 次 IETF RFC 修订）**、MITRE 密码学者 **Dr. Moses Liskov（#04）**、伦敦投行量化 **Dr. Andrei Serjantov（#06，2005 手写 HTML 仅 17.6% 双空格）**、MIT 非博士 **Todd C. Parnell（#03）**、**Dr. Stuart Stubblebine（#18，~1961 生偏早且 2008 专利/诉讼负载高）**，以及通过联合国 UNIDIR 文档破案证实 2005 后归国任阿曼国家网络战略司长（UTC+4 硬排除）的 **Dr. Sattam Al-Riyami（#19）**。
- **Group 3（一手代码/时间线实证降权，3 人）**：**Dr. Sean Rhea（#07）**（2009–2010 实名 300 条 GoldenCheetah C++/Qt 提交四维风格全面背离）、**Niels Ferguson（#08）**（`2008-10-31` 同日领衔 Skein SHA-3 提交四重并发冲突）、**Dr. Jonathan Herzog（#09）**（亲列 9 门语言独缺 C++ 且 61 篇博客低双空格）。

👉 供给侧总复盘报告：**https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md**

👉 全部 19 份候选人全景档案总索引：**https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/profiles/README.md**

## 四、无限接近，却必须排除：Group 1 重点样本与那场浪漫的“1999 鲁汶巧合”

在全部 5,669 人中，有一位一度让研究团队屏住呼吸——此前在初始模型中排在 Group 1A 第一位的 **Dr. Michael Gregory Szydlo（#01）**。

为什么他一度几乎像到了不可思议的地步？

第一，能力拼图全库最全：哈佛数学/椭圆曲线博士 + RSA Labs 密码学家（Merkle 树遍历优化、哈希、环签名）+ 1990s 在 Aetna 亲手写过 Windows GUI / C++、40 亿美元按揭违约模型与蒙特卡洛仿真 + 16 岁起独立做珍稀邮票交易商并自编 PC 计费软件 + 35 年美东 UTC-5（10 个一手 UTC 时间戳 0/10 撞睡眠谷底）+ 个人域名 szydlo.com 恰好在 2006–2011 冻结 + 极低社媒。

第二，一场浪漫的“1999 鲁汶时空巧合”：比特币白皮书总共只引用了 8 篇文献，其中文献 [2] 是一篇相当小众的 1999 年时间戳论文（Massias, Avila & Quisquater, 1999），出自比利时鲁汶学派。这篇论文并非 Szydlo 所写，在 2007 年也早已被 CiteSeer 收录，并不需要身处比利时才能找到。但当我们通过 Wayback Machine 复原了他早已撤下的 2006 年旧简历时，依然撞见了一场极富戏剧性的交汇：就在 1999–2000 年（恰逢他哈佛博士毕业前后），Szydlo 整整一年正好居住并工作在比利时鲁汶（Leuven），设计统计可靠广播协议，并于 2001 年在鲁汶大学（KU Leuven）作学术报告。一位能力拼图严丝合缝的人，又恰好在那篇冷门文献诞生的同一年走过同一座欧洲小城——与其说是破案铁证，不如说是这场考古途中最令人心动的一场浪漫巧合。

但为什么基于严谨逻辑，我们依然必须把他排除？

当我们把 Szydlo 横跨二十余年的全部 16 篇论文（含 12 篇独作/一作论文）、两份简历与历年网站快照逐字审计后，撞上了一堵任何巧合都无法穿透的铁墙——他性格中根深蒂固的**粗心书写习惯**：

- **全部 12 篇独作/一作论文，0 / 12 干净**：连经过专业期刊编辑审校的《数论杂志》（2004）都遍布 extention、the the、of of、be still be；
- 连短短 2 页的 2006 年个人求职简历都写满了 mortage、derivataves、patent panding、quantatative、serveral line；
- 且一贯 100% 拆写 can not（中本聪几乎 100% 连写 cannot）、纯美式拼写、0%–27% 低双空格、数学论文爱打感叹号。

这里有一条不可逆的“时间箭头”证伪：也许有人会问，会不会他本质上像中本聪一样严谨，只是平时假装粗心？时间线直接宣判了不可能——早在 2008 年比特币诞生之前整整十年，他所有的公开论文和求职简历就已经彻底暴露了这种粗心特质。人不可能在构想比特币十年前，就穿越回去在自己的求职简历里故意拼错 mortgage 来演戏；反过来，一个连自己简历都会写错十多处的人，也极难独自写出约 8 万词零低级叠词、100% cannot、96% 双空格的中本聪语料。

👉 Dr. Michael Szydlo 全维度深度取证报告：**https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md**

## 五、下一步：把「缺失证据」移出硬条件，重返 5,669 人初筛池重新筛选

Szydlo 的反证让我们猛然看清了旧筛选逻辑里的一个致命盲区：

> 公开资料越多的人，虽然越容易拿到高正向分，但也越容易暴露反证；反过来，大量因为“查不到公开 C++ 代码、查不到 2008 年活动记录、缺少地域标签”而被压低甚至淘汰的人，并不是因为有反证，仅仅是因为“没有公开证据”。

对于中本聪这样把反侦查做到极致的人，**没有公开证据绝不等于没有能力——恰恰相反，它大概率意味着作者刻意不留证据。**

因此，我们的下一步非常明确：**不再把“缺乏公开证据”当作硬条件，直接回到最初建立的 5,669 人初筛大池，从头做一轮全新筛选与逐一核查。**

- **取消“缺失即淘汰”**：不再因为某位候选人缺少开源代码库、缺少地域元数据、或仅留下 1–2 篇早期作品就将其提前打入冷宫——只要没有查出硬性的反证（如明确身处东亚/澳洲时区或年代严重越界），一律保留可能性；
- **不靠粗糙关键词一刀切**：全面重审整个 5,000+ 人池的逐年公开轨迹，既关注早年退出学界的沉默工程师，也留意 2008–2010 年出现异常发表低谷的时间线信号，避免任何草率预删；
- **把“找不到痕迹”视为高优先级观察态**：重点对那些早年受过顶级跨学科训练、随后在互联网上几乎不留公开足迹的人，沿着历史网页归档、早期论文原件与非学术公开记录展开更细粒度的逐一排查。

## 六、清醒的尾声：这场调查大概率不会“找出中本聪”

最后必须说一句清醒而诚实的话：我们的这项调查，结果很可能最终并不会找出中本聪。

因为他已经将身份隐藏与极度低调贯彻到了极致——大概率不会拥有任何公开的社交媒体账号，尤其是在 2008–2009 年发布比特币之后。因此，真正还可能残留无意印记的关键时间节点，必然是在他发布比特币之前，甚至更早的 1990 年代末至 2000 年代初。

但无论如何，除非本人主动用创世期私钥签名自证，仅凭公开史料与逻辑排雷，我们都很难找到直接、绝对、确定性的证据，去证明现实世界中的某一个人就是中本聪。

**这像是一场在现实世界里悄然展开的巨型解谜游戏。**

**它不需要下载任何安装包，没有官方服务器，没有新手教程，甚至没有任何规则限制。整个互联网三十年的历史就是它的地图——泛黄的九十年代邮件列表、早已 404 的大学旧主页、被 Wayback Machine 偶然封存的过期简历、一段陈年源码里奇怪的命名习惯、PDF 元数据里残留的时区偏移，乃至句号后面多敲出的那一个空格，都是散落在时间尘埃里的线索。你不需要门票，也不需要谁的许可；只要有一台能联网的电脑，和一点不肯轻易罢休的好奇心，任何人、在任何深夜，都可以随时按下“开始”。**

**它也是人类历史上奖惩最荒诞的一场游戏。规则看似简单得残酷：只要你能顺着公开信息，把“中本聪”从茫茫人海里找出来，你就能瞬间站到世界的聚光灯下，收获铺天盖地的关注、惊叹与掌声——但几乎同样确定的是，你也会收获同等量级的质疑、愤怒，甚至谩骂。**

如果你对这套公开、可复现的实证调查感兴趣，欢迎直接去 GitHub 仓库查看全部数据、代码与完整长文，也欢迎一起补全盲区：

- 开源主仓库：**https://github.com/ph4310822/finding-satoshi**
- 完整技术长文版：**https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md**

## References

- **Satoshi Nakamoto (2008). Bitcoin: A Peer-to-Peer Electronic Cash System**：https://bitcoin.org/bitcoin.pdf
- **H. Massias, X. S. Avila & J.-J. Quisquater (1999). Design of a Secure Timestamping Service with Minimal Trust Requirements (2007 CiteSeer Wayback Archive)**：https://web.archive.org/web/20070520140921/http://citeseer.ist.psu.edu/massias99design.html
- **Zigher Research — Finding Satoshi (Edition 20, Code & Stylometry Forensics)**：https://satoshi.zigher.xyz/#code
- **@zectrillionaire (2026-12-24). Zigher Research Archive-First Pool & Pr0duct Cypher → Mike Ingle Methodology**：https://x.com/zectrillionaire/status/2136036567458431140
- **KarenZ / Foresight News (@KarenZh30739159). 《加密故事会④｜中本聪，互联网反侦查大师？》**：https://x.com/KarenZh30739159/status/2137525764543467536
- **KarenZ / Foresight News. 《加密故事会③｜中本聪的钱包之谜：百万枚比特币，真是他的？》**：https://foresightnews.pro/article/detail/102241
- **Martti Malmi (Sirius). Satoshi - Sirius Emails 2009–2011 Archive**：https://mmalmi.github.io/satoshi/
- **本研究开源主仓库（全部脚本、概率模型、5,669 人初筛数据与 19 份全景档案）**：https://github.com/ph4310822/finding-satoshi
- **本仓库｜中本聪高把握信息综合与目标人群概率估算模型**：https://github.com/ph4310822/finding-satoshi/blob/main/01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md
- **本仓库｜供给侧跨学科筛选总复盘（5,669 人 × 13 校 × 19 份档案）**：https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md
- **本仓库｜Dr. Michael Gregory Szydlo 全维度深度取证报告**：https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/reports/szydlo-deep-osint-vs-satoshi.md
- **本仓库｜外部参考资料全文归档目录（含 Conor Grogan PDF ID、Bitslog、Bitcoin Institute IP 分析、COPA 案等）**：https://github.com/ph4310822/finding-satoshi/blob/main/06-external-references/README.md
