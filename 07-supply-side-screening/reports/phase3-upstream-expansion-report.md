# Phase 3 上游渠道扩容报告：Stanford / CMU / ETH Zurich / Cornell（1990–2008 密码学、电子现金与 P2P/BFT 样本池）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/phase3-upstream-expansion-report.md)  
> **日期**：2026-12-29  
> **状态**：已完成（供给侧合并总池由 **4,960 人** 扩容至 **5,123 名直接隶属独立人物 / 5,227 名全量独立人物**，并完成 4 校均衡 12 名净增高信号样本的开源核验与分诊）  
> **执行脚本**：[`phase3_upstream_fetch.py`](../scripts/phase3_upstream_fetch.py)、[`phase3_build_pool.py`](../scripts/phase3_build_pool.py)  
> **结构化产物**：[`provenance_manifest_phase3.json`](../raw/provenance_manifest_phase3.json)、[`phase3_expansion_summary.json`](../data/phase3_expansion_summary.json)、[`phase3_expansion_pool.csv`](../data/phase3_expansion_pool.csv)、[`phase3_shortlist.csv`](../data/phase3_shortlist.csv)

---

## 1. Phase 3 扩容目标与原始采集实况（全量补齐 4 校双主题）

Stage 1–4 与 Phase 2 已深度覆盖 MIT、Cambridge、UC Berkeley、Waterloo Putnam 波峰及部分工业界专利集群（累计 **4,960 人**）。但仍有四大全球顶级「密码学 × 电子现金 × 分布式 P2P / 拜占庭容错（BFT）」人才策源地尚未进行系统性 1990–2008 机构级全量拉网：

1. **Stanford University（美西 UTC-8）**：Dan Boneh 应用密码组、Hector Garcia-Molina P2P/微支付组、David Mazières 分布式系统组；
2. **Carnegie Mellon University（CMU，美东 UTC-5）**：J. D. Tygar 电子支付/NetBill/匿名拍卖组、Parallel Data Lab（PASIS / Q/U 拜占庭容错存储）、Adrian Perrig / Michael Reiter 安全系统组；
3. **ETH Zurich（欧洲 UTC+1）**：Ueli Maurer 密码学组（盲签名、可撤回隐私电子现金、拜占庭协议）、瑞士银行业/加密硬件（UBS UBILAB / Crypto AG）人才输出源；
4. **Cornell University（美东 UTC-5）**：Fred Schneider / Robbert van Renesse / Emin Gün Sirer 分布式共识与 P2P 声誉系统、早期 `EUROCRYPT` 通用电子货币研究与 Éva Tardos 机制设计学派。

### 原始抓取与防限流补采记录（零绕过反爬）

| 通道 / 目标机构 | OpenAlex 机构 ID & 时区 | 检索窗口与双查询组 | 采集状态与原始体量 | 严格相关性过滤后作品数（1990–2008） |
|---|---|---|---|---:|
| **Stanford University** | `I97018004`（美西 UTC-8） | `ecash_crypto`（p1–p2）+ `p2p_bft`（p1–p2）+ `crypto.stanford.edu` / `~dabo/` 主页 | ✅ 6/6 HTTP 200（4.74 MB） | **61** |
| **Carnegie Mellon University** | `I74973139`（美东 UTC-5） | `ecash_crypto`（p1–p2，限流退避补采成功）+ `p2p_bft`（p1–p2） | ✅ 4/4 OpenAlex HTTP 200（3.55 MB）；CMU SCS 旧归档页 HTTP 502 如实跳过 | **49** |
| **ETH Zurich** | `I35440088`（欧洲 UTC+1） | `ecash_crypto`（p1）+ `p2p_bft`（p1–p2，限流退避补采成功） | ✅ 3/3 OpenAlex HTTP 200（4.11 MB）；`crypto.ethz.ch` TLS EOF 如实跳过 | **32** |
| **Cornell University** | `I205783295`（美东 UTC-5） | `ecash_crypto`（p1，限流退避补采成功）+ `p2p_bft`（p1–p2） | ✅ 3/3 OpenAlex HTTP 200（3.48 MB） | **34** |
| **合计（去重跨校合著）** | 4 校联合（16 份有效快照，15.88 MB） | 剔除医学/戒酒互助会（*Alcoholics Anonymous*）/基因组/社会学假阳性后 | 全部写入 [`provenance_manifest_phase3.json`](../raw/provenance_manifest_phase3.json)（SHA-256 存证） | **173 篇核心文献** |

---

## 2. 去重与分层漏斗（相对既有 4,960 人池的净增量）

