# 面向「~88% 学术/科研训练谱系」的新一代初筛与深挖方案（V4 路线图）

> **立项依据**：基于本仓库最新完成的 [satoshi-full-stack-engineering-capability-audit.md](../01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md)（Bitcoin v0.1.0 六大子系统 × 10 个 2000–2008 同期开源项目源码逐行解剖），中本聪呈现全栈一致的「**S 级第一性原理科学直觉 × 六域全线缺失专职公网生产疤痕**」双峰特征，主观贝叶斯后验高达 **~88%** 指向广义「博士/科研训练谱系」——包括**非典型/具 Windows 背景的高校教授与院系研究员（28%）**、**工业界/国家研究院科学家（26%）**、**前学术独立研究者（22%）**与**传统高校教授（12%）**。
>
> **核心战略转向**：既然 ~88% 概率出身科研谱系，中本聪在 1990s–2000s 极大概率留下了**公开可检索的学术论文、学位论文、研究院技术报告或专利**。本方案专门针对既有 [07-supply-side-screening/](../07-supply-side-screening/) 在此结论下暴露出的**五大结构性盲区**，重构一套从「多源建池 → 自动化漏斗初筛 → PDF 实现章节与元信息扫描 → 批量 OSINT 分流 → 五维对抗性深度取证」的端到端执行方案。
>
> **伦理与方法论红线**：严格基于公开合规档案与学术文献；坚持「缺失公开证据 = 0 分（绝不扣分）」原则；严格区分硬事实与推断；绝不对任何真实个人作出中本聪身份指认。
>
> **编制日期**：2026-12-31
>
> **§6.4 / §6.5 口径校准注记（2026-12-31 Phase 4 同步更新）**：根据 [`satoshi-full-stack-engineering-capability-audit.md`](../01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md) 最新补充的 **§6.4（中本聪是“问题驱动的 BFT 圈外人”，非 CRYPTO/STOC/PODC 纯形式化证明派）** 与 **§6.5（排除纯发 paper 型学者，强化单兵 Windows C++98 交付史）**，在 Phase 4 终审与后续 Phase 5 中，**通道 C（PODC/DISC 等传统 BFT 顶会）核心常青作者不再作为正向加分项，而是作为“BFT 核心圈内人反向摩擦 / 排雷对照组”使用**（详见 [`phase4-v4-grand-synthesis-and-final-ranking.md`](reports/phase4-v4-grand-synthesis-and-final-ranking.md) 对 John R. Douceur 与 Peter S. Gemmell 的校准复盘）。

---

## 一、先诊旧疾：以最新工程结论复盘 `07-supply-side-screening` 的五大盲区

既有 `07` 轮已建成 5,664 人去重池与 19+ 份高质量档案，成果极扎实，但对照新的 **~88% 科研谱系 + Windows/MSVC/OpenOffice + 零专职生产疤痕** 画像，暴露出五个此前被系统性漏掉或误杀的巨大盲区：

