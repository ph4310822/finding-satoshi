# Stokes 验证行动：三条路的实测结果

执行日期：本轮调研。方法：① 找 GDF 论坛档案 → ② 用 SourceForge SVN 取纯 Stokes 代码重算代码指纹 → ③ 追 2005 年后的个人记录。**外加一趟原来做不到的检验：把他的技术散文（G2 规范）与 Satoshi 的邮件做语言指纹对照。**

---

## 结果速览

| 路径 | 结果 |
|---|---|
| ① GDF 论坛档案 | **拿不到**（Yahoo Groups 已关停；Wayback 只存下 0.5% 的帖子，且无一是他的）。**但意外找到 25,000 词他的规约文档** |
| ② 纯 Stokes 代码重算 | **成功**（Shareaza 2.0.0.0，666 个源文件，全在 SVN r3 一次导入）。**11/12 复现不出来，我数到约 7/12** |
| ③ 身份与 2005 年后记录 | **找到 4 份新的一手档案**（Mercora 官方简介、SEC Form D、ABR、WIPO 裁决），**仍无任何比特币相关表态** |

---

## 一、① GDF：失传，但捞到了 25,000 词

**GDF 原始帖子确实不可得**：
- `groups.yahoo.com/group/the_gdf` 的 Wayback 快照里，23,580 条消息只有约 120 条（0.5%）有 200 正文；逐一检索**没有一条是 Stokes 发的**（那里唯一的 "Mike" 是 2001 年的 Mike Green）。
- Archive Team 2019–2020 的 Yahoo Groups 完整抓取（`archiveteam_yahoogroups_*`）**全部 access-restricted**，需要 archive.org 登录，本次无法读取——这是唯一可能还存有 GDF 全文的地方。
- mail-archive / marc.info / Google Groups / Nabble / SourceForge 列表：都没有 GDF。

**替代品（新发现，比 GDF 更有用）**：他自己署名的技术文档，共约 2.5 万词：
1. **《Gnutella2 Specification Document — First Draft》2003-03-26**，约 19,250 词。
   `https://web.archive.org/web/20030401182127/http://www.gnutella2.com/gnutella2_draft.htm`
   Word 文档元数据自证：`<o:Author>Michael Stokes</o:Author>`、`<o:LastAuthor>Michael Stokes</o:LastAuthor>`，创建于 2003-03-25。
2. **《Gnutella2 Specifications Part Two — Packet Structure》2002-11-20**，约 2,983 词，署名 "Michael Stokes mike@shareaza.com"。
   `https://web.archive.org/web/20030208124408/http://www.gnutella2.com/gnutella2_structure.htm`
   （顺带首次拿到他的邮箱：**mike@shareaza.com**）
3. 2002 Slyck 专访 3,075 词（上一轮已找到）。
4. gnutella2.com 首页文案、Shareaza 论坛被 wiki 转引的一篇技术帖。

---

## 二、② 代码指纹重算：11/12 → 约 7/12

**取样**（两边的同一套算法，我自己写脚本跑）：
- **Bitcoin v0.1.0**：`https://cdn.nakamotoinstitute.org/code/bitcoin-0.1.0.tgz`，26 个源文件、16,220 代码行。
- **Shareaza 2.0.0.0**（他个人开发的最后一版，2004-06 GPL）：SourceForge SVN 标签 `tags/shareaza-2-0-0-0`，**tag 创建于 2004-07-11（rev 36），全部 666 个源文件都来自 rev 3 的首次导入** → 这就是他交棒前的代码，不含志愿者团队 2004 年后的任何一行。
  取法：SVN over HTTP + PROPFIND 逐目录枚举（网页界面被 Cloudflare 403，SVN 协议可用）。662 个源文件、**158,591 代码行**。

**实测对照表**：

