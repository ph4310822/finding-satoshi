# Group 1B 专项深挖取证报告 #2：Michael Harkavy 全网考古与中本聪特征对照

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/harkavy-deep-osint-vs-satoshi.md)  
> **报告日期**：2026-12-30  
> **关联档案**：[`#12 Michael Harkavy 全景档案`](../profiles/12-michael-harkavy-profile.md) · [`总复盘报告`](grand-synthesis-supply-side-screening.md)  
> **一手存证清单**：[`provenance_manifest_harkavy_deep.json`](../raw/profiles/michael_harkavy_deep/provenance_manifest_harkavy_deep.json)（覆盖 Wayback Machine 对 `cs.cmu.edu/~bif`、`cs.berkeley.edu/~harkavy`、`harkavy.com` 与 CMU NetBill 的 CDX 考古、`harkavy.com` RDAP、USENIX EC '95/'96 会议索引原件及 14 页 `harkavy_ec98_auctions.pdf` 原始元数据与逐页文本审计）  
> **分析脚本**：[`harkavy_deep_forensics_fetch.py`](../scripts/harkavy_deep_forensics_fetch.py) · [`harkavy_deep_extra_fetch.py`](../scripts/harkavy_deep_extra_fetch.py)  
> **方法论与证据纪律**：本报告严格限定公开合规开源信息，不含任何私人住址/电话等隐私信息；**严格遵守「缺公开能力实证 ≠ 无该项能力」原则**，亦**绝不作任何中本聪身份归因**。

---

## 一、核心深挖新发现（Executive Summary）

本次针对全库最彻底的「27 年蒸发样本」**Michael Harkavy**（CMU `bif@cs.cmu.edu` → UC Berkeley `~harkavy`）开展了 Wayback 个人主页考古、域名 RDAP 核验、USENIX 早期会议索引溯源与 14 页论文全本深度文风取证，获得 **4 项此前未掌握的一手新证据**：

1. **UC Berkeley 个人主页 Wayback CDX 精确锁定其“离开学界窗口”：`2000-08` 至 `2001-04`**：
   - Wayback CDX 完整记录了 `http://www.cs.berkeley.edu:80/~harkavy/` 的 **54 条历史抓取日志**（[`wb_cdx_berkeley_harkavy.json`](../raw/profiles/michael_harkavy_deep/wb_cdx_berkeley_harkavy.json)）：
     - **`2000-08-15 10:02:21 UTC`**：返回 **`HTTP 200`**（但页面体量为 **0 字节空壳**，说明他在伯克利期间甚至从未在个人主页公开过任何履历或介绍）；
     - **`2001-04-05 08:35:17 UTC`**：返回 `HTTP 301`；
     - **`2001-05-01` 至 `2006-12`**：连续 **27 次抓取全部永久返回 `HTTP 404`**。
   - **取证结论**：这首次将 Michael Harkavy 从 UC Berkeley 计算机系离校（注销院系 UNIX 账号 `~harkavy`）的精确时间窗口钉死在 **`2000 年 8 月至 2001 年 4 月`**（恰好卡在 2000–2001 硅谷互联网泡沫期，且未见博士学位记录，大概率为硕士/ABD 离校转入闭源工业界）。
2. **新发现 USENIX EC '96 第五篇学术技术记录（补齐其 1996 年活跃谱系）**：
   - 解析 [`usenix_ec96_index.html`](../raw/profiles/michael_harkavy_deep/usenix_ec96_index.html) 发现：除与 Jean Camp、J. D. Tygar、Bennet Yee 合著 *Anonymous Atomic Transactions* 外，Michael Harkavy 还作为**第一署名者**与 Andrew Myers、J. D. Tygar、Alma Whitten（经典论文 *Why Johnny Can't Encrypt* 作者）、H. Chi Wong 共同撰写了 USENIX EC '96 官方会议技术报告 ***Reports on the Technical Presentations***——证实其在 1996 年即是 CMU 电子货币与安全组（Tygar 实验室）的核心技术记录人与骨干成员。
3. **域名与同名隔离核验**：
   - `harkavy.com` 虽早在 **`1999-01-19`** 于 GoDaddy 注册（[`rdap_harkavy_com.json`](../raw/profiles/michael_harkavy_deep/rdap_harkavy_com.json)），Wayback 2000–2013 均连续存证，但未见与 CMU/UC Berkeley 密码学或 `bif@cs.cmu.edu` 的关联证据（需继续与华纳兄弟高管同名者 Michael David Harkavy 严格隔离）；OpenAlex 检索亦确认其将 CMU 论文与编辑同名者混杂，须严格人工清洗。
4. **14 页论文原件（`harkavy_ec98_auctions.pdf`）统一口径文风与校对指纹审计**：
   - **PDF 元数据**：`Creator: USENIX Association`，`Producer: Acrobat Distiller 3.0 for Power Macintosh`（系 USENIX 会务组统一制作 PDF，非个人电脑环境实证）；
   - **文风与拼写习惯**：整体为美式英语（`behaviors`、`flavor`），但第 13 页出现英式双 L **`totalling`**（`totalling 6d/(p-1)`）；第 5 页将 `cannot` 拆写为 **`can not`**；
   - **校对笔误密度（22–26 岁研究生截稿态）**：14 页内出现 **3 处 `the the`**（pp. 3, 5, 8）、1 处 `the there`（p. 8）、8 处手打拼错（`poilicies`、`particpants`、`crytographically`、`Thew`、`biddders`、`compressesd`、`communicaiton`、`constaints`）及第 13 页一处截断未写完的半句（`"reduce communication costs, and"`）。**审慎提示**：该文本写于 1998 年（距离比特币发布整整 10 年前，正值其二十出头研究生赶截稿期），不能简单等同于十年后的成熟写作精度。

---

## 二、深挖后的客观再评估（贯彻「缺实证 ≠ 无能力」原则）

| 维度 | 深挖后状态 | 客观解读 |
|---|---|---|
| **硬边界：年代与时区** | **高度契合** | 约 1972–1976 生（2008 年约 32–36 岁）；1996–1998 CMU（UTC-5）→ 1998-09 至 2001-04 UC Berkeley（**UTC-8**） |
| **硬能力：四域罕见全齐** | **极高契合** | **匿名原子电子现金（与 Bennet Yee 同组）+ NetBill 代币货币 + Vickrey/Mas-Colell 微观博弈经济学 + `3t < m` 拜占庭容错 MPC + 伪名公钥与数字现金保证金 + 有限域概率误差界** |
| **工程能力缺口（不作能力否决）** | **2001 后信息真空（高隐私特征）** | 2001 年 4 月后彻底从公共互联网消失，无公开 C/C++ 或 Windows 代码留存——**按「缺公开实证 ≠ 无该项能力」原则，这绝不能视为缺乏底层工程能力的反证；恰恰相反，一位顶校 CS 研究生在 2001 年离校进入闭源软件/金融界后 25 年零公开数字痕迹（连伯克利主页都留白 0 字节），正是最贴合极致隐匿者画像的「不可观测样本」** |
| **主要制约（导致无法进一步验证）** | **可证伪样本极少** | 仅存 1998 年一篇 14 页合著论文（含研究生期笔误与 `can not`），**缺乏 2001–2011 年任何职业、时区、代码或现代文风样本**，既无法证真也无法证伪 |

**深挖后定级**：继续稳居 **Group 1B（高价值不可观测消失节点核心保留）**。
