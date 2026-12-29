# Cornell eCommons 官方记录续核：安全、隐私、分布式/P2P（1990–2008）

## 严格口径

仅接受 Cornell eCommons 官方条目或论文扉页能够直接闭合的四项：完整作者、完整题名、1990–2008（含）年份，以及明确的 `Ph.D.` / `PhD` / doctoral dissertation 学位字段。主题须直接属于安全、隐私、密码学、分布式系统或技术性 P2P。与工作区全部 Markdown（特别是 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`）按规范化作者+完整题名去重；`dissertation or thesis` 这一宽泛 dc.type 不等同于明确 Ph.D.。

## 本轮直接读取的 Cornell 官方条目

### 1. A Security Architecture for Fault-Tolerant Systems

- 作者：**Michael K. Reiter**
- 年份：**1993-07**
- 主题：安全架构、容错系统、分布式系统中的安全与可用性，主题符合。
- 官方条目：[Cornell eCommons](https://ecommons.cornell.edu/items/1f23becc-9e3a-4724-a9b5-01fd984c09e6/full)
- 关键字段：页面直接显示 `citation_author = Reiter, Michael K.`、`citation_publication_date = 1993-07`，但 `dc.type = technical report`。本轮没有从该官方条目取得 `Ph.D.`/`PhD`/doctoral dissertation 学位字段。
- **判定：不纳入。** 不能把题名中的 `thesis`/安全主题或研究者身份自动升级为博士论文。

### 2. Defining and Enforcing Privacy in Data Sharing

- 作者：**Ashwin Kumar VenkataNaga Machanavajjhala**
- 年份：**2008-07-31**
- 主题：隐私、匿名数据发布、数据共享访问控制，主题符合。
- 官方条目：[Cornell eCommons](https://ecommons.cornell.edu/entities/publication/afcfce2a-a6f9-44d0-a5f6-3c7094f47553/full)
- 关键字段：官方页面直接显示作者、日期和 `dc.type = dissertation or thesis`，摘要明确称 dissertation；但公开条目仍没有独立、明确的 `Ph.D.`/`PhD`/degree 字段，论文 PDF 下载在本环境触发 AWS WAF，无法核对扉页。
- **判定：待核，不新增。** 该作者+题名已在既有 Cornell 续审记录和主文件未决节出现；即使后续补出博士扉页，也应先做主文件全文去重。

### 3. Substrate Support for Peer-to-Peer Applications

- 作者：**Vivek Vishnumurthy**
- 年份：**2008-08-13**
- 主题：P2P 应用、非结构化 P2P 网络负载均衡与邻近发现，主题符合。
- 官方条目：[Cornell eCommons](https://ecommons.cornell.edu/entities/publication/637c3486-13fa-498c-8e10-af000202fcf1/full)
- 关键字段：官方页面直接显示作者、日期和 `dc.type = dissertation or thesis`；没有独立、明确的 `Ph.D.`/`PhD`/degree 字段。
- **判定：待核，不新增。** 既有主文件/续审已记录该作者+题名，不能重复返回。

### 4. Techniques for increasing reliability and scalability of live streaming systems

- 作者：**Maya Haridasan**
- 年份：**2008-06-23**
- 主题：可靠性、可扩展性、实时流媒体系统，属于分布式/网络系统邻接方向。
- 官方条目：[Cornell eCommons](https://ecommons.cornell.edu/entities/publication/99abd82b-64bb-406c-b09a-7c95417ec247/full)
- 关键字段：官方页面直接显示作者、日期和 `dc.type = dissertation or thesis`；本轮公开元数据未直接显示 `Ph.D.`/`PhD`/degree 字段，且题名本身不直接证明安全、隐私或技术性 P2P。
- **判定：不升级，不新增。** 既缺明确博士学位字段，也只是分布式/网络邻接，不能按窄主题硬纳入。

### 5. Herbivore: A Scalable and Efficient Protocol for Anonymous Communication

- 作者：**Sharad Goel、Mark Robson、Milo Polte、Emin Sirer**
- 年份：**2003-01-28**
- 主题：匿名通信/P2P 协议，主题符合。
- 官方条目：[Cornell eCommons](https://ecommons.cornell.edu/entities/publication/330e3970-c521-4423-8d24-9ceede24b876/full)
- 关键字段：页面直接列出四位作者和日期，但 `dc.type = technical report`。
- **判定：不纳入。** 这是技术报告，不是博士论文；不能由匿名通信题名反推 Ph.D.。

## 去重结果与返回

- 与主文件及工作区既有续审报告按作者+完整题名全文核对后，没有发现一条同时满足：官方 Cornell 记录、1990–2008、目标窄主题、明确 Ph.D./degree 字段、且未被主文件收录。
- **严格新增：0 条。**
- **主文件未修改；本轮返回空白。**
- 仍可操作的待核空白：Machanavajjhala 的论文扉页/正式学位记录，以及 Vishnumurthy 的论文扉页/正式学位记录。Cornell 元数据中的 `dissertation or thesis` 不能替代明确 Ph.D. 字段。
