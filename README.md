# Satoshi 研究工作区目录导航

**Language**: 中文 | [English](README.en.md)

本目录按研究脉络与资料类型整理为六大模块，所有原始文件均已无损归类，未删除任何历史记录。英文全套译文镜像位于 [en/](en/)（英文导航见 [README.en.md](README.en.md)）。

## 目录总览

```text
satoshi/
├── README.md                          # 本索引文件（中文）
├── README.en.md                       # 英文导航索引（English）
├── 01-profile-and-synthesis/          # 核心画像、候选总表与阶段性结论
├── 02-p2p-candidates/                 # 2008 年前 P2P 项目与开发者逐项复核
├── 03-phd-directory-audits/           # 1990–2008 欧美高校博士论文库审计与原始快照
├── 04-pre2008-oss-and-stylometry/     # 2008 年前开源协作假设、代码盲筛与文体指纹报告
├── 05-experiments-and-data/           # 实验脚本、原始邮件语料与开源源码样本
├── 06-external-references/            # 外部文章与一手参考资料全文归档
├── 07-supply-side-screening/          # 供给侧跨学科初筛方案、脚本、证据与 Stage 1–4 报告
└── en/                                # 全仓库中文文档的完整英文镜像译文（240 份）
```

---

## 1. `01-profile-and-synthesis/` — 核心画像与综合结论

建议从这里开始阅读，包含基准画像、打分表、长名单以及综合研究主报告：

- `satoshi-profile.md` — 中本聪基准画像（书写指纹、沟通人格、代码风格）
- `satoshi-confidence-synthesis-and-pool-estimation.md` — 全项目高把握信息综合、目标人群规模费米估算算法与「主动风格伪装」再审视
- `satoshi-full-stack-engineering-capability-audit.md` — 中本聪全栈工程能力源码级解剖报告（Bitcoin v0.1.0 六大子系统 × 10 个 2000–2008 同期开源项目横向对比与前人研究索引）
- `satoshi-fingerprint-comparison.md` — 代码指纹 × 文字指纹 × 密码朋克参与度三轴对照
- `profile-vs-candidates.md` — 画像与候选名单逐轴比对
- `candidate-scorecard.md` — 候选人量化评分卡
- `p2p-developer-shortlist.md` — 2008 年前 P2P 开发者长名单（v2）
- `top-profile-candidates-comparison.md` — 最高画像候选对照（Kevin Hearn vs Jed McCaleb vs John Marshall）
- `birth-record-audit.md` — 出生年份来源与同名撞人审计
- `bitcoin-prehistory-findings/` — 比特币前史与专题深度评估：
  - `current-findings-and-conclusions.md` — 综合研究主文件
  - `intelligence-hypothesis-factcheck.md` — 情报机构假说事实核查
  - `yasushi-saito-dossier-and-satoshi-assessment.md` — Yasushi Saito 专题档案与评估

---

## 2. `02-p2p-candidates/` — P2P 项目与开发者逐项复核

- `p2p-code-audit-round1.md` — P2P 代码/档案审计第一轮汇总
- `bitcoin-vs-p2p-engineering-capability-audit.md` — 比特币 v0.1.0 与同期 P2P 开源项目（Shareaza / aMule 2.1.3 / DC++ / libtorrent）网络层源码级工程能力对比报告
- `deep-dives/` — 重点候选人与核心生态的多文件专题档案：
  - `winmx-kevin-hearn/` — Kevin Hearn / WinMX / Frontcode / Tixati（10 份）
  - `gnutella-ecosystem/` — Gnutella 核心、LimeWire、Gnucleus、WASTE 及相关开发者（18 份）
  - `edonkey-emule/` — eDonkey2000 / Jed McCaleb / Sam Yagan / eMule（6 份）
  - `napster-ecosystem/` — Napster / OpenNap 及核心成员（5 份）
  - `bearshare-falco/` — Vincent Falco / BearShare（3 份）
  - `shareaza-stokes/` — Michael Stokes / Shareaza（3 份）
  - `rohrer-mute/` — Jason Rohrer / MUTE（2 份）
  - `morpheus-imesh/` — Morpheus / StreamCast / iMesh（2 份）
  - `soulseek/` — Nir Arbel / Sean Delaney / Soulseek（2 份）