| # | 旧方案（`07`）结构性盲区 | 误杀 / 漏筛的对应高概率画像 | 新方案（`08` / V4）修正策略 |
|---|---|---|---|
| **1** | **一刀切过滤“在职常青教授/高产学者”**：Round 3 v2 将 `254` 名高校教授 + `132` 名（`≥15` 篇且 `≥2012`）常青学者 = **386 人直接移出幸存池** | 直接错杀 **画像 1（28%）+ 画像 2（26%）+ 画像 4（12%）= 66%**！中本聪完全可能是 2007–2010 年处于学术休假/发表低谷、2011 后恢复正常产出的在职教授或研究院科学家 | **Phase 0 立即解封这 386 人**；把“永久消失”判据升级为**「2007–2010 发表断崖/低谷检测器（Sabbatical / Lull Detector）」** |
| **2** | **缺失「工业界 & 国家级研究院技术报告全集」**：旧池主要抓高校论文与 5 个学术会议，从未系统拉取 1995–2008 年研究院技术报告库 | 直接漏掉 **画像 2（26% 研究院科学家）**——尤其是天然使用 **Windows XP + MSVC + Office**、只写研究原型的 **Microsoft Research（剑桥 UK & 雷德蒙德 US）**、**HP Labs**（注意 Round 3 新冒头的 `#4` Ellis Chi 与 `#5` Tomas Sander 竟然都出自 HP Labs！）、**IBM Research**、**Bell/AT&T Labs**、**DEC/Compaq SRC**、**RSA Labs / PARC / SRI** | **新建通道 A**：全量抓取 1995–2008 年 **MSR-TR、HP Labs HPL-TR、IBM RC/RJ、Bell/AT&T、SRC-RR、RSA Labs** 等研究院技术报告与作者目录 |
| **3** | **过度集中于 13 所顶级高校的纯 CS 理论系**：纯 CS 理论系 2000s 压倒性使用 Linux + LaTeX，与中本聪的 Windows XP + MSVC + OpenOffice 存在生态摩擦 | 漏掉 **画像 1（28%）** 中高比例分布的**应用数学、物理、电子工程（EE）、信息安全专门院系、金融工程/运筹系**以及欧美应用安全强校（如英国 **RHUL ISG、Bristol、Imperial、Edinburgh、Warwick**；北美 **Waterloo CACR、Purdue CERIAS、Georgia Tech、Johns Hopkins、UMich、UT Austin、UCSD、Wisconsin**） | **新建通道 B**：按**学科主题 + 应用安全/EE/应用数学重镇**扩池，不再仅按 CS 综合排名前 13 校建池 |
| **4** | **会议与期刊漏掉「BFT 共识 + 系统安全 + 应用密码」核心主场**：旧池仅抓 `FC / IPTPS / PETS / WEIS / ACM EC / IACR` | 漏掉大量擅长**拜占庭容错、分布式时间戳、系统级内存/栈安全防卫（对应 `IMPLEMENT_RANDOMIZE_STACK`）、应用密码原型**的研究者 | **新建通道 C**：补齐 1995–2008 年 **PODC / DISC / DSN / SRDS**（共识/BFT）、**USENIX Security / IEEE S&P / ACM CCS / NDSS / ACSAC / ESORICS**（系统安全）与 **J. Cryptology / IEEE TIT** 交叉作者 |
| **5** | **缺少把「全栈工程能力指纹」变成自动化筛选算子的工具**：旧打分仍偏重“P2P 客户端/密码库履历”，未利用论文原件里的实现细节与 PDF 工具链痕迹 | 无法自动区分“懂理论且写过 Windows C++ 研究原型的通才”与“纯理论证明者”或“大型开源生产老兵” | **新增两大自动化取证算子**：① **论文 `Implementation / Evaluation` 章节 C++/Win32/OpenSSL/BDB/模拟原型关键词扫描器**；② **1995–2008 原始 PDF 元数据扫描器（Word/OpenOffice/Windows 字体 vs 纯 Linux TeX）** |

---

## 二、新方案整体架构：五阶段端到端漏斗（Phase 0 – Phase 4）

```text
[Phase 0: 存量解封] 既有 5,664 人池中被误踢的 386 名在职教授/研究员 + Round 3 Top 20 并轨
        +
[Phase 1: 四大新增上游通道建池]（目标净新增 6,000–12,000 独立研究者）
  ├── 通道 A：工业界/国家研究院技术报告（MSR Cambridge/Redmond、HP Labs、IBM、Bell/AT&T、SRC、PARC、RSA Labs）
  ├── 通道 B：欧美应用安全/密码/EE/应用数学/物理重镇（RHUL、Waterloo、Bristol、Purdue、JHU、Georgia Tech 等）
  ├── 通道 C：补全核心会议（PODC/DISC/DSN + USENIX Sec/S&P/CCS/NDSS/ACSAC/ESORICS, 1995–2008）
  └── 通道 D：1995–2008 跨学科精准引文与概念交集（Feller 1957 概率/赌徒破产 × 密码/时间戳/BFT/电子现金 + 专利）
        │
        ▼  合并去重总库（预计 12,000–18,000 独立人物）
[Phase 2: 自动化多维初筛引擎]（目标收口至 300–500 高信号池）
  ├── 过滤 1：硬物理与显性排雷（东亚/澳洲常驻、明显年代越界、非 CS/数学撞词、公开知名比特币/顶流明星）
  ├── 过滤 2：2007–2010「发表断崖 / 学术休假检测器（Lull Index）」+ 永久消失节点并行保留
  ├── 过滤 3：跨学科原语交集打分（密码/ECC × 分布式/BFT/时间戳 × 概率/博弈/货币 × 系统原型）
  └── 过滤 4：工程疤痕反向排雷（降权大型公网 P2P / 密码库 / 编译器 / 金融核心清算专职老兵）
        │
        ▼  Top 300–500 高信号池
[Phase 3: 论文原件「实现章节 + PDF 元数据 + 轻量 OSINT」批量深筛]（目标收口至 30–50 短名单）
  ├── 算子 1：批量抓取代表作 PDF → 扫描 Implementation/Prototype 章节（C++/Windows/MSVC/OpenSSL/BDB/GUI/仿真）
  ├── 算子 2：PDF 元数据扫描（Creator/Producer 是否含 Word/OpenOffice/Win32 工具链痕迹；注意仅作加分、不作硬排除）
  ├── 算子 3：批量 OSINT 核验 2007–2011 真实在职机构、时区与公开负荷（剔除 2008–10 全职高曝光高管/顶会劳模）
  └── 算子 4：缺失 = 0 对称重算 → 输出 V4 Top 30–50 短名单
        │
        ▼  Top 30–50 短名单
[Phase 4: 五维对抗性一手深度取证与证伪闭环]（产出 Top 15–20 终极六板块双语档案）
  ├── 维度 1：物理时间线与昼夜作息（UTC 05–11 睡眠谷底 + 2007–2010 窗口负荷）
  ├── 维度 2：不可逆「时间箭头」书写精度审计（1995–2008 独作原件拼写误差率、`cannot` vs `can not`、双空格、母语语法）
  ├── 维度 3：双峰工程能力一致性审计（是否兼具“科学严谨 + 单人 C++/Windows 原型能力 + 无六域专职生产疤痕”）
  ├── 维度 4：原语知识谱系闭环（时间戳/Merkle/Hashcash/b-money/Feller/BFT/激励机制）
  └── 维度 5：主动风格伪装敏感性复核（区分硬排除 vs 软信号，避免误杀）
```

