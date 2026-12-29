# Phase 2 盲区扩容报告：剑桥/伯克利技术报告、Putnam 1989–1993 缺失波峰与工业界 ECC/电子现金专利池

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/phase2-blind-spot-expansion-report.md)  
> **日期**：2026-12-29  
> **状态**：已完成（供给侧总独立人物库由 4,864 人扩容至 **4,960 人**，并新增 15 名高信号跨学科/工业界/非博士盲区一手核验档案）  
> **执行脚本**：[`phase2_expand_fetch.py`](../scripts/phase2_expand_fetch.py)、[`phase2b_fetch.py`](../scripts/phase2b_fetch.py)、[`phase2c_mit_dspace_expand.py`](../scripts/phase2c_mit_dspace_expand.py)、[`phase2_build_and_filter.py`](../scripts/phase2_build_and_filter.py)、[`phase2_emit_shortlist.py`](../scripts/phase2_emit_shortlist.py)  
> **结构化产物**：[`provenance_manifest_phase2.json`](../raw/provenance_manifest_phase2.json)、[`phase2_expansion_summary.json`](../data/phase2_expansion_summary.json)、[`phase2_expansion_pool.csv`](../data/phase2_expansion_pool.csv)、[`phase2_shortlist.csv`](../data/phase2_shortlist.csv)

---

## 1. Phase 2 扩容目标与原始采集实况（含零绕过反爬透明记录）

Stage 4 复盘指出了 Stage 1–4 的三大剩余供给侧盲区：① MIT 之外的名校技术报告与非博士论文库；② Putnam 1989–1993 缺失年份（精准对应 **1969–1973 出生波峰**）；③ 闭源工业界 ECC/电子现金/时间戳专利发明人。Phase 2 定向补齐这三条通道，同时严格遵守**零绕过反爬/验证门**原则：

| 扩容通道 | 数据源与时间窗 | 采集结果 | 解析产出 | 透明状态记录 |
|---|---|---|---|---|
| **`E1_CAMBRIDGE_TR`** | **University of Cambridge Computer Laboratory** 全量官方 BibTeX（`UCAM-CL-TR.bib`，2.32 MB，**英国 UTC+0**） | ✅ HTTP 200 | 扫描 1988–2008 年共 **591 份完整报告（含全文摘要）** → 主题精准命中 **59 份 / 62 人** | 完整覆盖 Ross Anderson 安全组与剑桥计算机实验室 MPhil/PhD/TR 体系 |
| **`E1_BERKELEY_TR`** | **UC Berkeley EECS Technical Reports**（`1990–2008` 连续 19 个年度官方索引页，2.2 MB，**美西 UTC-8**） | ✅ 19/19 HTTP 200 | 扫描 1990–2008 年共 **2,695 份技术报告（B.S./M.S./Ph.D.）** → 主题精准命中 **33 份 / 56 人** | 完整覆盖 David Wagner、Doug Tygar、John Kubiatowicz、Ion Stoica 等安全/P2P/密码学门下非博士与博士报告 |
| **`E2_PUTNAM_89_93`** | **Putnam 数学竞赛 1989–1993**（*American Mathematical Monthly* 官方年报，**北美 UTC-8..UTC-5**） | ✅ 补齐 5 年 | 收录 **73 条 Winning Teams & Putnam Fellows 记录 / 46 人** | 精准补上 Kedlaya HTML 归档缺失的 **1969–1973 出生波峰**，立刻捕获 `secp256k1` 标准作者 **Daniel R. L. Brown** |
| **`E3_IND_PATENTS`** | **1995–2008 工业界核心专利与标准集群**（Certicom / SECG / Surety / CyberCash / Counterpane / ZKS） | ✅ 核验建档 | **7 个核心工业界专利/标准簇 / 20 名核心发明人** | 覆盖 `US 7,110,538`（GLV）、`SEC 1/SEC 2`（`secp256k1`）、`US 5,136,646` / `5,307,412`、`US 5,870,473` 等 |
| *受阻/限流源（严格跳过）* | Waterloo UWSpace（Anubis PoW 反爬门）、Waterloo CACR（HTTP 403）、CMU SCS（502）、Stanford InfoLab（502）、MIT DSpace 追查（429） | ⏭️ 如实记录跳过 | 0（全部写入 [`provenance_manifest_phase2.json`](../raw/provenance_manifest_phase2.json)） | 严守安全纪律，不绕过任何 PoW/反爬验证，已清理 4 份无效挑战页 |

