# Tier S 核心样本深度一手核验报告：精确出生年、2008–2011 时间线重叠与开源代码审计（9 人全量）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/tier-s-deep-forensic-audit.md)  
> **日期**：2026-12-29  
> **状态**：已完成（对 Stage 1–4 + Phase 2 累计沉淀的 **9 名 Tier S 净新增核心样本**逐一完成一手档案、个人简历 PDF、GitHub/Apache 提交时间戳、IETF RFC 修订史、IACR ePrint 与会议日程交叉核验）  
> **执行与解析脚本**：[`tier_s_forensic_fetch.py`](../scripts/tier_s_forensic_fetch.py)、[`tier_s_forensic_fetch_part2.py`](../scripts/tier_s_forensic_fetch_part2.py)、[`tier_s_forensic_analyze.py`](../scripts/tier_s_forensic_analyze.py)、[`tier_s_emit_summary.py`](../scripts/tier_s_emit_summary.py)  
> **一手存证与结构化产物**：[`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json)（35 份一手原始抓取 SHA-256 记录）、[`tier_s_deep_audit.csv`](../data/tier_s_deep_audit.csv)、[`tier_s_deep_audit.json`](../data/tier_s_deep_audit.json)

---

## 0. 审计基线与证据纪律

1. **绝不做身份归因**：本报告所有分析仅检验「物理/时间线硬冲突」「精确出生年」「2008–2011 公开产出与睡眠窗重叠」及「能力/工程栈覆盖度」，**绝不指认或暗示任何人为中本聪**。
2. **中本聪 2008–2011 实证硬时间锚点（对照基线）**：
   - `2008-08-18` 注册 `bitcoin.org`；`2008-08-20/22` 致信 Adam Back 与 Wei Dai；
   - `2008-10-31 18:10 UTC` 在 `cryptography@metzdowd.com` 发布白皮书；
   - `2009-01-03 18:15 UTC` 创世块（*The Times 03/Jan/2009*）；`2009-01-09` 发布 Windows v0.1.0；`2009-02-11`–`03-08` P2P Foundation 发帖；
   - `2009-04`–`2009-10` 公开低谷期（`2009-05` 接洽 Martti Malmi、`2009-08-30` SourceForge 首次提交）；
   - `2009-11-19` 上线 BitcoinTalk、`2009-12-16` 发布 v0.2.0；
   - `2010-07-06` 发布 v0.3、`2010-07-23` 高频发布 5x 同步加速与 RPC 协调帖、`2010-08-15` 紧急修复溢出漏洞、`2010-12-12/13` 最后一次公开帖与 SVN 提交、`2011-04-23/26` 最后私信。
   - **活跃睡眠低谷**：`05:00–11:00 UTC`（对应北美 `UTC-5`/`UTC-6`/`UTC-8` 或夜猫子 `UTC+0`）。
3. **硬排除 vs. 软约束**：遵循反伪装修正原则，**只有物理/生命/精确同时段异地矛盾才构成硬排除**；同期高负载、博客语言习惯或公开常用非 C++ 语言均作为**软约束**透明列出，不做一票否决。

---

## 1. 9 名 Tier S 核心样本深审总表（审后分层）

| 审后分组 | 排名 | 姓名 | 出生年核验状态 | 2008–2011 时区 | 2008–2011 ePrint | 一手代码 / 档案实测要点 | 硬时间线冲突 |
|---|---:|---|---|---|---:|---|---|
| **Group 1（最高综合契合 / 零硬冲突）** | **1** | **Dr. Michael Szydlo** | 推算约 **1968–1971**（1989 同步本科即入金融 C 编程；Harvard 数学 PhD 1999） | **美东 UTC-5**（麻省 Cambridge） | **0** | 一手 `Resume2025b.pdf` 证实**全四柱罕见闭环**：1989 Aetna **1 万行 C 金融现金流风险引擎（\$150 亿资产组合）** + Harvard **椭圆概形（Elliptic Schemes）**数学博士 + RSA Labs **Merkle Tree / MD5 / SHA-1 / 拍卖** + Akamai **C/C++（10K+ 行/模块）全球分布式控制** | **无** |
| **Group 1（最高综合契合 / 零硬冲突）** | **2** | **Dr. Bennet S. Yee** | 推算约 **1966–1968**（Oregon State 数学/CE；CMU PhD 1994） | **美西 UTC-8**（加州 Google） | **0** | CMU 电子商贸/密码学数字邮资 + **Microsoft** 工程师经历 + Google **Native Client（C++ x86 跨平台沙箱，覆盖 Windows，IEEE S&P 2009-05 最佳论文）** + 现任职区块链隐私公司 **Oasis Labs** | **无**（2009-05 会议恰在中本聪公开低谷期） |
| **Group 1（最高综合契合 / 零硬冲突）** | **3** | **Todd C. Parnell** | **实证 1977**（MIT DSpace LC 权威） | **美中 UTC-6**（Austin TX） | **0** | MIT `M.Eng.` 1999（Rivest 安全课笔记员）+ **US 6,629,153**（对等共享对象）+ **一手 JIRA `MATH-120` 实证：2006-02-24 `00:12 UTC` 亲自提交负二项 / Pascal 概率分布补丁**；**2008–2011 公开网络完全静默** | **无**（公开开源为 Java，C++/Windows 未核） |
| **Group 2（强契合 / 具明确软约束）** | **4** | **Dr. Moses Liskov** | **实证 1975**（MIT DSpace LC 权威） | **美东 UTC-5**（VA/MA） | **0** | *Amortized E-cash* + *Tweakable Block Ciphers* + *Mobile Proactive Secret Sharing*（2008→2010-12）；2009 离校入 **MITRE**（NSA/DHS/DoD 涉密承包商——软约束） | **无** |
| **Group 2（强契合 / 具明确软约束）** | **5** | **Dr. Daniel R. L. Brown** | 推算约 **1970–1972**（Putnam 1990–92 Waterloo 获奖队） | **加拿大 UTC-5**（Waterloo） | **9** | `secp256k1`（SECG `SEC 1`/`SEC 2`）作者；**2008-07-03 至 2009-12 存在 17 个月 ePrint 空白期**；但 IETF 实测 **2008–2010 共 39 次 RFC 修订事件**（含 `2008-10-30`、`2009-01-06`、`2009-11-19`，人为提交集中在 `18:12–23:04 UTC` = 美东白天） | **无**（缺 P2P/C++ 桌面/货币证据） |
| **Group 2（强契合 / 具明确软约束）** | **6** | **Dr. Andrei Serjantov** | 推算约 **1976–1978**（Cambridge PhD 2004） | **英国 UTC+0**（伦敦 BNP Paribas） | **0** | 剑桥匿名系统博士 → 伦敦投行 2007–2010 金融危机信用量化与电子交易主管；**实测日程重叠**：联合主持 **HotPETs 2009（8/5–7 西雅图）** 与 **HotPETs 2010（7/21–23 柏林 UTC+2）**，与中本聪 **2010-07-23 高频发帖**存在同期会议张力 | **无硬排除**（柏林 7/23 重叠属中度日程张力） |
| **Group 2（强契合 / 具明确软约束）** | **7** | **Dr. Sean Rhea** | **实证 1976-08-23**（2025-09-13 去世，远晚于 2008–2011） | **美西 UTC-8**（旧金山 Meraki） | **0** | **一手 GitHub 实测 302 条 GoldenCheetah C++/Qt 提交（2009-01-24 至 2010-07-29）**：仅 **6/302（2.0%）** 落在 `05:00–11:00 UTC`（**`06:00–09:59 UTC` 为 0 条**！），且 `2008-08..11` 与 `2009-01-01..23` 为 **0 提交**；**但 2009-12 爆发 92 条提交（12/12–20 达 45 条，与 v0.2 同期）** 且公开履历缺密码/货币研究 | **无**（2009-12 并发高产 + 缺密码/货币背景属软约束） |
| **Group 3（高并发负载 / 栈错配软约束）** | **8** | **Dr. Niels Ferguson** | **实证 1965-12-10**（荷兰 Eindhoven） | **美西 UTC-8**（微软雷德蒙德） | **4** | DigiCash 电子现金 + Windows BitLocker + CRYPTO 2007 揭露 `Dual_EC_DRBG` 后门；**极强并发负载**：主导 **Skein SHA-3 提交（NIST 截止日恰好为 `2008-10-31`！）**、2009–2010 连发 **4 篇 SHA-3 竞争对手攻击论文** + 出版 2010 专著 + 赴鲁汶（2009-02）/圣芭芭拉（2010-08）参会 | **无硬排除**（并发负载极重 + 荷兰母语背景） |
| **Group 3（高并发负载 / 栈错配软约束）** | **9** | **Dr. Jonathan Herzog** | 推算约 **1975**（Harvey Mudd 1993–1997） | **美西 → 美东 UTC-5**（MIT Lincoln Lab 2009+） | **0** | 一手抓取 `programming.html` 明确列出 9 门语言（Ada/C/Erlang/Java/MATLAB/OCaml/Prolog/Python/Swift）**唯独不含 C++**；一手抓取 `archives.html` 实证 **2009-09-25 至 2011-07-26 共 61 篇公开博客**（含 `2009-12-16`、`2010-12-28`） | **无硬排除**（非 C++ 栈 + 61 篇公开博客属强软约束） |

---

## 2. 关键一手实证深挖详情

### 2.1 Dr. Michael Szydlo — 一手 `Resume2025b.pdf` 证实全库最完整的「四柱闭环」
- **一手文件**：[`michael_szydlo_resume2025b.pdf`](../raw/provenance_manifest_tier_s.json)（拉取自 `http://www.szydlo.com/Resume2025b.pdf`，54,756 字节，3 页全文提取）。
- **四柱能力一手证据**：
  1. **金融现金流与风险建模（C 语言实作）**：简历第 3 页明确记载自 1989 年起在 **Aetna Life and Casualty** 同步学业担任软件开发与顾问，用 **C 语言编写 10,000 行算法代码**模拟 **\$150 亿美元证券与商业地产投资组合的资产负债现金流与金融风险**；
  2. **椭圆曲线几何博士**：Boston University 数学 Valedictorian → **Harvard University 数学 Ph.D.（1999）**，论文 *"Flat Regular Models of Elliptic Schemes"*；
  3. **密码学、Merkle Tree、哈希与拍卖（RSA Labs, 2000–2007）**：18 篇顶会论文（含最优 $O(\log N)$ Merkle Tree 遍历、`ePrint 2005/248` MD5/SHA-1 抗碰撞构造、密封竞价拍卖协议、格密码），并任 **Financial Cryptography 2008** 与 **ACNS 2009** 程序委员会委员；
  4. **大规模 C/C++ 分布式网络控制（Akamai, 2007–2011，美东 UTC-5）**：简历明确列出技术栈 **`C/C++ (10K+ lines/component)`**、控制与分布式数据库；2007–2009 任 Senior Software Developer 打造全球 CDN 限流与反馈系统，2009–2011 晋升 Manager 掌管全球中央控制器（管理 6 名高工、协调 25 人项目）。
- **时间线与缺口**：2008–2011 年在 IACR ePrint 上为 **0 篇新发文**（2007 年离开 RSA Labs 后彻底退出学术密码学发表）；无硬时间线冲突；尚缺精确出生年份与公开开源代码样本。

### 2.2 Dr. Bennet S. Yee — 微软 + 电子商贸密码 + Google C++ 底层沙箱（NaCl）
- **一手文件**：`bennetyee.org` 与 `ucsd-pages/index.html`（9.3 KB / 13.3 KB）+ IEEE S&P 2009 / CACM 2010 记录。
- **一手发现**：CMU 1994 博士（*Using Secure Coprocessors*，导师 Doug Tygar，涵盖电子商贸与密码学数字邮资）→ **Microsoft** 密码学家与软件设计工程师 → UCSD（1996–2003，提出 *Forward Integrity* 与 *Forward-Security in Private-Key Cryptography*）→ **Google（2003+，加州 UTC-8）**。2008–2010 年核心参与 **Google Native Client（NaCl）**——在 Windows/Linux/Mac 上以 C++ 实现原生 x86 沙箱；其个人主页显示近年任职于隐私区块链公司 **Oasis Labs**。
- **时间线与缺口**：2008–2011 年 ePrint 为 **0 篇**；IEEE S&P 2009（2009 年 5 月）发表 Native Client 恰落在中本聪 2009 年 4–10 月公开低谷期内，无硬冲突；尚缺精确出生年与 NaCl 单条提交小时分布。

### 2.3 Todd C. Parnell — Apache JIRA `MATH-120` 一手时间戳实证
- **一手文件**：`todd_parnell_jira_math120.json`（Apache JIRA REST API，15.7 KB）+ `apache/commons-math` 26 条 `PascalDistributionImpl.java` 提交史。
- **纠偏与实证**：Stage 4 摘要曾笼统提及 2008 年；一手 JIRA 原始记录精确证实：**`tparnell` 实际上于 `2006-02-24T00:12:20+0000` 创建 `MATH-120`（`[math][patch] Pascal / Negative Binomial Distribution`），并在 `00:13:50 UTC` 上传实现附件**（早于比特币白皮书第 11 节负二项/赌徒破产模型整整 2 年半！），`2007-04-05` 关闭，2008 年为维护者修改 Javadoc。
- **时间线与缺口**：**MIT DSpace LC 权威生年 1977**、奥斯汀 **UTC-6**、US Patent `6,629,153`（对等共享对象）、且 **2008–2011 公开网络完全静默**；主要缺口为公开开源代码为 Java，缺乏 C++/Windows 与 2007–2011 详细职业轨迹。

### 2.4 Dr. Sean Rhea — 302 条 2009–2010 GitHub 提交实测：睡眠窗吻合度惊人，但存在 2009-12 高产叠加
- **一手文件**：从 `GoldenCheetah/GoldenCheetah` GitHub API 实拉 `sean.c.rhea@gmail.com` 在 `2008-01-01` 至 `2011-05-01` 间的 **302 条 C++/Qt 提交**（总计 1.07 MB 原始 JSON）。
- **精确时间分布实测**：
  - **提交跨度**：`2009-01-24T17:50:06Z` → `2010-07-29T02:48:05Z`（实证生于 **1976-08-23**，2025-09-13 因脑胶质瘤去世，与 2008–2011 毫无冲突）。
  - **UTC 小时分布（与中本聪 `05:00–11:00 UTC` 睡眠低谷对比）**：302 条提交中仅 **6 条（2.0%）** 落在 `05:00–11:00 UTC`（其中 **`06:00–09:59 UTC` 为严格的 0 条**），主活跃窗为 `14:00–23:00 UTC`（旧金山 `UTC-8`/`UTC-7`），与中本聪的睡眠低谷高度一致。
  - **与中本聪关键里程碑日期交叉**：`2008-08`（注册域名）、`2008-10-31`（白皮书）、`2009-01-01..23`（创世块与 v0.1 发布冲刺期）均为 **0 条 GoldenCheetah 提交**；但 **`2009-12` 单月爆发 92 条提交**（其中 `2009-12-12..20` 达 45 条，与中本聪 `2009-12-16` 发布 v0.2.0 高度并发）。
  - **能力边界缺口**：具备顶配 P2P/DHT（OpenDHT/OceanStore）与独立 C++ 桌面 GUI（GoldenCheetah）工程实力，但公开档案中**完全缺失密码学（ECDSA/哈希）、电子现金或概率/货币经济学文献背景**。

### 2.5 Dr. Daniel R. L. Brown — 17 个月 ePrint 空白 vs. 39 次 IETF ECC RFC 修订实测
- **一手文件**：`datatracker.ietf.org` 四份 RFC JSON（`RFC 5480`、`5753`、`5758`、`5915`）+ IACR ePrint 全部 42 篇论文列表。
- **一手发现**：
  - 在 IACR ePrint 上，Daniel Brown 于 `2008-07-03` 更新 `2008/286`（*One-Up Problem for (EC)DSA*）后出现长达 **17 个月的发表空白**，直至 `2009-12`（`2009/620`）才恢复——时间窗与比特币筹备及上线高度重合；
  - 但 IETF Datatracker 证明同期他正密集推进 **4 份 ECC 标准草案**（2008–2010 共 **39 次发布/修订**，包括 `2008-10-30`、`2008-11-24`、`2008-12-12`、`2009-01-06`、`2009-11-19`、`2010-01-24/25`、`2010-06-08`）；其中非批处理的人为提交时间戳全部落在 `18:12–23:04 UTC`（精准对应安大略 `UTC-5` 下午）；
  - 无硬物理冲突，但主要短板为公开履历高度聚焦 Certicom 椭圆曲线标准化，缺乏 P2P 系统、Windows C++ 桌面软件及货币经济学记录。

### 2.6 Dr. Andrei Serjantov — 伦敦金融危机信用量化 + HotPETs 2010 柏林（7/21–23）日程重叠实测
- **一手文件**：`petsymposium.org/2009/`、`petsymposium.org/2010/` 原始 HTML + HotPETs 2009/2010 联合主席记录。
- **一手发现**：
  - 2008–2011 年在 ePrint 上为 **0 篇**，且正值其在**英国伦敦（UTC+0）BNP Paribas 执掌信用量化研究与电子信用交易**的 2007–2010 金融危机核心期；
  - 但官方页面实证他联合主持了 **HotPETs 2009（2009-08-05..07，美国西雅图 UTC-7）** 与 **HotPETs 2010（2010-07-21..23，德国柏林 UTC+2）**；而在 **`2010-07-23`** 当天，中本聪在 BitcoinTalk 连续发布了著名的 *"Faster initial block download (5x faster)"* 与多条 JSON-RPC / `rpcuser` 技术协调帖。虽不构成绝对物理排除（参会者仍可在间隙或晚间发帖），但构成明确的**同期跨国主持会议张力**。

### 2.7 Dr. Moses Liskov、Dr. Niels Ferguson 与 Dr. Jonathan Herzog 核验结论
- **Dr. Moses Liskov（实证生于 1975，美东 UTC-5）**：2008–2011 年 ePrint 为 **0 篇**，2009 年离校入 MITRE；无硬时间线冲突，主要软约束为 MITRE 联邦国防/NSA 涉密合同背景及缺乏公开 C++/Windows 客户端实证。
- **Dr. Niels Ferguson（实证生于 1965-12-10，美西 UTC-8）**：虽兼具 DigiCash 电子现金 + Windows BitLocker + 2007 揭露 NSA 椭圆曲线后门三大极强背景，但一手实测显示 **2008–2010 同期公开密码学负载极度饱和**：NIST SHA-3 提交截止日恰好为 **`2008-10-31`**（与比特币白皮书同日），随后 2009–2010 连续发表 **4 篇 SHA-3 竞争对手攻击 ePrint 论文**（`2009/113`、`2009/168`、`2009/378`、`2010/273`）、出版 2010 专著 *Cryptography Engineering* 并赴比利时鲁汶（2009-02）与圣芭芭拉（2010-08）出席 NIST SHA-3 会议。
- **Dr. Jonathan Herzog（推算生于约 1975，美东 UTC-5）**：一手抓取 `jonathanherzog.com/programming/` 与 `archives.html` 实证两项强软约束：① 其显式列举的 9 门编程语言（Ada、C、Erlang、Java、MATLAB、OCaml、Prolog、Python、Swift）**不含 C++**；② 其在 **`2009-09-25` 至 `2011-07-26` 间密集发布了 61 篇实名博客**（含 `2009-12-16`、`2010-12-28` 等日期），公开活跃度远高于学术消失节点。

---

## 3. 阶段总结

1. **硬排除检验结果**：9 名 Tier S 核心样本中 **无一人触发 100% 物理/生命硬排除**，证明前期 Stage 1–4 + Phase 2 供给侧筛选管道的硬边界精度极高。
2. **审后分化清晰**：
   - **最值得留作长期对照标杆的 Top 3（Group 1）**：**Dr. Michael Szydlo**（唯一以一手简历实证打通「C 金融现金流 + 椭圆概形数学博士 + Merkle Tree/哈希密码学 + Akamai C/C++ 分布式控制」全四柱的样本）、**Dr. Bennet S. Yee**（电子商贸密码 + 微软 + Google C++ 底层沙箱 + 区块链）、**Todd C. Parnell**（1977 实证 + Rivest 密码学 + 对等共享对象专利 + 2006 负二项概率分布代码 + 2008–2011 完全静默）。
   - **可继续追查一手细节的 4 个精准问题**（若后续继续深化）：① 核查 Michael Szydlo 与 Bennet Yee 的精确出生年份；② 核查 Niels Ferguson 在 2009 年 2 月鲁汶 SHA-3 会议期间与中本聪 2009-02-11..03-08 发帖的具体小时差；③ 核查 Andrei Serjantov 在 2010-07-23 柏林 HotPETs 日程表与中本聪当日发帖 UTC 分钟级重叠；④ 启动 Phase 3 欧洲（ETH / Oxford）与 USPTO 批量发明人扩容。
