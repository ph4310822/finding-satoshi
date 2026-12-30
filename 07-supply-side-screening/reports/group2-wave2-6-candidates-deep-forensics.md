# Group 2 第二波 6 名高信号消失节点一手深度取证合集（#14 – #19）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/group2-wave2-6-candidates-deep-forensics.md)  
> **报告日期**：2026-12-30  
> **覆盖对象**：在完成前 13 位候选人全景建档（`#01`–`#13`）及第一波 Group 1B / Group 2 深挖后，对供给侧上游筛选池中**其余 6 名最高信号未建档消失节点**开展的一手档案、域名 RDAP、Wayback 网页考古、原始 PDF 文风/工具链与 2007–2011 去向核验：  
> **`#14` Kai Wei（UC Berkeley *WhoPay*）**、**`#15` Stefano D'Amiano（Cornell/CMU/EUROCRYPT/BofA MD）**、**`#16` Dr. Prashant Puniya（NYU Courant / 德银/花旗 FX 期权）**、**`#17` Dr. Chris Hall（Counterpane *Twofish* / Princeton 数学）**、**`#18` Dr. Stuart G. Stubblebine（Bell Labs / CertCo / 专利专家证人）**、**`#19` Dr. Sattam S. Al-Riyami（Royal Holloway CL-PKC / 阿曼 ITA 司长）**  
> **核心方法论声明**：严格执行**「缺公开能力实证 ≠ 无该项能力」**原则——对未检出公开 C++ / Win32 / P2P 代码的候选人一律如实记为**可观测性缺口（Observability Gap）**，所有分层与张力判断仅依据经一手实证核验的硬时区、年代边界、职业负荷、语言文风及真实去向；**绝不作任何中本聪身份归因**。  
> **一手存证清单**：[`provenance_manifest_group2_wave2.json`](../raw/profiles/group2_wave2/provenance_manifest_group2_wave2.json)、[`provenance_manifest_group2_wave2_extra.json`](../raw/profiles/group2_wave2/provenance_manifest_group2_wave2_extra.json)、[`provenance_manifest_group2_wave2_stylometry.json`](../raw/profiles/group2_wave2/provenance_manifest_group2_wave2_stylometry.json)

---

## 一、全员 6 人一手取证对比总表（#14 – #19）

