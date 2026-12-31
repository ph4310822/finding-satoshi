# V4 深度取证档案 `#V4-02`：Dr. Peter S. Gemmell（已核明转行急诊科医生 + §6.4/§6.5 理论派剪枝，降出 Top 10）

> **档案定位**：V4 科研谱系通道 A（`SANDIA` 国家实验室）初评高分“消失节点” → **经深度跨界 OSINT 核明 2000–2004 离开计算机界入读医学院并转行全职急诊科医生（MD）+ 对照 §6.4/§6.5 纯理论派口径，大幅降级退出 Top 10**  
> **校准后对称评分**：正向 `+45` / 一手负向 `-22` / **净分 `+23`**（原初评 `+53` 误将其 2002 年后的学术静默视为“隐入闭源密码界”，现已彻底纠偏）  
> **合规与反指认声明**：本档案仅基于公开学术文献、美国专利及公开执业医师目录整理，**绝不对 Peter S. Gemmell 作出任何中本聪身份认定**。

---

## 一、关键跨界 OSINT 反转：为什么他在 2002 年后从计算机界“彻底消失”？（Dimension 1）

初筛阶段，Peter S. Gemmell 因“UC Berkeley 1993 CS 博士 → Sandia 国家实验室/新墨西哥大学（UNM）电子现金专家 → 2002 年后 24 年在计算机学术界彻底蒸发”而获得 `+10` 的高额“消失加分”。然而，本轮针对 **UNM / 阿尔伯克基 / 2002–2004 去向** 的深度核查揭示了完全不同的真实轨迹：

- **早期计算机理论履历**：1993 年获 **UC Berkeley EECS 博士**（导师图灵奖得主 Manuel Blum），论文 *Extensions of Result Checking and Authentication*；随后在 **Sandia National Laboratories**（`psgemme@cs.sandia.gov`）与 **University of New Mexico (UNM)** 计算机系从事理论密码学与电子现金研究，公开 CS 论文止于 **2002 年**（*Journal of Cryptology*）。
- **彻底离开计算机界转行临床医学（决定性时间线冲突，记 `-12` 且撤销 `+10` 消失加分）**：
  - 公开美国执业医师与医学院记录（WebMD、Sierra-Sacramento Valley Medical Society 等）显示：**Dr. Peter S. Gemmell, MD** 于 **2004 年毕业于 University of New Mexico School of Medicine（新墨西哥大学医学院）**，随后完成 3–4 年急诊医学住院医师规培（约 **2004–2007/2008**），并长期担任加州萨克拉门托 / 罗斯维尔地区 **Kaiser Permanente 医疗中心的全职急诊科主治医师（Emergency Medicine Physician）**。
  - **四重唯一性锁死（排除同名巧合）**：① **完整三段全名完全一致**——Mathematics Genealogy Project / Wikidata 明确登记 Manuel Blum 门下 1993 伯克利博士全名为 **`Peter Stewart Gemmell`**，WebMD 执业医师目录亦登记加州 Kaiser Permanente 急诊科医生全名为 **`Dr. Peter Stewart Gemmell, MD`**；② **完全重合的高校与城市**——计算机系教职在 **University of New Mexico（阿尔伯克基）**（`gemmell@cs.unm.edu`），医学院毕业同样在 **University of New Mexico School of Medicine（阿尔伯克基）**；③ **严丝合缝的 4 年制医学院时间线**——2000 年入学、2004 年毕业，完美解释为何其计算机论文在 2000–2002 年收尾后彻底归零；④ **罕见姓氏+中间名组合**（全美同时在阿尔伯克基新墨西哥大学读书/任教的同名 `Peter Stewart Gemmell` 概率几乎为零）。由此可高置信度确认为同一人弃 CS 从医，彻底终结“闭门隐居写比特币”的假消失猜想。
  - **2007–2011 时间窗冲突**：2007–2008 年正值急诊科住院医规培收官与新晋急诊主治医师轮班高负荷期，且临床急诊医生的昼夜倒班节律与中本聪高度稳定的 UTC 05–10 固定睡眠谷底截然不同。

---

## 二、一手 PDF 原件核验（Dimension 2）

- **调取原件**：*Authenticated Key Exchange Provably Secure Against the Man-in-the-Middle Attack*（*J. Cryptology* 2002，Springer PDF，`raw/phase4_verified_pdfs/peter_s_gemmell_c125a89cf4.pdf`，SHA-256 `c125a89cf40bb48712c988f22f45d904886e5ae946a84b0f28e35922e0eb0452`）。
- 出版社使用 `Acrobat Distiller 3.01 for Power Macintosh` 矢量封装，未提取到可用文本层；文风与 UTC 作息严格记 `0` 分。

---

## 三、对照 §6.4 & §6.5 的工程与学术派系硬剪枝（Dimension 3 & 4）

即便暂且撇开转行临床急诊科医生这一重大反转，仅按最新更新的 [satoshi-full-stack-engineering-capability-audit.md](../../01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md) **§6.4 与 §6.5** 标尺检验，Gemmell 同样存在明显负向摩擦（记 `-8`）：

1. **典型 STOC / FOCS / SODA 纯理论计算机派（§6.4 反向特征）**：
   - 其核心学术谱系为 UC Berkeley 理论派（导师 Manuel Blum，长期合著者为 **Richard Lipton、Avi Wigderson、Madhu Sudan、Moni Naor、Ronitt Rubinfeld**），专攻交互式证明、多项式自检测/自校正、内存校验与复杂度理论——恰恰属于 §6.4 明确区分的「CRYPTO/STOC 形式化纯理论顶会派」，而非应用建模/工程原型派。
2. **零公开单兵 Windows C++98 交付史（§6.5 反向特征）**：
   - 尽管在 1995–1997 年间贡献了匿名电子现金与匿名找零理论（SODA '95、`US 5,832,089`、1997 *IEEE Spectrum* *Traceable E-Cash*），但全履历无任何 Windows 桌面 C++98 工程交付记录，且在 2000 年前后已脱离软件工程与密码学实战环境长达近十年。

---

## 四、对称打分校准汇总（§6.4 / §6.5 + 转行医学 OSINT 纠偏）

| 维度 | 得分 | 校准依据摘要 |
|---|---:|---|
| A. 硬锚（年代 `+9` + 时区 `+9`） | **+18** | 1993 伯克利博士（~1965–67）；美国新墨西哥 UTC-7 → 加州 UTC-8 |
| B. 五大核心能力 | **+27** | 密码/PRNG/门限 `+10` + 概率程序校验 `+6` + 匿名电子现金/找零/专利 `+11`（P2P/Win32 缺失记 `0`） |
| C. 指纹与低曝光（撤销误加的 `+10`） | **0** | 2002 后 CS 消失系转行 UNM 医学院（2004 MD）与急诊医师，非闭门隐退（原 `+10` 撤销） |
| 一手负向实锤 | **-22** | 离开计算机界转行急诊医学 MD/住院医/主治医师（`-12`）+ §6.4/§6.5 纯理论 CS 派（Blum/Wigderson/Sudan/Lipton）零 Windows C++ 工程线（`-8`）+ 偏年长上缘（`-2`） |
| **校准后净总分** | **+23** | **从 `+53`（`#7`）大幅降级，彻底退出 Top 10，转入“高信号假消失”经典对照案例** |
