# 候选人全景档案 #09：Dr. Jonathan Herzog（乔纳森·赫尔佐格）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/09-jonathan-herzog-profile.md)  
> **建档日期**：2026-12-29  
> **所属分层**：供给侧 Stage 1–4 + Tier S 深审 **Group 3（高置信度技术栈与文风降权样本：亲列 9 门语言独缺 C++、2009–2011 活跃撰写 61 篇个人博客 + MIT Lincoln Lab 军工项目、且本仓库一手 `metzdowd` 与博客文风呈 0%–25% 低双空格纯美式口语）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_herzog.json`](../raw/provenance_manifest_profile_herzog.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`profile_herzog_fetch.py`](../scripts/profile_herzog_fetch.py)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、本人官网 `jonathanherzog.com` 公开简历与博客归档、IETF RFC 6278 及本仓库既有一手 `cryptography@metzdowd.com` 基线统计构建（已严格脱敏剔除具体街道门牌号，不含任何非公开隐私），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Jonathan Herzog** | 个人官网 [`https://jonathanherzog.com/`](https://jonathanherzog.com/)、一手 `HerzogCV.pdf`、IETF RFC 6278 [已核实] |
| **推算出生年代** | **约 1975 年**（2008 年约 **33 岁**，精确出生日未公开） | **1993–1997 Harvey Mudd College 数学本科**（常规 18 岁入学 → 推算生于 ~1975 年） [高置信度推算，正中 1965–1978 核心波峰] |
| **常驻地域与时区（1993–2026）** | **美西 UTC-8 ↔ 美东 UTC-5**：加州 Harvey Mudd（1993–1997）→ 麻省 MITRE / MIT（1997–2006，UTC-5）→ 加州 Monterey 海军研究生院 NPS（2006–2008，UTC-8）→ 麻省 Lexington MIT Lincoln Lab & Akamai（2009–2021，UTC-5）→ 康州 Hartford 地区 / AWS（2022–至今，UTC-5） | 一手 `HerzogCV.pdf`、`jonathanherzog.com` 主页 [已核实] |
| **常用邮箱 / 句柄** | `jherzog@jonathanherzog.com`（本人公开邮箱，并曾以此邮箱直接向 `cryptography@metzdowd.com` 发帖） | 官网、`HerzogCV.pdf`、本仓库 `metzdowd_satoshi_baseline.json` [已核实] |
| **本科教育** | **Harvey Mudd College** — 数学学士（B.S. in Mathematics，**1993–1997**，High Honors & Departmental Honors；**Putnam 数学竞赛得分 13 分**） | 一手 `HerzogCV.pdf`、`jonathan_herzog_resume.html` [已核实] |
| **硕博教育** | **Massachusetts Institute of Technology（MIT CS）**：<br>① **M.S.（2000–2002）**：*Computational Soundness for Formal Adversaries*；<br>② **Ph.D.（2002–2004）**：*Computational Soundness for Standard Assumptions of Formal Cryptography*（MIT 密码学派，与 **Profile #04 Moses Liskov** 及 **Silvio Micali** 合著 CRYPTO 2003，并与 **Ran Canetti**、**Ross Anderson**、**Ronald L. Rivest** 合作） | 一手 `HerzogCV.pdf` 第 1–4 页 [已核实] |
| **关键同名消歧（防误混）** | 本人在官网公开提示：与其同名的政界人士（2020 美国纽约国会竞选人 Jonathan Herzog）及同名律师均**非本人** | `jonathanherzog.com` 官网本人声明 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

