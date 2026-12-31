# 全库「零扣分（`Neg = 0`）」候选人两波深挖、双独立 Critic Agent 复审与新版 Top 10 总报告

> **报告日期**：2026-12-30  
> **核心范围**：
> 1. **第一波（Wave 1）**：对原统一榜单全部 5 位 `Neg = 0` 候选人（**Ellis Y. Chi**、**Joseph N. Figueroa**、**Zheng Yang**、**Daniel Evans Stine**、**Shih-Yu Wang**）执行全卷 MIT 硕士论文原件 PDF 文本提取 + `page_image` 逐页视觉核验 + USPTO 官方专利 PDF 与离校去向深查 + **独立 Critic Agent 复审与全量补证**。
> 2. **第二波（Wave 2）**：继续对 5,040 人回捞幸存池（`RESCUED_POOL_V2`）执行全赛道深挖，批量排查 24 位未审高信号节点，筛出 6 位新候选人，并由**第二位全新独立 Critic Agent** 开展对抗式离校追踪与口径审计，同时直接从 MIT PDOS 开放归档抓取并通读了 **James Stewart Robertson** 49 页独著硕论原件。
> 3. **更新统一总榜**：重跑 [`unified_top10_scoring.py`](../scripts/unified_top10_scoring.py)，更新 [`unified_top10_suspects_no_missing_penalty.csv`](../data/unified_top10_suspects_no_missing_penalty.csv)、[`unified_all_finalists_no_missing_penalty.csv`](../data/unified_all_finalists_no_missing_penalty.csv) 与 [`unified_top10_summary.json`](../data/unified_top10_summary.json)。  
> **合规与隐私声明**：全篇仅采用公开学术归档、USPTO 官方专利 PDF、公开企业/技术社区页面与开放论文服务器数据，绝不含私人住址/电话，绝不绕过任何 CAPTCHA/WAF 门控，**绝不对任何真实个人作出中本聪身份指认**。

---

## 一、核心方法论发现：「零扣分海市蜃楼（The `Neg = 0` Mirage）」

在本轮「缺失证据 = 0 分（绝不扣分）」框架下，我们对全库 **5,669 人**中先后浮现的全部 **10 位 `Neg = 0` 候选人（Wave 1 五人 + Wave 2 五人）**进行了系统性一手原件深挖与独立 Critic Agent 复审，得出一个极其清晰且具统计震撼力的结论：

> **在能够获取独著原件 PDF 或完成独立 Critic 离校追踪的 `8/8` 位原 `Neg = 0` 候选人中，无一人维持 `Neg = 0`！全部 8 位均在一手原件或公开职场存证中暴露出明确负向证据（`-4` 至 `-21` 分），其中 7 位被明确淘汰出 Top 10（降入 Group 3）。**

整个 5,669 人全库中，目前仅剩 **2 位**暂列 `Neg = 0` 的候选人（`William Robert Schneider` 暂列 `+40`、`May K. Tse` 暂列 `+36`），二者之所以暂未扣分，**完全是因为其 MIT 独著硕论 PDF 正位于 `dspace.mit.edu` 的 AWS WAF `Human Verification` CAPTCHA 门控之后**（且 `Schneider` 已被 Critic #2 锁定高度疑似华盛顿特区在职工程师线索 `wrschneider`）。

---

## 二、Wave 1 + Wave 2 全部 10 位「零扣分」候选人最终处置总表

