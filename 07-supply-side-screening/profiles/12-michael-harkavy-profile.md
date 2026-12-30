# 候选人全景档案 #12：Michael R. Harkavy

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/12-michael-harkavy-profile.md)  
> **建档与更新日期**：2026-12-29 建档；2026-12-30 **Round 1 + Round 2 一手全卷深挖完结**（含 USPTO 授权专利原件 `US 6,076,078`、IEICE 1999 期刊作者简介与照片原件、CMU-CS-96-156 / USENIX EC '96 全本、Doug Tygar 1998–2005 归档及 `harkavy.com` Wayback 证伪；另见第一轮专项报告 [`harkavy-deep-osint-vs-satoshi.md`](../reports/harkavy-deep-osint-vs-satoshi.md)）  
> **样本来源**：Phase 3 上游扩容（CMU）→ Phase 3 Tier S 4 人一手深审新晋 **Group 1B**  
> **一手存证清单**：[`provenance_manifest_phase3_tier_s.json`](../raw/provenance_manifest_phase3_tier_s.json)、[`provenance_manifest_harkavy_deep.json`](../raw/profiles/michael_harkavy_deep/provenance_manifest_harkavy_deep.json)、[`provenance_manifest_harkavy_round2.json`](../raw/profiles/michael_harkavy_deep/provenance_manifest_harkavy_round2.json)  
> **证据纪律声明**：本档案严格依据 USPTO 授权专利原件、USENIX / IEICE 公开论文原件、UC Berkeley EECS 公开档案与 Wayback Machine 历史快照整理，不含任何私人地址/电话等隐私信息，**严格遵守「缺公开能力实证 ≠ 无该项能力」原则，绝不构成任何中本聪身份归因**。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 实证事实 | 证据来源与置信度 |
|---|---|---|
| **法定全名与学术账号** | **Michael R. Harkavy**（中间名首字母 **`R.`** 经 USPTO 专利原件一手核实；导师页面昵称 **`Mike Harkavy`**；CMU 学术邮箱 **`bif@cs.cmu.edu`**；IEICE 1999 期刊排版误印为 `Michael Hakavy`，此为 OpenAlex 拼写误差源头） | USPTO `US 6,076,078` 封面、`wb_tygar_cmu_bio_1998.html`、`ieice_1999_multiround_auctions.pdf` p. 777（**极高**） |
| **推算出生年** | 约 **1972–1976 年**（至迟 1996 年 2 月 14 日前已在 CMU 计算机科学系攻读博士并递交临时专利；1998 年获 USENIX 最佳学生论文奖） | USPTO `60/011,145`（`1996-02-14`）、USENIX EC '96 / '98 原件（高 — 位于 1965–1978 核心窗正中） |
| **院校与迁移轨迹** | **Carnegie Mellon University (CMU)** 计算机科学系（SCS）Ph.D. 在读（至迟 1995 秋入学）→ **1998 年 9 月 1 日办理 CMU 休学（on leave of absence），随导师 J. D. Tygar 迁至 University of California, Berkeley（UC Berkeley 计算机科学系）工作/研究** → **2000-08 至 2001-04 离校注销 `~harkavy` 账号**（未见公开博士学位记录，系 ABD/未完成博士离校） | `harkavy_ec98_auctions.pdf` p. 2、`ieice_1999_multiround_auctions.pdf` p. 777、`wb_cdx_berkeley_harkavy.json` 54 条 CDX（**极高**） |
| **核实时区轨迹** | **美东 UTC-5（Pittsburgh, PA / CMU, ≤1996-02 至 1998-08）→ 美西 UTC-8（Berkeley, CA / UC Berkeley, 1998-09 至 2000-08/2001-04）**；2001 年 4 月后去向与时区彻底不可观测 | USPTO `US 6,076,078`、`harkavy_ec98_auctions.pdf`、`wb_cdx_berkeley_harkavy.json`（**极高**） |
| **导师与同门 Ph.D. 对照** | 导师：**J. D. (Doug) Tygar**（CMU → UC Berkeley 电子支付安全泰斗）。据 Tygar `1999-08-23` 归档简历，其同期仅指导 **4 名博士生**：**Mike Harkavy**、**Howard Gobioff**（CMU Ph.D. 1999，Google 文件系统 GFS 联合创始人）、**Adrian Perrig**（CMU Ph.D. 2001，ETH Zurich 教授）、**Alma Whitten**（CMU Ph.D. 2004，Google 隐私总监）。**Harkavy 是这 4 人中唯一未完成公开博士学位并在 2001 年后彻底从公共互联网蒸发者**；合作者还包括 **Dr. Bennet S. Yee**（本库 Tier S #02）、**L. Jean Camp**、**Hiroaki Kikuchi** | `wb_tygar_cmu_bio_1998.html`、USENIX EC '96 / '98 原件（**极高**） |
| **同校同僚第三方佐证** | CMU 纯粹与应用逻辑博士同窗 **Andrej Bauer**（CMU 1995–2000，知名数学家）在其 CMU 项目 *Forum 2000* 文档中专门致谢：*"Michael Harkavy, with his experience in **complexity theory**, pointed out the correct interpretation of the Eilenberg-Moore SOMAD."* ——证实其在 CMU 期间同时具备扎实的**计算复杂性理论**功底 | `andrej.com` *Forum 2000* 公开存档（高） |
| **2000-06 后公开产出** | 除 `2000-06-13` 授权的 CMU 专利 `US 6,076,078`（系 1996–1997 申请的滞后授权）外，**1999-04 至今 27 年公开学术、后续专利、开源与社媒产出全部归零** | `harkavy_cr.json`、`harkavy_eprint.html`、Google Patents / USPTO / Live Tygar Pubs（**极高**） |

