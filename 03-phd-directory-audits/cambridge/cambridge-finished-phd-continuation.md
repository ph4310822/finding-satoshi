# Cambridge finished-PhD 官方目录继续核查（1990–2008）

## 收尾摘要：明确新增与空白

- **明确新增：73 条**。这些条目同时满足：官方目录存在完整 `author`、`title`、`submitted` 字段；`submitted` 年份在 1990–2008；题名直接涉及系统、网络、分布式、软件、密码学或紧邻基础设施；并且按规范化作者+题名与主文件全文去重后未出现。
- **最直接的新增方向**：分布式/网络（如 *Distributed proximity query processing*、*Practical network coding for wireless mesh networks*、*A distributed compilation system*）、系统/软件（如 *A cluster storage system for modern virtual machines*、*Extensible virtual machines*、*Devices in a multi-service operating system*）、安全/密码（如 *Security evaluation at design time for cryptographic hardware*、*Security protocol design by composition*、*Cryptographic protocols for distributed systems*）。
- **明确空白**：本次目录核查没有发现可在 Cambridge 官方目录字段中直接证明“Bitcoin”“P2P 实现归属”或特定作者身份关联的记录；也没有把仅有宽泛 `system`/`network` 字样的自然语言、图形学、显示、一般编程语言题名硬列为新增。目录证据仍只证明博士目录中的作者、题名和提交日期。
- **重复/排除结论**：主文件已有的 Cambridge 条目、姓名或题名纠正、以及无法直接落入目标主题的宽泛候选均不计入 73 条。已有报告曾出现的“无新增”或其他计数与本次逐条主文件全文去重结果不一致时，以本报告的逐条核对为准。

## 方法与范围

