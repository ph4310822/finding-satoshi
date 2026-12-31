# Phase 4 总报告：V4 科研谱系端到端漏斗（Phase 0–4）五维对抗性深度审计与全库统一总榜（§6.4/§6.5 校准终版）

> **报告日期**：2026-12-31（已同步对齐 [`satoshi-full-stack-engineering-capability-audit.md`](../../01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md) 最新 **§6.4「问题驱动的 BFT 圈外人 / 非纯形式化顶会派」** 与 **§6.5「单兵 Windows C++98 工程交付史」** 双刃剪枝标尺）  
> **适用范围**：合并既有 `07-supply-side-screening`（5,664 人）与本轮 V4 `08-research-lineage-screening`（8,366 人，净新增 **7,394 人**，两代总覆盖去重独立研究者 **13,058 人**）后的全周期对称评估与五维对抗性深度审计。  
> **全链路可复现产物索引**：
> - 方案蓝图：[`methodology-and-plan.md`](../methodology-and-plan.md)
> - Phase 0 报告（386 位被误踢长青教职回捞）：[`phase0-evergreen-faculty-rescue.md`](phase0-evergreen-faculty-rescue.md)
> - Phase 1–3 报告（8,366 人建池、Crossref 消歧时间线、PDF 元数据扫描与批量 OSINT 分流）：[`phase1-to-3-v4-funnel-and-pdf-forensics-report.md`](phase1-to-3-v4-funnel-and-pdf-forensics-report.md)
> - Phase 4 原始 PDF 审计数据（含 SHA-256）：[`phase4_verified_primary_pdf_audit.json`](../data/phase4_verified_primary_pdf_audit.json)
> - 全库 V4 统一总榜结构化表：[`phase4_grand_unified_v4_ranking.csv`](../data/phase4_grand_unified_v4_ranking.csv)
> - 6 份净新增 V4 终极候选人深度档案：[`v4-01-john-r-douceur-profile.md`](../profiles/v4-01-john-r-douceur-profile.md) · [`v4-02-peter-s-gemmell-profile.md`](../profiles/v4-02-peter-s-gemmell-profile.md) · [`v4-03-john-malone-lee-profile.md`](../profiles/v4-03-john-malone-lee-profile.md) · [`v4-04-david-soldera-profile.md`](../profiles/v4-04-david-soldera-profile.md) · [`v4-05-nick-howgrave-graham-profile.md`](../profiles/v4-05-nick-howgrave-graham-profile.md) · [`v4-06-david-jao-profile.md`](../profiles/v4-06-david-jao-profile.md)
>
> **合规与反指认红线声明**：本报告全程仅采用公开学术目录、开放获取 PDF 原件、公开专利及合规网络检索记录，不包含任何私人隐私数据；严格坚持「**缺失公开证据 = 0 分（绝不扣分、不作硬性排除）**」原则，明确分离硬物理反证与软风格线索；**本报告绝不对任何真实个人作出中本聪身份指认**。

---

## 一、V4 端到端全漏斗执行复盘与 §6.4/§6.5 关键自我纠偏

本轮 V4 在完成 8,366 人全通道扩池（较 `07` 净新增 7,394 人，两代合计去重 **13,058 位独立研究者**）并推进至 Phase 4 一手 PDF 精读后，立即对照仓库最新更新的 **§6.4（中本聪是问题驱动的 BFT 圈外人，非 CRYPTO/STOC/PODC 纯形式化证明派）** 与 **§6.5（排除纯发 paper 型学者，强化单兵 Windows C++98 交付史）** 实施了严格的对抗性复审，并完成了**两项极其关键的高分自我纠偏**：