| 编号与候选人 | 推算出生年（2008 岁数） | 2008–2011 核实时区与职业去向 | 与比特币核心机制的交集 | 一手文档 / 网页 / 域名核心发现 | 客观张力与缺口区分 | 终审定级与档案 |
|---|---|---|---|---|---|---|
| **#14 Kai Wei** | ~1976–1981（~27–32） | 2005–06 驻伯克利 **UTC-8**；2007–11 因高频姓名未核实 | **极高**：*WhoPay*（2005/06）同时具备「公钥即硬币 + DHT 公开防双花账本 + 独立泊松过程建模」；致谢 Doug Tygar、引用 Stadler (`#13`) | 捕获 2006 伯克利主页 Wayback（`03-Jan-2005 PST`，用 `.bmp` 位图藏邮箱）；精读 15 页 `UCB/CSD-05-1386`（Solaris Distiller + Java Bouncy Castle） | **实证张力**：纯美式拼写 + 多处汉语母语英文痕迹（`Besides,`、`these fraud is`、`As system grows`）；**缺口**：2006 后工程/去向不可见 | **Group 2**（[档案 #14](../profiles/14-kai-wei-profile.md)） |
| **#15 Stefano D'Amiano** | **~1968–1972**（~36–40） | **美东 UTC-5**（Bank of America – Merrill Lynch 全球财富与投资管理部 **MD**）；近年移居罗马尼亚任 GQA 顾问 / TechAngels | **高**：EUROCRYPT '94 数字货币通用方法论 + EUROCRYPT '95 预处理匿名 NIZK + **CMU 计算金融硕士**（概率/金融货币） | 确证 `gqadvisors.com` 与 TechAngels 履历；IACR ePrint = `0`（1995 后学术彻底静默 30 年） | **实证张力**：2008–09 正逢 BofA 收购 Merrill Lynch 危机整合期 MD 高管负荷 + 意大利背景；**缺口**：1995 后零公开文风/代码实证 | **Group 2**（[档案 #15](../profiles/15-stefano-damiano-profile.md)） |
| **#16 Dr. Prashant Puniya** | ~1978–1981（~27–30） | **美东 UTC-5（纽约）→ 英国 UTC+0（伦敦）**；2007 夏 NYU 博毕入华尔街，**2008–2012 德银电子 FX 期权交易员** → 花旗伦敦 G10 FX 期权 | **高**：CRYPTO '05 *Merkle-Damgård Revisited*（635+ 引）+ **ACNS '08 *What if We Are Stuck with SHA?***（直指“黑盒调用 1–2 次 SHA”哲学）+ FX 随机定量金融 | 抓取 21 页 `puniya_nyu_sha_2008.pdf` 与 `puniya_nyu_crypto_2005.pdf`（`dvips(k)` + Ghostscript）；`puniya.com` 为 2015 停放域名 | **实证张力**：原件检出 `they is doing`、`Since..., so...`、`more than one possibilities` 等非母语痕迹 + 纯美式拼写 + 德银交易台高强度负荷；**缺口**：闭源交易代码不可见 | **Group 2**（[档案 #16](../profiles/16-prashant-puniya-profile.md)） |
| **#17 Dr. Chris Hall** | **~1973–1976**（~32–35） | **美东 UTC-5（密歇根 `2008-03`）→ 美山 UTC-7（怀俄明大学 `2009-08` 起）** → 加拿大 UWO 数学副教授 | **中高**：Counterpane **Twofish** AES 决赛联合设计者（与 Niels Ferguson `#08` 并肩）+ 普林斯顿椭圆曲线/阿贝尔簇算术几何博士 | 完成同名消歧（确认与 Twofish 作者系同一人）；抓取独作 `arXiv:0803.1682v1`（`2008-03-11` 提交）：纯美式拼写、`cannot`（`can not` 位于 Kowalski 附录）、仅 `a foriori` 1 处笔误 | **实证张力**：1999 后彻底转向纯算术几何，2008–09 密集发表 *Duke Math. J.* 与入职怀俄明教职；**缺口**：无公开电子现金/P2P/C++ 代码 | **Group 2**（[档案 #17](../profiles/17-chris-hall-profile.md)） |
| **#18 Dr. Stuart G. Stubblebine** | **~1961**（**~47 岁，偏早越界**） | **美东 UTC-5（新泽西 Madison）**；Stubblebine Consulting / Research Labs 创始人 + 联邦法院/ITC 专利诉讼专家证人 | **极广**：时间戳随机数（1993）、延迟函数公开抽签（1998）、不可链接序列交易（1999）、Merkle 认证发布（2002/03）、激励分布式计算（2002）、与 Gentry/Ramzan 合著（2005/09） | `STUBBLEBINE.COM` `2000-03-22` GoDaddy 注册；捕获 2004/2008 Wayback 首页及双子站（典型 Windows FrontPage 源码 + 公开 **DoCoMo USA**、IBM、NYPD 客户表）；`2008-06-16` 提交实时广告专利 | **实证张力**：出生偏早（~1961）、纯美式拼写、2008–2010 积极申报商业专利 + 署名发论文 + 联邦专家证人 + 标榜“美国政府科研商业化”；**缺口**：无公开 C++ 代码 | **Group 2 / 3 临界**（[档案 #18](../profiles/18-stuart-stubblebine-profile.md)） |
| **#19 Dr. Sattam S. Al-Riyami** | **~1974–1978**（~30–34） | **阿曼马斯喀特 UTC+4（海湾标准时区）**；**阿曼信息技术管理局（ITA）国家网络政策与战略司司长** + 联合国 UNIDIR 代表 | **中高**：Royal Holloway ISG 椭圆曲线配对博士（2004）+ **无证书公钥密码学 CL-PKC**（1,301+ 引）+ *Renewing Cryptographic Timestamps*（2002） | Crossref + ePrint 核明 2005-05 后 0 篇论文；通过 UNIDIR 与阿曼 ITA 官方文档彻底破案其 2005 后真实去向与全名 | **硬实证张力**：**阿曼 UTC+4 时区与中本聪 `05–10 UTC` 睡眠谷底反转约 10 小时** + 主权国家网络安全高官身份；**缺口**：无公开 C++/P2P 代码 | **Group 2 / 3 临界**（[档案 #19](../profiles/19-sattam-al-riyami-profile.md)） |

