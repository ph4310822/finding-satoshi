# Berkeley TechRpts 扉页继续审计：严格 `@phdthesis` 去重

窗口：1990–2008；主题：安全、隐私、分布式、P2P/overlay、网络安全及直接邻接。仅接受 Berkeley 官方年度 Ph.D. 目录 + TechRpts 官方页面 BibTeX 明确 `@phdthesis`，并按主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 的完整作者+完整题名去重。

## 去重后可回传主文件的 15 条

| 年份 | 作者 | 完整题名 | 方向 | 年度目录 | 官方扉页 |
|---:|---|---|---|---|---|
| 1994 | Han-gyu Kim | *Intelligent Cooperation and Communication for Integration of Distributed Computing Systems* | 分布式计算系统、协作通信 | [1994](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1994.html) | [8427](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1994/8427.html) |
| 1998 | Douglas P. Ghormley | *Efficient, Protected Extension of Commodity Operating Systems* | 受保护操作系统扩展、系统安全 | [1998](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html) | [8063](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1998/8063.html) |
| 1998 | Keith B. Vanderveen | *Distributed Resource Location Using Approximate Inference* | 分布式资源定位/查找 | [1998](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/1998.html) | [8051](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1998/8051.html) |
| 2000 | David A. Wagner | *Static Analysis and Computer Security: New Techniques for Software Assurance* | 软件安全、静态分析 | [2000](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html) | [8097](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2000/8097.html) |
| 2000 | Brian D. Whetten | *Reliable Multicast Congestion Control and Tree Based Reliable Multicast* | 可靠组播、网络协议 | [2000](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html) | [8100](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2000/8100.html) |
| 2000 | Yatin D. Chawathe | *Scattercast: An Architecture for Internet Broadcast Distribution as an Infrastructure Service* | Internet 分发、组播/overlay | [2000](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2000.html) | [8142](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2000/8142.html) |
| 2001 | Johnathan M. Reason | *End-to-End Confidentiality for Continuous-Media Applications in Wireless Systems* | 端到端机密性、无线安全 | [2001](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2001.html) | [8129](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2001/8129.html) |
| 2003 | Aaron B. Brown | *A Recovery-Oriented Approach to Dependable Services: Repairing Past Errors with System-Wide Undo* | 可靠服务、系统恢复 | [2003](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html) | [5300](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/5300.html) |
| 2003 | Yan Chen | *Towards a Scalable, Adaptive and Network-aware Content Distribution Network* | 内容分发、可扩展网络服务 | [2003](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2003.html) | [6362](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2003/6362.html) |
| 2004 | Ben Y. Zhao | *Decentralized Object Location and Routing: A New Networking Paradigm* | 去中心化对象定位、P2P/overlay | [2004](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html) | [8245](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2004/8245.html) |
| 2004 | Hao Chen | *Lightweight Model Checking for Improving Software Security* | 软件安全、模型检测 | [2004](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2004.html) | [8347](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2004/8347.html) |
| 2005 | Shelly Q. Zhuang | *Towards Robust Overlay Networks* | overlay 网络鲁棒性 | [2005](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2005.html) | [8341](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/8341.html) |
| 2006 | Umesh Shankar | *Bridging the Gap Between People and Policies in Security and Privacy* | 安全与隐私策略 | [2006](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html) | [EECS-2006-191](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-191.html) |
| 2006 | Hakim Weatherspoon | *Design and Evaluation of Distributed Wide-Area On-line Archival Storage Systems* | 分布式广域存储 | [2006](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2006.html) | [EECS-2006-130](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-130.html) |
| 2007 | Byung-Gon Chun | *Mechanisms to Tolerate Misbehavior in Replicated Systems* | 复制系统、恶意行为容忍 | [2007](https://www2.eecs.berkeley.edu/Pubs/Dissertations/Years/2007.html) | [EECS-2007-103](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/EECS-2007-103.html) |

## 严格核验

对上述 15 个官方页面逐页检查，均包含 `@phdthesis` BibTeX。主文件全文字符串去重显示：这 15 个完整题名均未出现；`P4P`（Yitao Duan）与 `Robust Reputations for Peer-to-peer Markets`（Jonathan David Traupman）再次命中但已在主文件，故不重复返回。TechRpts URL 本身不作为博士依据，年度 Ph.D. 目录归属 + `@phdthesis` 才是闭合证据。

这些记录只证明博士论文和研究主题，不证明与 Bitcoin、Satoshi 或任何身份的关系。
