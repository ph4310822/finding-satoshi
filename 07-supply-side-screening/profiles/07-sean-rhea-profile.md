# 候选人全景档案 #07：Dr. Sean Christopher Rhea（肖恩·克里斯托弗·雷亚，1976–2025）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/profiles/07-sean-rhea-profile.md)  
> **建档日期**：2026-12-29  
> **所属分层**：供给侧 Phase 2 盲区扩容（UC Berkeley EECS 通道）+ Tier S 深审 **Group 3（高置信度时间线与代码风格降权样本：300 条 2009–2010 GoldenCheetah 实名 GitHub C++/Qt 提交直接呈现强作息与风格反证）**  
> **原始取证与溯源清单**：[`provenance_manifest_profile_rhea.json`](../raw/provenance_manifest_profile_rhea.json) · [`provenance_manifest_tier_s.json`](../raw/provenance_manifest_tier_s.json) · [`profile_rhea_fetch.py`](../scripts/profile_rhea_fetch.py)  
> **证据声明**：本档案仅基于**完全公开、合规可核查**的互联网信息、个人纪念主页 `srhea.net`、GitHub 开源代码仓库（`GoldenCheetah`）历史提交与公开学术文献构建（不含任何非公开个人隐私/住址/电话），严格区分「已核实一手事实」「未核实缺口」与「软约束」，**绝不构成且绝不暗示对中本聪身份的任何指认**。谨对已故计算机科学家 Sean Rhea 博士（1976–2025）致以敬意。

---

## 一、核心身份卡片（Identity & Anchors）

| 字段 | 核实结果 | 证据来源与状态 |
|---|---|---|
| **完整姓名** | **Sean Christopher Rhea**（常用名 `Sean Rhea` / `Sean C. Rhea`，全网句柄 **`srhea`**） | `srhea.net`、GitHub `srhea`、Keybase `srhea`、SIGCOMM/SOSP/SIGMOD 署名 [已核实] |
| **精确生卒日期** | **1976 年 8 月 23 日 – 2025 年 9 月 13 日**（2008 年恰为 **32 岁**；2024 年 4 月确诊胶质母细胞瘤，2025 年 9 月安详离世） | `srhea.net` 官方纪念页与 CaringBridge 公开讣告 [已核实] |
| **成长地与常驻时区（1998–2025）** | 成长于**美国德州休斯敦（UTC-6）** → **加州伯克利 / 旧金山湾区（UTC-8）**（UC Berkeley 读博与 Intel Research Berkeley → MIT 博士后短暂赴美东 UTC-5 → 2007 年起定居旧金山湾区就职 Meraki / Cisco Meraki） | `srhea.net`、Keybase、UC Berkeley EECS 档案 [已核实] |
| **常用邮箱 / 句柄** | `srhea@srhea.net`、`sean.c.rhea@gmail.com`、`srhea`（GitHub / Keybase） | `srhea_home.html`、`PowerHist.cpp` 版权头 [已核实] |
| **博士与博后教育** | **UC Berkeley（加州大学伯克利分校 EECS）** — **计算机科学 Ph.D.（2005 年）**，师从 **John Kubiatowicz**；参与 **OceanStore / Pond**、发明 **Bamboo DHT** 并共同创建 **OpenDHT**；随后在 **MIT** 完成博士后研究 | UC Berkeley EECS 技术报告、SIGCOMM/USENIX 档案 [已核实] |
| **关键同名消歧（防误混）** | 检索 `"Sean Rhea"` 偶见德州大学奥斯汀分校地质/工程学系档案同名者，已按 `srhea` / UC Berkeley / OpenDHT / Meraki / GoldenCheetah 精确隔离 | 交叉核验 [已清洗] |

---

## 二、社交媒体与全网数字足迹盘点（Social Media & OSINT Sweep）

Dr. Sean Rhea 的公开数字足迹以**纯粹的开源工程师、系统架构师与业余自行车竞赛选手**面貌呈现，极少涉足热点舆论社交，但在开发者与技术社区留下了清晰完整的原始记录：

