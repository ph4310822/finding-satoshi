# 全库 5,669 人「缺失证据非硬条件」深度重筛（Round 3 v2）与统一 Top 10 高优先候选人总报告

> **报告日期**：2026-12-30  
> **上游承接文档**：[`from-dead-ends-to-supply-side-screening-investigation-chronicle.md`](from-dead-ends-to-supply-side-screening-investigation-chronicle.md)、[`no-missing-evidence-penalty-ranking-19-candidates.md`](no-missing-evidence-penalty-ranking-19-candidates.md)、[`rescreen-no-missing-penalty-round2-report.md`](rescreen-no-missing-penalty-round2-report.md)  
> **可复现脚本与结构化产物**：
> - 全库 v2 重筛引擎：[`rescreen_v2_full_pool.py`](../scripts/rescreen_v2_full_pool.py) → [`rescreen_v2_summary.json`](../data/rescreen_v2_summary.json) / [`rescreen_v2_top100.csv`](../data/rescreen_v2_top100.csv) / [`rescreen_v2_full_pool.csv`](../data/rescreen_v2_full_pool.csv)
> - 统一对称打分与 Top 10 引擎：[`unified_top10_scoring.py`](../scripts/unified_top10_scoring.py) → [`unified_top10_suspects_no_missing_penalty.csv`](../data/unified_top10_suspects_no_missing_penalty.csv) / [`unified_all_finalists_no_missing_penalty.csv`](../data/unified_all_finalists_no_missing_penalty.csv) / [`unified_top10_summary.json`](../data/unified_top10_summary.json)  
> **证据与伦理纪律声明**：本报告严格遵循「**缺公开证据 = 0 分（绝不扣分、不作硬性排除）**」原则，所有结论均基于本仓库一手存证文档与公开合规检索记录，不含任何私人隐私信息，**绝不对任何真实个人作出中本聪身份指认**。

---

## 一、Round 3（v2）全库重筛：修复三大结构性盲区，将可观测幸存池扩至 5,040 人

在审阅前序 Round 2 重筛脚本（`rescreen_no_missing_penalty.py`）与 5,669 人底层数据后，本轮在继续推进重筛前首先修复了三个导致高信号沉默节点被漏筛的系统性盲区：

1. **修复正则复数/词干漏判 Bug**：旧版正则 `\b(micropayment|blind signature|payment system|double.?spend|...)\b` 漏掉了复数与动名词形式（`Micropayments`、`Blind Signatures`、`Payment Systems`、`Double Spending`、`Clearinghouse`），直接漏判了 **16 位** 电子现金/微支付节点（如 MIT 1997 `Karl Sun`、MIT 1997 `Joseph Figueroa`、MIT 2002 `Xavier F. Brucker`、CMU 1995 `Lei Tang`、MIT 1999 `Shih-Yu Wang` 等）。
2. **解封被旧版 `in_existing_repo=True` 一刀切拦截的 448 名高校博士目录节点**：旧版把凡是出现在 `03-phd-directory-audits` 中的 **471 名**未建档博士一律归入 `ALREADY_AUDITED` 跳过，但当年博士目录审计恰恰是把“缺公开 C++/电子现金记录”作为硬淘汰条件的！v2 将 `19 位已建档`、`34 位已单审 Tier A/P2P` 与 `254 位知名常青教授` 精确分离，把其余 **448 位**未单审博士重新释放回幸存池（立即捞出 `Jonathan David Traupman`、`Adam M. Costello`、`Jeffrey P. Sidell`、`Charalampos Manifavas`、`Klaus Kursawe` 等高信号人物）。
3. **补全 `phase2_expansion_pool.json` 完整作品标题并统一 Western 院校地理推断**：同时将 Phase 2–4 此前仅因“缺公开电子现金/P2P 实证”被降级的工业界 Tier A 节点（尤其是 **`secp256k1` GLV 算法共同发明人 Robert J. Lambert 与 Robert P. Gallant**、Oxford DHT 消失节点 **Matthew John Leslie**）纳入同一套对称打分框架统一评审。

### 全库 5,664 人（合并去重）v2 重筛漏斗统计

