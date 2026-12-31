# V4 深度取证档案 `#V4-06`：Dr. David Jao

> **档案定位**：V4 科研谱系通道 A（`MSR_REDMOND`）+ 通道 C（`CT_RSA`）+ 通道 D（`ARX_CR_ECC`）三通道交叉净新增「微软研究院 → 加拿大滑铁卢大学椭圆曲线教授」节点  
> **综合对称评分（§6.4/§6.5 校准版）**：正向 `+49` / 一手负向 `-14` / **净分 `+35`**（§6.4/§6.5 纯数论教授剪枝后归入 Tier B 对照）  
> **合规与反指认声明**：本档案仅基于公开学术论文原件与大学官方公开履历整理，**绝不对 David Jao 作出任何中本聪身份认定**。

---

## 一、基础身份与物理时间线（Dimension 1）

- **学术履历**：**MIT 数学学士（1994–1998）** → **哈佛大学数学博士（1998–2003，导师 Noam Elkies）** → **Microsoft Research Redmond 密码与反盗版组博士后研究员（2003–2006）** → **加拿大滑铁卢大学（University of Waterloo，UTC-5）组合与优化系教授（2006–至今）**，并任滑铁卢应用密码研究中心（CACR）及量子计算研究所（IQC）核心成员。
- **出生窗与时区**：1998 年 MIT 本科毕业推算生于 **~1976 年**（2008 年 32 岁，正中核心窗）；2006 年起常驻**加拿大滑铁卢（UTC-5）**，与既有总榜 `#1` Wiener、`#7` Lambert、`#8` Gallant 同属加拿大安大略省密码生态圈！

---

## 二、一手 PDF 原件审计（Dimension 2）

本次 Phase 4 下载并逐页精读了两篇经验证的一手 arXiv 原件：
1. *Do All Elliptic Curves of the Same Order Have the Same Difficulty of Discrete Log?*（`arXiv:math/0411378v3`，2005-09-02，Microsoft Research Redmond 署名，与 Stephen Miller、Ramarathnam Venkatesan 合著；本地存证 `raw/phase4_verified_pdfs/david_jao_2004_c80586ca.pdf`，SHA-256 `c80586caaa2e4129b250d612b9f257cc1156cc839f2a17d791eb77ebfb5ab54e`）
2. *Constructing elliptic curve isogenies in quantum subexponential time*（`arXiv:1012.4019`，2010-12；本地存证 `raw/phase4_verified_pdfs/david_jao_2010_5a3dc1dc.pdf`）

- **一手正文亮点**：
  - `math/0411378v3` 第 5 页图注（Fig. 1）中直接出现英联邦/偏英式用词 **`amongst`**（*"typical difficulty amongst all elliptic curves"*），且全文 10 页精读零低级拼写与叠词错误；
  - 同页 Fig. 1 专门列表对比了 **NIST P-192..P-521 随机曲线**与 **NIST Koblitz 曲线家族（K-163..K-571）** 的自同态环导体差 $c_\pi$——直击比特币为何舍弃 NIST 随机曲线而选用 Koblitz 曲线 `secp256k1` 的同一数学语境！
- **工具链**：arXiv 版由 `dvips + LaTeX` 编译（学界数学标准，不扣分）。

---

## 三、双峰工程能力与疤痕审计（Dimension 3）

- **强项**：极强的代数数论、椭圆曲线同源图（Isogeny Graphs）、拉马努金扩展图随机游走概率分析；后期其 SIDH/SIKE 算法生态亦伴随 C/C++ 实现。
- **特征对比**：整体更偏“传统纯数学/密码学教授（画像 4，12%）”，公开履历中缺乏独立桌面客户端或网络协议原型记录（记 `0` 分不扣分）。

---

## 四、比特币原语知识谱系闭环（Dimension 4）

- **椭圆曲线与 Koblitz 曲线专精**：MSR Redmond 期间专攻椭圆曲线离散对数随机规约与 ECDH 比特安全性（*On the Bits of Elliptic Curve Diffie-Hellman Keys* 2007），2008–2010 在滑铁卢专攻双线性配对与同源构造（最终于 2011 年共同发明后量子 SIDH）。
- **随机过程与概率**：大量运用扩展图上的快速混合随机游走（Rapid Mixing Random Walks）。
- **缺失维度**：无公开电子现金、P2P 网络或拜占庭共识论文（记 `0` 分不扣分）。

---

## 五、对抗性证伪与软硬证据分离（Dimension 5）

- **硬排除项**：**无**。
- **软负向项（`-14`）**：2007–2010 年正处于滑铁卢大学助理教授冲刺终身教职的密集期——承担本科/研究生教学、指导硕士论文（如 2009 Kayo J. Yoshida）并持续发表 SAC '08、Pairing '08、*Journal of Number Theory* '09 及 2010-12 里程碑论文（`-8`）；对照 **§6.4/§6.5**，属典型纯代数数论高校教授且缺单兵 Windows C++98 桌面工程交付史（`-6`）。

---

## 六、对称打分汇总

| 维度 | 得分 | 依据摘要 |
|---|---:|---|
| A. 硬锚（年代 `+10` + 时区 `+10`） | **+20** | ~1976 生（MIT '98 / Harvard PhD '03）；加拿大滑铁卢 UTC-5 |
| B. 五大核心能力 | **+22** | 椭圆曲线/Koblitz 曲线 `+12` + 扩展图随机游走 `+7` + C++ 密码生态 `+3`（电子现金/P2P 缺失记 `0`） |
| C. 指纹与低曝光 | **+7** | 一手原件检出 `amongst` 且零笔误 `+4` + 2007–10 媒体低曝光 `+3` |
| 一手负向实锤 | **-14** | 2007–10 滑铁卢助理教授教学与多篇论文密集负荷（`-8`）+ §6.4/§6.5 纯数论教授/缺单兵 Win32 工程史（`-6`） |
| **净总分** | **+35** | **§6.4/§6.5 校准后归入 Tier B 对照（原初评 `+41`）** |
