# V4 深度取证档案 `#V4-01`：Dr. John R. (JD) Douceur（已按 §6.4/§6.5 口径校准降级）

> **档案定位**：V4 科研谱系通道 A（`MSR_REDMOND` / `MSR_UK`）高分初筛样本 → **经 §6.4「BFT 圈外人」与 §6.5「单兵原型」标尺对抗性校准后降出 Top 10，转入 Tier B 对照组**  
> **校准后对称评分**：正向 `+62` / 一手负向 `-22` / **净分 `+40`**（原初评 `+54` 曾误将 BFT 文献谱系计为正向 `+6`，现已严格纠偏）  
> **合规与反指认声明**：本档案仅基于公开学术论文原件与微软研究院公开记录开展特征比对，**绝不对 John R. Douceur 作出任何中本聪身份认定**。

---

## 一、基础身份与物理时间线（Dimension 1）

- **姓名与机构**：John R. Douceur（常署 JD Douceur），长期任职于 **Microsoft Research（美国华盛顿州雷德蒙德，UTC-8）** 分布式系统研究组，历任高级研究员与研究组管理者。
- **年代与世代窗口**：1990s 末期即活跃于 ACM SIGMETRICS / OSDI / IPTPS 等顶级系统会议（2000 年合著 *FARSITE*），推算处于 **1965–1971 世代窗口**。
- **2007–2011 真实工作负荷（一手负向 `-10`）**：
  - **2007**：SIGCOMM '07 发表 *Lottery Trees: Motivational Deployment of Networked Systems*（与 Thomas Moscibroda）；联合提出 *Asirra* CAPTCHA。
  - **2008（高强度多线顶会年）**：一年内连续在三大系统顶会产出多人合作大项目——**OSDI '08 *Xax***（浏览器安全运行遗留原生代码）、**SIGCOMM '08 *DCell***（数据中心容错网络）、**SIGCOMM '08 *Donnybrook***（大规模高速 P2P 游戏）。
  - **2010–2011**：继续在 MSR 主导 picoprocess 隔离层与瞬态内存容错研究。

---

## 二、不可逆「时间箭头」一手独作 PDF 原件审计（Dimension 2）

本次 Phase 4 直接下载并逐页精读了其 **100% 独作（Solo-Authored）论文原件**：
- **一手文件**：*The Sybil Attack*（IPTPS 2002，Microsoft Research 官方存档 `https://www.microsoft.com/en-us/research/wp-content/uploads/2002/01/IPTPS2002.pdf`，本地存证 `raw/phase4_verified_pdfs/john_r_douceur_2002_18c2cecf.pdf`）
- **SHA-256**：`18c2cecfde383f2d9b089036521ee29fd04ebb35c670f811d4b4c0d0d0a04527`

| 审计维度 | 一手实测结果 | 与中本聪基线比对 |
|---|---|---|
| **PDF 工具链元数据** | `Producer: Acrobat Distiller 4.05 for Windows`；`Creator: Pscript.dll Version 5.0`；字体 `TimesNewRoman` | **极具参考价值的生态样本**：实证了微软研究院科学家在 2000s 确实使用 Windows Word + Acrobat Distiller（而非 Linux LaTeX）排版顶会论文 |
| **拼写与校对精度** | 6 页全文 **0 处拼写错词、0 处叠词笔误**，文风克制凝练带冷幽默 | 与中本聪高精度散文水准吻合 |
| **英美拼写与连字符** | 第 5 页节标题 **`Acknowledgements`**；第 5 页 **`on-line`**；正文同时使用美式 `behavior`、`realizable`、`center` | 高度近似中本聪的英美混拼 + 连字符风格 |

---

## 三、双峰工程能力与 §6.4 / §6.5 核心摩擦审计（Dimension 3 & 4）