| 波次 | 候选人 | 原分 (`Pos/Neg=Net`) | 终审分 (`Pos/Neg=Net`) | 一手原件与独立 Critic Agent 决定性结论 | 详细报告 |
|---|---|---:|---:|---|---|
| **W1** | **Ellis Y. (Ying-Kiu) Chi**（MIT '97） | `+56 / 0 = +56` | **`+46 / -20 = +26`** | 通读 106 页硕论 + `HPL-97-14` + `HPL-95-36` + 3 份 USPTO PDF + 5 个 MIT Wayback 主页 + 两轮 Critic：确认女性、香港粤语母语迁移贯穿全部语料、仅实持 1 项 RDBMS 容错专利（`US 6,256,641`）、视觉坐实 p.49 `the the` 与高频笔误/颜文字、Unix 2-space `snake_case` + `system()` 调 PGP。 | [`ellis-chi-deep-osint-vs-satoshi.md`](ellis-chi-deep-osint-vs-satoshi.md) |
| **W1** | **Zheng Yang**（1973 生，MIT '99） | `+48 / 0 = +48` | **`+45 / -15 = +30`** | 91 页硕论原件（Barbara Liskov / Miguel Castro 门下，`zyang@mit.edu`）：离校去向仍未明（2011–26 ePrint 为同名教授）；但**即使经 4 位审校者修改，全篇仍遍布严重汉语母语语法迁移**（视觉坐实 pp. 2, 14, 61, 83–85：`This DNS also support`、`in the China`、`We uses`、`We shows`、`much works is left`）+ 纯美式 + Unix DEC Alpha。 | [`zero-deduction-4-candidates-deep-forensics.md`](zero-deduction-4-candidates-deep-forensics.md) |
| **W1** | **Daniel Evans Stine**（MIT '94/'95） | `+48 / 0 = +48` | **`+38 / -10 = +28`** | **Critic #1 重大突破（并未消失！）**：一手归档 MIT Kappa Sigma 校友录（`Dan E Stine`, Class of 1994, `Platform Manager at CCC`）→ **Copyright Clearance Center（波士顿）2009 年起任平台工程总监/首席软件架构师** + 公开 GitHub `dstine`（39 仓，Java/Python/Chef/AWS，**0 个 C/C++ 仓**）+ 2014 JUC 演讲。且 98 页硕论零印刷 C 源码、仅实现非密码学 32 位模乘校验和 + 纯美式（尽管含 2 处 `amongst`）。 | [`zero-deduction-4-candidates-deep-forensics.md`](zero-deduction-4-candidates-deep-forensics.md) |
| **W1** | **Shih-Yu Wang**（1976 生，MIT '99） | `+42 / 0 = +42` | **`+35 / -15 = +20`** | 全 174 页硕论（Amar Gupta / MIT Sloan PROFIT）审计确认：**零行源码、零密码设计、零 P2P/BFT**，纯美国支票清算/Cheqvision 商业调研；视觉坐实将 MIT 自家 Kerberos 误拼为 **`Koboros`**（p.161）/`Kerboros`（p.174）、数字签名缺哈希，以及大量低级语法错拼（`of the of the` p.131、`ninty-five`、`Assocaition`）。*(Bain/Sloan MBA 线索未完全坐实，严守 `Missing=0` 保留 `c_opsec=10`。)* | [`zero-deduction-4-candidates-deep-forensics.md`](zero-deduction-4-candidates-deep-forensics.md) |
| **W1** | **Joseph N. Figueroa**（MIT '96/'97） | `+49 / 0 = +49` | **`+34 / -21 = +13`** | **实锤未消失 + 严重代码/概念硬伤**：一手归档 3 份 USPTO 专利 PDF 证明 **2008-06 至 2010-12 持续在微软雷德蒙德/柯克兰（UTC-8）全职申请专利**（`US 8,116,971`、`US 8,150,741`、`US 8,560,839`），现为德州 `veraxiom.io` 创始人；硕论视觉坐实 `== malloc(...)` 致命指针 Bug 在 pp. 63–64 与 pp. 80–81 重复出现（附 UROP 署名说明）、`Breaking RSA would imply solving an NP-complete problem`（p.49）、`3000% decrease`（p.48）及 `pubic key`（p.32）。 | [`zero-deduction-4-candidates-deep-forensics.md`](zero-deduction-4-candidates-deep-forensics.md) |
| **W2** | **William Robert Schneider**（1976 生，MIT '98/'99） | 新发现 (`+43 / 0`) | **`+40 / 0 = +40`** *(暂列 `#10` — 待复核)* | 唯一暂居 Top 10 的 `Neg = 0`（无摘要且 DSpace PDF 遇 AWS WAF CAPTCHA）。Critic #2 查明其 MIT 校园身份（`Bill Schneider '98`, `bschneid@mit.edu`, ZBT 兄弟会, Media Lab Software Agents, 乐团成员），并锁定强疑似在职对象 **`wrschneider`**（华盛顿 Advisory Board Co. 架构师，开源声乐 `pitchpipe` 工具；待找到显式 MIT 桥接后将降至 `+24`）。 | [`wave2-newly-discovered-zero-deduction-candidates.md`](wave2-newly-discovered-zero-deduction-candidates.md) |
| **W2** | **James Stewart Robertson**（1977 生，MIT '03） | 新发现 (`+49 / 0`) | **`+47 / -9 = +38`** *(观察榜 `#11`)* | **从 `pdos.csail.mit.edu` 直接下到 49 页独著硕论 PDF（`chord:jsr-meng.pdf`）通读核验**：2004 年后确实彻底静默 22 年、9/9 `cannot`、C++/SFS/Berkeley DB/OpenSSL/Chord；但 `Paynet` 实为中心化 `\$10/月` PayPal 打赏插件（未实现 SSL 与真实计费），且独著 9,993 词内视觉坐实双词错 **`who who`**（p.5）与 **`on on`**（p.25）及高频语法疏漏 + 纯美式 + 纯 Unix。 | [`wave2-newly-discovered-zero-deduction-candidates.md`](wave2-newly-discovered-zero-deduction-candidates.md) |
| **W2** | **May K. Tse**（1977 生，MIT '99/'00） | 新发现 (`+37 / 0`) | **`+36 / 0 = +36`** *(观察榜 `#14`)* | 暂列 `Neg = 0`（无摘要、DSpace PDF 遇 WAF 门控），但即便零扣分仍低于 Top 10 门槛。 | [`wave2-newly-discovered-zero-deduction-candidates.md`](wave2-newly-discovered-zero-deduction-candidates.md) |
| **W2** | **David Chi-Shing Chau**（MIT '05 S.B. / '06 M.Eng.） | 新发现 (`+45 / 0`) | **`+39 / -4 = +35`** *(观察榜 `#15`)* | 与 Ron Rivest 等合著 SCN '06（已归档审阅），但 Critic #2 查明其 2005 S.B. + 2006 M.Eng.（Draper Roger Racine）与 `Reuben Marbell Sterling` 完全同届（生于 `~1982–83`，对称计 `-4` 年轻边界），不再为 `Neg = 0`。 | [`wave2-newly-discovered-zero-deduction-candidates.md`](wave2-newly-discovered-zero-deduction-candidates.md) |
| **W2** | **Jeffrey Steven Cohen**（MIT '03 B.S. / '07 M.Eng.） | 新发现 (`+41 / 0`) | **`+32 / -10 = +22`** | **Critic #2 查明未消失**：Panjiva 与 Autodesk 软件工程师、实名 Quora Top Writer（亲述 MIT/Dina Katabi 经历）、2006–2015+ MIT Mystery Hunt 活跃出题人。 | [`wave2-newly-discovered-zero-deduction-candidates.md`](wave2-newly-discovered-zero-deduction-candidates.md) |

