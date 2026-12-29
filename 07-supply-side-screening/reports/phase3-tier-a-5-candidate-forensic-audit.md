# Phase 3 Tier A 5 人一手取证深审报告（Ben Lynn / D'Amiano / Beverly Yang / Aaron Archer / Khamitov）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/phase3-tier-a-5-candidate-forensic-audit.md)  
> **日期**：2026-12-29  
> **状态**：已完成（Phase 3 全部 5 名 Tier A 样本完成一手主页、C 语言开源源码实测、IACR ePrint、Crossref 与 2008–2011 职业核查，无新晋 Group 1 样本，全部完成客观分诊）  
> **执行脚本**：[`phase3_tier_a_forensic_fetch.py`](../scripts/phase3_tier_a_forensic_fetch.py)  
> **结构化产物**：[`provenance_manifest_phase3_tier_a.json`](../raw/provenance_manifest_phase3_tier_a.json)、[`phase3_tier_a_audit.csv`](../data/phase3_tier_a_audit.csv)

---

## 1. 五人横向一手取证对比矩阵

| 排名 | 姓名 | 院校与通道 | 核实/推算出生年 | 2008–2011 时区与机构 | ePrint 命中 | 核心一手取证结果 | 审后分级 |
|---:|---|---|---|---|---:|---|---|
| **1** | **Stefano D'Amiano** | **Cornell**（CS M.Eng. 1990s 中期） | 约 **1970–1973** | **美东 UTC-5**（华尔街 / Bank of America 董事总经理） | `0` | 1994 年 `EUROCRYPT '94` 电子货币方法论论文作者，非博士 `M.Eng.` 离校后转入华尔街量化金融（亲历 2008 金融危机）；但受限于意大利背景、投行 MD 高管负载及零公开 C++/P2P/BFT 系统足迹 | **Group 2** |
| **2** | **Dr. Ben Lynn**（Benjamin Yin-Sun Lynn） | **Stanford** Ph.D. 2007 ∩ Stage 1 CryptoVenue | 约 **1977–1978**（悉尼大学本科，1994/1995 澳大利亚数学奥赛） | **美西 UTC-8**（Google 2007–2017） | `5`（2002–2003） | 实测其斯坦福个人主页 `lynn_stanford_home.html` 与 **1,120 行一手 PBC C 源码**（`bls.c` + `curve.c`）：**`118 / 118`（100.0%）K&R 大括号（`Allman = 0`）**、**2 空格缩进（`tabs = 0`）**、**零匈牙利命名（`Hungarian = 0`）**、纯 `snake_case` C、`README` 句末单空格（`0/6` 双空格），且 2007–2008 撰写著名 Linux/Git 教程 ***Git Magic*** 并重度偏好 **Haskell / Linux / Git**，与中本聪 Windows/MSVC/SVN/Allman/4 空格/匈牙利命名 C++ 栈全面反向，外加 Google 全职 SWE 负载 | **Group 2 / 3 临界** |
| **3** | **Dr. Beverly Yang** | **Stanford** CS Ph.D. 2004 | 约 **1976–1978** | **美西 UTC-8**（Google Research） | `0` | Crossref 证实其 2002–2004 发表 ***PPay***（P2P 微支付，1,359 引）与超级节点网络后即离开 P2P 学界入 Google Research 从事网页挖掘与数据库研究；缺乏公钥密码、ECC、概率论与 Win32 C++ 工程实证 | **Group 2 / 3 临界** |
| **4** | **Dr. Aaron F. Archer** | **Cornell** OR Ph.D. 2004 ∩ **Stage 1 Putnam** | 约 **1976**（Harvey Mudd 1998 级第一名） | **美东 UTC-5**（AT&T Shannon Labs 2004–2013） | `0` | 顶尖数学与算法博弈论学者（Putnam + Hertz 学者 + Éva Tardos 博士），但 2004–2013 在 AT&T 香农实验室专注组合优化与运筹学，零公钥密码/电子现金/P2P 工程足迹 | **Group 3** |
| **5** | **Ildar M. Khamitov** | **CMU**（2003–2004 *PayCash*） | 约 **1974–1980** | **俄罗斯圣彼得堡 UTC+3**（Cyphermint 软件工程总监） | `0` | 2004 与 CMU Jon Peha 合著 *PayCash*，但一手企业记录证实其长期驻留**俄罗斯圣彼得堡（UTC+3）**任 Cyphermint 工程总监，明显落出西方 `UTC-8..UTC+0` 时区硬边界且为俄语背景 | **Group 3** |

---

## 2. 本轮取证核心结论

1. **Ben Lynn 的一手 C 源码与个人主页（`crypto.stanford.edu/~blynn/`）提供了极清晰的工程文化降权实证**：尽管其同时具备澳大利亚数学奥赛（1994/1995）、英联邦英语、BLS 短签名共同发明人与顶尖 C 密码库作者身份，但 `100%` K&R + 2 空格 + 零匈牙利命名 + `Git Magic` / Haskell / Linux 文化 + Google 全职工程负载，使其与中本聪的工程与时间窗特征呈多维偏离。
2. **Ildar Khamitov 完成精准地缘排除**：由表面 CMU 论文署名还原出其真实的**俄罗斯圣彼得堡（UTC+3）Cyphermint 工程总监**身份，避免跨校合作者造成地理误判。
3. **至此 Phase 3 全部 9 名 Tier S + Tier A 样本已 100% 审结**：仅 **Michael Harkavy** 晋级 Group 1B（已建档 `#12`），**Dr. Markus A. Stadler** 定为 Group 2 欧洲消失节点标杆（已建档 `#13`），其余 7 人均已按客观证据完成分层归档。
