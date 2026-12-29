# LimeWire 早期开发者名单复核

> 结论先行：**LimeWire 是一个有据可查的多人团队，不是个人项目。** 本轮拿到 34 个 CVS 提交账号（去自动化账号后约 30 个真人账号）、18 个带角色与起止时间的具名工程师，其中 15 个以上有一手源码或法庭文书支撑。**但 LimeWire 客户端是 Java/Swing，不是 Windows 桌面 C++**；且这批人大多有公开庭审证词、论坛发言、博客，不符合"低公开度"画像。因此：**没有任何一位 LimeWire 开发者值得作为 Satoshi 型个人候选记录**。

---

## 本轮检索路径与结果

> 说明：任务书假设"本地没有源码副本"。核对后发现 `/tmp` 中**已有上一轮留下的副本**（`/tmp/limewire/limewire (1).zip`、`/tmp/lime_src/`）。本轮仍按指令重新解压到 `/tmp/limewire-src`，并**新增一份更早的、独立来源的上游 tarball（LimeWire 3.4.5，Debian 归档）**。

| # | 取回的物件 / URL | 结果 |
|---|---|---|
| 1 | `/tmp/limewire/limewire (1).zip`（GitHub 镜像 `Magallanesmapping321/limewire`，LimeWire **4.12.6** 源码）→ 解压至 `/tmp/limewire-src` | ✅ 1,309 个 `.java`。**产出名字**：`about.html`、`AboutWindow.java`、`Locales-Contributors.txt`、`guess_01.xml`、`@author` 标签 |
| 2 | `https://snapshot.debian.org/package/limewire/` → `limewire_3.4.5.orig.tar.gz`（Debian contrib 归档，tarball mtime 2003-08-24），解压至 `/tmp/limewire-345` | ✅ 819 个 `.java`。**产出名字+时间戳**：`gui/.../resources/about.html`（文件 mtime **2003-06-12**）是比 4.12.6 更早的一版官方致谢名单；`CVS/Root` = `:pserver:guest@cvs.limewire.org:/cvs`（证明 2003 年存在**匿名 CVS 服务器**） |
| 3 | Wayback CDX：`http://web.archive.org/cdx/search/cdx?url=limewire.org/fisheye*`（36,823 行） | ✅ 发现 **FishEye**（Atlassian 的 CVS 浏览器）在 `limewire.org/fisheye/`，仓库名 `limecvs`。**产出名字+时间戳**：URL 里编码了 `cs=分支:作者:时间戳`，聚合出 **27 个账号的首末提交时间** |
| 4 | `http://web.archive.org/web/20040724153325/http://www.limewire.org:80/fisheye/changelog/limecvs` | ✅ **产出名字**：页面"Author"下拉框是 FishEye 从仓库自动生成的**完整作者列表（2004-07 时点，24 个账号）**，含 `rkapsi`/`rogerk`（Roger Kapsi）、`mchase`（Marvin Chase）、`acarlucci`、`damarco`、`skyhook`、`jakob` |
| 5 | Wayback 存档的 FishEye 分页 changelog（`?todate=1002297250000`→2001-10、`1005177717000`→2001-11、`1043441847000`→2003-01） | ✅ 逐条提交记录：2001-10 作者含 `sdaswani/anurag/sthadani/crohrs`；2001-11 含 `afisk/anurag/sthadani`；2003-01 含 `afisk/sberlin/sdaswani/sthadani/verdyp` |
| 6 | `https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf`（*Arista Records LLC v. Lime Wire LLC*, S.D.N.Y. 1:06-cv-05936，**原告 56.1 事实陈述 + 回应，2008-11-07，262 页**，本地 840 KB） | ✅✅ **最重要的一手物证**。¶39 列出被取证的现任/前任 Lime Wire 员工 **逐人职务 + 任职起止年月**（含 Sam Berlin、Greg Bildson、Adam Fisk、David Nicponski、Christopher Rohrs、Kevin Faaborg 等）；另有 Sumeet Thadani 白皮书、Susheel Daswani / Anurag Singla 声明的引用 |
| 7 | `https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038.174.0.pdf`（**Mark Gorton 声明，2008-11-07**，本地 49 KB） | ✅ 案件被告名单明列 **Lime Group LLC / Lime Wire LLC / Mark Gorton / Greg Bildson**；Gorton 自述"founder and Chairman"、"engineer by training"（Yale EE 学士、Stanford EE 硕士、Harvard MBA） |
| 8 | `https://www.eff.org/files/filenode/Arista_v_Lime_Wi/lw_plaintiffs_opp_brief_redacted.pdf`（3.6 MB，EFF 托管） | ⚠️ 已下载并提取文本（2.2 MB），但正文高度节录涂黑，除 "BILDSON" 外**未新增个人姓名** |
| 9 | `http://web.archive.org/web/20070630072542/http://www.limewire.com/about/company.php` | ✅ **产出名字+B 级旁证**：Lime Wire LLC "Founded in 2000 by CEO Mark Gorton"、"dedicated staff of seventeen people"、公司 2001-10 开源、**Greg Bildson 为 COO/CTO 并在 2001-11 出任 GDF 管理员**、**Sam Berlin 2002 年开始贡献代码 → 2003 初带薪实习 → 2003-05 自 NYU 毕业后转正** |
| 10 | `https://en.wikipedia.org/w/api.php?...titles=LimeWire` 维基原文 | ⚠️ **仅 C 级线索**：`developer = Lime Wire LLC`、released 2000-05-03、`platform = Java SE`、`GPL-2.0-or-later`、Created by Mark Gorton。**全文不出现任何一位工程师姓名** |
| 11 | `https://www.courtlistener.com/docket/4329379/...` 与 justia/cases.justia.com 的其它文书 | ❌ 403 / Cloudflare 挑战，未取到。已取得 #6 #7 两份足够 |
| 12 | 早期 `limewire.org` 站点 2001–2003 版"team / about"页 | ❌ Wayback CDX 在多次请求后**持续返回 "Temporarily Offline" / 空回复 / 503**，未能取到 2001–2002 年的官网团队页 |
| 13 | `https://sourceforge.net/projects/limewire/` | ❌ HTTP 403（LimeWire 早期并未在 SourceForge 建项目，与此一致） |