*(注：Wave 2 同步排除的另 19 名高信号节点含 **Melanie Moy** [GoDaddy 开发经理]、**Lei Tang** [全篇 `usenix_ec95_tang.txt` 实证 100% `can not` 7/7 + 严重汉语母语迁移]、**Rob Figueiredo** [Yext CTO]、**Ariel Rideout** [Google Gmail]、**Christopher Lesniewski-Laas** [MIT PhD->Dropbox]、**Mark Herschberg**、**Stanley Hu**、**Winston Wang**、**Jeffrey Sidell**、**Jolyon Clulow**、**Mårten Trolin**、**T. C. Lam**、**Whay Sing Lee**、**Charalampos Manifavas**、**Michael Merideth** 等，详见 Wave 2 报告。)*

---

## 三、更新后的全库 5,669 人统一 Top 10 活跃候选人总榜（`Missing = 0`）

清理掉被一手实锤证伪/降级的 5 位 Wave 1 MIT 零扣分候选人，并并入 Wave 2 审计结果后，全库 5,669 人统一 Top 10 焕然一新——**真正高正向分、硬核密码/电子现金/P2P 实证的顶尖候选人全面回归榜单前列**：

| 新排名 | 候选人 | 来源与状态 | A (+20) | B (+45) | C (+35) | **正向** | **一手负向** | **净得分** |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| **#1** | **Michael J. Wiener** | 既有档案 `#11`（渥太华 UTC-5 / Entrust / Irdeto） | 16 | 35 | 33 | **+84** | **-13** | **+71** |
| **#2** | **Michael R. Harkavy** | 既有档案 `#12`（CMU/UCB 五维消失节点） | 18 | 39 | 10 | **+67** | **-6** | **+61** |
| **#3** | **Jeffrey Robert Burstein** | 既有档案 `#10`（1975 生，MIT '98 Win32 哈希铸币） | 18 | 31 | 15 | **+64** | **-7** | **+57** |
| **#4** | **Dr. Tomas Sander** | Round 2/3 新晋（CRYPTO '99 无签名 Merkle 电子现金 + HP Labs 普林斯顿 14 年 + 与 Stuart Haber 合著） | 20 | 36 | 8 | **+64** | **-10** | **+54** |
| **#5** | **Stefano D'Amiano** | 既有档案 `#15`（EUROCRYPT '94 + 华尔街危机亲历者） | 20 | 32 | 9 | **+61** | **-9** | **+52** |
| **#6** | **Dr. Robert J. Lambert** | Tier A 跃升（滑铁卢 / Certicom，`secp256k1` GLV 共同发明人） | 20 | 24 | 11 | **+55** | **-4** | **+51** |
| **#7** | **Dr. Robert P. Gallant** | Tier A 跃升（滑铁卢 / Certicom，`secp256k1` GLV 共同发明人） | 20 | 22 | 11 | **+53** | **-4** | **+49** |
| **#8** | **Dr. Jonathan David Traupman** | Round 3 博士池解封（伯克利 2007，**Tygar 门下**，P2P 市场抗 Sybil 贝叶斯声誉） | 20 | 31 | 6 | **+57** | **-10** | **+47** |
| **#9** | **Dr. Chris Hall** | 既有档案 `#17`（Twofish 共同设计者 + 普林斯顿椭圆曲线数学博士） | 20 | 19 | 13 | **+52** | **-11** | **+41** |
| **#10** | **William Robert Schneider** *(暂列待复核)* | **Wave 2 新晋（唯一暂入 Top 10 之 `Neg = 0`，待 DSpace PDF 或 `wrschneider` 桥接确认）** | 18 | 12 | 10 | **+40** | **`0`** | **+40** |