### 合并后全库规模（Stage 1 + Phase 2）
- Phase 2 共解析 **172 条高相关作品/获奖/专利记录**，覆盖 **182 名独立人物**（其中相对既有仓库 PhD/P2P 审计为**净新增 140 人**，相对 Stage 1 池为**净新增 96 人**，另有 **86 人与 Stage 1 形成跨通道强交集**）。
- **Stage 1 + Phase 2 累计供给侧独立人物大池达到 4,960 人**。

---

## 2. Phase 2 Top 15 净新增高信号候选人一手核验矩阵

> **证据声明**：以下全部 15 人均为**本仓库此前所有 P2P 审计、11 校 PhD 审计与 Stage 1–4 均未建档的净新增人物**；本表仅记录供给侧能力、年代、时区与工业界转向的客观事实，**绝不构成任何身份归因**。

| 排名 | 姓名 | Phase 2 命中通道 | 实证/推算出生年 | 2008–2010 核实时区 | 工业界转向 / 消失特征 | Phase 2 处置分级 | 核心一手事实摘要 |
|---:|---|---|---|---|---|---|---|
| **1** | **Dr. Daniel R. L. Brown** | **Putnam 1990/91/92** + **Certicom/SECG** + Stage 1 CryptoVenue | 约 **1970–1972**（与 Ian Goldberg 同届 Waterloo 获奖队） | **加拿大东部 UTC-5**（Waterloo/Mississauga） | **1999 起终生工业界密码学家（Certicom Research）** | **Tier S（核心保留）** | Waterloo 博士（2000，论文 ***The Exact Security of ECDSA***）；**SECG `SEC 1`/`SEC 2` 主要起草人（该标准直接定义了比特币曲线 `secp256k1`！）**；2009–2010 起草 IETF RFC 5480 / 5753 / 5758 / 5915 |
| **2** | **Dr. Andrei Serjantov** | **Cambridge TR (2004)** + Stage 1 CryptoVenue | 约 **1976–1978**（Cambridge MA & PhD 2004） | **英国伦敦 UTC+0**（BNP Paribas 量化研究） | **2000 年代中期离开剑桥学界，转入伦敦投行信用量化与电子交易（亲历 2007–2010 金融危机！）** | **Tier S（核心保留）** | 剑桥博士论文 ***On the anonymity of anonymity systems***（与 Danezis/Dingledine/Syverson 共筑 Tor/Mixnet 匿名度量）；任 BNP Paribas Flow Credit Quant Research & Electronic Credit Trading 主管（后曾任 Nym 隐私混币网 CFO） |
| **3** | **Dr. Niels Ferguson** | **工业界专利/密码簇**（DigiCash / Counterpane / Microsoft） | **1965-12-10**（公开实证） | **美西 UTC-8**（微软雷德蒙德） | **DigiCash 电子现金 → Counterpane → 微软 Windows BitLocker 架构师** | **Tier S（核心保留）** | David Chaum 旗下 **DigiCash 早期电子现金密码学家**；Twofish / Skein / Yarrow / Fortuna 共同设计者；Windows BitLocker 核心设计者；**CRYPTO 2007 揭露 NSA 在 NIST `Dual_EC_DRBG` 椭圆曲线中预埋后门**（注：生于荷兰，属软语言信号） |
| **4** | **Dr. Jonathan Herzog** | **Cambridge TR (2005)** + Stage 1 CryptoVenue | 约 **1974–1976**（1997 入 MITRE；MIT PhD） | **美西 → 美东 UTC-5**（2008 离开 NPS 回新英格兰） | **2006–2009 独立密码顾问（评估开源密码库）+ 2008 离校/短暂入 Basho → 2009 入 MIT Lincoln Lab** | **Tier S（核心保留）** | MIT 博士（导师 **Ron Rivest & Silvio Micali**）；合著剑桥 TR ***Robbing the bank with a theorem prover***（与 Rivest、Ross Anderson、Mike Bond）；2008 恰逢经济危机离开创业公司并开展独立密码咨询 |
| **5** | **Dr. Sean Rhea** | **UC Berkeley TR (2000)** + Stage 1 arXiv | 约 **1976–1978**（Berkeley PhD ~2005） | **美西 UTC-8**（加州 Meraki 2007–2010） | **2007 年离开 MIT/Intel 学术研究，转入 Meraki 主导 C++ 分布式后台** | **Tier S（核心保留）** | UC Berkeley **OceanStore** 核心作者、**OpenDHT** 创建者；2007–2010 在 Meraki 用 **C++** 打造大规模分布式网络与自研数据库；**亲手创办开源 C++ 桌面 GUI 软件 GoldenCheetah**（注：已于 2025 年 9 月去世，远晚于 2008–2011 窗口） |
| **6** | **Dr. Tim Deegan** | **Cambridge TR (2007)** | 约 **1978–1980**（Cambridge CS PhD 2006） | **英国剑桥 UTC+0**（XenSource / Citrix） | **2006 博士毕业即入 XenSource/Citrix 核心 Hypervisor 团队** | **Tier A（高信号保留）** | 合著剑桥 `UCAM-CL-TR-703`（2007）***Lazy Susan: dumb waiting as proof of work***；9 年 Xen 底层 **C/C++** 虚拟内存与安全核心开发者 |
| **7** | **Dr. Robert P. Gallant** | **Certicom 专利** + Stage 1 CryptoVenue | 约 1968–1974 | **加拿大东部 UTC-5**（Waterloo/Mississauga） | **Certicom 工业界核心密码研究员** | **Tier A（高信号保留）** | **GLV 椭圆曲线加速算法（`US 7,110,538`）第一发明人**（直接赋能 `secp256k1` 高效标量乘）；并行 Pollard rho/lambda 离散对数求解 |
| **8** | **Robert J. Lambert** | **Certicom 专利** | 约 1966–1973 | **加拿大东部 UTC-5**（Waterloo/Mississauga） | **Certicom / BlackBerry 工业界密码工程师** | **Tier A（高信号保留）** | **GLV 算法（`US 7,110,538`）共同发明人**；专注底层 C/C++ 椭圆曲线侧信道防护、蒙哥马利约减、哈希与 PRNG 专利 |
| **9** | **Dr. Mike Bond** | **Cambridge TR (2004)** | 约 1976–1978（Cambridge PhD 2004） | **英国剑桥 UTC+0**（Cryptomathic） | **2006/2007 离开剑桥 Ross Anderson 安全组，转入 Cryptomathic 任银行安全架构师** | **Tier A（高信号保留）** | 剑桥博士论文 *Understanding Security APIs*（攻破银行 HSM 与 ATM 网络）及 `UCAM-CL-TR-592`；为巴克莱等英国大行构建商业银行加密网关 |
| **10** | **Dr. Joe Hurd** | **Cambridge TR (2003)** | 约 1974–1976（Cambridge Trinity PhD 2001） | **美西 UTC-8**（波特兰 Galois Inc. 2007–2010） | **剑桥 PhD → Friendster → Galois 高保证安全软件工程师** | **Tier A（高信号保留）** | 剑桥 `UCAM-CL-TR` ***Formal verification of probabilistic algorithms***（测度论、随机游走、Miller–Rabin）；2010 年发表椭圆曲线密码形式化验证（偏 Haskell/HOL 栈） |
| **11** | **Jason Waddle** | **UC Berkeley TR (2005)** | 约 1978–1981（Berkeley M.S. ~2005） | **美西 UTC-8**（加州工业界） | **UC Berkeley 非博士 `M.S.` 毕业后离开学界入工业界安全工程** | **Tier A（非博士盲区）** | David Wagner 门下硕士；与 Nikita Borisov 合著 ***Anonymity in Structured Peer-to-Peer Networks***（Chord DHT 熵匿名度量）；持有多项密码与同态认证专利 |
| **12** | **Kai Wei** | **UC Berkeley TR (2005)** | 约 1976–1981 | **美西 UTC-8**（UC Berkeley 2005；后续失踪） | **发表 WhoPay 后从公开学术圈消失** | **Tier A（高信号保留）** | UC Berkeley `UCB/CSD-05-1386`（2005）第一作者：***WhoPay: A Scalable and Anonymous Payment System for Peer-to-Peer Environments***（**用公钥代表数字货币 + P2P 转账 + DHT 实时双花检测！**） |
| **13** | **Dr. Samuel A. Kutin** | **Putnam 1991/1992 Fellow** | 约 **1971–1972**（Harvard 两届 Putnam Fellow） | **美东 UTC-5**（普林斯顿 IDA/CCR） | UChicago PhD (2002) → **IDA 通信研究中心（CCR-P）副主任** | **Tier B（涉密机构软约束）** | 顶尖数学竞赛冠军 + 哈希碰撞分析与量子算术电路专家；长期供职于 NSA 关联涉密机构 IDA/CCR |
| **14** | **Dr. Piotr Zieliński** | **Cambridge TR (2004)** | 约 1977–1980（Cambridge PhD ~2005） | 英国/欧洲 → Google | 剑桥博士毕业后转入 **Google** 分布式系统工程 | **Tier B（背景软约束）** | 剑桥 *Paxos at war*（2004）、*Automatic verification and discovery of Byzantine Consensus protocols*（2007）、2009–2010 与 Feng Hao 合著匿名投票协议（波兰背景属软信号） |
| **15** | **Dr. Chris Karlof** | **UC Berkeley TR (2003)** | 约 1978–1980（Berkeley PhD Feb 2009） | **美西 UTC-8**（加州） | 2009 博士毕业后转入 **Mozilla** 浏览器安全 | **Tier B（博士负载软约束）** | David Wagner & Doug Tygar 联合指导；HMM 密码分析、TinySec、电子投票审计；2007–2009 正值博士答辩与加州电子投票公开审计高峰期 |

