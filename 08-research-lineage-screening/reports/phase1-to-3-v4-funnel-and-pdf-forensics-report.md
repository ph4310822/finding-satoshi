# Phase 1–3 报告：V4 科研谱系 8,366 人全通道建池、双峰低谷初筛、PDF 元数据扫描与批量 OSINT 分流

> **报告日期**：2026-12-31  
> **上游蓝图与承接报告**：[`methodology-and-plan.md`](../methodology-and-plan.md)、[`phase0-evergreen-faculty-rescue.md`](phase0-evergreen-faculty-rescue.md)  
> **核心可复现脚本与产物**：
> - Phase 1A/1B 多通道建池：[`phase1_build_v4_pool.py`](../scripts/phase1_build_v4_pool.py) + [`phase1b_complete_channels.py`](../scripts/phase1b_complete_channels.py) → [`phase1_v4_master_pool.csv`](../data/phase1_v4_master_pool.csv) / [`phase1_summary.json`](../data/phase1_summary.json)
> - Phase 2 双峰与低谷精筛：[`phase2_v4_bimodal_screen.py`](../scripts/phase2_v4_bimodal_screen.py) → [`phase2_top160_enriched.csv`](../data/phase2_top160_enriched.csv) / [`phase2_summary.json`](../data/phase2_summary.json)
> - Phase 3A 原始 PDF 自动化扫描：[`phase3_pdf_and_metadata_scanner.py`](../scripts/phase3_pdf_and_metadata_scanner.py) → [`phase3_pdf_forensics.csv`](../data/phase3_pdf_forensics.csv) / [`phase3_summary.json`](../data/phase3_summary.json)
> **伦理与方法论声明**：严格基于公开合规学术元数据与开放获取 PDF；全程坚持「缺失公开证据 = 0 分（绝不扣分、不作硬性排除）」；绝不对任何真实个人作出中本聪身份指认。

---

## 一、Phase 1：四大全新科研谱系通道建池（净新增 7,394 位研究者）

针对全栈工程审计确立的 **~88% 广义博士/科研训练谱系**（尤其是非典型 Windows 教职 28% + 企业/国家实验室科学家 26%）以及旧 `07` 池缺失研究院技术报告、英国/北美应用安全重镇与 BFT/系统安全顶会的四大结构性盲区，Phase 1 通过 OpenAlex + Crossref + arXiv 三源无重复抓取完成了 V4 扩展总库建设（期间因 OpenAlex IP 限流与 DBLP 启用 Anubis 反爬页面，Phase 1B 严格遵守合规边界，零绕过地全面切换至 Crossref 公开 API 与 arXiv 官方导出接口）：

### 1.1 四大通道采集明细与总库统计

| 采集通道 | 覆盖目标（1994–2008 核心窗口） | 贡献独立作者数 | 战略补盲意义 |
|---|---|---:|---|
| **通道 A：企业/国家级研究院** | MSR Cambridge UK (158)、MSR Redmond (98)、HP Labs US (200) & HP Labs Bristol UK (152)、IBM Research (198) & Almaden (152)、AT&T Labs (200) & Bell Labs (99)、PARC (108)、SRI (191)、MITRE (157)、Sandia National Labs (198) | **4,080** | 直击画像 2（26% 研究院科学家），完整补齐天然使用 Windows/MSVC/Office 且仅写研究原型的 MSR UK/US 与 HP Labs Bristol/Palo Alto/Princeton |
| **通道 B：英美应用安全/密码/EE 重镇** | RHUL ISG (191)、Bristol (175)、Waterloo CACR (100)、Purdue CERIAS (86)、JHU (99)、Georgia Tech (93)、Imperial (75)、Edinburgh (97)、UT Austin (92)、UMich (97)、UCSD (85)、UCL (96) | **2,606** | 补齐旧 `07` 仅限美系 13 校纯 CS 系的盲区，重点注入**英国（UTC+0 + 英式拼写）与加拿大滑铁卢（UTC-5）**应用密码/安全重镇 |
| **通道 C：BFT 共识与系统安全顶会** | PODC (120)、IEEE S&P (120)、ACM CCS (120)、DSN (120)、ESORICS (120)、SAC (120)、CT-RSA (118) | **1,141** | 补齐拜占庭容错、状态机复制、系统安全内存防卫与应用密码实现主场 |
| **通道 D：跨学科原语交集 + arXiv 预印本** | 6 组 Crossref 精准原语检索（e-cash 原型、BFT+激励、时间戳/Merkle、PoW/Puzzle、ECC 实现、P2P Sybil 经济学，共 593 篇）+ arXiv 1994–2008 `cs.CR`/`cs.DC` 预印本（124 篇，附直链 PDF） | **899** | 跨学科捕获未进入固定会议/实验室目录的独立/交叉研究者 |
| **Phase 1 合并去重总计** | 与 `07` 池重叠 **828 人** | **8,222** | **净新增 7,394 人（西方/未知地域 7,166 人）；跨 ≥2 通道 427 人，跨 ≥3 通道 66 人，带公开链接 7,352 人** |

