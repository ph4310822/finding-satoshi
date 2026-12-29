# Cornell / NYU 待核候选终审：严格增量与字段升级

## 口径

本轮只返回相对于既有待核记录的**新增或字段升级**；不重复返回已经在主文件中的条目，不把 `dissertation or thesis`、搜索摘要或第三方书目替代明确博士字段。范围为 1990–2008（含），主题限安全、隐私、密码学、分布式系统、网络协议或技术性 P2P。

## 严格新增

**0 条。**

## 字段升级（2 组）

### 1. Arash Baratloo：旧候选题名纠正，并闭合实际官方记录

- **旧待核题名（排除/纠正）**：_Mechanisms for Just-in-Time Allocation of Resources to Adaptive Parallel Programs_。它与 NYU 官方论文题名不一致，不应继续作为 Baratloo 的正式题名记录。
- **NYU 实际记录**：**Arash Baratloo**, _Metacomputing on Commodity Computers_，**1999**，**Ph.D. / Doctor of Philosophy, Department of Computer Science, New York University**。
- **主题字段**：metacomputing、networked commodity computers、adaptive distributed parallel execution、动态资源分配；按本项目口径归入**分布式系统**，不是狭义安全/隐私/密码学/P2P 新增。
- **证据等级**：A；NYU 官方 PDF 首页与 1999 官方目录均已闭合作者、完整题名、年份和博士属性。
- **去重结论**：主文件已有该实际记录；因此是**字段/题名升级，不是新增**。
- 来源：[NYU 官方 PDF](https://cs.nyu.edu/media/publications/baratloo_arash.pdf)；[NYU 1999 目录](https://cs.nyu.edu/dynamic/reports/?year=1999#1)

### 2. Sze-Ming（Sherman）Chow：博士属性闭合，但正式年份超窗

- **官方题名**：_New Privacy-Preserving Architectures for Identity-/Attribute-based Encryption_。
- **升级字段**：NYU 官方 PDF 的 Subject 明确为 **Doctor of Philosophy at New York University**；博士属性已确认。
- **年份处置**：正式记录为 **2010**，超出 1990–2008 窗口；不得按 CreationDate 或其他较早日期倒推为窗口内博士。
- **去重结论**：不计入窗口内新增；状态从“博士字段未闭合”升级为“博士属性已确认、超窗排除”。
- 来源：[NYU 官方 PDF](http://www.cs.nyu.edu/media/publications/Chow_Sze-Ming.pdf)

## 不返回（无新增或字段升级）

- **Vivek Vishnumurthy — _Substrate Support for Peer-to-Peer Applications_ (2008)**：Cornell eCommons 仍只有作者、题名、日期和宽泛 `dc.type = dissertation or thesis`；没有独立 `Ph.D.`/`degree`/doctoral 字段。保持待核，不新增、不升级。

## 终审结果

- **新增：0 条**
- **字段升级：2 组**（Baratloo 旧题名→实际官方题名/博士记录；Chow 博士属性确认但超窗）
- **Vishnumurthy：保持待核**
- 主文件无须追加重复条目；Baratloo 与 Chow 的上述升级已在主文件既有终审段落中体现。
