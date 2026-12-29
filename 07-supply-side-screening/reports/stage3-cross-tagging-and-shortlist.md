# Stage 3 报告：能力交叉打标、工业界转向识别与 Stage 4 精炼短名单

> **日期**：2026-12-29  
> **状态**：已完成  
> **执行脚本**：[stage3_shortlist.py](../scripts/stage3_shortlist.py)、[stage3_build_shortlist.py](../scripts/stage3_build_shortlist.py)  
> **结构化产物**：[stage3_shortlist.csv](../data/stage3_shortlist.csv)、[stage3_shortlist.json](../data/stage3_shortlist.json)

---

## 1. Stage 3 筛选设计与核心发现

从 Stage 2 的 398 名净新增高优先候选人（Tier 1 / Tier 2A / Tier 2B）中，本阶段按 **4 大供给侧原型（Archetype A–D）** 抽取 **34 名最高信号净新增候选人**，逐一通过公开学术档案、专利库、大学主页与工业界履历进行六维交叉核验：
1. **真实职业轨迹（是否离开学界转向闭源工业界/金融/安全公司）**；
2. **C++ / Windows / 分布式底层系统工程实证**；
3. **确凿时区与地域（UTC-8 至 UTC+0）**；
4. **精确出生年或学位推算年代（1965–1978 核心窗）**；
5. **2007–2011 年公开学术/媒体曝光度缺口**；
6. **硬物理排除与同名撞人清洗**。

### 关键清洗成果（防止假阳性污染 Stage 4）
- **硬物理排除（1 人）**：**Josh Cates**（MIT `M.Eng.` 2003，LC 出生年 1977-03-31，Chord/DHash 核心开发者）经 MIT 6.828 JOS 纪念页与 Legacy.com 证实**已于 2004 年 1 月 2 日因车祸去世**，构成 100% 硬物理排除。
- **同名撞人清洗（2 人）**：
  - **Eric M. Smith**：Stage 1 中 `Putnam 1994` 本科生与 arXiv 论文 *Statistical theory of the continuous double auction* 作者被同名合并；实查证实该论文作者为 Santa Fe Institute 的 **D. Eric Smith**（Caltech B.S. 1987, UT Austin 物理 PhD 1993），与 1994 年 Putnam 本科生并非同一人。
  - **Eric H. Kuo**：MIT Putnam 1995–1997 / 1999 Bucsela 奖得主专攻代数组合学（*Kuo's graphical condensation*），与 2008 年 ePrint 多变量公钥论文作者存在高同名风险，已标出暂不进入 Top 10。
- **年代偏小 / 偏老与高曝光对照组剥离**：Binh D. Vo（MIT B.S. 2005 → 生于约 1983）、Chris Crutchfield（Berkeley 本科约 2006 → 生于约 1984）偏年轻；Yacov Yacobi 活跃自 1980 年代偏年长；Bryan Ford（2008–2009 在德国 MPI-SWS，UTC+1）、Gerrit Bleumer（德国 UTC+1）、David Y. Jao（Waterloo 连续在岗教授）、Hoeteck Wee（纯理论密码学）划入对照组或区域保留组。

---

## 2. 进入 Stage 4 深度一手核验的 Top 10 净新增短名单

以下 10 人**全部为本仓库此前 P2P 审计与 11 校 PhD 审计从未深入建档的净新增人物**，且全部满足「无硬物理排除 + 强跨学科密码/货币/系统能力 + 明确工业界/独立实验室/学术消失特征」：