- 官方目录：[University of Cambridge Computer Laboratory — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)。目录表逐行解析 `author`、`title`、`submitted/approved`；本报告只使用提交日期（`submitted`）的年份，不把 approved 日期另算为完成记录。
- 本次从官方 HTML 表解析出 **374** 条 `submitted` 年份落在 1990–2008（含）的记录；先做 HTML 实体解码、大小写折叠、连续空白归一化，再以规范化 `author + title` 与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及已有 Cambridge 报告全文核对。
- 下表是本次仍未在主文件/已有报告全文发现同一作者+题名组合、且题名对系统、网络、分布式、软件或密码学具有直接相关性的增量。官方题名大小写、拼写和标点按页面保留。
- **新增条目数量：73 条**（不是沿用已有报告中的计数；这是本文件逐条统计的表格行数）。按 `submitted` 年份计数：1990（4）、1991（4）、1992（4）、1993（3）、1994（5）、1995（3）、1996（3）、1997（2）、1998（4）、1999（3）、2000（5）、2001（5）、2002（3）、2003（1）、2004（5）、2005（5）、2006（2）、2007（7）、2008（5）。
- **字段证据 URL：** 表中每条记录的 `author`、`title`、`submitted` 三字段均来自同一官方页面 [Cambridge finished-PhD index](https://www.cl.cam.ac.uk/lists/phd/)，因此每一行“官方来源”链接都是该字段证据 URL；未把搜索摘要、DBLP 或二手报告当作字段证据。
- **严格去重结果：** 73 条均未在 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 主文件全文找到规范化的同作者+同题名组合；同时也未在既有 Cambridge 报告全文中找到该组合。已在主文件出现或仅属题名/姓名纠错的记录不计入 73 条。已有报告的“无新增”或其他计数不作为依据。
- 证据等级：B（Cambridge 官方 finished-PhD 目录三字段），不是逐本论文扉页或全文证据。目录不证明作者身份、Bitcoin/P2P 实现经历或其他传记事实。

## 去重后仍未记录的高相关记录

| submitted | author | title | 题名层面的相关性 | 官方来源 |
|---|---|---|---|---|
| 2008-09-26 | Jonathan Davies | *Programming networks of vehicles* | 网络/分布式移动节点编程 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2008-09-26 | David Cottingham | *Vehicular wireless communication* | 无线网络通信 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2008-08-04 | Evangelia Kalyvianaki | *Resource provisioning for virtualized server applications* | 虚拟化服务器与资源配置 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2008-07-08 | Salman Taherian | *State-based Publish/Subscribe for Sensor Systems* | 发布/订阅、传感器系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2008-01-14 | Yu-En Lu | *Distributed proximity query processing* | 分布式查询处理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-12-21 | Lauri Pesonen | *A capability-based access control architecture for multi-domain publish/subscribe systems* | 能力访问控制、分布式发布/订阅 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-11-22 | Wenjun Hu | *A tale of two prototypes: Practical network coding for wireless mesh networks* | 网络编码、无线 Mesh 网络 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-08-01 | Pan Hui | *People are the network: Experimental design and evaluation of social based forwarding algorithms* | 移动/机会网络转发算法 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-05-30 | Ian Caulfield | *Complexity-effective superscalar embedded processors using instruction-level distributed processing* | 嵌入式系统、分布式处理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-05-17 | Doug Santry | *A cluster storage system for modern virtual machines* | 集群存储、虚拟机系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-02-19 | Timothy Moreton | *A wide-area file system for migrating virtual machines* | 广域文件系统、虚拟机迁移 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2007-01-01 | Manuel Costa | *End-to-end containment of Internet worm epidemics* | Internet 网络安全/蠕虫防御 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2006-09-27 | Eiko Yoneki | *ECCO: data centric asynchronous communication* | 异步通信、分布式数据系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2006-04-25 | Anil Madhavapeddy | *Creating high-performance statically type-safe network applications* | 网络应用与软件系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-12-22 | Hui-Yun Li | *Security evaluation at design time for cryptographic hardware* | 密码硬件安全评估 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-12-16 | Andrew Warfield | *Virtual devices for virtual machines* | 虚拟设备、虚拟机系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-09-30 | Piotr Zielinski | *Minimizing latency of agreement protocols* | 分布式一致/协议延迟 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-08-01 | David Spence | *Location based code placement in distributed systems* | 分布式系统中的代码部署 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2005-06-15 | Marco Palomino-Zuniga | *Distributed creation and maintenance of web content indices* | 分布式 Web 索引 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-12-22 | Hyun Jin Choi | *Security protocol design by composition* | 安全协议设计 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-11-11 | David Eyers | *Active privilege management for distributed access control systems* | 分布式访问控制 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-07-01 | Steven McKellar | *An extension to the OSI model of network management for large-scale collaborative performance measurement* | 大规模网络管理与测量 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-02-28 | Brian Shand | *Trust for resource control: self-enforcing automatic rational contracts between computers* | 计算机间资源控制、信任协议 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2004-01-30 | Michael Bond | *Understanding security APIs* | 软件安全 API | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2003-08-04 | Timothy Granger | *Reconfigurable wavelengh-switched optical networks for the internet core* | Internet 核心光网络（官方页面拼写 `wavelengh` 原样保留） | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2002-12-31 | James Hall | *Multi-layer network monitoring and analysis* | 网络监测与分析 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2002-09-30 | Walt Yao | *Trust management for widely distributed systems* | 广域分布式系统信任管理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2002-01-28 | Austin N Donnelly | *Resource control in network elements* | 网络资源控制 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2001-11-01 | Richard M Mortier | *Internet traffic engineering* | Internet 流量工程 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2001-05-15 | Andrew W Moore | *Measurement-based management of network resources* | 网络资源管理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2001-04-01 | Timothy L Harris | *Extensible virtual machines* | 虚拟机软件系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2001-03-09 | Asis Unyapoth | *Nomadic pi-calculi: expressing and verifying communication infrastructure for mobile computation* | 移动计算通信基础设施、形式验证 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2001-03-05 | Stephen O Childs | *Disk quality of service in a general purpose operating system* | 操作系统、磁盘 QoS | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2000-12-21 | Rebecca Isaacs | *Dynamic provisioning of resource-assured and programmable virtual private networks* | 可编程 VPN、网络资源配置 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2000-08-08 | Radina Stefanova | *Power in radio networks* | 无线电网络 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2000-05-01 | Yolanta Beresnevichiene | *A role and context based security model* | 软件安全模型 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2000-03-31 | Kan Zhang | *On Secure Information Flow in Computer Systems* | 计算机系统信息流安全 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 2000-01-01 | Shaw Chuang | *Security management in ATM networks* | ATM 网络安全管理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1999-11-01 | Che-Hao (Albert) Chang | *Reasoning about security protocols* | 安全协议推理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1999-09-01 | Hendrik J Bos | *Elastic network control* | 网络控制 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1999-06-01 | Geraint Price | *The interaction between fault tolerance and security* | 容错与安全交互 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1998-12-01 | Richard J Bradbury | *Architectures for the control of home area networks* | 家庭网络架构 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1998-06-01 | John B P Naylon | *A wireless ATM local area network* | 无线局域网 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1998-04-01 | Giles J Nelson | *Context-aware and location systems* | 上下文/位置感知系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1998-01-01 | M Jennifer Li Kam Wa | *A measurement-based approach to flow control in ATM networks* | ATM 网络流控 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1997-09-01 | Stefan G Hild | *Managing mobile connections* | 移动连接管理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1997-08-01 | Xiaobao Chen | *An end-to-end communication support architecture for multi-service applications* | 端到端通信架构 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1996-10-01 | Steven L Pope | *Application support for mobile computing* | 移动计算软件支持 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1996-07-05 | Paul Barham | *Devices in a multi-service operating system* | 多服务操作系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1996-01-01 | William S Harbison | *Trusting in computer systems* | 计算机系统信任 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1995-09-01 | Noha Adly | *Management of replicated data in large scale systems* | 大规模系统复制数据管理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1995-05-01 | Simon Andr Crosby | *Performance management in ATM networks* | ATM 网络性能管理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1995-04-01 | Timothy Roscoe | *The structure of a multi-service operating system* | 多服务操作系统结构 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1994-12-01 | Ross J Anderson | *Robust computer security* | 计算机安全 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1994-09-01 | Feng Huang | *Restructuring virtual memory to support distributed computing environments* | 分布式计算环境、虚拟内存 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1994-08-01 | Subir Kumar Biswas | *Handling Realtime Traffic In Mobile Networks* | 移动网络实时流量 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1994-04-01 | Narm Hee Lee | *Routing in high speed integrated services networks* | 高速网络路由 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1994-01-01 | Eoin Andrew Hyden | *Operating System Support For Quality Of Service* | 操作系统 QoS | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1993-12-01 | Simon R Kelley | *Congestion control for unreserved traffic in ATM networks* | 网络拥塞控制 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1993-10-01 | Steven M G Freeman | *An architecture for distributed user interfaces* | 分布式用户界面 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1993-08-01 | Guanxing Li | *Supporting distributed realtime computing* | 分布式实时计算 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1992-07-01 | T Mark A Lomas | *Aspects of Computer Network Security* | 计算机网络安全 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1992-04-28 | Ian Benson | *Reasoning About Contingent Events In Distributed Systems* | 分布式系统推理 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1992-04-01 | Xiao Qian Chen | *Congestion control and routing in integrated broadband networks* | 网络拥塞控制与路由 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1992-01-01 | Chu Suan Ang | *Continuous media in fast networks* | 高速网络/连续媒体 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1991-10-01 | Stephen M V Hailes | *The Design And Implementation Of Troy, A Distributed Object-Based Language* | 分布式对象语言与实现 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1991-10-01 | Timothy F Wiegand | *A parallel architecture for storage and retrieval of spatial data* | 并行存储与检索 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1991-09-01 | Michael Joseph Dixon | *System support for multi-service traffic* | 系统/网络流量支持 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1991-01-01 | Cosmos Nicolaou | *A Distributed Architecture for Multimedia Communication Systems* | 分布式多媒体通信系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1990-11-01 | Mian Wei | *A distributed compilation system* | 分布式编译系统 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1990-10-01 | Raphael Yahalom | *Managing the order of transactions in widely-distruted data systems* | 分布式数据事务（官方页面 `distruted` 拼写原样保留） | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1990-08-01 | Karen L Wrench | *A distributed and-or parallel Prolog network* | 分布式/并行软件网络 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |
| 1990-05-01 | Li Gong | *Cryptographic protocols for distributed systems* | 分布式系统密码协议 | [目录](https://www.cl.cam.ac.uk/lists/phd/) |

## 候选排除、重复与边界

1. **重复而不新增**：Andy Ozment（*Vulnerability discovery & software security*）、David B Stewart（*Quality of service for storage systems*）、Sergei Skorobogatov（*Semi-invasive attacks - a new approach to hardware security analysis*）以及已有主文件 Cambridge 各节中的 Tyler Moore、Jolyon Clulow、Steven Murdoch、David Dimmock、R. Chowdhury、David Yan、L. Dragovic、Jacques Fournier、Eng Keong Lua、Russ Ross、Magnus Myreen、David Turner、Arnab Banerjee、Gareth Stoyle、Alexander Ho、James Roy Bulpin、Michael R Warner、Paul W Jardetzky、Timothy D Wilson、Peter W Dickman 等，均按规范化作者+题名排除，不重复计数。
2. **题名过宽或非目标领域**：例如 *A text representation language for contextual and distributional processing*、*Expressive Power of Graph Languages*、自然语言处理/机器翻译题目、显示/图像/用户界面题目、一般编程语言题目、*A study of objects*、*Software visualization in Prolog*、*The development of an uncertain reasoning system* 等，虽可能含有 `system`、`network` 或 `language` 字样，但题名不能直接证明目标系统/网络/分布式/软件基础设施或密码学，排除。
3. **边界候选**：*Power in radio networks*、*Context-aware and location systems*、*Operating System Support For Quality Of Service*、*Robust computer security*、*Trusting in computer systems* 等已列入上表作为邻接候选；它们相关性来自题名，不能据此外推具体实现、协议或应用。
4. **关于“无新增”判断**：已有报告曾宣称本轮 Cambridge 无新增，但对官方目录 1990–2008 全部 374 条记录逐行复核后，发现上述大量作者+题名组合既未出现在主文件全文，也未出现在已有 Cambridge 报告全文。因此结论不是“无新增”，而是存在一批目录级新增；本文件不修改主文件。