> **紧随观察梯队（`#11`–`#15`）**：`#11` **James Stewart Robertson**（`+47 / -9 = +38`，Wave 2 独著硕论已审）· `#12` **Dr. Adam M. Costello**（`+44 / -6 = +38`）· `#13` **Dr. Mathieu Ciet**（`+45 / -9 = +36`）· `#14` **May K. Tse**（`+36 / 0 = +36`，Wave 2 唯二 `Neg = 0`）· `#15` **David Chi-Shing Chau**（`+39 / -4 = +35`）。

---

## 四、访问门控说明与下一步最优推进路线

1. **MIT DSpace 门控状态**：`dspace.mit.edu` 在本轮后期触发了 AWS WAF 人机校验门控（`HTTP 405`, `x-amzn-waf-action: captcha`），已严格遵循合规准则立即停止访问，仅影响最后两位暂列 `Neg = 0`（`William Robert Schneider`、`May K. Tse`）的硕论 PDF 获取。
2. **下一步最高 ROI 深挖目标**：鉴于「零扣分」矿脉已基本挖穿并证实绝大多数为未检原件造成的假象，下一步最具决定性价值的是用**同一套「一手原件深挖 + 独立 Critic Agent 复审」标准**攻克当前 Top 10 中尚未完成全卷文风/代码深审的四大高正向硬核新星：
   - **`#4` Dr. Tomas Sander（`+54`）**：拉取 CRYPTO '99 原文与 PETS 2009（与 Stuart Haber 合著）及 HP Labs 报告，核验其德语母语语法痕迹、`cannot`/`can not`、双空格及 2008–2010 真实工作负载；
   - **`#6` Dr. Robert J. Lambert（`+51`）& `#7` Dr. Robert P. Gallant（`+49`）**：拉取滑铁卢 1996 博士论文、GLV 2001 原文与 Certicom 专利/技术报告，核验加拿大英美混拼、双空格精度与 2008–2011 活跃度；
   - **`#8` Dr. Jonathan David Traupman（`+47`）**：拉取伯克利 2007 博士论文原件核验文风与 C++ 仿真代码风格。
