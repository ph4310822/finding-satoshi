# Phase 3 Tier S 4 人一手取证深审报告（Goodson / Wylie / Stadler / Harkavy）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/phase3-tier-s-forensic-audit.md)  
> **日期**：2026-12-29  
> **状态**：已完成（4 名 Phase 3 Tier S 净增样本全部完成全周期发表、IACR ePrint、一手论文原件与 2008–2011 履历核查；**Michael Harkavy 晋级 Group 1B**，**Markus A. Stadler 定为 Group 2 欧洲消失节点标杆**，二者进入全景建档 `#12`–`#13`）  
> **执行脚本**：[`phase3_tier_s_forensic_fetch.py`](../scripts/phase3_tier_s_forensic_fetch.py)  
> **结构化产物**：[`provenance_manifest_phase3_tier_s.json`](../raw/provenance_manifest_phase3_tier_s.json)、[`phase3_tier_s_audit.csv`](../data/phase3_tier_s_audit.csv)

---

## 1. 取证目标与原始存证概况

本轮对 Phase 3 上游扩容新晋的 **4 名 Phase 3 Tier S 净增样本**（Dr. Garth R. Goodson、Dr. Jay J. Wylie、Dr. Markus A. Stadler、Michael Harkavy）逐一执行：
1. **1990–2025 全周期学术与 2007–2011 重叠窗核查**（OpenAlex + Crossref + IACR ePrint）；
2. **一手原始 PDF 文本取证**（成功抓取并逐页审阅 Michael Harkavy 14 页 USENIX EC '98 最佳学生论文原件 `harkavy_ec98_auctions.pdf`，237 KB；CMU PDL 旧 FTP 与 ETH 旧归档 404/TLS EOF 均如实记录于 [`provenance_manifest_phase3_tier_s.json`](../raw/provenance_manifest_phase3_tier_s.json)）；
3. **工业界履历、专利与同名消歧验证**。

---

## 2. 四人横向一手取证对比矩阵

| 排名 | 姓名 | 院校与学术谱系 | 推算出生窗 | 2007–2011 核实去向与时区 | ePrint 命中 | 2007–2011 公开论文 | 一手核查核心发现 | 审后定级与处置 |
|---:|---|---|---|---|---:|---:|---|---|
| **1** | **Michael Harkavy** | **CMU → UC Berkeley（1998-09 随 J. D. Tygar 赴伯克利！）** | 约 **1972–1976** | **美西 UTC-8 / 美东 UTC-5**（1999 后彻底蒸发） | `0` | `0` | 审阅 14 页 `harkavy_ec98_auctions.pdf` 原件发现全新锚点：账号 **`bif@cs.cmu.edu`**、1998-09-01 迁往 **UC Berkeley CS**；同时融合 **机制设计经济学（Vickrey/Mas-Colell）+ 容错安全多方计算（`3t < m`）+ 匿名数字现金保证金 + 概率误差界**；1996 年直接与本库 Tier S #02 **Bennet Yee** 合著 *Anonymous Atomic Transactions*；文中混用英式 `totalling` 与美式 `behavior`；1999 后全网学术静默 27 年（与华纳兄弟出版高管 Michael David Harkavy 严格消歧） | **Group 1B（新晋升级）** → **建档 #12** |
| **2** | **Dr. Markus A. Stadler** | **ETH Zurich 博士（1996，导师 Ueli Maurer）** | 约 **1968–1971** | **瑞士楚格 UTC+1**（Crypto AG 研发与产品管理总监） | `0` | `0` | 1995–1996 写下 5 篇累计 1,362 引的电子现金与公平盲签名奠基论文 → 1997 **瑞士联合银行 UBS UBILAB** 电子支付研究 → **1999–2018 供职 Crypto AG**（主导从零设计专用加密芯片）→ 2018 参与管理层收购任 **CyOne Security CTO** 与 **InfoGuard 联合所有者**；学术静默 20 年但具瑞士德语区/UTC+1 及硬件管理层软约束 | **Group 2（欧洲消失节点标杆）** → **建档 #13** |
| **3** | **Dr. Garth R. Goodson** | **Waterloo 本科 → CMU ECE 博士（2004-08）** | 约 **1975–1976** | **美西 UTC-8**（硅谷 NetApp ATG） | `0` | **3+（FAST '08 / ATC '08 / FAST '12 + 专利）** | 虽具滑铁卢加拿大英语 + CMU Q/U & PASIS 拜占庭容错（BFT）博士背景，但 2005–2012 全周期完全聚焦于 **NetApp ATG 企业磁盘静默数据损坏（FAST 2008）、CIFS 负载（ATC 2008）与 SSD 去重专利**，零公钥密码/电子现金/货币金融足迹，且 2008–2012 持续高调发顶会 | **Group 2 / 3 临界**（暂不单建长档） |
| **4** | **Dr. Jay J. Wylie** | **Waterloo 1998 本科 → CMU PDL 博士（2005）** | 约 **1975–1976** | **美西 UTC-8**（帕洛阿尔托 HP Labs） | `0` | **8 篇（2007–2011 每年连发）** | Crossref 与公开检索证实其 2007–2011 在 **HP Labs** 保持**每年不断档发论文**（DSN '07、DSN '08、HotDep '08、OSR '09、MSST '10、Asilomar '11 + HP 纠删码专利），且 100% 聚焦于 **XOR 纠删码与磁盘存储可靠性**，零电子现金/公钥密码/货币足迹 | **Group 2 / 3 临界**（暂不单建长档） |

---

## 3. 本轮取证的核心认知增量

1. **Michael Harkavy 是本轮最意外的「三域融合 × 27 年彻底蒸发」高价值节点**：在审阅 `harkavy_ec98_auctions.pdf` 原件前，仅知其为 CMU 1998 隐私拍卖论文作者；逐页深审后才发现：① 他于 **1998 年 9 月随 J. D. Tygar 迁至 UC Berkeley（美西 UTC-8）**；② 其 1996–1998 三篇论文横跨 **匿名原子电子货币（与 Bennet Yee 合著）、NetBill 代币/记账货币理论、Vickrey 博弈机制设计、容错安全分布式计算（`3t < m`）与概率误差分析**；③ 1999 年后在 OpenAlex、Crossref、IACR ePrint 全部归零。
2. **Goodson 与 Wylie 展示了「BFT 博士转向纯企业存储」的典型分流**：两人虽在滑铁卢英语背景、出生波峰与 CMU 拜占庭容错博士上极具吸引力，但 2005 年入职 NetApp ATG / HP Labs 后完全转向磁盘纠删码与文件系统工程，且在 2008–2011 持续稳定发表顶会与企业专利，客观降为 Group 2/3 临界。
3. **下一步直接执行**：立即为审后胜出的前两名 **Michael Harkavy（Group 1B）** 与 **Dr. Markus A. Stadler（Group 2 欧洲标杆）** 建立完整 6 章节双语全景档案 `#12` 与 `#13`。