| 分层桶（Bucket） | 人数 | 说明 |
|---|---:|---|
| 合并去重总人数（去畸形多作者串） | **5,664** | 覆盖 Stage 1–2 + Phase 2–4 全部 13 校、IACR、MIT 非博士、Putnam 与专利池 |
| 过滤生物学/历史撞词噪声 | 180 | 细菌 `quorum-sensing`、拜占庭帝国史等非计算机撞词 |
| 知名常青高校教授 / 公开密码明星 | 254 | 持续高产学术领袖或已高度证伪的公众人物 |
| 其余高产常青控制组（`≥15` 篇且 `≥2012`） | 132 | 长期高曝光学术出版轨道 |
| 硬物理/年代/东亚澳洲已实证排除 | 5 | 确凿出生越界或已故/时区硬冲突 |
| 既往已建成 19 份全景档案 (`#01`–`#19`) | 19 | 与新回捞样本**并轨进入统一 Top 10 对称重算** |
| 既往已单审 Tier A / P2P 样本 | 34 | 含 `Robert J. Lambert`、`Robert P. Gallant`、`Matthew John Leslie` 等并轨重评 |
| **v2「缺失不扣分」回捞幸存池** | **5,040** | 其中 **448 人**系从旧博士目录解封释放；四条高信号赛道 `R1(48) + R2(57) + R3(518) + R4(1,399)` |

---

## 二、48 位新增/高信号回捞候选人批量 OSINT 核验分流结果

在 Round 2 首轮核验 14 人的基础上，本轮对 v2 浮出水面的 **34+ 位全新高信号节点**与 Round 2 A 档 6 人执行了系统性一手 OSINT 深查（覆盖教育履历、确切出生窗、2007–2011 在职机构与公开负荷、专利/论文合著者与同名消歧）：

### 1. 重大新增发现与升级晋级（进入 Top 10 或紧随其后的观察梯队）
- **Dr. Tomas Sander（Track R1 重大突破发现）**：核明德国多特蒙德大学 1996 数学博士（推算生于 **~1968–1970**）→ ICSI Berkeley 1996–99 发表 **CRYPTO '99《可审计匿名电子现金》**（**开创基于公开 Merkle 哈希树、银行无需私钥的“无签名”匿名电子现金**）→ Intertrust STAR Lab → **HP Labs（新泽西普林斯顿，美东 UTC-5）任职 14 年（~1998–2012，完美覆盖 2007–2011 核心窗）**；更令人震惊的是，他在 **PETS 2009 直接与比特币白皮书参考文献 `[3]`/`[4]` 发明人 Stuart Haber 合著**外包数据库验证论文！
- **Ellis Y. (Ying-Kiu) Chi（Track R2 零负证头号新发现）**：MIT EECS 1997 M.Eng.（`~1974–75` 生，MIT 账号 `eye`），同年写出 ***Clearinghouse: A Payment Framework for Distributed Object Systems*** 与 **HP Labs HPL-97-14《微支付方案横评》**（系统剖析 MicroMint、PayWord、Millicent、Wenbo Mao 及防双花机制），合持 HP 分布式数据管理专利 `US 6,202,060`，随后 **25 年彻底蒸发，零一手负向证据**。
- **Dr. Robert J. Lambert & Dr. Robert P. Gallant（Tier A「缺失不扣分」双星跃升）**：两位加拿大滑铁卢 / Certicom（**UTC-5**，天然加拿大英语）工业界密码学家，**GLV 椭圆曲线自同态加速算法（直接赋能 `secp256k1`）共同发明人**！核明 Lambert 为滑铁卢 1996 博士（`~1968–70` 生，底层 C/C++ 有限域/Montgomery/ECDSA 工程师，**2008–2011 ePrint 产出为 0 篇**），Gallant 为 1993 纽芬兰纪念大学总督银奖得主（`~1970–71` 生，并行 Pollard rho/lambda 概率碰撞搜索）。旧轮仅因“缺公开电子现金/P2P 实证”压低二人；新口径下直接跃入 Top 10！
- **Joseph Figueroa（Track R2 v2 正则回捞新发现）**：MIT EECS 1997 M.Eng.（`~1974–75` 生），撰写 ***ICheck—银行支票安全交易处理架构*** 且曾任 MIT 王牌密码课 **`6.857` 课程笔记撰稿人**，1997 年后 **29 年彻底蒸发，零一手负向证据**。
- **Zheng Yang（Track R2 v2 回捞新发现）**：MIT LC 权威核实生于 **`1973` 年**（2008 年 35 岁正中核心窗），MIT 1999 S.M.（导师图灵奖得主 **Barbara Liskov**），亲手设计并编写了 MIT 首套 **C++ 拜占庭容错（PBFT）安全 DNS 代码库**（明确批判 DNSSEC 依赖中心私钥不被攻破的信任假设，改用 BFT 状态机复制），1999 年后 **27 年彻底蒸发，零一手负向证据**（已与清华教授同名 `Zheng Yang` 彻底消歧）。
- **Daniel Evans Stine（Track R2 零负证并列 #10b）**：MIT EECS 1995 M.S.（`~1971–73` 生，导师 Stephen Ward），撰写 *Digital Signatures for a Byzantine Resilient Computer System*，1995 年后 **30 年彻底蒸发，零一手负向证据**。
- **Dr. Jonathan David Traupman（v2 博士目录解封发现）**：UC Berkeley 2007 EECS 博士，**导师正是 Michael Harkavy (`#12`) 与 Bennet Yee (`#02`) 的同一导师 J. D. Tygar！** 论文 *Robust Reputations for Peer-to-Peer Markets*（贝叶斯/EM 概率推断 + P2P 电子市场激励 + 抗 Sybil 攻击 + C++ 仿真器），2007 年离校入 Yahoo Research（UTC-8）；因后期转向在线广告机器学习/LinkedIn LASER 略扣分，居紧随观察榜 `#12`。