[`phase3_build_pool.py`](../scripts/phase3_build_pool.py) 对 173 篇严格相关作品中的所有作者逐一校验 **OpenAlex 逐作者机构隶属（`direct_inst_match`）**（防止仅因跨校合著被误判为 4 校校友），并与 Stage 1（4,864 人）+ Phase 2（净增 96 人）合计 **4,960 人** 既有总池做严格去重：

| 分层指标 | 人数 | 说明 |
|---|---:|---|
| 既有合并总池（Stage 1 + Phase 2） | **4,960** | 覆盖既有全仓库、MIT/Cambridge/Berkeley、Putnam 与专利池 |
| Phase 3 解析独立作者总计 | **364** | 跨 Stanford / CMU / ETH Zurich / Cornell 173 篇核心文献 |
| — 其中：**4 校直接隶属净新增作者** | **163** | 此前 4,960 人库中完全未收录的 4 校本校研究者/毕业生 |
| — 其中：全部净新增作者（含外部合著者） | **267** | 含跨校/工业界联合合著者 |
| — 其中：`P3_TIER1_NETNEW_MULTIDOMAIN` | **27** | **核心猎物池**：净新增、4 校直接隶属、非知名教授、横跨 ≥2 能力域（密码学 + 货币/支付 + P2P/BFT） |
| — 其中：`P3_TIER2_CROSS_INTERSECTION` | **24** | 既在 4,960 库内又直接隶属 4 校的**跨通道强交集**（如 `Aaron F. Archer` 命中 Putnam ∩ Cornell，`Ben Lynn` / `Philippe Golle` 命中密码顶会 ∩ Stanford） |
| — 其中：`P3_TIER3_SINGLE_DOMAIN_DIRECT` | **107** | 4 校直接隶属单域作者（含 PayCash、ECC 实现等专项节点） |
| — 其中：`P3_CONTROL_FACULTY_OR_KNOWN` | **83** | 知名终身教授与公开对照人物（Dan Boneh、Ueli Maurer、Emin Gün Sirer、Fred Schneider 等），单列避免污染消失节点检索 |
| — 其中：`P3_EXTERNAL_COAUTHOR` | **123** | 非 4 校直接隶属的外部合作者 |
| **最新累计供给侧总池（严格直接隶属口径）** | **5,123** | `4,960 + 163` |
| **最新累计供给侧总池（全量含合著者口径）** | **5,227** | `4,960 + 267` |

---

## 3. Phase 3 Top 12 跨校高信号样本开源核验与分诊矩阵

> **证据与伦理声明**：以下 12 名样本均从 [`phase3_expansion_pool.csv`](../data/phase3_expansion_pool.csv) 经客观能力与去重规则筛出（覆盖全部 4 所高校），全部信息严格来源于公开学术文献与公开机构档案；本分诊仅评估「2008 年前跨学科能力覆盖、年代与时区硬边界、工业界/消失节点特征」，**绝不构成任何中本聪身份归因**。