- `other-verifications/` — 其余单项目/单人独立复核（23 份，含 Ares、BitTorrent、DC++、Entropy、Freenet、GNUnet、I2P、Mojo Nation/Zooko、µTorrent、Winny 等）

---

## 3. `03-phd-directory-audits/` — 高校博士论文库审计（1990–2008）

按目标院校分目录存放各轮增量去重审计报告：

- 单校目录：`berkeley/`、`caltech/`、`cambridge/`、`cornell/`、`eth-saarland-mpi/`、`exeter/`、`mit/`、`nyu/`、`oxford/`、`stanford/`、`uw/`
- `cross-university/` — 跨校联合复核与阶段汇总（21 份）
- `raw-snapshots/` — 抓取保存的原始目录 HTML/XML 快照（22 份，含 `caltech-1990..2008.html`、`cornell-privacy-page.html`、`sw.html`、`mit-*-oai.xml`）

---

## 4. `04-pre2008-oss-and-stylometry/` — 2008 年前开源协作假设、代码盲筛与文体指纹报告

- 假设调研与可检索性测绘：`pre2008-hypothesis-research-round.md`、`pre2008-hypothesis-research-round-2.md`、`pre2008-collab-tooling-archive-map.md`、`code-search-backend-feasibility.md`
- 邮件列表文体指纹扫描：`cypherpunks-hashcash-stylometry-round.md`
- wxWidgets 与源码盲筛系列：`wxwidgets-three-projects-source-audit.md`、`batch-source-projects.md`、`pre2008-batch-blind-scan.md`、`pre2008-version-blind-scan.md`、`pre2008-file-level-blind-scan.md`、`pre2008-history-layer-amule.md`、`pre2008-author-purity-amule.md`

---

## 5. `05-experiments-and-data/` — 实验脚本、原始语料与源码样本

保留各实验目录内部结构及脚本间的相对路径（如 `cypherpunks-hashcash-stylometry/` 与 `pilot-mailfilter/` 保持同级）：

- `blind-scan/` — C++/wxWidgets 开源项目盲筛脚本、源码包、git 历史与指标数据
- `cypherpunks-hashcash-stylometry/` — cypherpunks / hashcash 文体指纹统计脚本、派生结果与原始语料
- `pilot-mailfilter/` — cryptography / p2p-research 邮件列表双空格辨别力实验数据与脚本
- `cypherpunks-archives/` — cypherpunks 1992–1998 原始文本归档
- `hashcash.mbox` — hashcash 邮件列表原始 mbox
- `probe/` — 历史站点与存档可检索性探测脚本与响应体
- `wx-source-candidates/` — wxWidgets 候选项目抓取脚本与原始页面
- `wx-three-audit/` — BitWise / Shinkuro / Difro 源码可得性核查 Wayback 原始数据
- `github-api/` — GitHub API 原始响应快照

---

## 6. `06-external-references/` — 外部文章与一手参考资料归档

收录中本聪匿名性、反侦查（OpSec）及早期链上/邮件取证相关外部文章及其参考资料全文：

- `README.md` — 外部文章与参考资料总索引
- `karenz-crypto-stories-04-satoshi-opsec.md` — 《加密故事会④｜中本聪，互联网反侦查大师？》（KarenZ / Foresight News, X Article）
- `karenz-crypto-stories-03-satoshi-wallet-mystery.md` — 《加密故事会③｜中本聪的钱包之谜：百万枚比特币，真是他的？》
- `zigher-finding-satoshi-code-summary.md` — Zigher Research《Finding Satoshi》（Edition 20）全站与 `#code` 模块工作总结
- `zigher-archive-first-pool-methodology-pr0duct-cypher.md` — Zigher Research 候选池构造与对抗性证伪方法论（Pr0duct Cypher → Mike Ingle 案例）
- `references/` — 《加密故事会④》引用的参考资料归档（Conor Grogan PDF ID 破解、Bitslog 2014、BitcoinTalk WHOIS 与最后发帖、AnonymousSpeech 2008 存档、Business Insider 2014、The Chain Bulletin 2020、Bitcoin Institute 2026 IP 分析、Martti Malmi 邮件关键摘录、Guvnir / Gavin Andresen `alert key` 邮件等）