---

## 二、第二波深挖的五大突破性实证发现

### 1. 「英国高引密码消失节点」破案：Dr. Sattam S. Al-Riyami（#19）归国出任阿曼国家网络战略司长
在供给侧初筛中，Dr. Sattam S. Al-Riyami 表面拥有令人咋舌的匹配度：英国皇家霍洛威学院（Royal Holloway ISG，UTC+0）椭圆曲线博士、2002 年密码时间戳论文、2003 年 1,301+ 引无证书公钥密码学（CL-PKC）奠基人、且于 2005 年 5 月之后从学界“人间蒸发”。本次跨源检索联合国 **UNIDIR** 与阿曼 **Information Technology Authority (ITA)** 官方文件后，彻底解开了这一消失之谜——他学成返回祖国**阿曼（UTC+4）**出任**国家网络政策与战略司司长**。这揭示了上游供给侧筛查必须正视的一类常见伪消失机制：**国际留学生在英美名校产出高引密码学博士论文后，归国进入本国政府/国防/国家级网络治理机构，造成纯西文学界视角下的“彻底静默”**。

### 2. 两条与比特币底层架构惊人呼应的一手文献通道：*WhoPay*（#14）与 *Stuck with SHA*（#16）
- **Kai Wei（`#14`）的 *WhoPay*（`UCB/CSD-05-1386`, 2005）**：不仅用公私钥 `(pk_C, sk_C)` 直接表征电子硬币、用 DHT 公开硬币绑定表在 P2P 层实时防双花、用独立泊松过程建模交易，更在参考文献与致谢中把本库多条人物线索串成一张网（致谢 Bennet Yee `#02` 与 Michael Harkavy `#12` 的共同导师 **Doug Tygar**，引用 **Markus Stadler `#13`** 与 **Rivest-Shamir**）。但 15 页原件的逐页语言审计检出多处典型汉语母语英文痕迹（`"Besides,"`、`"these fraud is"`、`"As system grows"`），提供了客观的语言学区分锚点。
- **Dr. Prashant Puniya（`#16`）的 *What if We Are Stuck with SHA?*（ACNS 2008）**：21 页一手 PDF 开篇即提出「在 SHA-3 短期无望标准化的现实下，工程实践者只能通过 **1–2 次黑盒调用现有 SHA** 而不改动内部结构来规避长度扩展缺陷」——这与比特币采用 `SHA256d` 的工程思想高度共鸣。但同时，正文内检出 `"they is doing"`、`"Since ..., so ..."`、`"more than one possibilities"` 等非母语语法细节，结合其 2008–2012 年德银外汇期权电子交易台高强度实战背景，使其停留在 Group 2。

### 3. 精准同名消歧与“附录误归因”防坑：Dr. Chris Hall（#17）
- **同名消歧**：经 Wikipedia、Counterpane 1998 原始规范与 UWO 数学系页三重核验，确认 **Counterpane *Twofish* 联合设计者（与 Niels Ferguson `#08` 同组）** 与 **普林斯顿 Nick Katz 门下 2003 数学博士 / 怀俄明大学 / 西安大略大学数学副教授**确系同一人。
- **文风归属防坑**：对其 `2008-03-11` 独作提交的 [`hall_arxiv_0803_1682.pdf`](../raw/profiles/group2_wave2/hall_arxiv_0803_1682.pdf) 进行逐页核查时发现，第 8 页确实存在一处 `can not`，但它位于 ETH Zurich 数学家 **Emmanuel Kowalski 独立撰写的 Appendix** 中；而 Chris Hall 本人撰写的第 1–6 页正文使用的是单拼 **`cannot`**（p. 1）与干净严谨的美式数学英语（仅 p. 6 偶见 1 处拉丁语拼误 `a foriori`）。