---

## 二、社交媒体、域名与全网数字足迹盘点（OSINT Sweep & Homonym Isolation）

### 1. 同名人物严格消歧（已彻底隔离 4 类无关同名者）
经 Round 2 逐一调取 Wayback 快照、专利原件与新闻报道，共清除 **4 组高频混淆源**：
- **无关同名 A（娱乐高管 / 作家）**：**Michael David Harkavy**，长期任 **Warner Bros. Entertainment** 全球出版/音乐/互动娱乐高级副总裁（演员 Juliana Harkavy 之父），著有《*101 Careers*》等职场指南及百科全书，亦为 Encino, CA 外观设计专利 `US D394,453`（*Book with an external three-dimensional character*）发明人——与 CMU/UC Berkeley 计算机科学研究者 **Michael R. Harkavy** 完全无关。
- **无关同名 B（`harkavy.com` 域名持有者 — Round 2 Wayback 彻底证伪）**：此前 Round 1 曾保留 `harkavy.com`（`1999-01-19` GoDaddy 注册）作为待核验线索；Round 2 调取 Wayback `2000-03-04` 快照（[`wb_harkavy_com_2000.html`](../raw/profiles/michael_harkavy_deep/round2/wb_harkavy_com_2000.html)）及 `2008-01-30` 快照后彻底证实，该域名标题为 **`Michael Harkavy Photography`**（成人/艺术摄影工作室，2008 年跳转至 `portrait-arts.net`），与目标人物 **100% 无关**。
- **无关同名 C（纽约州地方公众人物）**：纽约州 Saugerties 社区/政界人士 **Michael / Mike Harkavy**（*Hudson Valley One* 报道其拥有 Queens College B.S. 与生物科学 M.S.）——与目标人物 **100% 无关**。
- **无关同名 D（学界与商界同姓者）**：Joseph Harkavy（医学）、Jonathan R. Harkavy（雇佣法）、Oscar Harkavy（人口学）、Ira Harkavy（宾大社会学）、John Harkavy（UC Berkeley Haas '95 CFO）、Ari Harkavy（UCB 本科生）、Brad Harkavy（LED 专利 `US 6,701,143`）——全部无关。