---

## 二、Phase 2：合并 Phase 0（8,366 人）双峰初筛与 Crossref 精确时间线消歧

Phase 2 将 Phase 1 的 8,222 人与 Phase 0 回捞的 299 名非顶流活跃学者合并，形成 **8,366 位独立研究者**的 V4 联合总池：

1. **首层清洗与预筛**：剔除 248 名已知顶流名人/已完审 `07` 样本（确保 V4 优先把算力聚焦在**全新发现**上，待 Phase 4 再与 `07` Round 3 Top 10 对称并轨）与 414 例东亚/澳洲机构人员，共 **3,688 人**达到 `pre_score >= 34` 预筛阈值。
2. **精确消歧时间线与 Lull 测算**：对预筛 **Top 150**（其中 **102 人为 `07` 池从未触及的净新增研究者**，**132 人具企业/国家实验室背景**）执行 Crossref 按作者姓氏+名字精确消歧的 CS/密码/分布式年度发文直方图查询（`1985–2022`），过滤掉 1 例澳大利亚非西方节点（QUT `Ed Dawson`）后，保留 **149 名西方/未知地域高信号候选人**（见 [`phase2_top160_enriched.csv`](../data/phase2_top160_enriched.csv)）。

---

## 三、Phase 3A：原始 PDF 实现章节与 Producer 元数据自动化扫描

对 Phase 2 胜出的 **Top 70** 西方/未知地域候选人运行纯标准库 PDF 取证引擎 [`phase3_pdf_and_metadata_scanner.py`](../scripts/phase3_pdf_and_metadata_scanner.py)，在**严格执行“无开放 PDF = 0 分不扣分”**的前提下，自动拉取并解压分析了 **17 位候选人的 25 篇开放获取 PDF 原件**（全部存证于 `08-research-lineage-screening/raw/pdfs/`）：

| 扫描指标 | 结果 | 关键观测 |
|---|---:|---|
| 扫描候选人数 | 70 | 覆盖 Phase 2 全部最高分科研实验室与高校重镇节点 |
| 成功抓取并解压正文/元数据的候选人 | **17 人（25 篇 PDF）** | 其余多数为 IEEE/ACM 付费墙 DOI 链接，按原则记 `0` 分并在 Phase 4 针对终审名单定向补抓 IACR ePrint / arXiv / 机构仓储原件 |
| 检出 Windows/Office/Acrobat Distiller 元数据 | **6 人** | `Yair Frankel`（Acrobat 5.0 Windows）、`Indranil Gupta`（Acrobat Distiller 7.0.5 Windows）、`Nigel Paul Smart`、`Liqun Chen`、`Bernardo A. Huberman`、`Christof Paar`（Acrobat Distiller 4.05） |
| 检出英式拼写 / 英美混拼 | **3 人** | `Steve A. Schneider`（RHUL，英式拼写 + 100% `cannot`）、`Laurent Massoulié`（MSR UK，英式拼写）、`Indranil Gupta`（英美混拼 `1/8`） |
| 检出 `can not` 分写或叠词笔误软警告 | **2 人** | `Yair Frankel`（1995 Springer 合著 PDF 出现 `cannot/can not = 6/2`）、`Kevin Lai`（2004 arXiv PDF 出现 1 处叠词） |

---

## 四、Phase 3B：Top 30+ 高信号净新增/回捞节点批量 OSINT 分流表

结合 Phase 2 排序与 Phase 3A PDF 扫描结果，我们对最具代表性的 **30 位企业/国家实验室、英美密码重镇及 Phase 0 回捞候选人**进行了批量一手 OSINT 履历核验（聚焦确切博士年份、出生窗、2007–2011 实际所在国家/时区、公开工作负荷、原生语言与工程疤痕）：

### 4.1 明确淘汰的 21 位高分假阳性 / 冲突节点（确保进入 Phase 4 的极高纯度）