| 排名 | 姓名 | 来源高校与通道 | 推算出生窗 | 2008–2010 核实时区 | 工业界转向 / 消失特征 | Phase 3 分级 | 核心一手事实摘要 |
|---:|---|---|---|---|---|---|---|
| **1** | **Dr. Garth R. Goodson** | **CMU**（净新增） | 约 **1975–1976**（Waterloo 本科 → CMU 博士 2004-08） | **美西 UTC-8**（NetApp 硅谷） | **2004 博士毕业即离校转入 NetApp 从事闭源 C/C++ 企业存储与容错工程** | **Phase 3 Tier S（核心保留）** | **滑铁卢大学 B.A.Sc.（加拿大英语背景！）** + CMU ECE 博士（2004，导师 Gregory Ganger）；**Q/U 与 PASIS** 拜占庭容错（BFT）可扩展服务核心作者（`SOSP 2005` / `DSN 2004`，719 引）；后在 NetApp 深耕大规模生产存储静默数据损坏与纠删码容错 |
| **2** | **Dr. Jay J. Wylie** | **CMU**（净新增） | 约 **1975–1976**（Waterloo B.A.Sc. 1998 → CMU 博士 2005） | **美西 UTC-8**（HP Labs 帕洛阿尔托） | **2005 博士毕业离校入 HP Labs 主导分布式 BFT 与纠删码归档系统** | **Phase 3 Tier S（核心保留）** | **滑铁卢大学系统设计工程 B.A.Sc.（1998，加拿大英语背景！）** + CMU Parallel Data Lab 博士（2005）；合著 ***Fault-Scalable Byzantine Fault-Tolerant Services***（Q/U 协议，`SOSP 2005`）与拜占庭容错纠删码存储；2005–2010 在 HP Labs 帕洛阿尔托主导高生存力存储架构 |
| **3** | **Dr. Markus A. Stadler** | **ETH Zurich**（净新增） | 约 **1968–1971**（ETH 博士 1996） | **欧洲 UTC+1**（瑞士楚格 Crypto AG） | **1997 后从学术圈彻底消失：ETH → 瑞士联合银行 UBS UBILAB → Crypto AG（1999–2015+）** | **Phase 3 Tier S（核心保留）** | Ueli Maurer 门下 1996 博士（5 篇 1995–1996 奠基论文累计 **1,362 引**）：**公平盲签名（Fair Blind Signatures）**、***Digital Payment Systems with Passive Anonymity-Revoking Trustees***、公开可验证秘密共享（PVSS）与离散对数零知识证明；1997 在 **UBS 银行实验室**研究电子支付，1999 起在 **Crypto AG** 主导底层加密硬件与安全系统研发（软注：瑞士德语区 / UTC+1 边缘） |
| **4** | **Michael Harkavy** | **CMU**（净新增，修正 OpenAlex 拼写 `Hakavy`） | 约 **1972–1976**（CMU 1996–1998 研究生） | **美东 UTC-5**（1999 后转入闭源工业界） | **1999 后彻底从公开学术文献蒸发（非博士 / 早期工业界消失节点）** | **Phase 3 Tier S（核心保留）** | CMU J. D. Tygar 门下；**1996 年直接与本库 Tier S #02 余仕斌（Bennet S. Yee）合著 *Anonymous Atomic Transactions*（USENIX EC '96）**；1998 年以 *Electronic Auctions with Private Bids*（秘密共享与安全多方计算）获 USENIX 最佳学生论文奖并参与 **NetBill** 电子支付协议，1999 后全网学术静默 |
| **5** | **Dr. Ben Lynn** | **Stanford** ∩ Stage 1 CryptoVenue | 约 **1978–1981**（Stanford 博士 2007） | **美西 UTC-8**（Google 2007–2017） | **2007 博士毕业即离校入 Google 任全职软件工程师（2007–2017，后赴 DFINITY）** | **Phase 3 Tier A（高信号保留）** | Dan Boneh 门下博士；**BLS 短签名**共同发明人；独立编写并维护广为流传的 **C 语言双线性对密码库 `PBC`**；具备澳大利亚/英联邦英语背景与顶尖 C 密码工程功底（软约束：2007–2011 处于 Google 全职核心工程期，且出生年偏晚边缘） |
| **6** | **Stefano D'Amiano** | **Cornell**（净新增） | 约 **1970–1973**（Cornell CS M.Eng. 1990s 中期） | **美东 UTC-5**（华尔街 / Bank of America） | **康奈尔非博士 `M.Eng.` 毕业后彻底离开 CS 学界，转入华尔街量化金融（任美银董事总经理）** | **Phase 3 Tier A（高信号保留）** | 1994 年在 `EUROCRYPT '94` 合著 ***Methodology for Digital Money based on General Cryptographic Tools***（通用密码学工具构建电子货币方法论）；随后转向华尔街量化与银行核心业务，亲历 2008 金融危机（软约束：意大利背景 + 投行高管日常负载） |
| **7** | **Dr. Beverly Yang** | **Stanford**（净新增） | 约 **1976–1978**（Stanford CS 博士 2004） | **美西 UTC-8**（Google Research） | **2004 博士毕业后转入 Google Research 工业界** | **Phase 3 Tier A（高信号保留）** | Hector Garcia-Molina 门下博士；***PPay: Micropayments for Peer-to-Peer Systems***（**1,359 引**，提出可转让 P2P 电子硬币与欺诈检测机制）第一作者（软约束：专长偏分布式数据库与 P2P 检索，缺少底层 ECC/Win32 密码实现证据） |
| **8** | **Dr. Aaron F. Archer** | **Cornell** ∩ **Stage 1 Putnam** | 约 **1976**（Harvey Mudd 1998 级第一名 → Cornell 博士 2004） | **美东 UTC-5**（AT&T Shannon Labs 2004–2013） | **2004 博士毕业后转入 AT&T 香农实验室研究部（2004–2013）** | **Phase 3 Tier A（跨通道保留）** | **Putnam 数学竞赛 × 康奈尔运筹学博士（Hertz 学者，导师 Éva Tardos）**；专攻理性主体离散优化、防作弊组合拍卖与算法博弈论（软约束：直接密码学协议与 P2P 工程足迹较弱） |
| **9** | **Ildar M. Khamitov** | **CMU**（净新增） | 约 **1974–1980**（CMU 2003–2004） | 美东 / 商业支付工业界 | **2004 后离开学术发表，转入全球电子支付系统商业工程** | **Phase 3 Tier A（高信号保留）** | 与 CMU Jon M. Peha 合著 ***PayCash: A Secure Efficient Internet Payment System***（2003–2004，支持灵活匿名与反欺诈的互联网电子现金系统），随后转入商业电子支付架构工程（注：CMU 同期的 **Lei Tang** 1995–1996 *Protocols for Micropayments in Distributed Systems* 亦属同类早期微支付学术消失节点） |
| **10** | **Dr. Philippe Golle** | **Stanford** ∩ Stage 1 CryptoVenue | 约 **1974–1976**（Stanford 博士 ~2002） | **美西 UTC-8**（PARC 帕洛阿尔托 2003–2011） | PARC 首席研究员 → Google | **Phase 3 Tier B（时间窗重载降权）** | 能力契合度极高（合著**工作量证明通信/存储原语**、*Uncheatable Distributed Computations*、*Incentives for Sharing in P2P Networks*），**但 2008 年狂发 16 篇论文、2009 年发 13 篇论文**，正值比特币核心编码窗的学术产出绝对峰值，时间负载冲突显著（且法国背景属软信号） |
| **11** | **Dr. Kevin S. Walsh** | **Cornell**（净新增） | 约 **1978–1981**（Cornell 博士 ~2008） | **美东 UTC-5**（康奈尔 → 圣十字学院） | 走高校教职路线（College of the Holy Cross），非闭源工业界消失节点 | **Phase 3 Tier B（教职路径/域偏置）** | Emin Gün Sirer 门下博士，主导 **Credence** 去中心化 P2P 声誉系统与 **Nexus OS** 可信内核；但主要从事 OS/教职工作，缺乏电子现金与货币/概率融合足迹 |
| **12** | **Dr. Michael Hamburg** | **Stanford**（净新增） | 约 **1984**（Harvard 本科 2006 → Stanford 博士 2011） | **美西 UTC-8**（斯坦福在读博士） | 2006–2011 斯坦福博士在读，后赴 Cryptography Research / Rambus | **Phase 3 Tier B（年龄与博士期排除）** | 顶级椭圆曲线与 C/C++ 密码工程大师（Ed448-Goldilocks、Elligator、Strobe 发明人），**但生于约 1984 年（偏小，落出 1965–1978 核心窗）且 2006–2011 正值斯坦福博士在读高峰** |

---

## 4. Phase 3 核心结构性发现与后续建议

1. **「滑铁卢大学本科 → CMU 拜占庭容错博士 → 硅谷闭源存储工业界」隐秘通道浮现**：Phase 3 一次性在 CMU 拜占庭容错（Q/U & PASIS）组捕获了两位**同时满足滑铁卢加拿大英语教育背景 + 约 1975–1976 出生波峰 + BFT 分布式容错博士 + 2004–2005 离校转入美西硅谷（UTC-8）闭源大厂（NetApp / HP Labs）**的净新增高信号样本——**Garth R. Goodson** 与 **Jay J. Wylie**。
2. **ETH Zurich × 瑞士银行业/加密工业界的「彻底消失节点」验证**：**Dr. Markus A. Stadler** 完美印证了供给侧方法论的假设——1995–1996 年在 ETH Zurich 写下 5 篇被引用超 1,300 次的电子现金与盲签名奠基论文，经瑞士联合银行 UBILAB 过渡后，1999 年转入闭源加密硬件厂商 Crypto AG，此后在公开学术检索中彻底静默近 20 年。
3. **CMU 1996–1998 电子支付生态与本库既有 Tier S 节点形成直接谱系连接**：净新增消失节点 **Michael Harkavy** 不仅参与 CMU NetBill 与隐私电子拍卖，更于 1996 年直接与本库 Tier S #02 **Bennet S. Yee** 合著 *Anonymous Atomic Transactions*，并在 1999 年后彻底淡出公开学术界。
4. **下一阶段建议（按证据回报率排序）**：
   - **优先动作 A**：为前一步骤（Tier A 10 人深审）中新晋的两位 **Group 1B** 高契合样本——**Jeffrey Robert Burstein**（1975 年生 MIT 1998 Win32 `MicroMint` DLL 实作 + 28 年全网蒸发）与 **Michael J. Wiener**（加拿大渥太华 UTC-5 + 86%–98% 句末双空格 + 英美混拼 + Entrust/Irdeto C++ 密码架构）——建立与 `#01`–`#09` 同规格的 6 章节双语全景档案（`#10`、`#11`）；
   - **优先动作 B**：对 Phase 3 新筛出的 4 名 **Phase 3 Tier S** 样本（Garth R. Goodson、Jay J. Wylie、Markus A. Stadler、Michael Harkavy）启动一手论文 PDF / 专利 / 开源代码元数据深审（重点核查其 2008–2011 公开时间窗与双空格/工程栈特征）。