### 2. 目标本人的极致反足迹特征（含 1999 年即已显现的异常极简自述）
- **1999 年期刊作者简介即呈异常极简（距比特币发布早 10 年）**：在 [`ieice_1999_multiround_auctions.pdf`](../raw/profiles/michael_harkavy_deep/round2b/ieice_1999_multiround_auctions.pdf) 第 777 页（1999 年 4 月发表，1999 年 1 月定稿）的「作者简介与照片」栏中，第一作者 Hiroaki Kikuchi 与第三作者 Doug Tygar 均按惯例写明了**出生地、本科院校、各学位年份与履历**；唯独 **Michael Harkavy** 仅留下**短短两句话**（且留有照片）：
  > *"Michael Hakavy is a Ph.D. student in the School of Computer Science at Carnegie Mellon Univeristy. He is currently on leave of absence and working at University of California, Berkeley."*
  **零出生地、零本科学校、零毕业年份、零个人履历**——即便在 1999 年学术期刊常规自述中，也未透露任何早年背景。
- **UC Berkeley 个人主页始终留白 0 字节**：Wayback CDX 54 条记录证实，`http://www.cs.berkeley.edu/~harkavy/` 在 2000-08-15 存续期间返回 `HTTP 200` 但体量仅为 **0 字节空壳**，从未张贴过简历或个人链接；CMU 旧个人主页 `cs.cmu.edu/~bif` 在 Wayback CDX 亦为 0 条记录。
- **2001 年后全网零公开痕迹**：以 `Michael R. Harkavy`、`Michael Harkavy`、`Mike Harkavy`、`bif@cs.cmu.edu`、`harkavy@cs.berkeley.edu` 检索 LinkedIn、GitHub、SourceForge、Crunchbase、X (Twitter)、USPTO 2001–2026 专利库与学术索引，均**零独立命中**。

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary Resume & Archives）