1. **纠偏一：Dr. John R. (JD) Douceur（`+54 → +40`，降出 Top 10 转入 Tier B 对照组）**
   - 初评曾沿用旧 `07` 规则将 Douceur 的 BFT 文献谱系误计为正向 `+6`；但对照 §6.4 逐页复核其独作一手 PDF（*The Sybil Attack*, IPTPS 2002, SHA-256 `18c2cecf...`）可见：Douceur 第 2 页直接沿用 BFT 标准术语、第 5 页致谢 **PBFT 共同发明人 Miguel Castro 本人**、第 6 页直引 Lamport–Shostak–Pease (1982) `[21]` 与 Castro–Liskov PBFT (1999) `[4]`。这说明他正是 **MSR/OSDI/IPTPS/PBFT 核心圈内人**，与中本聪白皮书完全漏引 Lamport '82 与 PBFT '99、直至邮件列表被质询后才借用“拜占庭将军问题”的 **BFT 圈外人** 画像存在直接矛盾（移除 `+6` 正向并计入 `-8` BFT 核心圈内人摩擦），叠加 2008 三顶会并行（`-10`）与大厂系统团队管理者疤痕（`-4`），净分由 `+54` 校准为 **`+40`**。
2. **纠偏二：Dr. Peter S. Gemmell（`+53 → +23`，彻底降级退出 Top 10）**
   - 初评误将其“2002 年后从计算机学界消失 24 年”计为 `+10` 的神秘隐退加分；但跨界深度 OSINT 核实：**Peter S. Gemmell** 离开 UNM 计算机系后入读 **University of New Mexico School of Medicine（2004 获 MD 学位）**，经急诊医学住院医规培（~2004–2007/08），转行成为加州萨克拉门托/罗斯维尔 **Kaiser Permanente 全职急诊科医生**！加之其早年属 UC Berkeley 纯理论派（导师 Manuel Blum，长期合著者 Wigderson/Sudan/Lipton/Naor，零 Windows C++98 交付史），撤销 `+10` 消失加分并计入转行医学（`-12`）与 §6.4/§6.5 纯理论派摩擦（`-8`），净分由 `+53` 校准为 **`+23`**。
3. **联动校准其余纯学术/理论节点**：
   - 对照 §6.4/§6.5，对偏可证明安全形式化规约的 **Dr. John Malone-Lee**（`+46 → +40`）与纯代数数论教授 **Dr. David Jao**（`+41 → +35`）同步补记 `-6` 的“纯学术理论/缺乏单兵 Windows C++98 交付证据”软摩擦；而具备真实 **HP Labs 曲线实现 → 英国 NGS Software Windows/C++ 应用安全 → EA 架构师** 履历的 **David Soldera（`+45`）** 跃升为本轮 V4 净新增最高分幸存者！

```text
[Phase 0] 解封 07 轮误踢的 386 位常青教职 → 299 人重算 2007–2010 Lull 指数
    +
[Phase 1] 四大全新科研谱系通道建池（OpenAlex + Crossref + arXiv，零绕过合规边界）
  ├── 通道 A（12 大企业/国家研究院）：4,080 人
  ├── 通道 B（12 所英美加应用安全/密码重镇）：2,606 人
  ├── 通道 C（7 大 BFT/系统安全顶会 1994–2008）：1,141 人
  └── 通道 D（6 组跨学科原语交集 + arXiv 1994–2008 预印本）：899 人
    │  （Phase 1 去重 8,222 人；净新增 7,394 人；合并 Phase 0 合计 8,366 人）
    ▼
[Phase 2] V4 双峰工程评分 + Crossref 精确消歧时间线（Top 150 精算，剔除 248 名人 & 414 东亚澳洲）→ 149 人
    ▼
[Phase 3] 自动化 PDF 元数据扫描（Top 70 → 25 篇开放 PDF）+ 30 人批量 OSINT 分流 → 淘汰 21 例假阳性 → 9 位 V4 终审
    ▼
[Phase 4 + §6.4/§6.5 对抗性复审] 逐页精读 9 篇一手 PDF（SHA-256 存证）+ 跨界职业核查 + BFT 圈外人纠偏
  ├── 0 位 V4 纯理论/BFT 圈内学者撼动既有 07 Round 3 Top 10（反向强验证了既有 Top 10 极高含金量！）
  ├── 2 位 V4 应用密码/闭源工业界净新增进入 Tier A 紧随观察梯队：David Soldera (+45)、Nick Howgrave-Graham (+42)
  └── 3 位高分初筛样本完成精准排雷/降级：John Douceur (+40, BFT圈内人)、Kevin Lai (+25, 9页9错+Linux)、Peter Gemmell (+23, 转行急诊MD+纯理论)
```

