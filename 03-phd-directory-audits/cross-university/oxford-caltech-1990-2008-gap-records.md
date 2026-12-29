# Oxford ORA / CaltechTHESIS gap records (1990–2008)

严格口径：仅计官方库明确标注 `PhD`/`Dissertation (Ph.D.)` 的记录；关键词相关不等于安全主题，Master's/Engineer’s 不计入博士主表。年龄区间不是出生事实。

## CaltechTHESIS：主文件中未出现的高相关博士记录

| 年份 | 作者 | 完整题名 | 学位/机构 | 方向判定 | 官方记录 |
|---:|---|---|---|---|---|
| 1999 | Lihao Xu | *Highly available distributed storage systems* | Dissertation (Ph.D.), Caltech | 分布式存储、高可用系统；强相关 | [CaltechTHESIS /1834/](https://thesis.caltech.edu/1834/) |
| 2001 | Chenggong Charles Fan | *Fault-tolerant cluster of networking elements* | Dissertation (Ph.D.), Caltech | 容错集群、网络系统；相关 | [CaltechTHESIS /3121/](https://thesis.library.caltech.edu/3121/) |
| 2003 | Massimo Franceschetti | *Wireless Networks, from Collective Behavior to the Physics of Propagation* | Dissertation (Ph.D.), Caltech | 网络系统/无线网络；边界相关，非安全专论 | [CaltechTHESIS /1887/](https://thesis.caltech.edu/1887/) |
| 2006 | Tang Ao (Kevin) | *Heterogeneous Congestion Control Protocols* | Dissertation (Ph.D.), Caltech | 网络协议；边界相关，非安全专论 | [CaltechTHESIS /2011/](https://thesis.caltech.edu/2011/) |
| 2006 | Jiantao Wang | *Internet Congestion Control* | Dissertation (Ph.D.), Caltech | 互联网协议/网络系统；边界相关 | [CaltechTHESIS /4530/](https://thesis.caltech.edu/4530/) |
| 2007 | Mortada Mehyar | *Distributed Averaging and Efficient File Sharing on Peer-to-Peer Networks* | Dissertation (Ph.D.), Caltech | **P2P/文件分享；最高相关** | [CaltechTHESIS /104/](https://thesis.caltech.edu/104/) |
| 2007 | Vijay Gupta | *Distributed Estimation and Control in Networked Systems* | Dissertation (Ph.D.), Caltech | 分布式网络系统；边界相关 | [CaltechTHESIS /3157/](https://thesis.caltech.edu/3157/) |
| 2008 | Edwin Soedarmadji | *Generalized Network Routing Metrics and Algorithms* | Dissertation (Ph.D.), Caltech | 网络路由；边界相关 | [CaltechTHESIS /2313/](https://thesis.caltech.edu/2313/) |

### 排除

- Peter Carlin, *Distributed linear algebra on networks of workstations*（1994，`/6873/`）官方目录标为 **Master's thesis**，不计博士。
- Cristian Țăpuș 的 *Kernel Level Distributed Inter-Process Communication System (KDIPC)*（2004，`/3290/`）标为 **Master's thesis**；其 2006 *Distributed Speculations*（`/2402/`）才是 Dissertation (Ph.D.)。

## Oxford ORA

本轮未找到可安全升级为 1990–2008 博士记录的 ORA 元数据。已直接核验的官方 ORA 安全/P2P入口均超出窗口：A. Aktypi（2023，*Adding security and privacy guarantees in structured peer-to-peer networks*，UUID `092a1fed-a0d9-438e-b75b-c1bc5d7ffdf6`）和 T. Deshprabhu（2024，*Identification and mitigation of attacks in trust-based distributed communication networks*，UUID `34e2cd66-d405-48fd-aa39-f9fa36c2470e`）。这不能证明 Oxford 1990–2008 为空；仍需 ORA collection/OAI 或院系历史索引枚举。

## 结论

最值得加入主文件的新增记录是 **Mehyar 2007（P2P）**、**Xu 1999（分布式存储）**、**Fan 2001（容错网络集群）**。其余 Caltech 条目应作为“网络/分布式边界相关”保留，不能误写为密码学或隐私博士论文。