### 3.1 正向重合（原语与 Windows 生态）
- *The Sybil Attack* (2002) 第 2 页明确写出 *“A straightforward form for an identity is a secure hash of a public key.”*（公钥哈希即身份）；第 3 页直接写出前导/尾随零比特工作量证明谜题 $\text{LSB}_n(\text{hash}(x \mid y \mid z)) = 0$（求解 $2^{n-1}$、验证 $O(1)$）；2007 *Lottery Trees* 进一步结合抗 Sybil 密码学彩票经济激励；且长期工作于 MSR Windows 桌面 C++ 系统环境（FARSITE）。

### 3.2 决定性反向冲突（对照 `satoshi-full-stack-engineering-capability-audit.md` §6.4 & §6.5）
1. **与 §6.4「中本聪是问题驱动的 BFT 圈外人」形成直接矛盾（记 `-8` 强摩擦）**：
   - 本仓库 §6.4 明确论证：比特币白皮书正文完全未引用 Lamport–Shostak–Pease (1982) 或 Castro–Liskov PBFT (1999)，甚至通篇未提“Byzantine”一词，直到 2008 年 11 月在邮件列表被 James A. Donald 质询后才借用“拜占庭将军问题”回应。
   - 而 Douceur 的一手独作论文恰恰证明他是 **BFT / PBFT 顶级核心圈内人**：
     - 第 2 页明确沿用 BFT 标准术语：*“(The terms ‘correct’ and ‘faulty’ are standard in the domain of Byzantine fault tolerance [21]...)”*；
     - 第 5 页致谢直接感谢 **PBFT 共同发明人 Miguel Castro 本人**：*“The author thanks Miguel Castro for issuing the challenge that led to this paper...”*；
     - 第 6 页参考文献直引 **`[4] M. Castro, B. Liskov, "Practical Byzantine Fault Tolerance", 3rd OSDI, 1999`** 与 **`[21] L. Lamport, R. Shostak, M. Pease, "The Byzantine Generals Problem", TPLS 4(3), 1982`**。
   - *审慎反伪装注记*：虽然刻意匿名的作者可能为了防自引暴露而故意不引用 *The Sybil Attack*，但同时完全脱离自身数十年扎根的 BFT/PBFT/OSDI 概念框架，并在 §6.5 工程形态上出现严重背离，仍构成显著的综合反向证据。
2. **与 §6.5「脱离大厂多人团队规训的单兵原型者」形成摩擦（记 `-4`）**：
   - Douceur 作为 MSR 分布式系统研究组资深管理者，常年领导 4–7 人团队交付 OSDI/SIGCOMM 级系统架构（FARSITE、Xax 原生代码浏览器沙箱、DCell、Donnybrook），带有典型的顶级系统研究团队架构规范与抽象意识，与 Bitcoin v0.1.0 极度朴素的零命名空间、零抽象单文件 `main.cpp` 存在明显风格张力。

---

## 四、对称打分校准汇总（§6.4 / §6.5 口径）

| 维度 | 得分 | 校准依据摘要 |
|---|---:|---|
| A. 硬锚（年代 `+9` + 时区 `+9`） | **+18** | ~1965–71 世代；美西 UTC-8 |
| B. 核心能力（移除 BFT 误加分） | **+33** | 密码/PoW `+9` + 概率/彩票 `+8` + 激励机制 `+10` + Windows C++ `+6`（原 P2P/BFT `+6` 移出正向） |
| C. 指纹与低曝光 | **+11** | 独作 PDF Windows Word 元数据 + 0 笔误 + `Acknowledgements`/`on-line` (`+11`)；UTC/低曝光 `0` |
| 一手负向实锤 | **-22** | 2008 三顶会并行高负载 (`-10`) + **§6.4 BFT/PBFT 核心圈内人直接摩擦 (`-8`)** + §6.5 大厂系统团队管理者疤痕 (`-4`) |
| **校准后净总分** | **+40** | **从 `+54` 降出 Top 10，归入 Tier B 研究院生态对照组** |
