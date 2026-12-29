# Phase 4 终极上游盲区扩容报告：Oxford / UCL / Princeton / Toronto / NYU / UIUC（1990–2008 密码学与 P2P/BFT 样本池）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/phase4-upstream-expansion-report.md)  
> **日期**：2026-12-29  
> **状态**：已完成（供给侧累计独立人物池由 **5,227 人** 扩容至 **5,423 名直接隶属 / 5,669 名全量独立人物**，覆盖全球 **13 所顶级高校** + Putnam + IACR/密码顶会 + arXiv + 工业界专利簇）  
> **执行脚本**：[`phase4_upstream_fetch.py`](../scripts/phase4_upstream_fetch.py)、[`phase4_build_pool.py`](../scripts/phase4_build_pool.py)  
> **结构化产物**：[`provenance_manifest_phase4.json`](../raw/provenance_manifest_phase4.json)、[`phase4_expansion_summary.json`](../data/phase4_expansion_summary.json)、[`phase4_expansion_pool.csv`](../data/phase4_expansion_pool.csv)、[`phase4_shortlist.csv`](../data/phase4_shortlist.csv)

---

## 1. Phase 4 扩容范围与 6 校全量抓取实况

继 Stage 1–4（MIT 等）、Phase 2（Cambridge、UC Berkeley、Putnam 1989–1993、工业界专利）与 Phase 3（Stanford、CMU、ETH Zurich、Cornell）之后，Phase 4 对欧美英加最后 **6 所顶级密码学、分布式系统与概率/数论高校** 进行 1990–2008 双主题收官拉网（12/12 HTTP 200，0 限流缺口，原始体量 **9.31 MB**）：

| 目标高校 | OpenAlex 机构 ID & 时区 | 采集状态与原始体量 | 清洗考古/历史/纯数论假阳性后有效作品数（1990–2008） |
|---|---|---|---:|
| **University of Oxford** | `I40120149`（英国 UTC+0） | ✅ 2/2 HTTP 200（1.72 MB） | **18** |
| **University College London (UCL)** | `I45129253`（英国 UTC+0） | ✅ 2/2 HTTP 200（1.50 MB） | **34** |
| **Princeton University** | `I20089843`（美东 UTC-5） | ✅ 2/2 HTTP 200（1.69 MB） | **81** |
| **University of Toronto** | `I185261750`（加拿大 UTC-5） | ✅ 2/2 HTTP 200（1.72 MB） | **69** |
| **New York University (NYU)** | `I57206974`（美东 UTC-5） | ✅ 2/2 HTTP 200（0.89 MB） | **32** |
| **Univ. of Illinois Urbana-Champaign (UIUC)** | `I157725225`（美中 UTC-6） | ✅ 2/2 HTTP 200（1.79 MB） | **82** |
| **合计（去重跨校合著）** | **6 校 12 份快照（9.31 MB）** | 严格剔除“拜占庭考古/马赛克/玻璃/教堂”与纯代数几何假阳性；SHA-256 存证于 [`provenance_manifest_phase4.json`](../raw/provenance_manifest_phase4.json) | **312 篇核心 CS/密码文献** |

---

## 2. 去重增量与全库规模（累计突破 5,669 人）

[`phase4_build_pool.py`](../scripts/phase4_build_pool.py) 与既有 Stage 1 + Phase 2 + Phase 3 全部 **5,227 名**独立人物严格去重，并校验逐作者机构隶属：

| 分层指标 | 人数 | 说明 |
|---|---:|---|
| 既有累计总池（Stage 1 + Phase 2 + Phase 3） | **5,227** | 此前全量独立人物池 |
| Phase 4 解析独立作者总计 | **562** | 覆盖 6 校 312 篇严格相关作品 |
| — 其中：**6 校直接隶属净新增作者** | **300** | 此前 5,227 人库中从未收录的本校研究者 |
| — 其中：全部净新增作者（含外部合著者） | **442** | 含跨校/工业界合作者 |
| — 其中：`P4_TIER1_NETNEW_MULTIDOMAIN` | **69** | 净新增、直接隶属、非知名教授、多域交叉样本 |
| — 其中：`P4_TIER2_CROSS_INTERSECTION` | **41** | 与前序库形成跨通道交集（如 `Chris Hall` Counterpane ∩ Princeton、`Prashant Puniya` NYU ∩ CryptoVenue、`Douglas Stebila` Oxford ∩ Stage 1） |
| — 其中：`P4_CONTROL_FACULTY` | **43** | 6 校知名终身教授对照池 |
| **最终累计供给侧总池（严格直接隶属口径）** | **5,423** | `5,123 + 300` |
| **最终累计供给侧总池（全量含合著者口径）** | **5,669** | `5,227 + 442` |

---

## 3. Phase 4 Top 8 跨校高信号样本核验分诊表