| 平台 / 渠道 | 核查结果 | 详细发现与说明 |
|---|---|---|
| **个人官网** | ✅ 存在（现保留为纪念归档站） | [`https://www.srhea.net/`](https://www.srhea.net/)，简洁手写 HTML，列出 Cisco Meraki、自行车竞赛、GoldenCheetah 创始项目、Prison University Project（现 Mount Tamalpais College）监狱代数志愿教学、学术论文页、密码保险箱 `passwords` 与 `obituary.html` |
| **GitHub** | ✅ 存在且极活跃（`srhea` & `GoldenCheetah`） | [`https://github.com/srhea`](https://github.com/srhea)（含 `scalaqlite`、`passwords`、`pgreplay` 等）以及其创始的开源项目 [`GoldenCheetah/GoldenCheetah`](https://github.com/GoldenCheetah/GoldenCheetah)（2006 年创立，仅 `2009-09` 至 `2010-07` 即有 **300 条一手实名 C++/Qt 提交**！注：本次脚本抓取 GitHub API 时触发未认证每小时限流 403，已直接复用 `raw/tier_s/` 中此前成功抓取的 300 条 JSON 及 `raw.githubusercontent.com` 源码） |
| **Keybase** | ✅ 存在 | [`https://keybase.io/srhea`](https://keybase.io/srhea)，公开认证其个人身份、Meraki 后端扩展团队负责人与开源项目 |
| **YouTube / 技术演讲** | ✅ 存在 | 曾代表 **Cisco Meraki** 在 **Tech Field Day** 等公开技术视频中主讲 Meraki 云端仪表盘与后端高扩展架构 |
| **X / Twitter / Facebook / Reddit** | ⚠️ 极低调 / 非核心 | 未见活跃公共评论账号 |
| **早期密码学邮件列表（Cypherpunks / Hashcash / `metzdowd`）** | ❌ 0 条命中 | 对本仓库 `01`–`06` 全部既有语料库全文 `grep` 命中 **0 条** |
| **IACR ePrint 档案** | ❌ 0 篇 | 全站检索 `"Sean Rhea"` 返回 `No results`（其全部学术产出位于 SOSP / SIGCOMM / NSDI / USENIX ATC / SIGMOD 分布式系统顶会） |
| **关于比特币 / 加密货币的公开表态** | ❌ 零公开表态 | 整个公开网络与 GitHub 项目中未见任何比特币/加密货币相关代码或公开发言 |

---

## 三、完整职业轨迹与 2007–2011 关键时间线（Primary GitHub & Archives）

| 时间段 | 机构与地点（时区） | 职位与实证工作内容 |
|---|---|---|
| **~2000 – 2005** | **UC Berkeley & Intel Research Berkeley**（加州伯克利，**UTC-8**） | **Ph.D. 研究员（导师 John Kubiatowicz，合作 Scott Shenker、Sylvia Ratnasamy、Timothy Roscoe、Eric Brewer）**：<br>① **OceanStore / Pond（2000–2003）**：全球规模、**拜占庭容错（BFT）**、防篡改自验证分布式存储系统；<br>② **Bamboo DHT（USENIX ATC 2004）**：解决大规模 P2P 网络节点高流失率（churn）的经典架构；<br>③ **OpenDHT / OpenHash（SIGCOMM 2005）**：面向公众开放的通用 P2P 分布式哈希表服务 |
| **2005 – 2007** | **MIT**（麻省剑桥，**UTC-5**） | **博士后研究员**；业余时间于 **2006 年创立开源 C++/Qt 自行车功率分析软件 `GoldenCheetah`**（Copyright 2006 `srhea@srhea.net`） |
| **2007 – 2025** | **Meraki → Cisco Meraki**（加州旧金山，**UTC-8**） | **早期核心后端架构师 / Dashboard Team Lead / 后端扩展性负责人**：**2007 年离开学术界加入初创公司 Meraki**（后被 Cisco 收购），从 **2008 年起主导设计与扩展 Meraki 云管网络后端与自研时间序列数据库 `LittleTable`**（2017 年发表于 ACM SIGMOD）；长期志愿担任 **Prison University Project（圣昆汀监狱）** 代数教师 |
| **2008 – 2010（一手 GitHub 高频重叠取证）** | **Meraki 全职（旧金山 UTC-8）+ GoldenCheetah 业余高频开发** | ① **2008 年起**：全职在创业期 Meraki 架构 `LittleTable` 后端时间序列存储；<br>② **2009-09-01 至 2010-07-29（300 条一手实名 Git 提交精确审计）**：平均每月数十次高强度提交开源项目 **GoldenCheetah**——其中 **`2009-09`（47 次）、`2009-10`（31 次）、`2009-11`（61 次）、`2009-12`（92 次！）、`2010-01`（34 次）、`2010-02`（13 次）、`2010-03`（17 次）**——在 Meraki 全职工作之余，其业余编码时间几乎全部实名倾注在 GoldenCheetah C++/Qt 代码库中！ |

---

## 四、学术发表全集、核心合作者网络与专利记录

### 4.1 已核实核心学术发表（分布式系统/P2P 顶会精选）

| 年份 | 题名 | 会议 / 期刊 | 合作者 | 关联能力标签 |
|---:|---|---|---|---|
| 2000 | *OceanStore: An Architecture for Global-Scale Persistent Storage* | ASPLOS 2000 | John Kubiatowicz 等 | **全局拜占庭容错（BFT）持久化存储** |
| 2003 | *Pond: The OceanStore Prototype* | USENIX FAST 2003 | Patrick Eaton, Dennis Geels, Hakim Weatherspoon, Ben Zhao, John Kubiatowicz | 分布式容错存储工程原型 |
| 2003 | *Value-Based Web Caching* | WWW 2003 | Kevin Liang, Eric Brewer | 内容寻址与哈希分块 |
| 2003 | *Structured Peer-to-Peer Overlays Need Application-Driven Benchmarks* | IPTPS 2003 | Timothy Roscoe, John Kubiatowicz | **P2P 覆盖网工程** |
| 2004 | ***Handling Churn in a DHT***（**Bamboo DHT**） | **USENIX ATC 2004** | Dennis Geels, Timothy Roscoe, John Kubiatowicz | **高动态 P2P 网络容错与路由** |
| 2005 | ***OpenDHT: A Public DHT Service and Its Uses*** / *OpenHash* | **ACM SIGCOMM 2005** / IPTPS 2005 | Brighten Godfrey, Brad Karp, John Kubiatowicz, Sylvia Ratnasamy, **Scott Shenker**, Ion Stoica | **开放无许可 P2P 基础设施** |
| 2005 | *A Need for Componentized Transport Protocols* | ACM SOSP 2005 | Tyson Condie, Joseph Hellerstein, Petros Maniatis, Timothy Roscoe | 传输层网络协议 |
| 2017 | ***LittleTable: A Time-Series Database and Its Uses*** | **ACM SIGMOD 2017** | Eric Wang, Edmund Wong, Ethan Atkins, Nat Storer | 工业级高性能存储引擎（2008 年始建于 Meraki） |

### 4.2 专利记录
- 拥有多项归属 **Meraki / Cisco** 及 UC Berkeley 体系的分布式存储、云端遥测与网络数据管理美国专利。

---

## 五、一手代码与提交时间戳取证（300 条 2009–2010 提交 + `PowerHist.cpp` 实测）

这是本批次 9 人中**唯一拥有 2009–2010 同期数百条实名 C++ 源码提交**的候选人，因此可以直接执行**最严格的 UTC 作息分布与 1-to-1 C++ 编码指纹比对**：

### 5.1 300 条 GoldenCheetah 提交的 UTC 小时作息分布（`2009-09-01` 至 `2010-07-29`）
- **总样本量**：`300` 条一手实名 Git 提交（`raw/tier_s/sean_rhea_gc_by_author_p1..p3.json`）；
- **06:00 – 09:59 UTC**：**`0 / 300`（0.0%）**；
- **05:00 – 10:59 UTC**：仅 **`6 / 300`（2.0%）**（其中 05 时 4 次、10 时 2 次）；
- **14:00 – 23:59 UTC（美西太平洋白天/傍晚）**：占绝大部分（15–17 UTC 峰值各 29–31 次）；
- **月度爆发点**：**2009 年 11–12 月合计 153 次提交（单月高达 92 次！）**，直接证明其在 2009 Q4 业余精力高度聚焦于自行车软件 GoldenCheetah。

### 5.2 2009-09-04 一手 C++ 源码风格实测（`gc_2009_powerhist.cpp` vs. Bitcoin 0.1）
直接抓取并逐行比对其 `2009-09-04` 提交版本的 [`gc_2009_powerhist.cpp`](../raw/provenance_manifest_profile_rhea.json)（651 行，Copyright 2006 Sean C. Rhea）：

| 编码指纹维度 | Sean Rhea 2009 C++（`PowerHist.cpp`） | 中本聪 2009 C++（Bitcoin 0.1） | 比对结果 |
|---|---|---|---|
| **跨平台 GUI 框架** | **Qt 4 + Qwt**（`QPainter`、`QString`、`QList<int>`、`#if QT_VERSION`） | **wxWidgets 2.8 + Win32**（`wxFrame`、`wxString`、`CCriticalSection`） | **显著背离**（若已精通 Qt 4，无需选用较冷门的 wxWidgets 2.8） |
| **变量命名规范（匈牙利命名法）** | **零匈牙利前缀**：纯驼峰 `rideItem` / `zoneRange()` 与蛇形 `num_zones` / `zone_lows` / `shading_color` | **极高频 Win32 匈牙利前缀**：`nHeight`、`fGenerate`、`strAddress`、`vtx`、`pindex`、`mapBlockIndex` | **截然不同** |
| **大括号与缩进风格** | **K&R / 1TBS 同行大括号**（`if (num_zones > 0) {`）+ GNU 独立返回类型行（`static inline int\nmax(...)`） | **Whitesmiths / 缩进独立行大括号**（`if (...)\n    {\n    ...\n    }`） | **截然不同** |
| **开源许可证偏好** | **GNU GPLv2**（`PowerHist.cpp` 文件头） | **MIT License** | 明显不同 |

---

## 六、与中本聪画像的平衡评估（不作身份指认）

### 6.1 强反面证据与降权依据（决定其归入 Group 3）
1. **2008–2010 双重高负载时间线直接挤压**：2008 年起全职在创业期 Meraki 从零构建 `LittleTable` 后端存储，同时业余时间在 2009–2010 年向开源项目 **GoldenCheetah** 实名高频提交 **300+ 次 C++/Qt 代码（单 2009 年 12 月就高达 92 次！）**——从精力分配与时间窗口看，极难同时独立编写并维护 Bitcoin 0.1–0.3；
2. **2009 同期真实 C++ 源码四维全面背离**：GUI 栈（Qt 4 vs. wxWidgets）、命名体系（零匈牙利前缀 vs. 重度匈牙利前缀）、大括号风格（K&R/GNU vs. Whitesmiths）与许可证（GPLv2 vs. MIT）均呈显著背离；
3. **密码学与货币经济维度明显偏弱**：IACR ePrint 0 篇，核心专长是**大规模分布式系统、DHT 与数据库**，缺乏深入的椭圆曲线密码学、电子现金协议与货币理论研究背景。

### 6.2 客观保留的契合点（为何当初进入 Phase 2 Tier S）
- 精确生年 **1976-08-23**（2008 年 32 岁）、美西 **UTC-8**、UC Berkeley 顶级 **P2P + BFT 分布式存储（OceanStore / Bamboo / OpenDHT）** 博士、2007 年离开学术界进入工业界并具备顶级 C++ 独立造轮子能力。

### 6.3 待补缺口（Open Gaps）
- 已无继续深挖的必要优先级：现有的 300 条 2009–2010 提交记录、同期 C++/Qt 源码与 Meraki `LittleTable` 架构史已足以支撑其 **Group 3 强降权** 评级。

> **综合定位**：Dr. Sean Christopher Rhea 是一位令人敬重的分布式系统与开源软件先驱（OceanStore / OpenDHT / Meraki LittleTable / GoldenCheetah / 监狱教育志愿者），同时也是本仓库实证审计中**利用 2009–2010 同期一手开源 C++ 代码与提交时间戳完成客观降权的典范案例**。维持 **Group 3（已降权归档）** 评级，**不作任何身份归属结论**。