| 特征 | Bitcoin v0.1.0 | Shareaza 2.0.0.0（纯 Stokes） | 判定 |
|---|---|---|---|
| 缩进 | 4 空格 **100%**，tab 0 | tab **95.4%**，4 空格 4.6% | ✗ 不符 |
| `if` 括号内留空格 | `if (x)` **100%** | `if ( x )` **99.7%** | ✗ 不符（且远不止"一处细节"） |
| 括号内加空格总数 | 11 处 | **15,209 处** | ✗ |
| 布尔变量前缀 | `fSomething` **139**，`BOOL b` 0 | `BOOL bSomething` **1,504**，`f` 6 | ✗ 不符 |
| 指针前缀大小写 | `pnode`/`pindex` 小写 **2,777**，`pFoo` 3 | `pFoo` 驼峰 **33,303**，`pfoo` 13,263 | ✗ 不符 |
| 成员变量 `m_` 密度 | 95.5 / 千行 | 247.2 / 千行（2.6 倍） | ~ |
| `n`/`str`/`psz` 前缀密度 | 118 / 29 / 9.7 | 111.5 / 38.6 / 22.6 | ✓ 接近 |
| C 前缀类名 | 76 个 | 390 个 | ✓ 相符 |
| 花括号（行首 `{` 占比） | 55.4% | 53.8% | ✓ 相符 |
| 注释 `//` vs `/*` | 4145 / 25 | 105,310 / 3,130 | ✓ 都以 `//` 为主 |
| `return(x)` | 175（占 15%） | 208（占 3%） | ~ 都以 `return x` 为主 |
| 指针星号贴类型 | 91.0% | 84.4% | ~ 接近 |
| `NULL` / `nullptr` | 446 / 0 | 5,918 / 0 | ✓ 相符 |
| 平台 | Win32 + wxWidgets | Win32 + MFC/ATL | ✓ 相符 |
| `using namespace` | 2 | 0 | ~ |
| 序列化拼写 serialise/serialize | 0 / 209（美式） | 1 / 275（美式） | ✓ 一致 |
| **英式拼写 colour** | 41 处 —— **全是 wxWidgets 的 API 名**（`SetBackgroundColour`、`wxColour`、`wxSYS_COLOUR_*`） | colour 221 / **color 859**（他自己更常用美式） | ✗ 这一条本来是假的 |

**关键发现三条**：
1. **"匈牙利命名 match" 是靠忽略具体前缀蒙过去的。** whowrotebitcoin 自己的对照表里就写着 Satoshi = `f/n/map/v`、Stokes = `m_b/n/p full`——两边前缀本来不同，却记成一分。实测：布尔前缀 `f`（Satoshi）vs `b`（Stokes），指针大小写 `pnode`（Satoshi）vs `pFoo`（Stokes），共 3 万余处对不齐。
2. **"英式拼写像" 是 wxWidgets 造成的假特征。** Bitcoin v0.1 的 41 个 `colour` 全是 wx 控件 API 名；Shareaza 里他自己写的 color:colour = 859:221，偏美式。
3. **结论**：在真正属于他一个人的那份代码上，12 项里我数到 **7 项相符、4 项明确不符、2 项介于两者之间**。11/12 复现不出来。独立研究 BTCTKVR 对 Shareaza 2.3.1（团队版）的结论方向一致，还点明 "It's a team … house style, not a person's handwriting"。

---

## 三、③ 2005 年之后的身份记录（新增四条一手档案）

1. **Mercora 官方团队页给了他完整简介（第一方）** — 2004-11-17 快照
   `https://web.archive.org/web/20041117021042/http://www.mercora.com/team.asp`
   > "Michael is **22 years old** … the **inventor of Gnutella 2** … the creator of Shareaza … Michael is an extreme programmer and has been programming **since age 12**. Michael has completed **three of his five year dual degree program** in Computer Science and Business Administration from **University of Western Australia**."
   → **2004 年 11 月 22 岁，即生于约 1981–82 年**。
2. **SEC EDGAR Form D**（Mercora, Inc.，CIK 0001306871，2004-10-22 提交，扫描件经离线 OCR）列出 **"Stokes, Michael — 3970 Freedom Circle, Santa Clara, CA 95054"**，公司 2004 年在特拉华注册，发 Series B 优先股。
3. **澳洲 ABR**：SHAREAZA PTY LTD，ABN 84 102 912 667，**主营业地 WA 6014（珀斯）**，**ABN 自 2006-02-02 注销**。
4. **WIPO 域名裁决 D2009-0503** 记明 `<shareaza.com>` 由 **Michael Stokes 于 2002 年 6 月注册**，2004-07-27 转让给 Jon Nilson；权利主张被驳回（2009-07-29）。
5. **时间点收窄**：2005-09-12 团队页上他的头衔已从 CTO 降为 "Client Architect"；2005-11-25 页面已无他 —— **公开消失的窗口就是 2005 年 9 月中到 11 月下这两三个月。**