| 排名 | 姓名 | 原型 | 出生年 / 推算 | 核实时区/地域 | 学术消失 / 工业界转向特征 | 核心跨学科命中点 |
|---:|---|---|---|---|---|---|
| **1** | **Dr. Michael Szydlo** | D（三域单通道） | 约 1971–1973（Harvard 数学 PhD 1999） | **美东 UTC-5**（麻省 Bedford / Cambridge） | **2007 年离开 RSA Labs 密码学研究，转入 Akamai 任 Senior Software Developer（2007–2009）** | **Merkle Tree 遍历算法世界权威**（*Fractal Merkle Tree*、*Log Space and Time*）+ 密封拍卖 + 全球分布式网络控制工程 |
| **2** | **Dr. Moses Liskov** | B（三通道全四域） | **1975**（LC 实证） | **美东 UTC-5**（VA / MA） | **2009 年离开 William & Mary 教职，转入 MITRE 负责应用密码学** | MIT PhD (2004)，与 Micali 合著 ***Amortized E-cash***，与 Rivest/Wagner 合著 *Tweakable Block Ciphers*，2008 *Mobile Proactive Secret Sharing* |
| **3** | **Michael J. Wiener** | B（双通道工业界） | 约 1963–1964（Waterloo B.A.Sc. 1986，边界窗） | **加拿大东部 UTC-5**（渥太华） | **终生工业界密码架构师**（BNR → Entrust 早期 PKI 架构师 → Irdeto 白盒密码/防篡改） | **哈希与椭圆曲线离散对数并行碰撞搜索** + DES 破解硬件架构 + C/C++ 防篡改 + 长期撰写个人金融博客 *Michael James on Money* |
| **4** | **Dr. Bennet S. Yee** | B（双通道工业界） | 约 1966–1970（CMU PhD ~1994） | **美西 UTC-8**（加州） | **2003 年离开 UCSD 教职转入 Google 任软件工程师**（此前曾在 **Microsoft** 任职） | CMU Doug Tygar 门下**电子商贸与密码学数字邮资** + Microsoft 经历 + Google **Native Client (C++ SFI)** 与 ALTS 应用密码学 |
| **5** | **Dr. Zulfikar Amin Ramzan** | B（三通道） | **1975**（LC 实证） | **美西 UTC-8**（加州） | **工业界转向**：MIT PhD (Rivest) → Bell Labs → DoCoMo USA → **Symantec STAR 技术总监（2007–2009）** | 博士论文 *Group blind digital signatures* + Windows 恶意软件与声誉系统底层架构（注：2008–2010 企业与 Crypto 2010 主席曝光较高） |
| **6** | **Dr. Stuart G. Stubblebine** | B（双通道独立） | 约 1964–1968 | **美东 UTC-5**（NJ / NY） | **2001–2015 独立运营 Stubblebine Research Labs LLC**（极少数自主支配时间的密码学家） | AT&T Labs → CertCo VP/密码学家 → 独立研究时间戳认证、数据多源证明、比特承诺与公平抽签协议 |
| **7** | **Dr. Aleksandr Yampolskiy** | B（双通道金融） | 约 1978–1980（Yale PhD 2006） | **美东 UTC-5**（纽约） | **2006 年博士毕业即离开学界**：Microsoft → Oracle → **Goldman Sachs** → Gilt Groupe CISO | *Towards a Theory of Data Entanglement*（抗审查分布式存储全有或全无完整性）+ VRF + 华尔街交易系统安全架构 |
| **8** | **Dr. Sattam S. Al-Riyami** | B（双通道消失） | 约 1974–1979（RHUL PhD 2004） | **英国 UTC+0**（伦敦 Royal Holloway；2006 后待核） | **2006 年后从公开密码学文献彻底消失** | 2002 ***Renewing Cryptographic Timestamps*** + 2003 无证书公钥密码（CL-PKC）+ 椭圆曲线配对博士论文 |
| **9** | **Jeffrey Burstein** | C（MIT M.Eng. 盲区） | **1975**（LC 实证） | **美东 UTC-5**（MIT 1998；后续待核） | **1998 年 MIT M.Eng. 毕业后从公开学术与媒体网络彻底消失** | Ron Rivest 组硕士论文 ***An Implementation of MicroMint***（1998 年亲手工程实现 Rivest–Shamir 哈希碰撞电子币！） |
| **10** | **Todd C. Parnell** | C（MIT M.Eng. 盲区） | **1977**（LC 实证） | **美中 UTC-6**（德州奥斯汀） | **1999 年 MIT S.B./M.Eng. 毕业即进入闭源企业软件界**（Trilogy），无后续学术发文 | 论文 *Anonymous Authentication of Membership in Dynamic Groups* + 专利 *Peer ownership of shared objects* + Apache Commons 数学库贡献 |

> **另附 2 名 MIT 盲区「彻底消失节点」备选（Stage 4 顺带复核）**：
> - **Xavier F. Brucker**（LC 出生年 **1976**，MIT S.M. 2002，电子支付系统分类与防双花微支付架构，2002 年后公开履历极稀缺）；
> - **Ariel Lauren Rideout**（MIT M.Eng. 2005，开发 **Apuma** 邮件代理，直接结合 **Hashcash 工作量证明**与微支付/微保证金机制，2005 年后离开学界）。

---

## 3. 下一步（进入 Stage 4 深度一手档案核验）

Stage 4 将对上述 **Top 10 短名单人物**逐一开展一手公开证据深挖（个人网站/CV/专利/论文扉页/2007–2011 精确活动记录/编程语言与平台证据），严格区分**实证事实**、**信息缺口**与**硬排除结论**（绝不以表层写作或代码风格做硬否决，也绝不做身份归因宣称），形成最终 Stage 4 核验报告。