Dr. Jonathan Herzog 在个人官网极其坦率地交代了全部社媒政策与历史博客归档，透明度极高：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **个人官网与历史博客** | ✅ 完整公开（Pelican 静态站） | [`https://jonathanherzog.com/`](https://jonathanherzog.com/)，自述 *「I am a cryptographer, programmer, and ivory-tower escapee. I am not on Facebook, Twitter, Google+, or any social media site other than LinkedIn. I used to blog, but do so no longer.」*；完整保留 **2009–2011 年间 61 篇个人博客原文**（涵盖研究生建议、CS 性别比例、股市定价、咨询心得、RFC 6278、电子游戏等） |
| **LinkedIn** | ✅ 存在（本人声明的唯一社媒） | 官网底部直接外链其 LinkedIn 职业主页 |
| **Facebook / X / Twitter / Google+** | ❌ 明确缺席 | 本人在官网显式声明不使用上述任何社交平台 |
| **GitHub / GitLab** | ❌ 无公开个人主力开源项目 | 在 `programming.html` 明确说明：*「Unfortunately, most of my software has been written for employers and so is not available for public download」* |
| **密码学邮件列表（`cryptography@metzdowd.com`）** | ✅ **本仓库一手命中本人发帖记录！** | 本仓库 [`05-experiments-and-data/cypherpunks-hashcash-stylometry/derived/metzdowd_satoshi_baseline.json`](../../05-experiments-and-data/cypherpunks-hashcash-stylometry/derived/metzdowd_satoshi_baseline.json)（第 10368 行）一手记录到 **`jherzog at jonathanherzog.com (jonathan herzog)`** 在中本聪发布比特币白皮书的同一邮件列表 **`cryptography@metzdowd.com`** 上发表过 1 篇 443 词实名邮件；Cypherpunks 1992–1998 与 Hashcash 归档命中 0 条 |
| **IACR ePrint 档案** | ⚠️ 仅 1 篇 | `2004/334`（with Ran Canetti，*Universally Composable Symbolic Analysis of Cryptographic Protocols*） |
| **关于比特币 / 加密货币的公开表态** | ❌ 未见公开评论 | 61 篇 2009–2011 博客及 `metzdowd` 统计中关键词 `bitcoin` / `ecash` / `hashcash` / `p2p` 均为 **0 次** |

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary CV & Blog Archives）

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **1997 – 2006** | **The MITRE Corporation**（麻省 Bedford，**UTC-5**；2000–2004 同期在 MIT 攻读硕博） | **Cryptographer**：与 Joshua D. Guttman、F. Javier Thayer 共同创立形式化安全协议证明框架 **Strand Spaces**；主导 SSHv2、TLS 1.0、DNSSEC 形式化分析；参与开发 **CPPL**（OCaml 编译器 + OpenSSL）与 **CPSA**；直接向 **NSA 与美国空军（Air Force）**提供密码咨询 |
| **2006 – 2008** | **Naval Postgraduate School（海军研究生院）**（加州 Monterey，**UTC-8**）<br>*（2006–2009 并行运营 `Jonathan Herzog Consulting`；2008 年短暂任职 **Basho Technologies**）* | **计算机科学系副教授**：讲授算法与数据结构、编程语言（Java/Python/OCaml/Perl/Erlang/Ada/Prolog）与密码协议；与 Ross Anderson、Ronald L. Rivest 等合作 *Robbing the Bank with a Theorem Prover*（2005/2007） |
| **2009 – 2014（关键窗口完全透明）** | **MIT Lincoln Laboratory（麻省理工学院林肯实验室）**（麻省 Lexington，**UTC-5**） | **Technical Staff（国防/战术安全研发）**：<br>① **2009-01**：发表 NPS 技术报告 `NPS-MA-09-001`（*Implementing AES on the CellBE*）；同年发表 MITRE 报告 ***Using Attestation to Lift Crash Resilience to Byzantine Resilience***（拜占庭容错）及 *Journal of Computer Security* 论文；<br>② **2009-09 至 2011-07**：在 `jonathanherzog.com` **公开连载 61 篇个人博客**（含 `2010-12-28` 的《*On pricing stocks*》——距中本聪最后一次 Bitcointalk 发帖仅 16 天）；<br>③ **2011-01 至 2011-11**：与 Ran Canetti 发表 *Journal of Cryptology* 论文、与 Roger Khazan 发布 **IETF RFC 6278**（`2011-06`，CMS 静态-静态椭圆曲线 Diffie-Hellman）、并在 **IEEE MILCOM 2011** 连发 **3 篇战术无人机/军用通信密钥管理论文** |
| **2012 – 2021** | **Amy Herzog Designs（`CustomFit`）**（两人初创公司，**UTC-5**） | **联合创始人 & 唯一工程师**：使用 **Python / Django**（Heroku/AWS）独立开发并运维服务 **3.1 万名编织爱好者用户**的盈利 Web 应用 `CustomFit` 及 **Swift iOS App**（*Knitter's Toolbox*），直至公司成功出售 |
| **2014 – 2021** | **Akamai Technologies**（麻省/康州，**UTC-5**；与 **Profile #01 Michael Szydlo** 同司同期！） | **Security Architect → Senior → Principal Security Architect**：负责复杂系统技术风险与安全危害分析（Hazard Analysis）及全公司培训 |
| **2022 – 至今** | **Amazon Web Services（AWS）**（康州 Hartford 地区，**UTC-5**） | **Principal Security Architect**：负责 AWS 密码计算（Cryptographic Computing）产品的设计与实施 |

---

## 四、学术发表全集、标准与合作者网络

### 4.1 已核实核心发表与标准（来自一手 `HerzogCV.pdf` 5 页完整目录，精选 14 项）

| 年份 | 题名 | 会议 / 期刊 / 标准 | 合作者 | 关联能力标签 |
|---:|---|---|---|---|
| 1998 | *Generalized $k$-matches* | *Statistics and Probability Letters* | Christopher McLaren, Anant Godbole | **概率论与统计分布** |
| 1998/99 | *Strand Spaces: Why is a Security Protocol Correct?* / *Proving Security Protocols Correct* | **IEEE S&P 1998** / *J. Computer Security* | F. Javier Thayer, Joshua D. Guttman | 形式化协议验证奠基作 |
| 2003 | *Plaintext Awareness via Key Registration* | **CRYPTO 2003** | **Moses Liskov（Profile #04）**, **Silvio Micali** | 公钥密码理论（与 #04 同门合著） |
| 2005 | *A Computational Interpretation of Dolev-Yao Adversaries* | *Theoretical Computer Science* | **独立作者** | 形式化与计算安全桥接 |
| 2005/07 | ***Robbing the Bank with a Theorem Prover*** | Cambridge TR / Security Protocols Workshop | Paul Youn, Ben Adida, Mike Bond, Jolyon Clulow, **Ronald L. Rivest**, **Ross Anderson** | 银行 HSM / 金融安全协议分析 |
| 2006/11 | *Universally Composable Symbolic Security Analysis* | TCC 2006 / ***Journal of Cryptology*** (2011) | **Ran Canetti** | 通用可组合（UC）密码证明 |
| 2009 | *Implementing AES on the CellBE* | NPS Technical Report `NPS-MA-09-001` | David Canright, Simson Garfinkel 等 | 底层对称密码性能实现 |
| 2009 | *Using Attestation to Lift Crash Resilience to Byzantine Resilience* | MITRE Technical Report | Jonathan Millen, John Ramsdell 等 | **拜占庭容错（BFT）** |
| 2009 | *Soundness and Completeness of Formal Encryption* | *J. Computer Security* | Pedro Adão, Gergei Bana, Andrej Scedrov | 形式化加密完备性 |
| **2011-06** | **IETF RFC 6278**：*Use of Static-Static Elliptic Curve Diffie-Hellman Key Agreement in CMS* | **IETF** | Roger Khazan (MIT Lincoln Lab) | **椭圆曲线（ECDH）工业标准** |
| **2011-11** | 3 篇战术/无人机密钥管理与认知网络论文 | **IEEE MILCOM 2011** | Roger Khazan, Gabriel Wachman 等 | 国防/战术通信密码架构 |
| 2015 | *Automated Assessment of Secure Search Systems* | *ACM SIGOPS OSR* | Mayank Varia 等 | 隐私保护数据库评测 |

---

## 五、一手代码栈与散文文风实测（`programming.html` + `metzdowd` + 2010–2011 博客）

### 5.1 本人亲列编程语言清单（明确不含 C++！）
在 `jonathan_herzog_programming.html` 与 `HerzogCV.pdf` 第 4 页中，Jonathan Herzog 完整列出其全部 9 门编程语言：
> **`Ada, C, Erlang, Java, MATLAB, OCaml, Prolog, Python, Swift`**

- **全程未出现 `C++`**，也未见 Win32 / MSVC / wxWidgets 桌面软件开发记录；
- 其实际软件代表作全部为 **OCaml（CPPL 编译器）**、**Python / Django（SPARTA & CustomFit 3.1 万用户 Web 应用）**、**Swift（iOS App）** 以及形式化定理证明器（**SPIN、FDR、Isabelle、Coq、CryptoVerif、EasyCrypt**）；
- `HerzogCV.pdf` 元数据为 `/Creator: TeX`、`/Producer: pdfTeX-1.40.20`、`/CreationDate: D:20220130120828-05'00'`（美东 EST）。

### 5.2 一手文风与拼写实测（三重独立来源高度一致偏离中本聪！）

| 样本来源 | 句末双空格实测 | 英美拼写与语体特征 | 与中本聪基线比对 |
|---|---|---|---|
| **`cryptography@metzdowd.com` 一手邮件**（本仓库 `metzdowd_satoshi_baseline.json`，443 词） | **`6 / 24`（25.0%）** | 关键词 `bitcoin`/`ecash`/`p2p`/`hashcash` 均为 0 | 远低于中本聪 **93%+** 双空格基线 |
| **`blog_2010_12_pricing_stocks.html`**（`2010-12-28`，谈股票估值） | **`0 / 63`（0.0%）** | 轻松美式口语：*「because... well, what the hey.」*、*「guesstimate」* | 句末双空格与语体风格均截然不同 |
| **`blog_2011_07_consulting.html`**（`2011-07-26`，谈密码咨询） | **`2 / 38`（5.3%）** | 纯美式英语：**`standardize`、`organization`**；亲切随笔风 *「Dear reader:」* | 远低于中本聪基线且为纯美式拼写 |

---

## 六、与中本聪画像的平衡评估（不作身份指认）

### 6.1 决定性降权依据（归入 Group 3）
1. **显式技术栈错位（9 门语言独缺 C++）**：作为一位极度坦诚列出全部 9 门编程语言（`Ada, C, Erlang, Java, MATLAB, OCaml, Prolog, Python, Swift`）的密码学家，其职业工程核心在 **OCaml 形式化编译器 + Python/Django Web + 形式化定理证明（Coq/Isabelle/Strand Spaces）**，完全不含 C++ / Win32 / wxWidgets；
2. **2009–2011 活跃国防实验室任职 + 61 篇同期实名个人博客**：在 **MIT Lincoln Laboratory** 承担美国国防部/军用战术通信（MILCOM 2011 × 3 篇 + RFC 6278）研发，并持续公开连载 61 篇生活与职场博客；
3. **本仓库一手 `metzdowd` 邮件与同期博客文风三重背离**：无论是在中本聪同款 `metzdowd` 邮件列表（25.0% 双空格）还是 2010–2011 个人博客（0.0%–5.3% 双空格 + 纯美式口语 *「well, what the hey」*），均与中本聪 93%+ 双空格、克制英式倾向的书面语截然不同；
4. **缺乏电子现金与去中心化货币体系实践**：其金融相关论文仅限于传统银行 HSM 漏洞形式化分析（*Robbing the Bank with a Theorem Prover*），无电子现金/支付协议设计史。

### 6.2 客观保留的原始契合点（为何当初进入 Stage 4 Tier S）
- 推算生年 **~1975**（Putnam 13 分 + 概率论论文 *Generalized $k$-matches*）、MIT 密码博士、2006–2009 离开 MITRE 独立咨询并短暂涉足 Erlang 分布式公司 Basho、懂 ECDH（RFC 6278）与拜占庭容错（2009 MITRE 报告）、且曾直接出现在 `cryptography@metzdowd.com` 邮件列表。

> **综合定位**：Dr. Jonathan Herzog 拥有极佳的透明度与跨学科履历（MIT 形式化密码 + 概率论 + MITRE/Lincoln Lab/Akamai/AWS），但其**亲列 9 门语言独缺 C++**、**2009–2011 活跃于 MIT Lincoln Lab 国防通信并连载 61 篇个人博客**、以及**一手 `metzdowd` 与博客实测 0%–25% 低双空格纯美式口语文风**，构成了充分的客观降权证据。维持 **Group 3（已降权归档）** 评级，**不作任何身份归属结论**。