### 2. 本轮 OSINT 迅速证伪 / 明确淘汰的 22 位高分假阳性（确保 Top 10 极高纯度）

| 排除类别 | 已核验排除名单及客观依据 |
|---|---|
| **硬物理 / 年代 / 地域排除（6 人）** | **Patrick P. Tsang**（2009-10-27 癌症英年早逝，28 岁）；**Dave Bayer**（1955-11-29 生，哥大/巴纳德终身教授）；**Don B. Johnson**（1970s 起 IBM 资历偏早）；**Jon Callas**（1980 本科生于 ~1958 + 2009–11 Apple FileVault 2）；**Quan Son Nguyen**（越南河内理工 UTC+7）；**Xavier F. Brucker**（法国巴黎 Mews Partners 管理合伙人 UTC+1） |
| **高曝光高管 / 军政领导 / 创业 CEO（6 人）** | **Anne L. Clark**（美空军上校、空军学院教务长、AFRL/GTRI 军工高官）；**Karl Sun**（Google 专利主管→驻华建办公室→Lucidchart CEO）；**Austin Hill**（蒙特利尔 VC / Blockstream CEO）；**Dion M. Edge**（西点军校军官→MIT Sloan MBA→BI/综合格斗馆老板）；**Justin Michael Schmidt**（对冲基金经理→高盛数字资产主管→Ondo Finance 总裁）；**Prakash Linga**（IIT Madras→RAPsphere CTO / BluBracket CEO） |
| **2008–2011 高强度公开学术/开源/标准负荷（10 人）** | **Dr. Mira Belenkiy (née Meyerovich)**（2008–10 在 MSR 连发 NetEcon '08 / CRYPTO '09 / EUROCRYPT '10 / NDSS '10 四篇顶会）；**Doug Whiting**（2008–10 与 Ferguson 并肩打 Skein SHA-3 竞赛）；**René (Marinus) Struik**（2008–10 高频 IETF/NIST/SAC 标准演讲与 IPR 申报）；**Frank Dabek**（2008–10 全职主导 Google Caffeine / Percolator，OSDI '10）；**Derek A. Atkins**（2008–10 在 GnuCash 邮件列表极高频发帖 + PGP Corp）；**Michael Rogers**（2008–11 UCL 博士高频发帖/论文→Briar Java 创始人）；**Daniel A. Nagy**（匈牙利 ELTE 教授 UTC+1→以太坊 Swarm 架构师）；**Marc Rennhard / David Hausheer / Klaus Kursawe**（瑞士/德国 UTC+1 高校教授与欧洲电网安全）；**Bogdan Carbunar / Kevin S. Walsh / James Cowling**（FIU/Holy Cross 教授或 2012 年才博士毕业） |