| 时间点/阶段 | 经一手原件核验的精确记录 | 一手证据来源 |
|---|---|---|
| **≤1995 秋** | 考入 **Carnegie Mellon University (CMU)** 计算机科学系（SCS）攻读 Ph.D.，师从 **J. D. (Doug) Tygar**（本科院校与出生年份至今未见任何公开记录）。 | `wb_tygar_cmu_bio_1998.html`、`US 6,076,078` |
| **1996-02-14** | 与 **Linda Jean Camp、Justin D. Tygar** 共同作为发明人递交美国临时专利申请 **`60/011,145`**（Pittsburgh, PA），成为其最早可核验的密码学数字现金发明时间戳。 | USPTO `US 6,076,078` 封面 |
| **1996-07** | 发布 CMU 技术报告 **`CMU-CS-96-156`**（18 页）：*Anonymous Atomic Transactions*（与 Jean Camp、J. D. Tygar、Bennet Yee 合著）。 | `cmu_cs_96_156.pdf` |
| **1996-11** | 在加州奥克兰出席 **2nd USENIX Workshop on Electronic Commerce**，正式发表 *Anonymous Atomic Transactions*（pp. 123–133），并作为**第一署名者**与 Andrew Myers、J. D. Tygar、Alma Whitten、H. Chi Wong 共同担任大会技术报告记录人。 | `anon_atom_conf_1996.pdf`、`usenix_ec96_summaries_index.html` |
| **1997-02-14** | 正式递交美国发明专利申请 **`08/800,504`**（*Anonymous Certified Delivery*），受让人为 Carnegie Mellon University。 | USPTO `US 6,076,078` 封面 |
| **1998-01-06** | 在 Windows 环境下经 `dvips` / `Acrobat Distiller 3.01 for Windows` 生成 `anon.atom.harkavy.combined.pdf`（`combined.dvi`）。 | `anon_atom_harkavy_combined.pdf` PDF 元数据 |
| **1998-08-31 – 09-03** | 在波士顿出席 **3rd USENIX Workshop on Electronic Commerce**，以第一作者发表 *Electronic Auctions with Private Bids*（pp. 61–74），荣膺 **Best Student Paper Award**；同场论文集附录刊出其第一署名的 *Notes from the Second USENIX Workshop on Electronic Commerce*（pp. 225–242）。 | `harkavy_ec98_auctions.pdf`、`notes_2nd_usenix_ec96.pdf` |
| **1998-09-01** | 正式办理 **CMU SCS 博士休学（on leave of absence）**，随导师 J. D. Tygar 迁往 **UC Berkeley 计算机科学系（Berkeley, CA 94720，美西 UTC-8）**工作/研究。 | `harkavy_ec98_auctions.pdf` p. 2、`ieice_1999_multiround_auctions.pdf` p. 777 |
| **1998-09-29 → 1999-04** | 向日本 *IEICE Transactions on Information and Systems* 投稿（`1998-09-29`）、修订（`1999-01-05`）并发表 *Multi-Round Anonymous Auction Protocols*（E82-D:4, pp. 769–777；与 H. Kikuchi、D. Tygar 合著）。 | `ieice_1999_multiround_auctions.pdf` |
| **2000-06-13** | 共同发明的 **U.S. Patent 6,076,078（*Anonymous Certified Delivery*，64 项权利要求）**正式获 USPTO 授权公告。 | `patent_us6076078_pdf.pdf` |
| **2000-08-15 → 2001-04-05** | UC Berkeley 个人主页 `cs.berkeley.edu/~harkavy/` 由 0 字节 `HTTP 200` 变为 `HTTP 301`，并于 **`2001-05-01`** 起永久 `HTTP 404`——**精确锁定其离开 UC Berkeley 计算机系的时间窗为 2000 年 8 月至 2001 年 4 月**（正值硅谷互联网泡沫尾声）。 | `wb_cdx_berkeley_harkavy.json` |
| **2001-05 – 2011+（含 2008–2011 核心窗）** | **彻底离开公开学术界与公共网络**：未完成公开博士学位，亦未在任何后续专利、开源项目或社交平台留痕；**2007–2011 窗口零公开时间线冲突**，呈完全不可观测状态。 | Crossref / OpenAlex / ePrint / USPTO / Tygar 2005 Bio |

---

## 四、经一手核实的学术发表全集与授权专利清单（含重要勘误）

经直接比对 Doug Tygar UC Berkeley EECS 实时出版主页（[`live_tygar_people_pubs.html`](../raw/profiles/michael_harkavy_deep/round2b/live_tygar_people_pubs.html)）及所有本地 PDF 原件，确认 Michael R. Harkavy 公开署名产出共计 **4 篇学术论文/报告 + 1 项 USPTO 授权发明专利**：

### 论文与会议报告（4 篇）
1. **L. Jean Camp, Michael Harkavy, J. D. Tygar & Bennet Yee** (1996). *Anonymous Atomic Transactions*. Proceedings of the 2nd USENIX Workshop on Electronic Commerce, Nov. 1996, pp. 123–133.（早期技术报告：`CMU-CS-96-156`, July 1996；本地全本存证：`cmu_cs_96_156.pdf`、`anon_atom_conf_1996.pdf`、`anon_atom_harkavy_combined.pdf`）
2. **Michael Harkavy, J. D. Tygar & Hiroaki Kikuchi** (1998). *Electronic Auctions with Private Bids*. Proceedings of the 3rd USENIX Workshop on Electronic Commerce, Aug. 31 – Sept. 3, 1998, pp. 61–74.（**Best Student Paper Award**；本地全本存证：`harkavy_ec98_auctions.pdf`）
3. **Michael Harkavy, Andrew Myers, J. D. Tygar, Alma Whitten & H. Chi Wong** (1998). *Notes from the Second USENIX Workshop on Electronic Commerce*. Proceedings of the 3rd USENIX Workshop on Electronic Commerce, Appendix, pp. 225–242.（本地存证：`notes_2nd_usenix_ec96.pdf` 及 `usenix_ec96_summary_*.html`；HTML 版由 Alma Whitten 于 `1998-07-21` 编译）
4. **Hiroaki Kikuchi, Michael Hakavy [sic] & Doug Tygar** (1999). *Multi-Round Anonymous Auction Protocols*. *IEICE Transactions on Information and Systems*, Vol. E82-D, No. 4, April 1999, pp. 769–777.（本地全本存证：`ieice_1999_multiround_auctions.pdf`）