---

## 3. Phase 2 扩容核心价值复盘

1. **填补 Putnam 1989–1993 缺失波峰的回报极高**：仅补齐这 5 年官方年报，就立刻把 **Daniel R. L. Brown**（1990–1992 Waterloo Putnam 获奖队成员 → Waterloo ECDSA 博士 → Certicom `secp256k1` 标准主要作者）与 **Samuel A. Kutin** 拉入供给侧全景视野。
2. **英国剑桥 `UCAM-CL-TR.bib` 直接打开了「英国 UTC+0 × 银行/金融密码 × 匿名/PoW/共识」宝库**：一次性捕获 **Andrei Serjantov**（剑桥匿名系统博士 → 伦敦投行 2007–2010 信用量化主管）、**Mike Bond**（剑桥银行 HSM 密码博士 → Cryptomathic 银行安全架构师）、**Tim Deegan**（剑桥 2007 工作量证明论文 → Xen C/C++ 内核工程师）、**Jonathan Herzog**（MIT Rivest/Micali 博士 + 剑桥银行安全论文 → 2008 独立密码咨询）、**Joe Hurd**（剑桥概率算法形式化验证 + ECC 验证）。
3. **UC Berkeley 19 年技术报告（2,695 份）补齐美西 UTC-8 分布式 P2P + 匿名支付盲区**：直接命中 2005 年用「公钥代表数字货币 + DHT 防双花」的 **WhoPay（Kai Wei 等）**、开源 C++ 桌面软件兼 OpenDHT/Meraki 大神 **Sean Rhea**、以及 David Wagner 门下非博士硕士盲区 **Jason Waddle**。
4. **累计 Stage 1–4 + Phase 2 供给侧高契合保留库（Tier S 合计 9 人）**：
   - **Stage 1–4 Tier S（4 人）**：Dr. Michael Szydlo、Dr. Bennet S. Yee、Dr. Moses Liskov、Todd C. Parnell
   - **Phase 2 Tier S（5 人）**：Dr. Daniel R. L. Brown、Dr. Andrei Serjantov、Dr. Niels Ferguson、Dr. Jonathan Herzog、Dr. Sean Rhea
