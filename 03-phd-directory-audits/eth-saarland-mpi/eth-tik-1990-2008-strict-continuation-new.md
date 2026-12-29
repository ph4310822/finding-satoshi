# ETH Zürich TIK Research Collection 1990–2008：严格博士字段续审与主文件去重

## 口径

继续检查 ETH TIK 官方 publication database 的历史 `PhD Thesis` 记录，时间窗为 1990–2008（含）。仅保留官方记录直接闭合的完整作者、完整题名、年份和 `PhD Thesis` 博士字段，且题目属于安全、隐私、分布式系统、P2P、网络/协议系统或直接系统邻接。随后与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 全文按规范化作者 + 完整题名去重；不因普通论文、硕士论文、项目关联或题名关键词不足而升级。

## 去重后新增（3 条）

| 年份 | 作者 | 官方完整题名 | 官方博士字段/方向 | 官方 ETH TIK 记录 |
|---:|---|---|---|---|
| 1995 | **Thomas Plagemann** | *A Framework for Dynamic Protocol Configuration* | TIK 记录直接标为 `PhD Thesis`，年份 January 1995；协议配置、网络/分布式通信系统 | [ETH TIK publication 514](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=514) |
| 1995 | **Thomas Siegrist** | *Transparent Fault-Tolerance for Process Control Systems* | TIK 记录直接标为 `PhD Thesis`，年份 January 1995；容错控制系统、可靠分布式系统邻接 | [ETH TIK publication 520](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=520) |
| 2007 | **Pascal Kurtansky** | *Prepaid Charging for IP Services* | TIK 记录直接标为 `PhD Thesis`，年份 November 2007；IP 网络服务、计费/网络系统 | [ETH TIK publication 3009](https://tik-db.ee.ethz.ch/db/public/tik/?db=publications&form=report_single_publication&publication_id=3009) |

上述三组“作者 + 完整题名”均未在主文件全文命中，故按本轮严格去重规则返回。它们属于网络/协议、容错分布式系统和 IP 服务系统邻接记录；不将其夸大为密码学、匿名通信或 P2P 专论，也不据此推断任何身份关联。

## 已有或排除

- ETH TIK 2006–2008 的 Jan Gerke、Thomas Moscibroda、Thomas Dübendorfer、Arno Wagner、Ralph Keller、David Hausheer、Stefan Schmid、Georgios Parissidis、Keno Albrecht、Rainer Baumann、Germano Caronni、Jan Mischke、Fabian Kuhn、Thomas Haas、Vincent Lenders 等已在主文件或既有 ETH 报告中，未重复返回。
- 1997–2008 的其他 TIK 博士记录若为语音、硬件、演化算法等，与目标主题不直接相关，本轮不纳入。
- 本报告是增量审计，不修改主文件；若后续要求整合，再将三条写入主文件并保留官方记录 URL。

## 结论

**严格新增：3 条（ETH TIK 3；Saarland/MPI-INF 本轮未复核）。**