---

## 二、Phase 4 九位 V4 终审候选人一手取证与 §6.4/§6.5 校准总表

| V4 校准排序 | 候选人 | 核心科研谱系与时区 | 一手 PDF 原件核验（SHA-256 前 8 位） | 五维核心正向特征 | §6.4/§6.5 及一手负向实锤 | 正向 / 负向 / **净分** | 建档状态 |
|---:|---|---|---|---|---|---:|---|
| **V4-1** | **David (Dave) Soldera** | **HP Labs Bristol UK** → **NGS Software UK** → **EA**（英国 **UTC+0**） | ePrint `2002/008` 受 Cloudflare 拦截（未绕过，记 `0`） | **最契合 §6.4/§6.5 的 V4 净新增**：英国 UTC+0 + HP Labs 椭圆曲线 Tate Pairing 实现 + 2003 离学术界 + 英国 Windows/C++ 应用安全（NGS）→ EA 游戏架构 | 2008 NGS 漏洞顾问与专职 CVE 挖掘疤痕（CVE-2008-1582，`-4`） | `+49 / -4` / **`+45`** | [`#V4-04`](../profiles/v4-04-david-soldera-profile.md) |
| **V4-2** | **Dr. Nicholas Howgrave-Graham** | **Bath UK PhD '98** → Bristol → IBM → **NTRU / Ab Initio（波士顿 UTC-5）** | `6de23169` *arXiv:1006.1661v2* (2010)：署名 `Ab Initio Software, Lexington, MA`；0 叠词 | **旅美英裔（英式背景 + 美东 UTC-5 双锚）** + 非 BFT 圈内人 + 应用签名/格密码 + 闭源企业软件安全主管 | 2007–10 NTRU/IEEE 1363.1 及多场会议负荷（`-7`）+ 缺公开单兵 Win32 桌面记录（`-2`） | `+51 / -9` / **`+42`** | [`#V4-05`](../profiles/v4-05-nick-howgrave-graham-profile.md) |
| **V4-3 (并列)** | **Dr. John R. Douceur** | **Microsoft Research Redmond**（美西 UTC-8） | `18c2cecf` 独作 *The Sybil Attack* (IPTPS '02)：**Windows Word + `Pscript.dll 5.0` + `Acrobat 4.05`**；0 笔误；`Acknowledgements` + `on-line` | 公钥哈希身份 + `LSBn(hash)=0` PoW + *Lottery Trees* + Windows 桌面生态样本价值极高 | **§6.4 BFT/PBFT 核心圈内人直接矛盾（致谢 Miguel Castro + 直引 Lamport '82 & PBFT '99，`-8`）** + 2008 三顶会并行（`-10`）+ §6.5 团队管理者疤痕（`-4`） | `+62 / -22` / **`+40`** | [`#V4-01`](../profiles/v4-01-john-r-douceur-profile.md) |
| **V4-3 (并列)** | **Dr. John Charles Malone-Lee** | **University of Bristol PhD '04**（英国 **UTC+0**） | ePrint 受 Cloudflare 拦截（未绕过，记 `0`） | 英国母语 UTC+0 + ECDSA 签名缺陷/签密 + 后期淡出公开学界入私企 | 2008–10 仍有 3 篇期刊/会议合著（`-4`）+ §6.4/§6.5 偏可证明安全 ROM 形式化派、无公开 Win32 C++ 工程史（`-6`） | `+50 / -10` / **`+40`** | [`#V4-03`](../profiles/v4-03-john-malone-lee-profile.md) |
| **V4-5** | **Dr. Yair Frankel** | Columbia PhD '93 → Sandia → CertCo → **Deutsche Bank NYC（UTC-5）** | `6125e7a7` & `fd68feed` (CRYPTO '95)：Windows Acrobat 5.0；**`cannot/can not = 8/2`，纯美式 `0/9`** | Fair Off-Line E-Cash + Proactive RSA + 2000–2011 学术完全静默 | PDF 含 `can not` 分写与纯美式 (`-6`) + 2007–10 德银高级金融科技高管负荷与后续美银区块链专利 (`-10`) | `+55 / -16` / **`+39`** | Tier B 对照 |
| **V4-6** | **Dr. Ilya Mironov** | Phase 0 `#1`：圣彼得堡国立 → Stanford PhD '03 → **MSR Silicon Valley (03–14)** | OpenAlex 实证 `15→7→17, lull=0.485` | P2P 分享激励 + Merkle-Damgård / SHA-256 / RC4 密码分析 + 真实 `lull=0.485` | 俄语母语/圣彼得堡本科 (`-10`) + 07–10 仍发 7 篇 (`-6`) + 偏差分隐私/机器学习理论 (`-4`) | `+56 / -20` / **`+36`** | Phase 0 归档 |
| **V4-7** | **Dr. David Jao** | **MIT '98 / Harvard PhD '03** → **MSR Redmond** → **Waterloo（UTC-5）** | `c80586ca` *math/0411378* & `5a3dc1dc` (2010)：**一手检出 `amongst` + 专表剖析 NIST Koblitz 曲线** | MSR 密码组 + 加拿大滑铁卢 CACR（UTC-5）+ 椭圆曲线/Koblitz 曲线 | 2007–10 滑铁卢助理教授教学与多篇论文（`-8`）+ §6.4/§6.5 纯代数数论教授、缺单兵 Win32 工程史（`-6`） | `+49 / -14` / **`+35`** | [`#V4-06`](../profiles/v4-06-david-jao-profile.md) |
| **V4-8** | **Dr. Kevin Lai** | Stanford PhD → Berkeley → **HP Labs Palo Alto**（美西 UTC-8） | `a42f8f49` *Tycoon* (`arXiv:cs/0412038v1`)：**9 页内抓获 9 处低级拼写/语法错 + 纯 Linux VServer 2.4.22 内核栈** | 分布式代币市场资源分配（Tycoon 闭环经济） | **不可逆时间箭头散文校对缺陷 (`-14`)** + **纯 Linux 内核/CLI 栈 (`-6`)** + HP Labs 活跃至 2011 (`-4`) | `+49 / -24` / **`+25`** | **软证伪降级** |
| **V4-9** | **Dr. Peter S. Gemmell** | UC Berkeley PhD '93 (Manuel Blum) → Sandia / UNM → **UNM 医学院 2004 MD** | `c125a89c` *J. Cryptology* 2002（矢量无文本层） | 1995 SODA 匿名现金/匿名找零 + `US 5,832,089` + 1997 *IEEE Spectrum* | **2000–2004 离开计算机界入读 UNM 医学院并转行加州 Kaiser 全职急诊科医生（`-12`，撤销 `+10` 消失分）** + §6.4/§6.5 纯理论 CS 派（`-8`）+ 年长上缘（`-2`） | `+45 / -22` / **`+23`** | [`#V4-02`](../profiles/v4-02-peter-s-gemmell-profile.md)（**转行排雷**） |