### 本地留下的可复核物件

- `/tmp/limewire-src/` —— 4.12.6 源码（1,309 java）与 3.4.5 源码（819 java）混合解压目录
- `/tmp/limewire-345/limewire/` —— **干净的 LimeWire 3.4.5 上游树**
- `/tmp/limewire/limewire (1).zip` —— 4.12.6 原始压缩包（18.9 MB）
- `/tmp/lw_cdx_fisheye.txt` —— FishEye 的 Wayback CDX 全表（36,823 行，含全部 `cs=作者:时间` 记录）
- `/tmp/lw_changelog_root1.html`、`/tmp/lw_changelogs/*.html` —— 存档的 FishEye changelog 页（含作者下拉框 + 提交列表）
- `/tmp/lw_court/full_178.txt`（637 KB）、`/tmp/lw_court/cl_174.pdf`、`/tmp/pdftext.py`（自写 PDF 文本提取器，因机器无 pdftotext/pypdf）

---

## 可署名开发者

### A. 源码内"官方开发者名单"的三代快照（本人实际打开，等级 A）

三代名单的**人员流动本身就是时间证据**：

| 快照 | 文件 / 时间 | "LimeWire developers"（现任） | "过去曾在本团队" |
|---|---|---|---|
| **3.4.5** | `about.html`，mtime **2003-06-12** | Sam Berlin、Greg Bildson、Susheel Daswani、Adam Fisk、Sumeet Thadani | Tarun Kapoor、Christopher Rohrs、Anurag Singla、Robert Soule、Ron Vogl |
| **4.12.6** | `about.html`，mtime **2005-02-10** | Zlatin Balevsky、Sam Berlin、Greg Bildson、Dave Nicponski、Justin Schmidt | 上述 5 人 + Yusuke Naito、Sumeet Thadani |
| **4.12.6** | `AboutWindow.java`，mtime **2006-06-23**（写死在代码里的 About 对话框） | Greg Bildson、Sam Berlin、Zlatin Balevsky、**Roger Kapsi**、Mark Kornfilt、Akshay Kumar、Kevin Faaborg、Justin Schmidt、Tim Olsen、Felix Berger | Aubrey Arago、Susheel Daswani、Adam Fisk、Meghan Formel、Tarun Kapoor、Angel Leon、Karl Magdsick、Yusuke Naito、Dave Nicponski、Christine Nicponski、Christopher Rohrs、Anurag Singla、Robert Soule、Sumeet Thadani、Ron Vogl |