| 排名 | 姓名 | 来源高校与通道 | 推算出生窗 | 2008–2010 核实时区 | 工业界转向 / 消失特征 | Phase 4 分级 | 核心一手事实摘要 |
|---:|---|---|---|---|---|---|---|
| **1** | **Dr. Prashant Puniya** | **NYU** ∩ Stage 1 CryptoVenue | 约 **1977–1981**（NYU Courant 博士 2007 夏） | **美东 UTC-5**（纽约德意志银行 / 花旗量化） | **2007 博士毕业即离校转入华尔街量化金融（Citigroup 2007 → Deutsche Bank 2008–2012！）** | **Phase 4 Tier S（Group 2 量化密码消失节点）** | Yevgeniy Dodis 博士；合著 ***Merkle-Damgård Revisited***（`CRYPTO 2005`，635 引，深度解剖 SHA 迭代哈希长度扩展漏洞）与 ***What if We Are Stuck with SHA?***（`ACNS 2008`）；2008 金融危机期间直任华尔街投行量化风控（软约束：印度背景 + 投行量化岗 + 无 P2P/Win32 足迹） |
| **2** | **Dr. Chris Hall** | **Princeton** ∩ Stage 1 Counterpane | 约 **1973–1976**（Princeton 数学博士 2003） | **加拿大东部 UTC-5**（西安大略大学） | **Counterpane 工业界应用密码工程师 → 普林斯顿数学博士 → 加拿大数论教职** | **Phase 4 Tier S（Group 2 应用密码+椭圆曲线）** | 1990s 末在 Bruce Schneier 旗下 **Counterpane** 与 John Kelsey、Niels Ferguson、David Wagner 共同设计 **Twofish**（AES 决赛算法）与 PRNG 密码分析；2003 获普林斯顿数论/算术几何博士（专攻椭圆曲线），后任教加拿大西安大略大学（软约束：高校纯数学教职路径） |
| **3** | **Dr. Matthew John Leslie** | **Oxford**（净新增） | 约 **1978–1981**（Oxford DPhil 2005–2006） | **英国 UTC+0**（牛津 / 英国） | **2006 后从学术发表彻底消失** | **Phase 4 Tier A（英国 DHT/P2P 消失节点）** | 牛津计算实验室研究 ***Reliable Data Storage in Distributed Hash Tables*** 与 ***Replication Strategies for Reliable Decentralised Storage***（`ARES 2006`，英式 `-ised` 拼写），为 CERN 大型强子对撞机 SAM-Grid 构建去中心化 P2P 存储；缺密码/电子现金证据 |
| **4** | **Dr. Samuel M. Weber** | **Toronto**（净新增） | 约 **1966–1972**（Toronto 本硕 → Cornell 博士） | **美东 UTC-5**（IBM T.J. Watson / NSF） | 多伦多大学 → 康奈尔 → **IBM T.J. Watson 研究员** | **Phase 4 Tier A（加拿大 BFT 与可信系统）** | 与 Vassos Hadzilacos 在多伦多合著二元拜占庭协议通信复杂度；长期任职 IBM Research 从事可信软件架构与程序流安全监控（缺电子现金/ECC 足迹） |
| **5** | **Dr. A. Murat Fiskiran** | **Princeton**（净新增） | 约 **1975–1980**（Princeton EE） | 美东 / 工业界 | 2005 后离开普林斯顿硬件/ECC 学界 | **Phase 4 Tier A（ECC 架构消失节点）** | 普林斯顿 Ruby B. Lee 实验室，专攻椭圆曲线密码（ECC）指令集扩展与二元有限域加速负载分析（偏硬件架构，缺 P2P/货币足迹） |
| **6** | **Dr. Antonio R. Nicolosi** | **NYU** ∩ Stage 1 | 约 **1977–1980**（NYU 博士 2007） | 美西/美东（Stanford → Stevens） | 高校教职路线（Stevens Institute of Technology） | **Phase 4 Tier B（教职路径）** | David Mazières & Yevgeniy Dodis 联合指导，构建去中心化 `P2PCast` 组播系统，走学术教职路径 |
| **7** | **Dr. Gregory A. Koenig** | **UIUC**（净新增） | 约 **1974–1980**（UIUC PPL） | 美中 UTC-6（UIUC / HPC） | 高性能计算（HPC）集群容错方向 | **Phase 4 Tier B（超算硬件域偏置）** | UIUC `Charm++`（C++）拜占庭硬件异常检测 *ByzwATCh*，纯超算集群容错，零密码货币交集 |
| **8** | **Dr. Douglas Stebila** | **Oxford** ∩ Stage 1 | 约 **1980–1982**（Oxford MSc 2004 → Waterloo PhD 2009） | **澳大利亚布里斯班 UTC+10**（QUT 2009–2010） | 学术教职路线（QUT → McMaster → Waterloo） | **Phase 4 Tier B（时区与博士期排除）** | 2004 牛津硕士即研究 ECC 与 Web TLS 集成，2009 滑铁卢博士毕业后赴**澳大利亚 QUT（UTC+10）**任博士后/讲师，与中本聪时区及博士答辩窗双重冲突 |

---

## 4. Phase 4 收官评价（边际收益收敛信号）

经过 Stage 1–4 + Phase 2 + Phase 3 + Phase 4 四轮累计 **13 所顶级高校 × 5,669 名独立人物** 的供给侧全量覆盖，可以清晰观察到**边际收益收敛效应**：
- **Phase 1–2（MIT / Cambridge / Berkeley / Putnam / 工业界专利）** 贡献了全库绝大多数 Group 1A/1B 核心样本（Michael Szydlo、Bennet Yee、Jeffrey Burstein、Michael J. Wiener）；
- **Phase 3（Stanford / CMU / ETH / Cornell）** 成功捕获 1 名新晋 Group 1B（**Michael Harkavy**）与 1 名欧洲标杆 Group 2（**Markus A. Stadler**）；
- **Phase 4（Oxford / UCL / Princeton / Toronto / NYU / UIUC）** 虽再增 442 名净增作者并发现 **Prashant Puniya**（SHA 漏洞博士 → 华尔街德银量化）与 **Chris Hall**（Twofish 共同设计者 → 普林斯顿椭圆曲线博士），但已未再出现新的 Group 1A/1B 级突破——表明当前公开学术/专利上游通道的高置信度核心池已基本饱和。