---

## 三、全库 13,058 人统一对称总榜（§6.4/§6.5 校准终版 Top 15）

在统一执行「**缺失 = 0 不扣分**」与「**§6.4 非 BFT/纯理论圈内人 + §6.5 单兵 Windows C++98 交付史**」校准后，横跨 `07` + `08` 两代 **13,058 位独立研究者** 的终极排行榜格局高度收束——既有 `07` Round 3 顶级梯队经受住了 7,394 位净新增科研人员的全面冲击而稳居前十，本轮 V4 新增的 **David Soldera（`#13`）** 与 **Dr. Nicholas Howgrave-Graham（`#14`）** 紧随其后补强了英国/旅美英裔工业界应用密码阵营：

| 统一排名 | 候选人 | 发现轮次与来源原型 | 出生窗 & 核心时区 | A (+20) | B (+45) | C (+35) | 正向 | 一手负向 | **净总分** | 对应深度档案 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **#1** | **Michael J. Wiener** | `07` 既有一档（闭源工业界密码老兵，Entrust/Irdeto） | ~1963–64；加拿大渥太华 **UTC-5** | 16 | 35 | 33 | +84 | -13 | **+71** | [`#11`](../../07-supply-side-screening/profiles/11-michael-wiener-profile.md) |
| **#2** | **Michael R. Harkavy** | `07` 既有一档（CMU/伯克利电子现金+BFT 消失） | ~1972–76；UTC-5 → UTC-8（2001 失联） | 18 | 39 | 10 | +67 | -6 | **+61** | [`#12`](../../07-supply-side-screening/profiles/12-michael-harkavy-profile.md) |
| **#3** | **Jeffrey Robert Burstein** | `07` 既有一档（MIT 非博士 Win32 哈希铸币） | **1975**；MIT **UTC-5**（1998 失联） | 18 | 31 | 15 | +64 | -7 | **+57** | [`#10`](../../07-supply-side-screening/profiles/10-jeffrey-burstein-profile.md) |
| **#4** | **Ellis Y. (Ying-Kiu) Chi** | `07` R3 新发现（MIT + HP Labs 微支付消失） | ~1974–75；美国时区（~2001 失联） | 18 | 28 | 10 | +56 | **0** | **+56** | 见 `07` R3 总报告 |
| **#5** | **Dr. Tomas Sander** | `07` R3 新发现（CRYPTO '99 Merkle 电子现金 + HP Labs 14 年） | ~1968–70；HP Labs 普林斯顿 **UTC-5** | 20 | 36 | 8 | +64 | -10 | **+54** | 见 `07` R3 总报告 |
| **#6** | **Stefano D'Amiano** | `07` 既有一档（数字货币 + 华尔街危机亲历） | ~1970–73；纽约 **UTC-5** | 20 | 32 | 9 | +61 | -9 | **+52** | [`#15`](../../07-supply-side-screening/profiles/15-stefano-damiano-profile.md) |
| **#7** | **Dr. Robert J. Lambert** | `07` R3 跃升（滑铁卢 / Certicom `secp256k1` GLV） | ~1968–70；加拿大滑铁卢 **UTC-5** | 20 | 24 | 11 | +55 | -4 | **+51** | 见 `07` R3 总报告 |
| **#8 (并列)** | **Dr. Robert P. Gallant** | `07` R3 跃升（滑铁卢 / Certicom `secp256k1` GLV） | ~1970–71；加拿大滑铁卢 **UTC-5** | 20 | 22 | 11 | +53 | -4 | **+49** | 见 `07` R3 总报告 |
| **#8 (并列)** | **Joseph Figueroa** | `07` R3 新发现（MIT `6.857` 电子支票 29 年消失） | ~1974–75；MIT **UTC-5**（1997 失联） | 18 | 21 | 10 | +49 | **0** | **+49** | 见 `07` R3 总报告 |
| **#10 (并列)** | **Zheng Yang** | `07` R3 新发现（MIT Liskov 门下 C++ PBFT 消失） | **1973**；MIT **UTC-5**（1999 失联） | 18 | 20 | 10 | +48 | **0** | **+48** | 见 `07` R3 总报告 |
| **#10 (并列)** | **Daniel Evans Stine** | `07` R3 新发现（MIT 1995 BFT 签名 30 年消失） | ~1971–73；MIT **UTC-5**（1995 失联） | 18 | 20 | 10 | +48 | **0** | **+48** | 见 `07` R3 总报告 |
| **#12** | **Dr. Jonathan David Traupman** | `07` R3 解封（伯克利 Tygar 门下 P2P 市场抗 Sybil + C++） | ~1975–79；伯克利/Yahoo **UTC-8** | 18 | 31 | 8 | +57 | -10 | **+47** | 见 `07` R3 总报告 |
| **#13** | **David (Dave) Soldera** | **V4 净新增 `#1`（HP Labs Bristol + NGS UK Windows/C++ + EA）** | ~1974–78；英国 **UTC+0** | 19 | 18 | 12 | +49 | -4 | **+45** | [`#V4-04`](../profiles/v4-04-david-soldera-profile.md) |
| **#14** | **Dr. Nicholas Howgrave-Graham** | **V4 净新增 `#2`（Bath UK PhD → 波士顿 NTRU/Ab Initio 旅美英裔）** | ~1971–73；美东 **UTC-5**（英裔） | 20 | 21 | 10 | +51 | -9 | **+42** | [`#V4-05`](../profiles/v4-05-nick-howgrave-graham-profile.md) |
| **#15 (并列)** | **Dr. Chris Hall** | `07` 既有一档（普林斯顿密码/应用安全） | ~1971–75；美国 | 18 | 25 | 8 | +51 | -10 | **+41** | [`#17`](../../07-supply-side-screening/profiles/17-chris-hall-profile.md) |

