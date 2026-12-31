# V4 深度取证档案 `#V4-04`：David (Dave) Soldera

> **档案定位**：V4 科研谱系通道 A（`HP_UK` 布里斯托实验室）+ 通道 B（`RHUL`/`BRISTOL` 合作圈）净新增“研究院密码实现→英国 Windows/C++ 安全工程→游戏架构”跨界节点  
> **综合对称评分**：正向 `+49` / 一手负向 `-4` / **净分 `+45`**（V4 净新增 `#4`）  
> **合规与反指认声明**：本档案仅基于公开学术论文目录、公开安全公告（CVE）与公开技术会议资料整理，**绝不对 David Soldera 作出任何中本聪身份认定**。

---

## 一、基础身份与物理时间线（Dimension 1）

- **科研起点（英国 HP Labs Bristol，UTC+0）**：2002–2003 年任职于 **Hewlett-Packard Laboratories Bristol（Trusted E-Services Laboratory）**，与 Steven D. Galbraith（RHUL）、Keith Harrison（HP Labs Bristol）、Nigel P. Smart（Bristol）、Liqun Chen 合作发表椭圆曲线配对优化与公钥认证论文。推算生于 **~1974–1978 年**。
- **2003 后彻底离开学术界 → 英国安全工程界（2006–2010 核心窗）**：2003 年后停止发表任何学术论文，转入英国老牌底层漏洞研究公司 **NGS Software（Next Generation Security Software，后被 NCC Group 收购，英国 UTC+0）** 担任安全研究员/顾问——2008 年因发现 Apple QuickTime 内存破坏漏洞（**CVE-2008-1582**）获公开致谢，并撰写应用安全与输入校验技术白皮书。
- **后期轨迹**：转任 **Electronic Arts (EA)** 安全架构师 / 首席安全架构师，活跃于应用安全与威胁建模社区（Threat Modeling Connect / NDC Security）。

---

## 二、文风与原件取证状态（Dimension 2）

- **英国/英联邦英语与 UTC+0 窗口**：HP Labs Bristol → NGS Software UK 全程处于英国语境与 UTC+0 时区。
- **原件核验注记**：本轮 Phase 4 纠错排除了同名材料学作者 `Flavio Soldera`（`arXiv:0806.1425`）与错误映射的 `cs/0202010`；其真实的 *Implementing the Tate Pairing*（ANTS 2002 / `eprint.iacr.org/2002/008`）受 Cloudflare 保护未下载。按「缺失 = 0 分」原则，细粒度文风与 UTC 作息严格记 `0` 分。

---

## 三、双峰工程能力与疤痕审计（Dimension 3）

- **正向（罕见的“密码实现 + Windows/C++ 应用安全 + 游戏安全架构”组合）**：
  - 既在 HP Labs Bristol 亲手写过**椭圆曲线 Tate Pairing 高性能优化代码**，又在 NGS Software 长期剖析 Windows/C++ 底层二进制与应用安全，后期更进入 **EA**（与中本聪 Bitcoin v0.1.0 源码中遗留的 `poker` / 在线市场代码风格形成有趣的行业联想）。
- **反向（专职漏洞研究员疤痕，记 `-4`）**：作为 2008 年在 NGS Software 专职挖内存破坏 CVE（CVE-2008-1582）并撰写输入校验白皮书的漏洞研究员，其职业本能对输入校验与边界溢出极为敏感，这与 Bitcoin v0.1.0 中出现的多处网络反序列化/整数溢出低级漏洞存在一定工程疤痕摩擦（记 `-4` 软扣分）。

---

## 四、比特币原语知识谱系闭环（Dimension 4）

- **椭圆曲线与高效有限域实现**：*Implementing the Tate Pairing*（ANTS 2002）、*Smooth Orders and Cryptographic Applications*、*Certification of Public Keys within an Identity Based System*（2003）、*Applications of Multiple Trust Authorities in Pairing Based Cryptosystems*（2002/03）。
- **缺失维度**：公开记录中未见电子现金、P2P 网络协议或概率论建模文献（记 `0` 分不扣分）。

---

## 五、对抗性证伪与软硬证据分离（Dimension 5）

- **硬排除项**：**无**。
- **软负向项（`-4`）**：2008 年在 NGS Software 从事安全咨询/CVE 披露及专职漏洞挖掘工程疤痕（`-4`）。
- **后续验证抓手**：检索其 NGS Software / NCC Group 2006–2009 技术白皮书原件与公开演讲稿，核验 `cannot`/`can not`、双空格及英美拼写特征。

---

## 六、对称打分汇总

| 维度 | 得分 | 依据摘要 |
|---|---:|---|
| A. 硬锚（年代 `+9` + 时区 `+10`） | **+19** | ~1974–78 世代；英国布里斯托/英国 UTC+0 |
| B. 五大核心能力 | **+18** | 椭圆曲线配对实现 `+12` + Windows/C++ 应用安全 `+6`（电子现金/P2P/概率缺失记 `0`） |
| C. 指纹与低曝光 | **+12** | 英国英语背景 `+4` + 2003 年后彻底离开学界 `+8`（细粒度文风/UTC 缺失记 `0`） |
| 一手负向实锤 | **-4** | 2008 NGS Software CVE 研究员工程疤痕与公开工作负荷（`-4`） |
| **净总分** | **+45** | **V4 净新增 `#4`（HP Labs Bristol → 英国安全工程跨界代表）** |
