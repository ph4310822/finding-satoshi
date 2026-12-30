# 07 · 供给侧跨学科筛选（Supply-Side Interdisciplinary Screening）

本目录记录「供给侧能力画像筛选法」的完整方案、可复现采集与分层脚本、SHA-256 原始数据快照与 Stage 1–4 阶段性审计报告。

## 核心思路

跳出"先找公开电子现金/P2P 活跃人物"的幸存者偏差，改从**2008 年前已具备整合「密码学 + 概率论（Feller 1957）+ 货币/支付文献」跨学科能力**、**出生约 1965–1978**、**西方时区（UTC-8 至 UTC+0）**的人才供给侧上游出发，通过多通道交叉构建候选池，并重点定位**离开学界进入闭源工业界或非 PhD 工程硕本的「学术消失节点」**。

## 目录结构与产物索引

| 路径 | 内容说明 |
|---|---|
| [methodology-and-plan.md](methodology-and-plan.md) | 完整方法论、5 大上游通道设计、Stage 1–4 路线图与证据纪律 |
| [raw/provenance_manifest.json](raw/provenance_manifest.json) | 93 份原始公开接口/官方归档快照（15.22 MB）的 URL、HTTP 状态与 SHA-256 存证清单 |
| [scripts/stage1_fetch.py](scripts/stage1_fetch.py) / [stage1b_enrich.py](scripts/stage1b_enrich.py) / [stage1_build.py](scripts/stage1_build.py) | Stage 1 原始数据抓取与统一实体解析脚本 |
| [scripts/stage2_filter.py](scripts/stage2_filter.py) | Stage 2 硬边界过滤与「学术消失节点」分层脚本 |
| [scripts/stage3_shortlist.py](scripts/stage3_shortlist.py) / [stage3_build_shortlist.py](scripts/stage3_build_shortlist.py) | Stage 3 原型抽样与交叉打标短名单生成脚本 |
| [data/stage1_pool.csv](data/stage1_pool.csv) / [stage1_summary.json](data/stage1_summary.json) | Stage 1 供给侧大池（**4,864 名独立人物**，其中净新增 **4,356 人**） |
| [data/stage2_filtered.csv](data/stage2_filtered.csv) / [stage2_summary.json](data/stage2_summary.json) | Stage 2 分层池（核心优先池 **444 人**，含 **92 名净新增跨通道低曝光节点** + **45 名 MIT 非博士工程硕本盲区**） |
| [data/stage3_shortlist.csv](data/stage3_shortlist.csv) / [stage3_shortlist.json](data/stage3_shortlist.json) | Stage 3 交叉打标短名单（34 名深度交叉核验样本 → Top 10 进入 Stage 4） |
| [reports/stage1-pool-construction-report.md](reports/stage1-pool-construction-report.md) | **Stage 1 报告**：多通道采集规模、两两交集矩阵与 API 缺口透明记录 |
| [reports/stage2-hard-filter-and-vanishing-nodes.md](reports/stage2-hard-filter-and-vanishing-nodes.md) | **Stage 2 报告**：Putnam 交集校准、硬字段分层漏斗与 MIT 工程硕士盲区发现 |
| [reports/stage3-cross-tagging-and-shortlist.md](reports/stage3-cross-tagging-and-shortlist.md) | **Stage 3 报告**：硬排除/同名撞人清洗与 Top 10 净新增短名单 |
| [reports/stage4-dossier-verification.md](reports/stage4-dossier-verification.md) | **Stage 4 最终核验报告**：Top 10 一手档案、Tier S/A 分级与后续扩容方向 |
| [reports/phase2-blind-spot-expansion-report.md](reports/phase2-blind-spot-expansion-report.md) | **Phase 2 盲区扩容报告**：Cambridge `UCAM-CL-TR`（591 份）、UC Berkeley `1990–2008`（2,695 份）、Putnam `1989–1993` 缺失波峰与工业界 ECC/电子现金专利池（合并总池 **4,960 人**，新增 **5 名 Tier S + 7 名 Tier A** 净新增档案） |
| [reports/tier-s-deep-forensic-audit.md](reports/tier-s-deep-forensic-audit.md) | **Tier S 9 人深度一手核验报告**：精确出生年、2008–2011 开源代码/RFC/ePrint/会议时间线重叠与硬冲突核查（审后分出 Group 1 Top 3） |
| [reports/tier-a-10-candidate-forensic-audit.md](reports/tier-a-10-candidate-forensic-audit.md) | **Tier A 10 人一手取证深审报告**：MIT 1998 `MicroMint` Win32 DLL 原件（Burstein 1975）与 `michaeljamesonmoney.com` 98 篇 2009–2010 博文双空格/英联邦拼写实测（Michael J. Wiener），新晋 2 名 Group 1B |
| [reports/phase3-upstream-expansion-report.md](reports/phase3-upstream-expansion-report.md) | **Phase 3 上游渠道扩容报告**：Stanford / CMU / ETH Zurich / Cornell（1990–2008 密码学、电子现金与 P2P/BFT，173 篇核心文献；总池扩至 **5,123 名直接隶属 / 5,227 名全量独立人物**，新增 4 名 Phase 3 Tier S + 5 名 Tier A） |
| [reports/phase3-tier-s-forensic-audit.md](reports/phase3-tier-s-forensic-audit.md) | **Phase 3 Tier S 4 人一手深审报告**：Goodson / Wylie / Stadler / Harkavy 全周期发表与原件审阅（**Michael Harkavy 晋级 Group 1B**，**Markus Stadler 定为 Group 2 欧洲标杆**） |
| [reports/phase3-tier-a-5-candidate-forensic-audit.md](reports/phase3-tier-a-5-candidate-forensic-audit.md) | **Phase 3 Tier A 5 人一手深审报告**：Ben Lynn（1,120 行 PBC C 源码实测）、Stefano D'Amiano、Beverly Yang、Aaron Archer、Ildar Khamitov |
| [reports/phase4-upstream-expansion-report.md](reports/phase4-upstream-expansion-report.md) | **Phase 4 终极上游盲区扩容报告**：Oxford / UCL / Princeton / Toronto / NYU / UIUC 6 校 312 篇核心文献（总池扩至 **5,423 名直接隶属 / 5,669 名全量独立人物**，观测到边际收益收敛） |
| [reports/grand-synthesis-supply-side-screening.md](reports/grand-synthesis-supply-side-screening.md) | **全周期总复盘报告**：横跨 Stage 1–4 + Phase 2–4（13 校 × 5,669 人 × 36 人深审 × 13 份全景档案）的最终 Group 1A/1B/2/3 总榜单与方法论复盘 |
| [reports/szydlo-deep-osint-vs-satoshi.md](reports/szydlo-deep-osint-vs-satoshi.md) | **Dr. Michael Szydlo 专项全维度深挖报告**：`szydlo.com` GoDaddy RDAP/DNS、Wayback 2006 旧简历复原（鲁汶 1999–2000 / 阿姆斯特丹 ABN-AMRO / Aetna GUI 与按揭违约模型 / 邮票商 / `US 8,156,029`）、28 份文件元数据、10 点昼夜图谱与 23 年全语料文风双向对照 |
| [profiles/README.md](profiles/README.md) | **核心候选人全景档案总索引（`#01`–`#13` 全部建档完毕）** |
| [profiles/01-michael-szydlo-profile.md](profiles/01-michael-szydlo-profile.md) | **候选人全景档案 #01：Dr. Michael Gregory Szydlo**（全网社媒 OSINT、同名消歧、履历/专利/发表全集、Windows XP 元数据与一手文风实测） |
| [profiles/02-bennet-yee-profile.md](profiles/02-bennet-yee-profile.md) | **候选人全景档案 #02：Dr. Bennet S. Yee（余仕斌）**（GitHub/Mastodon/博客 10 年静默窗、微软不可追踪电子现金专利、1997 Haber & Stornetta 直连与 94%–100% 句末双空格实测） |
| [profiles/03-todd-parnell-profile.md](profiles/03-todd-parnell-profile.md) | **候选人全景档案 #03：Todd C. Parnell**（1977 年生 MIT 非 PhD 工程硕本、FC '99 匿名群认证、Apache JIRA `tparnell@vecna.com` 负二项分布原始补丁与 2006 后全网蒸发核查） |
| [profiles/04-moses-liskov-profile.md](profiles/04-moses-liskov-profile.md) | **候选人全景档案 #04：Dr. Moses D. Liskov**（1975 年生 Harvard/MIT 密码博士、*Amortized E-Cash* 与 BFT 存储重构、2009 离校入职 MITRE 联邦安全顾问与纯理论工程栈张力） |
| [profiles/05-daniel-brown-profile.md](profiles/05-daniel-brown-profile.md) | **候选人全景档案 #05：Dr. Daniel R. L. Brown**（SECG `secp256k1` 主编、滑铁卢 Putnam 冠军、2008–2010 IETF 39 次草稿时间线反证与 *Bitcoin Magazine* 公开引文核查） |
| [profiles/06-andrei-serjantov-profile.md](profiles/06-andrei-serjantov-profile.md) | **候选人全景档案 #06：Dr. Andrei Alekseevich Serjantov**（1979-02 生剑桥匿名/P2P 博士、伦敦 BNP Paribas 信贷量化与 Nym CFO、162 页博士论文英美混拼实测） |
| [profiles/07-sean-rhea-profile.md](profiles/07-sean-rhea-profile.md) | **候选人全景档案 #07：Dr. Sean Christopher Rhea**（1976–2025 伯克利 P2P/BFT 博士、Meraki `LittleTable`、2009–2010 300 条 GoldenCheetah 提交与 C++/Qt 源码四维降权实证） |
| [profiles/08-niels-ferguson-profile.md](profiles/08-niels-ferguson-profile.md) | **候选人全景档案 #08：Niels T. Ferguson**（DigiCash / `SHA256d` / BitLocker / `Dual_EC_DRBG`、1993 Cypherpunks 亲发 PGP 邮件实测与 `2008-10-31` Skein SHA-3 四重负荷降权） |
| [profiles/09-jonathan-herzog-profile.md](profiles/09-jonathan-herzog-profile.md) | **候选人全景档案 #09：Dr. Jonathan Herzog**（亲列 9 门语言独缺 C++、2009–2011 MIT Lincoln Lab + 61 篇博客与一手 `metzdowd`/博客低双空格文风降权） |
| [profiles/10-jeffrey-burstein-profile.md](profiles/10-jeffrey-burstein-profile.md) | **候选人全景档案 #10：Jeffrey Robert Burstein**（1975 生 MIT 1998 `MicroMint` 46 页全本实测：`NPMM32.DLL` + Windows NT 首选 + 本地钱包 + `distributed.net` + 28 年学术归零） |
| [profiles/11-michael-wiener-profile.md](profiles/11-michael-wiener-profile.md) | **候选人全景档案 #11：Michael J. Wiener**（滑铁卢非博士工业界密码架构师、渥太华 UTC-5、98 篇 2009–2010 博文 85.9%–97.6% 双空格 + 加拿大英美混拼 + 定时发帖实证） |
| [profiles/12-michael-harkavy-profile.md](profiles/12-michael-harkavy-profile.md) | **候选人全景档案 #12：Michael Harkavy**（CMU → 1998-09 迁入 UC Berkeley、`bif@cs.cmu.edu`、与余仕斌合著匿名原子交易 + Vickrey 经济学 + `3t < m` 容错 MPC + 27 年彻底蒸发） |
| [profiles/13-markus-stadler-profile.md](profiles/13-markus-stadler-profile.md) | **候选人全景档案 #13：Dr. Markus A. Stadler**（ETH 公平盲签名/电子现金/PVSS 博士 → UBS UBILAB → Crypto AG 研发总监与加密芯片设计 → CyOne CTO，欧洲消失节点标杆） |
| [data/phase2_expansion_pool.csv](data/phase2_expansion_pool.csv) / [phase3_expansion_pool.csv](data/phase3_expansion_pool.csv) / [phase4_expansion_pool.csv](data/phase4_expansion_pool.csv) / [phase3_tier_s_audit.csv](data/phase3_tier_s_audit.csv) / [phase3_tier_a_audit.csv](data/phase3_tier_a_audit.csv) / [phase4_shortlist.csv](data/phase4_shortlist.csv) | Phase 2–4 扩容数据池、短名单与各阶段深度核验 CSV 汇总 |