> **V4 Tier B 重要对照归档（`+40` 及以下）**：
> - `Dr. John R. Douceur（+40）`（[`#V4-01`](../profiles/v4-01-john-r-douceur-profile.md)）：虽具备 Windows Word PDF 工具链与 `Acknowledgements`/`on-line` 极高生态对照价值，但属 **PBFT/BFT 核心圈内人**（与 Miguel Castro 合作、直引 Lamport '82 & PBFT '99）且 2008 三顶会并行；
> - `Dr. John Charles Malone-Lee（+40）`（[`#V4-03`](../profiles/v4-03-john-malone-lee-profile.md)）：英国布里斯托 ECDSA 博士淡出节点，但偏可证明安全 ROM 形式化派；
> - `Dr. Yair Frankel（+39）`（德银金融科技高管 + `can not` 分写）· `Dr. Ilya Mironov（+36）`（Phase 0 回捞 `lull=0.485`，俄语母语）· `Dr. David Jao（+35）`（[`#V4-06`](../profiles/v4-06-david-jao-profile.md)，纯代数数论教授）· `Dr. Kevin Lai（+25，一手 PDF 9 页 9 错 + Linux 栈软证伪）` · `Dr. Peter S. Gemmell（+23，转行 UNM 医学院 2004 MD 急诊科医生 + 纯理论 CS 派排雷）`。