> **Round 2 重要勘误（消除此前二手误引）**：旧版档案曾将 1995 年 *Token and Notational Money in Electronic Commerce* 误列为 Harkavy 合著论文并称其为 NetBill 成员。经 Round 2 一手核查 [`anon_atom_harkavy_combined.pdf`](../raw/profiles/michael_harkavy_deep/round2b/anon_atom_harkavy_combined.pdf) 第 10 页参考文献 `[4]` 及 Wayback 1997 年 CMU NetBill 团队名单（[`wb_netbill_members.html`](../raw/profiles/michael_harkavy_deep/round2b/wb_netbill_members.html)），该 1995 年论文实际作者仅为 **L. Jean Camp, Marvin Sirbu, and J. D. Tygar**（不含 Harkavy），且 Harkavy 亦不在 1997 年 NetBill 工程职员名单中；他系 Tygar 门下独立从事匿名原子交易与隐私拍卖协议研究的 CS 博士生。

### 授权发明专利（1 项，Round 2 新增重大发现）
- **U.S. Patent No. 6,076,078**：***Anonymous Certified Delivery***
  - **发明人**：Linda Jean Camp (Livermore, CA)、Justin D. Tygar (Pittsburgh, PA)、**Michael R. Harkavy** (Pittsburgh, PA)
  - **受让人**：Carnegie Mellon University
  - **优先权/申请/授权日**：临时申请 `60/011,145`（`1996-02-14`）→ 正式申请 `08/800,504`（`1997-02-14`）→ 授权公告 **`2000-06-13`**（64 项权利要求，8 页附图；本地原件：`patent_us6076078_pdf.pdf`）
  - **引证先例**：全面涵盖 David Chaum（1985–1994 盲签名/电子现金全系）、Stefan Brands（1993 离线电子现金）、R. J. F. Cramer（1993）、T. Okamoto（1993）与 NetBill 专利 `US 5,809,144`。

---

## 五、全卷一手文档取证：技术思想谱系、跨学科深度与文风实测

Round 2 首次集齐并逐页精读其 **1996–1999 全部 4 篇论文原件与 1 项授权专利**，发现两个极具分量、且方向相反的实证维度：

### 1. 罕见的比特币核心原语思想谱系（1996 + 1998 + 1999）
1. **1996 年论文直接引用 Haber & Stornetta (1991) 密码学时间戳 + 公开可读交易日志**（`anon_atom_harkavy_combined.pdf` 第 8.4 节与参考文献 **`[13]`**，即**比特币白皮书参考文献 `[3]`**）：
   - 论文明确设计以**公开可读的外部交易日志（publicly readable transaction log）**作为全局承诺与防双花（double-spending / race condition）仲裁层，并在第 8.4 节（p. 9）专门提出引入 **Haber & Stornetta (1991) 的密码学时间戳（cryptographic time-stamping `[13]`）**以大幅降低对日志节点诚实性的信任假设（*“if the log is compromised, the log entries made prior to the time of compromise may still be trusted”*）。
   - 同时在第 3.2 节与第 8.1 节明确提出：**每个数字现金代币本身即为一个新生成的一次性公私钥对 `(Q, q)`**，依靠私钥签名授权资金转移；若重复使用同一公钥 `Q`，则允许观察者将多笔交易关联至同一所有者（与比特币白皮书第 10 节 *Privacy* 架构表述高度同构）。
   - 第 8.2–8.3 节进一步设计了**多代币组合输入（Multiple Token Transactions，用向量私钥共同签名支付任意金额）**与**部分花费找零（Partial Token Spending）**机制；第 1 节明确要求电子货币协议能抵御**任意拜占庭故障（arbitrary Byzantine faults）**；第 9 节甚至点出美国《洗钱法案》（`12 USC §1829`）对超过 \$100 匿名交易的记录法规约束。