---

## 三、统一对称打分口径与全库 5,669 人 Top 10 高优先候选人总榜

为了将**既往 19 份档案的未证伪幸存者**、**Tier A 跃升者**与**Round 2/3 新回捞发现**放在绝对公平的同一把尺子上，本轮严格沿用 [`no-missing-evidence-penalty-ranking-19-candidates.md`](no-missing-evidence-penalty-ranking-19-candidates.md) 的对称重算体系，并明确加上**「不可逆逻辑证伪门控」**：

- **正向分（满分 `+100`）**：`A 硬锚 (+20)`（年代 `+10` + 时区 `+10`）+ `B 五大核心能力 (+45)`（密码/ECC `+12`、概率/量化 `+10`、电子现金/货币 `+11`、P2P/BFT `+6`、Win32/C++ `+6`）+ `C 指纹与低曝光 (+35)`（UTC 昼夜 `+10`、文风精度 `+15`、低曝光/消失 `+10`）。**任何缺失维度一律记 `0` 分，绝不扣分。**
- **负向分（仅扣一手实锤反证）**：缺失永远为 `0`。
- **不可逆证伪门控（遵循总述长文第四章时间箭头铁律）**：凡存在不可逆一手硬反证（如 **Dr. Michael G. Szydlo `#01`** 跨 23 年 12/12 论文与简历慢性拼写错乱及 100% `can not`、**Dr. Bennet S. Yee `#02`** 393 提交+38 博文双线坐实 4–5h 昼夜偏移、**Niels Ferguson `#08`** `2008-10-31` 同日 Skein 提交、**Sean Rhea `#07`** 300 条 Qt/K&R 提交、**Moses Liskov `#04`** MITRE/形式化/文风 `-26`、**Sattam Al-Riyami `#19`** 阿曼 UTC+4）者，单独列入对照基准表，不占用活跃 Top 10 席位。
- *同步校准注*：根据今日 16:15 完结的 [`12-michael-harkavy-profile.md`](../profiles/12-michael-harkavy-profile.md) Round 2 全卷原件深挖，**Michael R. Harkavy** 补增了 `US 6,076,078` + 1996 论文直引 Haber & Stornetta (1991) `[13]` + 一次性公钥硬币/多输入找零正向分（`+64 → +67`），同时客观计入 1996–98 研究生期合著论文 `can not` 与 `the the`/笔误的软负向信号（`-6`，属非成熟期软信号而非硬证伪），净分更新为 **`+61`**。

### 全库 5,669 人统一 Top 10 活跃嫌疑/高优先候选人总榜（缺失 = 0，绝不扣分）