**负面结论（严格核过）**：
- 专利：Mercora 名下 0 件；两个 "Michael Stokes" 发明人集群（微软的色彩管理研究者、Ethicon 的外科器械工程师）都不是他。
- 论文：OpenAlex 里 Gnutella2 相关 103 篇，**无一带 Stokes 这个名字**（2004 年他还是本科在读）。
- 2005 年后：无社交账号、无 GitHub 活动、无采访、无照片、无演讲可查。GitHub 上 13 个同名账号逐一核查，唯一地点写 "Australia" 的 `MikeWS` 是空账号，无法建立任何联系。
- **比特币相关表态：仍然为零。** 没有任何人（包括 2026-04 NYT 调查和 whowrotebitcoin 站主）报告过尝试联系他。
- 一个**仅限于"可能的同名"级别**的线索：ABR 里 WA 6014 有一位 **STOKES, MICHAEL JAMES** 的个体工商户（ABN 39 658 510 398，**2025-04-14 注销**）。同城、同名、2025 年还在，但没有任何正面链接。要证实只看一样东西：ASIC 对 ACN 102 912 667 的付费董事摘录（会给出姓名全称、出生日期、地址）。

---

## 四、原先做不到的检验：他的散文 vs Satoshi 的散文

Stokes 侧 = G2 两篇规约 + 2002 专访（25,311 词）；Satoshi 侧 = 18 封 2008–2009 年密码学邮件列表邮件（去引用、去分隔线后 5,199 词）。

| 特征 | Stokes | Satoshi |
|---|---|---|
| 句号后双空格 | 规约 52.9%（Word→HTML 会把部分双空格转成 `&nbsp;`，实数更高）；2003 初稿另有 193 个 `&nbsp;` | **94.8%** |
| 缩写频率（非正式语域） | 专访 **19.5** / 千词 | **19.0** / 千词 |
| 规约里使用缩写 | 0 | （无对应正式文本） |
| 连字符："peer-to-peer" | 1 次 | **6 次，0 次不连字符** |
| "peer to peer"（不连字符） | **22 次** | 0 |
| "e-mail" / "email" | 0 / 0 | **4** / 0 |
| `-ise` 与 `-ize` 混用 | authorise / summarise / maximise 与 recognized / realized / serialized 并存 | optimisation / synchronisation 与 optimize / decentralized 并存 |
| "amongst" | 1 | 0 |
| 破折号 | 规约用 `--`（137 次）；专访用 ` - `（13 次） | 用 `--` |
| 英式拼写 | behaviour, neighbour | neighbour |

**能说的**：两边都习惯**句号后双空格**、都**英美拼写混用**（-ise/-ize 都混）、都以 `--` 表示破折号；**在非正式语域里缩写密度几乎一样**（19.5 vs 19.0/千词）。
**不能说的**：Satoshi 一律写 `peer-to-peer`、`e-mail`，Stokes 一律写 `peer to peer`、从不用 e-mail；双空格率 94.8% vs 约 53%（但这一项被 Word→HTML 编码污染，不宜当硬差异）。
**总体**：这些是**极其普遍的老派英文邮件习惯**，不是可辨识的个人指纹；两边都不构成指向对方的证据。仍然只能说"不矛盾"，不能说"吻合"。

---

## 五、结论

1. **能验证的部分基本都验证完了。** 用他一个人的代码重算，代码指纹从 11/12 掉到约 7/12，而"匈牙利命名""英式拼写"这两条本来就站不住。
2. **他的公开文字现在有 2.5 万词可用了，但结论是"不矛盾"而非"吻合"。**
3. **他本人从未就比特币说过一个字**，2005 年 9–11 月之后公开痕迹为零；四条新一手档案把身份钉死了（1981–82 年生、珀斯、UWA 在读、22 岁做 Mercora CTO），但也把他钉在**珀斯时区**——与 Satoshi 的发帖作息冲突。
4. **还剩两个洞**：GDF 全文（需 archive.org 登录查 `archiveteam_yahoogroups_*`）；ASIC 付费董事摘录（能定 "Michael James Stokes" 这条同名线索）。

---

## 附：本轮新用到的数据源

- Bitcoin v0.1.0 源码包：`https://cdn.nakamotoinstitute.org/code/bitcoin-0.1.0.tgz`
- Shareaza 2.0.0.0（SVN 标签，rev 3/36）：`https://svn.code.sf.net/p/shareaza/code/tags/shareaza-2-0-0-0/`
- G2 初稿规约：`https://web.archive.org/web/20030401182127/http://www.gnutella2.com/gnutella2_draft.htm`
- G2 包结构规约：`https://web.archive.org/web/20030208124408/http://www.gnutella2.com/gnutella2_structure.htm`
- Satoshi 邮件（18 封）：`http://www.metzdowd.com/pipermail/cryptography/`
- Mercora 团队页：`https://web.archive.org/web/20041117021042/http://www.mercora.com/team.asp`
- ABR：`https://abr.business.gov.au/ABN/View?abn=84102912667`
- WIPO：`https://www.wipo.int/amc/en/domains/decisions/html/2009/d2009-0503.html`