---

## 三、分阶段详细执行设计

### Phase 0：存量池 48 小时速赢（解封 386 名被误杀在职学者）

在拉取任何新数据之前，直接对既有 `07-supply-side-screening/` 本地已存的 5,664 人全库执行零成本重算：

1. **提取被 Round 3 v2 移出的 `254`（知名/常青教授）+ `132`（`≥15` 篇且 `≥2012`）= `386` 人名单**；
2. **仅保留真正不可争议的公开排除项**（如已被充分审计的顶级密码明星/公开比特币早期参与者/东亚澳洲常驻/生年明显 `<1960` 或 `>1982` 者）；
3. 对剩余的**低调在职教授与研究院资深科学家**计算 **2007–2010 发表低谷指数（Lull Score）**：
   $$\text{Lull}(i) = 1 - \frac{\text{Papers}_{2007\text{–}2010}(i) / 4}{\max\!\left(\text{Papers}_{2002\text{–}2006}(i) / 5,\; \text{Papers}_{2011\text{–}2015}(i) / 5,\; 0.5\right)}$$
   - **高信号特征**：2002–2006 年产出稳定（每年 1–4 篇），**在 2007–2010 年突然跌至 0–1 篇/年（疑似闭门写比特币或学术休假）**，2011 年后又恢复发表或彻底低调；
4. 将 Phase 0 捞出的高 Lull + 高跨学科得分学者（预计 20–40 人）直接送入 Phase 3 核验。

---

### Phase 1：四大新增上游建池通道（直击 ~88% 科研谱系的核心盲区）

全部通过可复现 Python 脚本拉取公开 API / 归档并保存原始快照与 SHA-256：

#### 通道 A：工业界与国家级研究院技术报告库（主攻画像 2：26%）
- **目标机构（按与 Windows C++ + 应用密码/分布式安全契合度排序）**：
  1. **Microsoft Research（MSR Cambridge UK & MSR Redmond US）**：抓取 `MSR-TR-1995` 至 `MSR-TR-2008`（via OpenAlex institution ID + Microsoft Research Archive / DBLP / CiteSeerX）。*战略价值极高*：MSR 剑桥同时满足 **英国英式/英美混拼 + UTC+0 + 伦敦《泰晤士报》 + 顶级密码/分布式/概率科学家 + 原生 Windows XP/MSVC/Office 环境 + 只写研究原型**！
  2. **HP Labs（Princeton / Palo Alto / Bristol UK）**：抓取 `HPL-1995` 至 `HPL-2008` 技术报告全集（HP Labs Bristol 在英国、HP Labs Princeton 有 Stuart Haber 坐镇且已命中 `#4` Ellis Chi 与 `#5` Tomas Sander！）。
  3. **IBM Research（T. J. Watson / Almaden / Zurich）**、**Bell Labs / AT&T Labs Research**、**DEC / Compaq SRC (`SRC-RR`)**、**Xerox PARC / SRI / RSA Labs / Certicom Research / Entrust / MITRE**（1995–2008 安全/密码/分布式/支付技术报告与论文）。