| 排名 | 候选人 | 来源与本轮状态 | 出生窗 & 2008–11 时区 | A (+20) | B (+45) | C (+35) | **正向** | 缺失项（记 0 不扣） | **一手负向** | **净得分** |
|---:|---|---|---|---:|---:|---:|---:|---|---:|---:|
| **#1** | **Michael J. Wiener** | 既有档案 [`#11`](../profiles/11-michael-wiener-profile.md)（稳居榜首） | ~1963–64；加拿大渥太华 **UTC-5**（实证） | 16 | 35 | 33 | **+84** | 公开 P2P/BFT、电子现金 | **-13**（偏年长上缘 `-3`；2008–11 月发 18–27 篇博 `-8`；怀疑 BTC `-2`） | **+71** |
| **#2** | **Michael R. Harkavy** | 既有档案 [`#12`](../profiles/12-michael-harkavy-profile.md)（Round 2 校准） | ~1972–76；CMU UTC-5 → 伯克利 **UTC-8**（2001 后失联） | 18 | 39 | 10 | **+67** | 2001 后 C++/Win32、UTC 作息、成熟期独著文风 | **-6**（1996–98 研究生期合著 `can not`/笔误软信号 `-6`） | **+61** |
| **#3** | **Jeffrey Robert Burstein** | 既有档案 [`#10`](../profiles/10-jeffrey-burstein-profile.md)（MIT 非博士） | **1975**（实证）；MIT **UTC-5**（1998 后失联） | 18 | 31 | 15 | **+64** | 1998 后去向、概率论、UTC、双空格 | **-7**（纯美式 `-3`；23 岁硕论轻微笔误 `-2`；VeriSign PM 可能 `-2`） | **+57** |
| **#4** | **Ellis Y. (Ying-Kiu) Chi** | **全新回捞（Track R2 MIT 非博士）** | ~1974–75；MIT / HP Labs **美国时区**（~2001 后失联） | 18 | 28 | 10 | **+56** | 2001 后去向、概率论、Win32/C++、文风、UTC | **`0`（全库新发现零一手负向实锤！）** | **+56** |
| **#5** | **Dr. Tomas Sander** | **全新回捞（Track R1 电子现金）** | ~1968–70；新泽西普林斯顿 HP Labs **UTC-5**（实证） | 20 | 36 | 8 | **+64** | Win32/C++、P2P 客户端、文风、UTC | **-10**（德国母语背景 `-5`；2008–10 发 3–4 篇 HP Labs 隐私论文 `-5`） | **+54** |
| **#6** | **Stefano D'Amiano** | 既有档案 [`#15`](../profiles/15-stefano-damiano-profile.md)（Cornell/华尔街） | ~1970–73；纽约华尔街 **UTC-5**（实证） | 20 | 32 | 9 | **+61** | 1995 后 P2P、C++/Win32、文风、UTC | **-9**（2008–09 美银美林并购 MD 负载 `-6`；意大利背景 `-3`） | **+52** |
| **#7** | **Dr. Robert J. Lambert** | **Tier A 跃升（滑铁卢 / Certicom）** | ~1968–70；加拿大滑铁卢 **UTC-5**（实证） | 20 | 24 | 11 | **+55** | 公开电子现金/货币、P2P、UTC、长篇散文 | **-4**（2007–11 Certicom/BlackBerry 移动 ECC 专利 `-4`） | **+51** |
| **#8** | **Dr. Robert P. Gallant** | **Tier A 跃升（滑铁卢 / Certicom）** | ~1970–71；加拿大滑铁卢 **UTC-5**（实证） | 20 | 22 | 11 | **+53** | 公开电子现金/货币、P2P、Win32 客户端、UTC | **-4**（ePrint `2010/370` 与黑莓并购期 `-4`） | **+49** |
| **#9** | **Joseph Figueroa** | **全新回捞（Track R2 MIT 非博士）** | ~1974–75；MIT **UTC-5**（1997 后失联） | 18 | 21 | 10 | **+49** | 1997 后去向、P2P、概率论、Win32/C++、文风、UTC | **`0`（零一手负向实锤）** | **+49** |
| **#10** | **Zheng Yang** | **全新回捞（Track R2 MIT 非博士）** | **1973**（实证）；MIT **UTC-5**（1999 后失联） | 18 | 20 | 10 | **+48** | 1999 后去向、电子现金、概率论、文风、UTC | **`0`（零一手负向实锤）** | **+48** |