## 执行进度

- [x] 方案文档落盘（`methodology-and-plan.md`）
- [x] Stage 1：多通道构建初始大池并留存原始证据（4,738 条作品 / 4,864 人 / 93 份原始快照）
- [x] Stage 2：硬字段过滤与「学术消失节点」分层（444 名核心优先池 / 398 净新增）
- [x] Stage 3：能力交叉打标、同名/硬排除清洗与短名单输出（34 人核验 → Top 10）
- [x] Stage 4：Top 10 一手档案核验与最终报告（4 名 Tier S + 3 名 Tier A 净新增高契合样本）
- [x] Phase 2 盲区扩容：剑桥/伯克利技术报告 + Putnam 1989–1993 + 工业界专利集群（总池扩至 **4,960 人**；新增 5 名 Tier S + 7 名 Tier A 净新增样本）
- [x] Tier S 9 人一手时间线与开源代码深审（35 份一手原始存证；Group 1 Top 3 保留：Michael Szydlo、Bennet S. Yee、Todd C. Parnell）
- [x] Tier S 9 人全景 OSINT 与一手取证双语档案全部建档完毕（[`profiles/README.md`](profiles/README.md)，`#01`–`#09` 均含独立 SHA-256 存证清单）
- [x] 定向一手深审（Bennet Yee 393 条 Google NaCl 提交时区分析 + Todd Parnell 61 页 MIT 论文原件 + 10 名 Tier A 净增候选人一手深审，新晋 Burstein / Wiener 两位 Group 1B）
- [x] Phase 3 上游渠道扩容：Stanford / CMU / ETH Zurich / Cornell（1990–2008，总池扩至 **5,123 名直接隶属 / 5,227 名全量独立人物**，并完成全部 4 名 Tier S + 5 名 Tier A 一手深审）
- [x] 新增 4 份双语全景档案（`#10` Jeffrey Burstein、`#11` Michael J. Wiener、`#12` Michael Harkavy、`#13` Markus A. Stadler；累计建成 **13 份** 6 章节双语档案）
- [x] Phase 4 终极上游扩容（Oxford / UCL / Princeton / Toronto / NYU / UIUC，总池扩至 **5,423 名直接隶属 / 5,669 名全量独立人物**）与《全周期总复盘报告》结项落盘