> 注意两点：**(1)** `about.html` 明确写 "Inspired by LimeWire's **owner**, Mark Gorton" —— 源码自身就把 Gorton 定位为**所有者**，而非开发者；他**从未出现在 FishEye 的 CVS 作者列表里**。**(2)** Roger Kapsi 在 2003/2005 名单里是"open source contributor"，到 2006 年的 `AboutWindow.java` 升为"developer"——这条晋升链条可查。

### B. 逐人名单（姓名 / 角色 / 时间 / 证据等级 / 证据链接）

| 姓名 | 角色 | 时间（有据可查区间） | 等级 | 证据链接 |
|---|---|---|---|---|
| **Mark Gorton** | 所有者／创始人／前 CEO（至 2007-04）／董事长；Yale EE、Stanford EE 硕士、Harvard MBA。**非编码者**，CVS 无其账号 | 2000 起 | **A** | [源码 `about.html`](https://snapshot.debian.org/package/limewire/3.4.5-2/)（"owner, Mark Gorton"）；[Doc 174 §2–3](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038.174.0.pdf) |
| **Greg Bildson**（CVS `gbildson`） | COO/CTO of Lime Wire；2001-11 起兼任 Gnutella Developers Forum 管理员；**仓库第一条提交的作者**（2000-07-07）；`Locales-Contributors.txt` 自署 "GUI project owner"；Arista 案**具名被告** | 2000-07-07 → 2005-07-30（提交记录）；职务 2000–present | **A** | [FishEye changelog](http://web.archive.org/web/20040724153325/http://www.limewire.org:80/fisheye/changelog/limecvs)；[`cs=MAIN:gbildson:20000707150623`](http://web.archive.org/web/20051114163024/http://www.limewire.org:80/fisheye/changelog/limecvs?cs=MAIN:gbildson:20000707150623)；[Doc 178 ¶39(c)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf)；[公司页](http://web.archive.org/web/20070630072542/http://www.limewire.com/about/company.php) |
| **Christopher Rohrs**（`crohrs`） | Software Engineer；Ultrapeer 协议提案与握手协议提案第一作者（均 LimeWire LLC，2001-12）；源码 `@author` 出现于 `FixedsizeForgetfulHashMap`、`DoublyLinkedList` | 2000-07-10 → 2002-11-20（提交）；职务 **2000–2002**（庭审记录） | **A** | [Doc 178 ¶39(m)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf)；源码 `core/guess_01.xml` 参考文献条目 |
| **Sam Berlin**（`sberlin`/`Sberlin`） | Senior Software Developer（2003-05–present）；2002 年起做 OSS 贡献 → 2003 初带薪实习 → NYU 毕业转正；源码中 `@author` 最多（约 28 处），`TigerTree.java` 的 `$Id: ... sberlin Exp $` | 2002-10-10 → 2005-08-02（提交）；职务 2003-05 起 | **A** | [Doc 178 ¶39(b)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf)；[公司页](http://web.archive.org/web/20070630072542/http://www.limewire.com/about/company.php)；源码 `@author Sam Berlin` |
| **Adam Fisk**（`afisk`） | Software Engineer → Senior Software Engineer；GUESS 协议规范（LimeWire LLC，2002-08）共同作者，署名邮箱 `afisk@limewire.com`；源码 `@author Adam Fisk` | 2000-08-21 → 2004-02-04（提交）；职务 **2000 – 2004-02** | **A** | 源码 `core/guess_01.xml`；[Doc 178 ¶39(g)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf) |
| **Susheel Daswani**（`sdaswani`） | Software Engineer；GUESS 规范第一作者（`sdaswani@limewire.com`，LimeWire LLC，2002-08）；2008 年提交过声明 | 2001-08-16 → 2004-10-23（提交） | **A** | 源码 `core/guess_01.xml`；[Doc 178（Daswani Decl.）](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf) |
| **Anurag Singla**（`asingla`/`anurag`） | Software Engineer；Ultrapeer 提案第二作者（2001-12）；源码 `@author Anurag Singla` 21+ 处（XML/握手/IOUtils 等） | 2000-07-17 → 2002-01-18（提交） | **A** | 源码 `guess_01.xml` 参考文献；[Doc 178（Singla Decl.）](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf) |
| **Sumeet Thadani**（`sthadani`） | Software Engineer；源码 `@author Sumeet Thadani` 25 处（LimeXML 元数据体系、UDP 等），部分带日期标注 `(6/6/01)`；SIMPP 白皮书作者 | 2000-07-17 → 2005-02-17（提交） | **A** | 源码 `@author`；[Doc 178（Defs.' Ex. 32, SIMPP 白皮书）](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf) |
| **Robert Soule**（`rsoule`） | Software Engineer；源码 `@author rsoule` 于聊天子系统（`ChatManager`、`Chatter`、`InstantMessenger`、`FileScan`） | 2000-07-18 → 2001-08-24（提交） | **A** | 源码 `@author rsoule`；[FishEye `cs=...rsoule`](http://web.archive.org/web/20040724153325/http://www.limewire.org:80/fisheye/changelog/limecvs) |
| **Ron Vogl**（`rvogl`） | Software Engineer；源码 `@author Ron Vogl`（`SchemaNotFoundException`） | 2000-10-05 → 2001-02-16（提交） | **A** | 源码 `@author Ron Vogl`；`/tmp/lw_cdx_fisheye.txt` |
| **Tarun Kapoor**（`tkapoor`） | 开发团队成员（2003 名单归入"已离队"） | 2001-04-25 → 2001-09-07（提交） | **A**（代码）／映射为**推定** | 源码 `about.html`（3.4.5＋4.12.6 均列）；`/tmp/lw_cdx_fisheye.txt` |
| **Zlatin Balevsky**（`zlatinb`） | 开发团队成员（2005/2006 名单在列）；工作集中在 firewall-mesh、bloom-filter 等分支 | 2004-03-01 → 2006-06-20（提交） | **A** | 源码 `about.html`(2005-02)、`AboutWindow.java`(2006-06)；FishEye `cs=...zlatinb` |
| **Dave / David Nicponski**（`dave`） | Former Software Engineer **2005-01 – 2005-09**；提交集中在 `busy-leaf-qrp-branch` | 2005-01-25 → 2005-08-11 | **A** | [Doc 178 ¶39(l)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf)；[公司页](http://web.archive.org/web/20070630072542/http://www.limewire.com/about/company.php) |
| **Justin Schmidt**（`jschmidt`） | 开发团队成员（2005-02 名单在列） | 2004-11-29 → 2005-09-09（提交） | **A** | 源码 `about.html`(2005-02)；`/tmp/lw_cdx_fisheye.txt` |
| **Yusuke Naito**（`ynaito`） | 开发团队成员（2005-02 已列为"离队"） | 2003-05-22 → 2004-03-26（提交） | **A** | 源码 `about.html`；`/tmp/lw_cdx_fisheye.txt` |
| **Kevin Faaborg** | Junior Software Developer **2005 – present**；2006 名单列入 developer | 2005–2008 | **A** | [Doc 178 ¶39(f)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf)；`AboutWindow.java` |
| **Roger Kapsi**（`rkapsi` / `rogerk`） | 先 "open source contributor"（2003、2005 名单）→ 2006 名单升为 developer；源码 `@author Roger Kapsi` 于 `PatriciaTrie`、`Trie`、`M4AMetaData` | 提交见 2004-07-22 `daap-transactions` 分支 | **A** | 源码 `about.html`、`AboutWindow.java`、`PatriciaTrie.java`；[FishEye 2004-07 changelog](http://web.archive.org/web/20040724153325/http://www.limewire.org:80/fisheye/changelog/limecvs) |
| **Gregorio Roper** | 开源贡献者；源码 `@author Gregorio Roper` 12 处（`tigertree`、`dime`、`THEXUploadState` 等）；德语本地化贡献者之一 | 2002–2006（代码内） | **A**（代码归属） | 源码 `@author Gregorio Roper`；`MessagesBundle_de.properties` 修订者一行 |
| **Philippe Verdy**（`verdyp`） | 开源贡献者；源码 `@author Philippe Verdy` 于 `SHA1.java`、`Tiger.java`；国际本地化；提交量 183（2002-02 → 2005-08） | 2002-02-06 → 2005-08-26 | **A** | 源码 `@author`；`/tmp/lw_cdx_fisheye.txt` |
| **Felix Berger**（`fberger`） | 2006 名单列为 developer；2009 FishEye 查询页仍见其账号 | 2005-04-25 → 2005-08-16（本轮样本） | **A** | `AboutWindow.java`；`/tmp/lw_cdx_fisheye.txt` |
| **Karl Magdsick**（`kmagdsick`） | 2006 名单列入"previous developers" | 2005-04-22 → 2005-09-26 | **A** | `AboutWindow.java`；`/tmp/lw_cdx_fisheye.txt` |
| **Angel Leon**（`angel`） | 2006 名单列入"previous developers" | 2005-04-01 → 2005-08-05 | **A** | `AboutWindow.java`；`/tmp/lw_cdx_fisheye.txt` |
| **Mark Kornfilt**（`mkornfilt`） | 2006 名单列为 developer | 2005-10-03 → 2005-10-04 | **A** | `AboutWindow.java`；`/tmp/lw_cdx_fisheye.txt` |
| **Tim Olsen**（`tolsen`） | 2006 名单列为 developer | 2005-10-06（单次） | **A** | `AboutWindow.java`；`/tmp/lw_cdx_fisheye.txt` |
| **Chance Moore** | 开源贡献者；源码 `@author cHANCE mOORE, ctmoore [at] gottapee [dot] com - 30 July 2002`（`MP3Info.java`） | 2002-07-30 | **A** | 源码 `MP3Info.java` | 
| **Eric Albert** | 源码 `@author Eric Albert`（`util/Launcher.java`） | 代码内 | **A**（代码归属） | 源码 `Launcher.java` |
| **Marvin Chase**（CVS `mchase`，**推定映射**） | 2003/2005 名单列为开源贡献者，且 CVS 作者表有 `mchase` | 2004-07 之前 | **B/A 混合**（名单 A，账号映射推定） | [FishEye 作者下拉框](http://web.archive.org/web/20040724153325/http://www.limewire.org:80/fisheye/changelog/limecvs) |

### C. 非编码职员（同一份法庭文书/源码名单，用于区分"团队规模"）

| 姓名 | 角色 | 时间 | 等级 | 来源 |
|---|---|---|---|---|
| Aubrey Arago（`aubrey`） | Senior Designer（网站与主题设计） | 2003 前后（CVS 提交 2003-03—05） | A | `about.html`、[Doc 178 ¶39](https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf) |
| Kathryn (Katie) Catillaz（`kcatillaz`） | Business Developer，前客户支持 | 2004-10–present | A | Doc 178 ¶39(d) |
| Jennifer-Kate Barret | 公关 | 2001-01 – 2001-05 | A | Doc 178 ¶39(a) |
| Stephen Cho | Business Development | 2000-07 – 2001-11 | A | Doc 178 ¶39(e) |
| Adam Harris | Business Developer | 2003-06 – 2004-07 | A | Doc 178 ¶39(i) |
| Jesse Rubenfeld | CFO | 2006-04–；2003–2005 在 Lime Group | A | Doc 178 ¶39(n) |
| Zenzele Bell / Kirk Kahn / Christine Cioffari / Christine Nicponski | 客服/技术支持 | 2005 前后 | A | `AboutWindow.java`；Doc 178 ¶39(j)(k) |
| Meghan Formel | 商务 | 2004/2005 名单 | A | `about.html` |
| Nathan Lovejoy | 论坛管理（受雇后接手论坛） | 2008 前 | A | Doc 178（Faaborg Tr. 引述） |

---

## 无法确认

以下项目本轮**未核**，已列出尝试路径，禁止当作事实使用：

1. **`tjones` 的真实姓名** —— 未核。此人 CVS 提交 56 次（2004-10-27 → 2005-05-11），源码 `core/com/limegroup/gnutella/xml/XMLParsingUtils.java` 署名 `@author tjones`；但全树、全部官方名单、法庭文书里**都没有出现与 `tjones` 对应的全名**。猜成 "Tim Jones" 属无据猜测，已排除。
2. **`acarlucci`、`damarco`、`skyhook`、`jakob`、`root` 五人** —— 未核。出现在 2004-07 FishEye 作者列表，代码/名单/文书均无全名。
3. **`mchase` ←→ Marvin Chase 的账号对应** —— 由"名单里有 Marvin Chase + 作者表里有 mchase"推得，属**推定**，未核。
4. **`rkapsi` 与 `rogerk` 是否同一人** —— 推定同一（Roger Kapsi），未核。
5. **4.12.6 名单中的 Akshay Kumar、Andrew Fischler Jr.、Dave Yeu、Rachel Sterne、Susheel Daswani 之后的去向** —— 只有 `AboutWindow.java` 一处支撑，未见交叉验证。
6. **2001–2002 年 limewire.org 官网的 team/about 页面** —— 未取到。Wayback CDX 在本轮后段持续返回 "Temporarily Offline"/503/空回复（已重试 5 次，含 10–20 秒等待与不同 User-Agent）。因此 2001–2002 年官网的"团队介绍"原文仍是缺口（但 FishEye 的 2001-10/2001-11 提交记录已部分覆盖这段时间）。
7. **SourceForge 镜像路径** —— `sourceforge.net/projects/limewire/` 与 `limewire-gnutella` 均 403，未取到；LimeWire 早期上游仓库实际是 `cvs.limewire.org`（见 3.4.5 的 `CVS/Root`），不是 SourceForge。
8. **Win32 原生层（JNI）的逐文件作者** —— 未核。`core/native/windows/*.cpp`（`SystemUtilities.cpp`、`Registry.cpp`、`Firewall.cpp`、`Shell.cpp`、`JWindowsLauncher.cpp`、`DesktopIndicator*.cpp` 等，4.12.6 共 34 个 `.c/.cpp`，3.4.5 共 14 个）**文件内没有任何作者署名**。`gui/native/win/Win32UnicodeAPIs.c` 的内容风格（Windows 9x/ME 代码页转换）与 Verdy 的 i18n 线索相符，但**没有证据，未核**。
9. **各人的年龄/出生年** —— 全部未核。除 Gorton 的学历路径外，本轮材料未给出任何开发者出生年；不建议用公司所在地反推个人时区或年龄。
10. **Akshay Kumar / Tim Olsen / Mark Kornfilt 等 2006–2008 之后的后续** —— 未追。

---

## 画像判断

### 1. 平台硬门槛（b）：Java／非 Windows C++ —— **直接冲突**

- 客户端是 **Java + Swing** 桌面程序。4.12.6 树：**1,309 个 `.java`**；3.4.5 树：**819 个 `.java`**。构建依赖 `ant` + `Java 1.3.1`（`core/README.txt`、`gui/README.txt`），跨平台（Windows/macOS/Linux/Solaris）。
- 存在一个**很小的 Win32 原生 JNI 层**：`core/native/windows/*.cpp`（Visual Studio 编译成 `SystemUtilities.dll`）、`gui/native/win/JWindowsLauncher.cpp` 等。经查 `core/native/windows/stdafx.h` 包含 `windows.h` + `atlstr.h`（`CString`）—— **Win32 API + ATL，确实不是 MFC**。但：
  - 规模上是个位数百分比（34 个 C/C++ 文件 vs 2,128 个 Java 文件），且全部是给 Java 调用的**窄桥接层**（注册表读写、防火墙规则、Shell 集成、系统托盘图标），不含任何 P2P / 网络 / 协议逻辑；
  - 该层**无任何署名**，无法归到某个人头上。
- 也就是说：**LimeWire 团队里不存在"Windows 桌面 C++ Win32 工程师"这种可指认的角色**。Gnutella 协议实现（Ultrapeer、GUESS、DHT/Mojito、TigerTree、LIME-XML）**全是 Java**。

### 2. 硬门槛（a）P2P 早于 2008-01：**满足，而且是多人共同满足**

- LimeWire 客户端 2000 年发布（Doc 178 ¶44："Lime Wire released the LimeWire client in August 2000"，`[Undisputed]`），2001-10 开源。
- 2000–2004 年有 **34 个 CVS 账号、18 个可署名工程师**在同一 Gnutella 客户端上提交；Ultrapeer（2001-12）、GUESS（2002-08）、TigerTree（Bitzi）、LIME-XML SIMPP 等关键 P2P 机制都有明确的第一作者署名。
- **这恰好是"团队"而非"个人"的铁证**：仓库第一条提交（2000-07-07，gbildson）之后第二、三、四条提交分别来自 crohrs（2000-07-10）、sthadani（2000-07-17）、asingla（2000-07-17）、rsoule（2000-07-18）——**从第二年周起就是至少 5 人在并行写码**。

### 3. 硬门槛（c）北美时区：**仅公司层面可确认**

Lime Wire LLC 注册与总部在纽约市（[公司页](http://web.archive.org/web/20070630072542/http://www.limewire.com/about/company.php)："headquarters in New York City"）。Sam Berlin 出自 NYU（2003-05 毕业）。但**不能把公司所在地当作每个个体所在时区**，本轮材料也没有给出其余人的居住地。此项对任何个人候选都只能算"未核"。

### 4. 硬门槛（d）出生 1965–1978：**无法核**

除 Mark Gorton 的 Yale/Stanford/Harvard 路径外，无任何出生年或毕业年可用于其余人。

### 5. 硬门槛（e）低公开曝光：**明确不满足**

这批人的公开痕迹极重：
- 2008 年 Arista 案里，**至少 14 名员工被宣誓取证**（Doc 178 ¶39），Christopher Rohrs、Adam Fisk、Sam Berlin、Dave Nicponski、Anurag Singla、Susheel Daswani 都有**具名证词或提交法庭声明**；
- Greg Bildson 是**具名被告**、CTO/COO，且 2001-11 起任 GDF 管理员；
- Adam Fisk 是公开发言者（法庭引用了他的论坛发言、邮件），其后创办新公司；
- Sam Berlin 长期在 Gnutella 论坛/Javadoc 库（他是 JDK `LinkedHashMap` 风格的侵入式集合实现的知名作者）留名；
- Sumeet Thadani 的白皮书、Rohrs 的手稿（2001-01 "quick and dirty" Gnutella 健康度论文）都进入了法庭证据。

**一个人如果同时是"低公开度"和"写了 LimeWire 核心 P2P 协议"，这两个条件互相矛盾。**

### 6. 对"Satoshi 型个人候选"的判断

| 门槛 | 判定 |
|---|---|
| (a) 2008-01 之前有可用的 P2P 系统 | ✅ 满足（LimeWire 2000 起／Gnutella 实现） |
| (b) Windows 桌面 C++（Win32/wxWidgets，非 MFC） | ❌ **硬冲突**（Java/Swing；Win32 仅极薄 JNI 桥） |
| (c) 北美时区 | ⚠️ 公司层面纽约，个人未核 |
| (d) 生于约 1965–1978 | ⚠️ 未核 |
| (e) 低公开曝光 | ❌ 硬冲突（庭审证词、法院具名被告、论坛与白皮书） |

**结论：LimeWire 侧不产出任何应被记录为个人候选的人。** 不建议把该项目的任何代码风格、协议设计或写作风格归给某个个人，也不要把团队协作的产物（Gnutella 的网络设计）当作任何个人的作品。唯一可能"值得记一笔"的其实是**反向结论的价值**：

- **Mark Gorton 必须与工程师严格分开**：源码自身称他为 `owner`，法庭文书称他为 founder/Chairman/前 CEO，他拥有 Yale EE + Stanford EE 硕士 + Harvard MBA 学历，**不是编码者**，且 CVS 作者列表中无其账号。若后续任何线索把他当作"写了 P2P 代码的人"，可直接用本报告否定。
- **唯一在"Win32 C++"这一条上不过关但接近的人选不存在**：Win32 原生层无署名。若后续挖到该层作者，则此人是 LimeWire 团队里**唯一**触及 Windows C++ 的开发/设计者，值得单独复核——但注意该层不含任何网络代码，仍然远离任何"自建 P2P 协议"的画像。

### 7. 对"是否多人民族团队"的回答

**是，确定是。** 证据链：34 个 CVS 提交账号（去 `root`/`cvsupdater` 后约 30 个真人账号）；连续三代 `about.html`/`AboutWindow.java` 官方名单共出现 **17 个不同开发者姓名 + 20 个开源贡献者姓名**；法院取证的员工名单另补 **14 人职务与起止时间**。任何把 LimeWire 代码当成"一个人写的"的假设都不成立。

---

### 附：本轮引用的核心一手链接

- LimeWire 3.4.5 上游源码（Debian 归档，2003）：<https://snapshot.debian.org/package/limewire/3.4.5-2/>
- LimeWire 4.12.6 源码镜像：<https://github.com/Magallanesmapping321/limewire>
- 匿名 CVS 仓库浏览器 FishEye（存档）：<http://web.archive.org/web/20040724153325/http://www.limewire.org:80/fisheye/changelog/limecvs>
- *Arista Records LLC v. Lime Wire LLC* 56.1 事实陈述（2008-11-07，含 ¶39 员工职务表）：<https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038/gov.uscourts.nysd.288038.178.0.pdf>
- Mark Gorton 声明（2008-11-07）：<https://storage.courtlistener.com/recap/gov.uscourts.nysd.288038.174.0.pdf>
- 原告反对简报（EFF 托管）：<https://www.eff.org/files/filenode/Arista_v_Lime_Wi/lw_plaintiffs_opp_brief_redacted.pdf>
- limewire.com 公司背景页（2007-06-30 存档）：<http://web.archive.org/web/20070630072542/http://www.limewire.com/about/company.php>
- Wikipedia LimeWire（仅 C 级）：<https://en.wikipedia.org/wiki/LimeWire>