> **并列 `#10b` 及紧随高优观察梯队（`#11`–`#19`）**：
> - **`#10b / #11` Daniel Evans Stine（`+48` 分，正向 `+48` / 负向 `0`）**：与 Zheng Yang 净分完全并列（MIT 1995 M.S.《面向拜占庭容错计算机系统的数字签名》，30 年彻底蒸发，零负向证据；仅因 Zheng Yang 具备 MIT LC 实证 `1973` 生年与实证 C++ PBFT 代码库而在平分决胜中列 `#10`）。
> - **`#12` Dr. Jonathan David Traupman（`+47` 分，正向 `+57` / 负向 `-10`）**：伯克利 2007 博士（**Tygar 门下，与 Harkavy/Yee 同师门**），专攻 P2P 市场抗 Sybil 声誉与贝叶斯概率模型 + C++ 仿真。
> - **`#13` Shih-Yu Wang（`+42` 分，正向 `+42` / 负向 `0`）**：实证 `1976` 生，MIT 1999 硕本《美国支付系统自动化》，27 年彻底蒸发，零负向。
> - **`#14` Dr. Chris Hall（`+41` 分，既有 `#17`）** · **`#15` Dr. Adam M. Costello（`+38` 分，伯克利 2005 P2P 容错 + Punycode 作者）** · **`#16` Dr. Mathieu Ciet（`+36` 分，比利时 UCLouvain 2003 椭圆曲线博士——与白皮书文献 `[5]` 同实验室→Apple 库比蒂诺白盒密码）** · **`#17` Dr. Thomas J. Giuli（`+34` 分，Stanford LOCKSS→Ford 密歇根 UTC-5）** · **`#18` Dr. Matthew John Leslie（`+34` 分，Oxford 2006 DHT 消失节点、英式拼写）** · **`#19` Reuben Marbell Sterling（`+31` 分，MIT 2006 软件 BFT 消失节点，偏年轻边缘）**。

### 附：逻辑证伪/硬冲突对照基准（为何不入活跃 Top 10）

| 对照编号 | 候选人 | 正向 / 负向 / 净分 | 不可逆核心证伪理由 |
|---|---|---:|---|
| `F1` | **Dr. Michael Gregory Szydlo (`#01`)** | `+82 / -29 / +53` | 时间箭头逻辑证伪：1999–2024 跨 23 年 12/12 论文与 2 页求职简历遍布 `mortage`/`quantatative`/`the the` 低级错拼 + 100% `can not` + 0–27% 双空格 + 2009–11 Akamai 经理 |
| `F2` | **Dr. Bennet S. Yee (`#02`)** | `+70 / -25 / +45` | 393 条 Google NaCl 提交（`10–14 UTC = 0/393`）+ 38 篇个人博客双线坐实较中本聪晚 4–5h 昼夜偏移 + 212 条全职提交 |
| `F3` | **Dr. Moses D. Liskov (`#04`)** | `+66 / -26 / +40` | 2009 转入 MITRE（NSA/DHS/DoD 路径）+ 纯理论形式化风格 + 纯美式/低双空格 |

---

## 四、Top 10 高优先候选人深度速写（四大结构原型）

本轮将“缺失证据不再作为硬条件”彻底贯彻到全库 5,669 人后，最终胜出的 **Top 10** 清晰收敛为**四大极高信号原型**——其中 **6 位是此前未建档或被旧规则埋没的新晋人选**：

1. **原型一：高实证指纹的闭源工业界密码老兵（3 人：`#1` Wiener、`#7` Lambert、`#8` Gallant）**
   - **共性**：全部扎根**加拿大滑铁卢 / 渥太华密码生态（UTC-5 + 天然加拿大英美混合拼写）**，常年在 Entrust / Irdeto / Certicom / BlackBerry 内部写闭源 C/C++ 核心密码算法，极度低调。
   - **为何新口径下大爆发**：旧漏斗因他们公开履历里“缺 P2P / 电子现金”而压低甚至搁置了 Lambert 与 Gallant；一旦缺失不扣分，**Wiener** 凭借全库唯一 `05–10 UTC = 1.1%` 实时作息 + 24.2 万词 91% 双空格/100% `cannot`/0 双词错稳坐 `#1`，而 **`secp256k1` GLV 加速算法双发明人 Lambert（`#7`）与 Gallant（`#8`）**则凭借极罕见的底层曲线专精、核心出生窗与零/极低 2008–11 学术暴露强势入榜！