| 排除类别 | 核验淘汰名单与客观一手依据 |
|---|---|
| **硬物理 / 已故 / 东亚澳洲迁徙（6 人）** | **Stefek Zaba**（HP Labs Bristol，**2007-03-26 逝世**，享年 47 岁，硬物理排除）；**Wenbo Mao**（HP Labs Bristol → 2000s 末迁回中国任 **EMC Research China 院长** + 后创 Daoli Cloud，时区与高管排除）；**Ed Dawson**（澳大利亚 QUT，UTC+10）；**Shipeng Li / Guobin Shen**（Microsoft Research Asia 北京，UTC+8）；**Minglu Li**（上海交大，UTC+8）；**Fatima Patel2 / Bruno Popov1 / Noah Sarkar1 等**（`parj.org` 异常合成元数据噪声，已识别剔除） |
| **高曝光高管 / 创业 CEO / 标准组织主席（5 人）** | **Neil Daswani**（Phase 0 `lull=0.712` 回捞节点：2008 年离职 Google 联合创立 **Dasient** 并任高管，2007 出版 Apress 专著，同时联合执掌 Stanford 高级安全认证项目）；**Graeme Proudler**（HP Labs Bristol：TCG 技术委员会主席直至 2013，TPM 主规范编辑，2008–10 高频欧洲暑期班授课）；**Mike Dahlin**（UT Austin 知名讲席教授，2007–08 密集发表 Zyzzyva/BAR 后转 Google）；**Nigel Paul Smart**（Bristol 密码组掌门人，顶流高曝光教授）；**Christof Paar**（德国波鸿鲁尔大学讲座教授，UTC+1，硬件/智能卡密码权威） |
| **2007–2010 顶会超高产 / 纯理论或生产疤痕明显（10 人）** | **Manuel Costa**（MSR Cambridge VP/Distinguished Engineer：2008 IEEE S&P WIT + 2008 TOCS + 2009 USENIX Security Baggy Bounds 密集发表，且深耕内存安全/边界检查编译器工具链，与中本聪零边界检查原型 C++ 存在明显工程疤痕摩擦）；**Ramarathnam Venkatesan**（MSR Redmond Principal Researcher：2008 PLDI + 2009 四篇软件混淆/超级优化论文，同时协作 MSR India）；**Thomas Holenstein**（瑞士 ETH/MSR 博士后：2007 STOC、2008 EC、2009 TCC、2010 EUROCRYPT 密集理论高产）；**Miranda Mowbray**（HP Labs Bristol：2007–10 密集发表云计算与法律/治理论文，如 *The Fog over the Grimpen Mire* 2009，纯代数出身无 C++ 系统线）；**Fabien Coelho**（法国巴黎高矿教授/CRI 副主任，UTC+1，法语母语，主业编译器与并行架构）；**Ayalvadi J. Ganesh**（2007 从 MSR UK 转 Bristol 数学系，2008–10 密集发随机图论并获 2010 ACM SIGMETRICS 最佳论文）；**Dan (Daniel R.) Page**（Bristol 讲师，专注缓存侧信道与硬件加密工程）；**Keith A. Harrison**（1980 入职 HP，推算生于 ~1958 偏年长上缘，主攻 IBE/QKD）；**Charalampos Manifavas**（希腊背景，转入轻量级物联网与移动安全教学）；**Binh Dao Vo & Kiew Yoong Wei**（2005–06 UC Berkeley 研究生合写 WhoPay，时间线偏年轻且缺乏独立后续科研深耕证据） |

### 4.2 晋级 Phase 4 五维对抗性深度取证的 9 位 V4 净新增/回捞终极候选人

经过 8,366 → 3,688 → 149 → 70 → 30 的四级收口，以下 **9 位**（除 Ilya Mironov 系 Phase 0 回捞外，其余 8 位均从未在 `07` 轮建档或深审）进入 **Phase 4 一手 PDF 原件与五维对抗性深度审计**：

1. **Dr. John Charles Malone-Lee**（英国布里斯托大学密码组 2004 博士，UTC+0，*Modifications of ECDSA* + 签名/签密安全，后期淡出学界转入工业界）
2. **David Soldera**（英国 HP Labs Bristol 可信电子服务实验室，UTC+0，椭圆曲线 Tate Pairing 实现者，2003 后彻底离开学界，后任 EA 安全架构师）
3. **Dr. Nicholas (Nick) Howgrave-Graham**（英国巴斯大学 1998 博士 → 布里斯托 → IBM Research → 美国东岸波士顿 NTRU/Security Innovation UTC-5，**旅美英裔应用密码学家**）
4. **Dr. David Jao**（MIT 1998 → 哈佛 2003 数学博士 → **Microsoft Research Redmond 2003–2006** → **加拿大滑铁卢大学 CACR 2006–至今 UTC-5**，椭圆曲线离散对数专家）
5. **Dr. Peter S. Gemmell**（UC Berkeley 1993 博士，导师图灵奖得主 Manuel Blum → **Sandia 国家实验室 / UNM**，1995–97 匿名电子现金与可追踪找零专家，**2002 后从公开学界彻底消失**）
6. **Dr. Yair Frankel**（哥伦比亚大学 1993 博士 → **Sandia / CertCo / 德意志银行纽约 UTC-5 (2007–09)**，Fair Off-Line E-Cash + Proactive RSA，2000–2011 学术完全静默，PDF 检出 Windows Acrobat 元数据）
7. **Dr. Ilya Mironov**（Phase 0 `#1` 回捞：斯坦福 2003 博士，导师 Dan Boneh → **Microsoft Research Silicon Valley 2003–2014**，P2P 激励 + Merkle-Damgård 哈希 + SHA-256/RC4 密码分析，`lull=0.485`）
8. **Dr. Kevin Lai**（斯坦福博士 → UC Berkeley → **HP Labs Palo Alto**，分布式代币市场资源分配系统 **Tycoon** 核心架构师 + P2P 激励机制）
9. **Dr. John R. Douceur**（**Microsoft Research Redmond**，2002 年 **Sybil 攻击**发明人 + *Lottery Trees* SIGCOMM '07 + *FARSITE* Windows C++ 分布式拜占庭存储系统）