- **字段保留**：作者名、机构分部（精确到城市/时区）、年份、标题、摘要、PDF 直链、合作者列表。

#### 通道 B：非纯 CS 院系与应用安全/密码/EE/应用数学重镇（主攻画像 1：28% & 画像 3：22%）
- **重点补全高校（补齐旧 13 校之外的 1995–2008 密码/安全/分布式/应用数学重镇）**：
  - **英国/爱尔兰（高优先级，补足英式拼写 + UTC+0 盲区）**：Royal Holloway University of London (**RHUL ISG**，全英最大信息安全研究生院)、University of Bristol（密码组）、Imperial College London、University of Edinburgh、University of Warwick、University of Manchester、University of Southampton、Trinity College Dublin（通过 **British Library EThOS** / OpenAlex / 各校开放仓储）。
  - **北美（补足加拿大 UTC-5 与美国工程/安全强校）**：University of Waterloo (**CACR**，含硕博与技术报告)、Purdue (**CERIAS**)、Johns Hopkins (Information Security Institute)、Georgia Tech、UT Austin、University of Michigan、UCSD、UW-Madison、University of Maryland、Columbia、Brown、UPenn。
- **重点覆盖院系**：不再限定 CS 系，显式纳入 **Electrical Engineering (EE)、Applied Mathematics、Physics、Information Security、Operations Research & Financial Engineering** 的硕博论文与青年教职/博士后。

#### 通道 C：补全核心系统安全与分布式共识会议（1995–2008，via DBLP API）
- **分布式共识与拜占庭容错**：`PODC`、`DISC`、`DSN`、`SRDS`、`OPODIS`（1995–2008）。
- **系统安全与应用密码**：`USENIX Security`、`IEEE S&P (Oakland)`、`ACM CCS`、`NDSS`、`ACSAC`、`ESORICS`、`SAC (Selected Areas in Cryptography)`、`CT-RSA`（1995–2008）。
- **系统原型与网络**：`SOSP`、`OSDI`、`NSDI`、`USENIX ATC`（1995–2008，仅筛含安全/P2P/容错/存储关键词者）。
- **筛选条件**：提取 1995–2008 年间在**至少 2 个不同主题簇**出现，或在单一核心主题（时间戳、电子现金、拜占庭容错、Sybil 防御、ECC、哈希树、微支付）有直接代表作的欧美作者。

#### 通道 D：精准概念/引文交叉与早期独立研究者回捞（主攻画像 3：22% & 画像 5：8%）
- **OpenAlex / Crossref 扩展引文与全文检索（1990–2008）**：
  - 引用 **Feller (1957/1968)** + 计算机安全/密码/分布式/排队/破产概率交叉论文；
  - 主题交叉：`(byzantine OR consensus OR timestamp OR merkle) AND (incentive OR economic OR payment OR cash OR sybil OR proof-of-work OR puzzle)`；
  - 专利补网（USPTO / Lens.org，1995–2008）：发明人同时拥有 **学术论文（OpenAlex 匹配）+ 闭源安全/支付/ECC/分布式专利** 的“学界→工业界跨界研究者”。

---

### Phase 2：V4 自动化初筛与「双峰工程加权」打分引擎（收口至 300–500 人）

严格遵循「**缺失公开证据 = 0 分，绝不扣分**」原则，升级为面向「88% 科研谱系 + 双峰工程画像」的 100 分制初筛模型（先过滤掉硬物理冲突：明确东亚/澳洲常驻、明确 1960 前已成名资深教授或 2009 后才发首篇论文者、非 CS/数学撞词）：