2. **原型二：五维原语齐备的“比特币前史直系架构师”（2 人：`#2` Harkavy、`#5` Sander）**
   - **`#2` Michael R. Harkavy**：全库比特币原语拼图最全者——1996 年论文已直引 **Haber & Stornetta (1991)** 密码学时间戳公开日志、提出一次性公钥硬币 + 多输入找零 + `12 USC §1829` 反洗钱法认知，1998 年再补齐 Vickrey 博弈经济学与 `3t < m` 拜占庭容错，2001 年彻底人间蒸发 25 年。
   - **`#5` Dr. Tomas Sander（本轮最大新惊喜）**：1999 年在 CRYPTO '99 提出**用公开 Merkle 哈希树实现银行无需持有私钥的“无签名可审计匿名电子现金”**，随后在 **HP Labs 普林斯顿（UTC-5）潜伏闭源实验室 14 年（1998–2012）**，并在 2009 年直接与比特币白皮书文献 `[3]`/`[4]` 发明人 **Stuart Haber** 同事合著论文！

3. **原型三：MIT 1995–1999「非博士电子支付/BFT 消失军团」（4 人：`#3` Burstein、`#4` Ellis Chi、`#9` Figueroa、`#10` Zheng Yang + 并列 `#10b` Stine）**
   - 这是本轮「缺失证据不再是硬条件」释放出的**最震撼的新群体**：5 位均在 **1995–1999 年间**于 MIT EECS 拿到工程硕士（`M.Eng./M.S./S.M.`）而非博士，毕业论文精准命中 **Win32 哈希铸币本地钱包（Burstein）**、**分布式支付清算框架与 MicroMint/PayWord/Millicent 微支付横评（Ellis Chi）**、**安全电子支票交易架构与 6.857 密码课（Figueroa）**、**C++ PBFT 拜占庭容错安全 DNS（Zheng Yang）** 以及 **拜占庭容错数字签名（Stine）**，随后**全部在 1995–2001 年间彻底告别公开学界 25–30 年**！
   - 旧漏斗因为他们仅 1–2 篇早期作品、查不到 2008 年后的代码与行踪就把除 Burstein 外的 4 人全部埋没；新范式下，他们以**零一手负向实锤**集体杀入 Top 10！

4. **原型四：早年数字货币 + 华尔街 2008 金融危机亲历者（1 人：`#6` D'Amiano）**
   - 1994 年 EUROCRYPT 数字货币作者 + CMU 计算金融随机过程训练 + 2008 金融危机华尔街一线亲历者 + 30 年学界完全静默。

---

## 五、下一步深挖推进建议（针对新入榜 Top 10 的 6 位新晋人员）

1. **优先调取 MIT DSpace 原件 PDF 做一手文风/代码审计（`#4` Ellis Y. Chi、`#9` Joseph Figueroa、`#10` Zheng Yang、`#10b` Daniel Evans Stine）**：
   - 仿照 `#10` Jeffrey Burstein 与 `#12` Michael Harkavy 的深度解剖流程，直接下载 4 人的 MIT 硕士论文原件与 HP Labs `HPL-97-14` PDF，核验：① 实际实现语言（是否含 Windows C/C++ 代码片段）；② 精确 `can not` vs `cannot`、句末双空格、拼写校对精度与英美拼写习惯；③ 致谢页与导师/实验室线索。
2. **对 `#5` Dr. Tomas Sander 开展全语料文风与 HP Labs 2008–2011 时间线精审**：
   - 拉取其 CRYPTO '99 *Auditable, Anonymous Electronic Cash* 与 2008–2010 HP Labs 技术报告（尤其与 Stuart Haber 合著的 PETS 2009 论文），检验其英语母语化程度（是否存在德语母语语法痕迹）、拼写习惯与 2008–2010 精确工作负载。
3. **对 `#7` Dr. Robert J. Lambert 与 `#8` Dr. Robert P. Gallant 开展 Certicom / 滑铁卢一手文风与作息核查**：
   - 调取 Lambert 1996 年滑铁卢博士论文原件、GLV 2001 原文与 2007–2011 专利/技术报告，验证加拿大英美混拼、双空格、校对精度及 2008–2011 真实工作节奏。
4. **为新入榜的 6 位正式补建 6 板块双语全景档案（`#20`–`#25`）**：使全库 Top 10 全部达到与 `#01`–`#19` 同等的一手取证完备度。