### 4. `stubblebine.com` Wayback 考古复原商业基因与 DoCoMo USA 隐秘桥接（#18）
- `STUBBLEBINE.COM` 注册于 `2000-03-22`（GoDaddy）；2008 年 Wayback 归档页暴露出标准 Windows FrontPage 源码与完整客户清单——其中赫然列出 **`DoCoMo USA`**（直接解释了其 2005 年与 DoCoMo 研究员 **Craig Gentry**、**Zulfikar Ramzan** 合著论文的商业渊源！）。
- 尽管 Stubblebine 在 1993–2010 年间几乎触及了比特币的每一项概念拼图（延迟函数、不可链接序列交易、Merkle 数据认证、激励分布式计算），但其 **~1961 年出生（2008 年 47 岁）**、**2008 年 6 月申报商业广告专利**、**高频美国联邦专利诉讼专家证人**及明确宣称“将美国政府科研商业化”的职业取向，与中本聪画像形成清晰结构张力。

### 5. 华尔街金融危机中心的早期电子现金学者：Stefano D'Amiano（#15）
- 1994–1995 年在 EUROCRYPT 连续发表数字货币与匿名 NIZK 论文后，Stefano D'Amiano 取得 **Cornell CS M.Eng. + CMU 计算金融硕士（MSCF）**，随即在公开密码学界静默近 30 年，一路升任 **Bank of America – Merrill Lynch 董事总经理（MD）**。他与 **Prashant Puniya（#16）**、**Andrei Serjantov（#06）** 共同印证了一个供给侧核心现象：**1994–2007 年代大批具备顶级密码学与概率论功底的博士/硕士，并未留在学术界或硅谷开源社区，而是整体流入了纽约（UTC-5）与伦敦（UTC+0）的顶级投行量化与财富管理体系**。

---

## 三、两波 19 位全景档案（#01 – #19）的全局方法论沉淀

随着 `#14`–`#19` 全部建档完毕，本仓库现已建成 **19 份完全统一 6 板块标准、双语同步、全部附带一手 SHA-256 存证的供给侧全景档案**：
- **Group 1A（1 人）**：`#01` Dr. Michael Gregory Szydlo（综合维度最全，但 16 篇论文实测锁定慢性拼写/双词错与 100% `can not` 强张力）；
- **Group 1B（2 人核心 + 2 人 1B/2 临界）**：`#11` Michael J. Wiener（文风/精度/UTC 作息全库最高契合，张力为 2008–11 博客高频不断更）、`#12` Michael Harkavy（2001 后彻底蒸发 25 年，四域齐备，极度干净的零负证观测真空）、`#10` Jeffrey Burstein（Win32 电子现金原型）、`#02` Dr. Bennet S. Yee（2026-12-30 双线作息核实偏晚 4–5h）；
- **Group 2（9 人）**：`#13` Markus Stadler、`#03` Todd Parnell、`#04` Moses Liskov、`#05` Daniel Brown、`#06` Andrei Serjantov、`#14` Kai Wei、`#15` Stefano D'Amiano、`#16` Prashant Puniya、`#17` Chris Hall；
- **Group 2 / 3 临界（2 人）**：`#18` Stuart Stubblebine（~1961 年代偏早 + 2008 专利/专家证人高负载）、`#19` Sattam Al-Riyami（阿曼 UTC+4 时区反转 + 国家级网络安全高官）；
- **Group 3 已降权（3 人）**：`#07` Sean Rhea、`#08` Niels Ferguson、`#09` Jonathan Herzog。

这 19 份一手深度档案共同验证了供给侧研究的核心结论：**真正高价值的“沉默供给池”确实存在（如 Harkavy 2001 蒸发、Stadler 1997 进瑞士闭源硬件、D'Amiano 1995 进华尔街、Puniya 2007 进德银交易台、Al-Riyami 2005 归阿曼政府），且每一条“消失”路径背后都可以通过 Wayback、RDAP、一手 PDF 元数据与跨机构公开文档逐步剥离出客观可复现的实证张力与真实可观测性缺口。**