| 评分板块 | 满分 | 细分指标（全部可由 Phase 1 结构化元数据自动计算） | 与全栈工程审计结论的对应关系 |
|---|---:|---|---|
| **A. 硬边界匹配** | **+20** | 学术活跃起止年对应 `1965–1978` 出生窗（+10）；欧美时区 `UTC-8..UTC+0`（+10，英/加/美东优先） | 锁定生理时区与 C++98 世代 |
| **B. 跨学科原语交集** | **+35** | 命中 4 域覆盖度：密码/ECC/哈希树（+10）、分布式/BFT/时间戳/防 Sybil（+10）、电子现金/微支付/货币激励/博弈（+9）、概率论/随机过程/Feller（+6） | 复现中本聪 S 级第一性原理理论底座 |
| **C. 科研栖息地 × Windows 原型加分** | **+25** | 隶属高契合研究院（MSR / HP Labs / IBM / Bell / Certicom / RSA Labs 等）或 EE/应用数学/信息安全交叉院系（+10）；论文标题/摘要显露**系统原型实现/实验评测/Windows/C++**而非纯数学抽象证明（+15） | 精准命中画像 1–3（消解纯 Linux/LaTeX 教授摩擦） |
| **D. 2007–2010 时间窗口特征** | **+20** | **两条并行加分轨（取较高值，不再误杀在职学者！）**：① 2007–2010 发表断崖/低谷指数 $\text{Lull} \ge 0.6$（+15~20）；② 1995–2007 发表 1–6 篇后转入闭源/学术静默（+15~20） | 同时捕获“学术休假/低谷在职学者”与“退隐独立研究者” |
| **E. 工程疤痕反向排雷（仅实锤扣分）** | **0 ~ -30** | 若实证为大型公网 P2P 客户端主程（-15）、底层基础密码库作者（-15）、语言 VM/编译器核心作者（-15）、大厂规范化开源明星/高管（-15）、2008–2010 顶会超高产劳模（≥6 篇第一/主要作者，-15） | 直接落地全栈六子系统“无专职生产疤痕”排雷结论 |

---

### Phase 3：核心创新环节——「原件实现章节 + PDF 元数据 + 批量 OSINT」自动化深筛（300–500 → 30–50 人）

这是 V4 方案相比旧方案最具穿透力的技术武器。对 Phase 2 胜出的 **Top 300–500 人**，自动拉取其 1995–2008 年间 1–3 篇公开 PDF 原件（OpenAlex OA 链接、机构仓储、CiteSeerX/Wayback、IACR），运行三大自动化脚本：

1. **算子 1：`Implementation / Experimental Evaluation` 章节代码指纹扫描器**
   - 自动抽取论文中的实现/实验章节，检索以下**高诊断力词簇**：
     - **强正向（研究型 Windows C++ 通才）**：`C++`, `Visual C++`, `MSVC`, `Windows XP`, `Windows 2000`, `Windows NT`, `Win32`, `MFC`, `wxWidgets`, `OpenSSL`, `Berkeley DB`, `Crypto++`, `prototype implementation`, `desktop client`, `simulator`;
     - **强反向（提示不同技术栈，作软参考而非硬一票否决）**：仅用 `Java`, `OCaml`, `Haskell`, `Coq`, `Isabelle`, `Python`, `Perl`, `Linux kernel module` 且终生无 C++ 迹象。
2. **算子 2：原始 PDF 工具链元数据扫描器（`pypdf` / `pdfinfo`）**
   - 批量读取 1998–2008 年原始 PDF 的 `Creator` / `Producer` / 内嵌字体 / 页面尺寸（US Letter vs A4）与时区偏移：
     - 若检出 `OpenOffice.org` / `Microsoft Word` / `Acrobat Distiller (Windows)` / `MiKTeX (Windows)` + Windows 字体（Times New Roman / Arial）→ **显著加分**（与中本聪 Windows XP + OpenOffice 办公环境高度吻合）；
     - 若全量均为 Unix `dvips`/`pdfTeX` + `LaTeX` → **不作硬淘汰**（高校合著论文常由合作者或会议模板编译），仅记录为基线特征。
3. **算子 3：轻量批量 OSINT 清洗与分流**
   - 批量核验 300–500 人的 2007–2011 履历（LinkedIn/学术主页/Wayback/专利/新闻），迅速剔除：
     - 明确在 2008–2010 年担任高曝光高管/CEO/军政要职或全职高负荷开源维护者；
     - 明确移居东亚/澳洲时区或 2009 前已去世者；
     - 同名撞人噪声。
   - 收口输出 **V4 Top 30–50 深度候选短名单**（与既有 Round 3 Top 10 无缝并轨排序）。

---

### Phase 4：五维对抗性一手深度取证与证伪闭环（Top 30–50 → Top 15–20 终极全景档案）

对进入 Top 30–50 的每位候选人，按统一 6 板块双语全景档案规范执行**对抗性证伪审计（核心目标不是“找巧合凑像”，而是“主动寻找不可逆硬反证”）**：

1. **物理时间线与昼夜作息审计（最强硬过滤）**
   - 检索其邮件列表、Usenet、博客、Git/SVN、RFC、Wiki 或评论区带精确 UTC 时间戳的发言，对比中本聪 **05:00–10:59 UTC 睡眠谷底**；核验 2007-05 至 2011-04 期间是否具备持续单兵开发与高频论坛答疑的物理时间窗口。