---

## 四、V4 专项研究（§6.4/§6.5 校准后）的四大核心结论

1. **强力验证了既有 Top 10 的结构性统治力，并坐实“纯理论/BFT 学术顶会不是靶区”**：
   - 尽管本轮 V4 向 12 大研究院、12 所英美安全重镇与 7 大 BFT/系统安全顶会大规模扩池净新增了 **7,394 位独立研究者**，但在严格套用 **§6.4（非 BFT/形式化顶会圈内人）+ §6.5（单兵 Windows C++98 交付史）** 双刃剪枝后，**传统 BFT 圈内学者（如 Douceur）与纯理论 CS 教授（如 Gemmell、Jao、Malone-Lee）悉数滑落至 Tier B 或被证伪**，无一人撼动既有 Top 10（`Wiener`、`Harkavy`、`Burstein`、`Ellis Chi`、`Tomas Sander`、`D'Amiano`、`Lambert`、`Gallant`、`Figueroa`、`Zheng Yang / Stine`）。
2. **「科研训练 + 离开公开学术界转入闭源工业界/应用安全/Win32 C++」仍是全库最高信噪比黄金原型**：
   - 无论是既有 Top 10（`Wiener`、`Burstein`、`Ellis Chi`、`Tomas Sander`、`Lambert`、`Gallant`），还是本轮 V4 校准后最稳健的两位净新增（`David Soldera` HP Labs Bristol → NGS UK Windows/C++ → EA；`Nicholas Howgrave-Graham` Bath UK → IBM/NTRU → Ab Initio），几乎全部满足**「受过硕博级严格科学/密码训练，但并未留在高校纯理论发 paper 赛道，而是进入闭源工业界/研究院/桌面应用安全写实操工程」**。