2. **1998 年论文的四维跨学科融合**（`harkavy_ec98_auctions.pdf`，第一作者）：
   - **货币经济学与机制设计**：援引 Mas-Colell–Whinston–Green《微观经济理论》、诺奖得主 Vickrey (1961)、Milgrom (1985)、Wilson (1987)；第 12 页专门分析**锁定匿名数字现金保证金的资金机会成本与利息损失**，第 14 页讨论连续时间双向拍卖市场出清均衡。
   - **拜占庭容错分布式计算**：运用 BGW (1988)、Shamir (1979) 有限域多项式秘密共享、单位原根纠错码与 **`3t < m` 拜占庭容错**；提出**伪名公钥 + 匿名数字现金保证金 + 可验证签名共享**并强调网络层匿名转发。
   - **概率误差界与复杂性理论**：第 4.8 节导出有限域求和误归零联合上界 $6d/(p-1)$ 以标定 64–128 位素数域（1999 IEICE 论文第 4 节则进一步给出二项分布与正态分布下的多轮期望复杂度闭式推导 $E[R'] = \log_k(n)$ 与带宽优化微分方程）；同时获 CMU 同窗 Andrej Bauer 旁证其**计算复杂性理论**专长。

### 2. 跨文本语言风格与校对精度实测（重要反向观察信号）
通读 1996（`anon_atom_harkavy_combined.pdf`）、1998（`harkavy_ec98_auctions.pdf`）与 1999（`ieice_1999_multiround_auctions.pdf`）三份原件发现两项需高度审慎对待的文风差异：
1. **跨三篇一致出现分写 `can not`**：
   - 1996 年《匿名原子交易》：`can not` 至少 4 处（pp. 1, 2, 3：`can not be tracked`、`can not establish`、`can not prove`、`can not specifically identify`）；
   - 1998 年《隐私拍卖》（第一作者）：p. 5 出现 `can not`；
   - 1999 年 IEICE 扩展版：pp. 769, 772 出现 3 处 `can not`。
   - **归因审慎注**：三篇均由 **J. D. Tygar** 合著，因此 `can not` 既可能源于 Harkavy 习惯，也可能源于导师 Tygar 的润色习惯；不过中本聪在白皮书与论坛文本中几乎清一色连写 `cannot`。
2. **1996 与 1998 原件均呈较高手打笔误与重复词 `the the` 密度**：
   - 1996 年 `anon_atom_harkavy_combined.pdf`（Harkavy 维护的 `combined.dvi` 版本）中出现 **1 处 `the the`**（p. 7：`receives the the commit`）以及 `purchace`、`unsable`、`prvacy`、`Laudering` 和 5 处漏空格粘连词（`istransferred`、`identityof`、`keyto`、`followsthe`、`providinganonymous`）；
   - 1998 年第一作者论文 `harkavy_ec98_auctions.pdf` 中出现 **3 处 `the the`**（pp. 3, 5, 8）、1 处 `the there`（p. 8）、8 处拼错（`poilicies`、`particpants`、`crytographically`、`Thew`、`biddders`、`compressesd`、`communicaiton`、`constaints`）及第 13 页一处未写完的半句（`"reduce communication costs, and"`）。
   - （1999 年 IEICE 版亦有 `the the` 及大量非母语拼错，但主要归因于日本第一作者 Hiroaki Kikuchi 主笔与期刊排版，连 `Michael Hakavy` 和 `Univeristy` 都被排错。）
   - **拼写方言**：整体为美式英语（`behaviors`、`behavior`、`flavor`），仅偶见英式双 L **`totalling`**（1998 p. 13）与 `cancelled`（1999 p. 770）。
   - **与 Szydlo 案的关键方法论区别**：Dr. Michael Szydlo 的低级拼写错误跨越 2000–2024 年 24 年独著论文、个人网站与现代 LinkedIn 帖文（覆盖其 30–55 岁全成熟期）；而 Harkavy 的全部公开文本仅限于 **1996–1999 年 22–26 岁研究生截稿期合著论文**，缺失其 2000–2011 年任何成熟期独立文本，因此 1996–1998 笔误密度构成**值得记录的文风反向信号，但不足以充当硬排他依据**。

---

## 六、对照中本聪画像的综合客观评估

| 评估维度 | 结论 | 客观依据 |
|---|---|---|
| **硬约束 1：年代与年龄（1965–1978）** | **高度契合** | 至迟 1995 秋入读 CMU CS 博士（`1996-02-14` 首件专利优先权），推算生于约 **1972–1976 年**（2008 年约 32–36 岁） |
| **硬约束 2：时区与地理（UTC-8..UTC+0）** | **高度契合** | CMU（Pittsburgh，UTC-5，≤1996–1998-08）→ UC Berkeley（Berkeley，**UTC-8**，1998-09 至 2000-08/2001-04） |
| **核心能力：电子现金 + 时间戳日志 + 博弈经济学 + 拜占庭容错 + 复杂性/概率论** | **全库最罕见五维齐备** | 一手论文与专利 `US 6,076,078` 实证其同时掌握：**一次性公钥匿名电子现金（含多输入/部分找零、防双花与 `12 USC §1829` 法规认知）+ Haber & Stornetta (1991) 密码学时间戳公开日志 + Vickrey/Mas-Colell 微观博弈经济学 + `3t < m` 拜占庭容错计算 + 复杂性理论（Andrej Bauer 旁证）与概率界推导** |
| **隐匿与消失节点特征** | **全库最高（极致不可观测）** | 1999 年期刊作者简介即拒绝透露出生地与本科背景；UC Berkeley 主页留白 0 字节；作为 Tygar 4 名博士生中唯一未毕业离校者，自 **2000-08/2001-04** 起 25+ 年全网学术、专利、开源与社媒彻底归零；**2007–2011 零时间线冲突** |
| **主要制约与反向信号** | **① 2001 后零工程/时区可观测样本；② 1996–1998 研究生期笔误与 `can not` 习惯** | 严格贯彻「缺公开能力实证 ≠ 无该项能力」，其 2001 年后零公开 C++/Windows 足迹属**可观测性真空**而非能力否决；但 1996–1998 论文中反复出现 `the the`、`can not` 与手打笔误，且缺乏 2001–2011 年任何独立代码、现代文风或真实去向可资核验，目前**既无法证真、亦无法硬性证伪** |

**综合定级**：**Group 1B（全库最高价值“极致隐匿不可观测节点”核心保留样本 · Round 2 一手全卷深挖完结）**。Round 2 深挖一次性补齐了法定中间名 `Michael R. Harkavy`、授权专利 `US 6,076,078`、1996 年论文对 Haber & Stornetta (1991) 时间戳公开日志与一次性公钥代币的直接设计、IEICE 1999 极简作者自述与 Tygar 四人同门对照，并彻底证伪了 `harkavy.com` 摄影同名干扰与 1995 年论文误引。在遵循「无直接证据绝不归因、缺公开实证不作能力否决」铁律的前提下，其档案已达当前公开开源情报极限，稳居 **Group 1B** 长期重点留档。