2. **不可逆「时间箭头」书写精度审计（复用 Szydlo 排雷范式）**
   - 抽检候选人 **1995–2008 年独作论文、学位论文、简历或早期网页原件**（绝只以合著文章定论）：
     - 核查低级拼写/叠词误差率（中本聪 ~8 万词几乎 0 低级叠词/错拼）；
     - 核查 `cannot` vs `can not`、`e-mail` vs `email`、英美混拼倾向（重点留意**英国/加拿大/旅美英裔学者**）；
     - 核查纯文本/HTML/邮件中的句末双空格率（仅作加分与软参考，防止误杀主动风格伪装者）。
3. **双峰工程能力一致性审计（本方案核心新维度）**
   - 若候选人留有任何公开/教学/研究原型代码或技术报告实现细节，重点检验：
     - **正向**：是否能独自打通系统原型（数据结构、序列化、密码调用、简易 UI/仿真）？
     - **反向**：是否展现出与 Bitcoin v0.1.0 冲突的“专职生产疤痕”（如资深高并发异步网络引擎、专业密码库常量时间实现、大型企业级模块化架构与完善 TDD 单元测试）？
4. **原语知识闭环与隐秘连接点核验**
   - 检验其早期作品是否独立触及白皮书核心谱系（Merkle 树、Haber–Stornetta/Massias 时间戳、Hashcash/工作量证明、b-money/匿名电子现金、Feller 概率论/泊松攻击模型、拜占庭容错、防 Sybil 机制）。
5. **主动风格伪装鲁棒性与伦理合规复核**
   - 明确标注每条证据属于**硬物理排除**还是**软风格参考**；保留全部一手 URL、Wayback 快照与 SHA-256 哈希；绝不下任何身份指认结论。

---

## 四、建议落地节奏与目录规划

为保证每一步都可复现、可审计且与既有 `07-supply-side-screening/` 清晰解耦，建议在 `08-research-lineage-screening/` 下按四个里程碑推进：

| 里程碑 | 核心动作 | 预计耗时 / 产出 | 阶段验收标准 |
|---|---|---|---|
| **M1（立即启动：Phase 0）** | 编写 `phase0_rescue_386_faculty.py`，解封既有 5,664 池中被误踢的 386 名在职教授/研究员，计算 `2007–2010 Lull Index` 与双峰打分 | 脚本 + CSV + `reports/phase0-evergreen-faculty-rescue.md` | 捞出并完成 Top 15–25 此前被误杀的在职教授/研究院科学家首轮审计 |
| **M2（Phase 1：新通道建池）** | 优先编写 **通道 A（MSR Cambridge/Redmond + HP Labs + IBM/Bell/SRC 技术报告）** 与 **通道 B/C（RHUL/Waterloo/Bristol/Purdue/JHU + PODC/USENIX Sec/S&P/CCS）** 抓取脚本 | `scripts/`、`raw/`（含 SHA-256）、`data/v4_master_pool.csv` | 净新增 6,000–12,000 名欧美科研人员，且 MSR/HP Labs/RHUL/Waterloo 覆盖率完整 |
| **M3（Phase 2–3：自动化初筛与 PDF 实现章节扫描）** | 运行 V4 双峰打分引擎缩至 300–500 人；批量拉取公开 PDF 执行 `Implementation` 章节 + `PDF Producer` 元数据扫描 + 轻量 OSINT 分流 | `scripts/pdf_impl_and_meta_scanner.py` + `reports/v4-top50-shortlist.md` | 产出与 `07` Round 3 Top 10 并轨后的 **V4 统一 Top 30–50 短名单** |
| **M4（Phase 4：五维深度取证）** | 对 V4 Top 15–20 新晋高优先节点逐一执行五维一手取证与时间箭头审计，补建标准 6 板块双语全景档案 | `profiles/` 双语档案 + `reports/v4-grand-synthesis.md` | 每位终极候选人均有完整一手证据链、无未核实断言、可独立复现 |

> **建议第一步立即执行 `M1（Phase 0）` + `M2 通道 A（MSR Cambridge/Redmond & HP Labs 技术报告全量建池）`**：前者无需额外抓网即可在几分钟内检验“我们之前是不是亲手把真命天子踢进了 386 人常青教授排除桶”，后者则直接打穿与中本聪 Windows/MSVC/Office + 博士级科研原型画像契合度最高的第一大外部金矿。