---

## 7. `07-supply-side-screening/` — 供给侧跨学科初筛、盲区扩容与 19 位全景档案（Stage 1–4 + Phase 2–4）

从“密码学 + 概率论 + 货币/支付文献跨学科能力 + 1965–1978 世代 + 欧美时区”出发，执行四轮供给侧筛选与两波一手深度取证（覆盖全球 **13 所顶级高校 × 5,669 名独立人物**，建成 **19 份** 6 板块双语全景档案）：

- **旗舰总述长文**：[`reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md`](07-supply-side-screening/reports/from-dead-ends-to-supply-side-screening-investigation-chronicle.md) — **《寻找中本聪的方法论突围：从传统猜想的死胡同，到供给侧跨学科筛选与「缺失证据」的再审视》**（建议首读）
- [`reports/grand-synthesis-supply-side-screening.md`](07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md) — 供给侧跨学科筛选全周期总复盘报告（5,669 人 × 13 校 × 19 份档案）
- [`reports/no-missing-evidence-penalty-ranking-19-candidates.md`](07-supply-side-screening/reports/no-missing-evidence-penalty-ranking-19-candidates.md) — **19 位候选人「缺失证据不扣分」对称重算排行榜**
- [`reports/rescreen-no-missing-penalty-round2-report.md`](07-supply-side-screening/reports/rescreen-no-missing-penalty-round2-report.md) — **全库 5,669 人「缺失不扣分」二轮回捞重筛报告**（四赛道回捞 4,639 幸存池 + 14 位新候选 OSINT 首轮核验，新发现 6 位高优先节点）
- [`profiles/README.md`](07-supply-side-screening/profiles/README.md) — 19 份核心候选人双语全景档案总索引（`#01`–`#19`）
- [`README.md`](07-supply-side-screening/README.md) & [`methodology-and-plan.md`](07-supply-side-screening/methodology-and-plan.md) — 五大供给侧渠道与 Stage 1–4 完整方案
- [`reports/stage1-pool-construction-report.md`](07-supply-side-screening/reports/stage1-pool-construction-report.md) — Stage 1 多通道建池（4,864 人 / 4,356 净新增）
- [`reports/stage2-hard-filter-and-vanishing-nodes.md`](07-supply-side-screening/reports/stage2-hard-filter-and-vanishing-nodes.md) — Stage 2 硬边界过滤与学术消失节点分层（444 核心优先池 / 45 MIT 非博士盲区）
- [`reports/stage3-cross-tagging-and-shortlist.md`](07-supply-side-screening/reports/stage3-cross-tagging-and-shortlist.md) — Stage 3 交叉打标、同名/硬排除清洗与 Top 10 短名单
- [`reports/stage4-dossier-verification.md`](07-supply-side-screening/reports/stage4-dossier-verification.md) — Stage 4 Top 10 一手档案核验（4 Tier S + 3 Tier A）
- [`reports/phase2-blind-spot-expansion-report.md`](07-supply-side-screening/reports/phase2-blind-spot-expansion-report.md) — **Phase 2 盲区扩容**（剑桥 `UCAM-CL-TR`、伯克利 1990–2008、Putnam 1989–1993 缺失波峰、工业界 ECC/电子现金专利池；+5 Tier S / +7 Tier A）
- [`reports/tier-s-deep-forensic-audit.md`](07-supply-side-screening/reports/tier-s-deep-forensic-audit.md) — **Tier S 9 人深度一手核验**（精确出生年、2008–2011 开源提交/RFC/ePrint/会议时间线交叉与硬冲突审计）
- `scripts/`、`raw/`、`data/` — 可复现脚本、SHA-256 溯源清单及结构化 CSV 名单