3. **「反高分假消失」与「一手 PDF 逐页验真」必须成为永久性纪律**：
   - 本轮两大最深刻的排雷案例——**Peter S. Gemmell**（看似“24 年神秘学术蒸发”，深挖竟是转行读医学院成为 Kaiser 急诊科医生！）与 **Kevin Lai**（看似高分 HP Labs 分布式市场架构师，精读一手 PDF 却在 9 页内抓获 9 处低级拼写/语法错与纯 Linux VServer 内核栈）——证明绝不可把“CS 论文中断”直接等同于“隐居造比特币”，也绝不可跳过一手原件。
4. **Windows Word/Office 学术排版生态得到直接实证**：
   - 对 John R. Douceur 2002 年独作论文 `IPTPS2002.pdf` 的二进制取证依然具有重要的方法论副产品价值：它一手实证了 **Microsoft Research 等 Windows-first 研究院科学家在 2000s 确实使用 Windows 办公套件（`Pscript.dll 5.0` + `TimesNewRoman` + `Acrobat Distiller for Windows`）而非 Linux LaTeX 撰写顶会论文**，彻底打消了“学术训练背景与 OpenOffice/Word 排版存在矛盾”的疑虑。

---

## 五、下一步最高杠杆的 Phase 5 推进方向（严格对齐 §6.4 + §6.5）

1. **优先补全既有 Top 10 尚未单独立档的 6 位核心节点的一手原件与双语档案**：
   - 重点拉取 **Ellis Y. Chi（`#4`，`+56`）**（MIT 1997 硕论 + HP Labs `HPL-97-14`）、**Dr. Tomas Sander（`#5`，`+54`）**（CRYPTO '99 + PETS '09 与 Stuart Haber 合著）、**Dr. Robert J. Lambert（`#7`，`+51`）**（滑铁卢 1996 博论）、**Dr. Robert P. Gallant（`#8`，`+49`）**、**Joseph Figueroa（`#8`，`+49`）** 与 **Zheng Yang（`#10`，`+48`）** 的一手原件，同时按 **§6.4 核查 `Zheng Yang`、`Daniel Stine` 与 `Michael Harkavy` 的 BFT 文献熟悉度边界**（注意三者均属 1995–1999 研究生期而非 2000s PODC 圈内常青专家，需逐一精细界定）。
2. **若继续向外扩池，彻底放弃 PODC/STOC/FOCS 纯理论顶会，转攻「应用工程硕博 + 1995–2005 Windows 共享/安全/棋牌 C++ 开发者」交叉带**：
   - 重点定向挖掘英国 **EThOS**（RHUL / Bristol / Imperial / Cambridge / Oxford **1995–2006 应用密码/安全/分布式硕士与工程博士**）、**MIT DSpace / Waterloo UWSpace 非博士工程硕士**，以及 **1995–2005 SourceForge / CodeProject / Crypto++ / OpenSSL / wxWidgets / 独立 Windows 棋牌与安全工具作者**（直击 §6.5 的「单兵 Windows C++98 桌面产品心智」）。
