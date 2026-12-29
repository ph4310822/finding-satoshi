# Cambridge finished-PhD index：严格目标主题最终去重轮

## 口径

- 官方来源：[Cambridge Department of Computer Science and Technology — List of finished PhD students](https://www.cl.cam.ac.uk/lists/phd/)。使用页面直接给出的 `author`、`title`、`submitted` 字段；年份取 `submitted` 年份。
- 窗口：1990–2008（含）。目标：安全、密码学、访问控制、隐私、分布式系统或 P2P。
- 去重：将作者与题名做大小写折叠、HTML 实体解码、连续空白归一化后，与主文件 [`bitcoin-prehistory-findings/current-findings-and-conclusions.md`](bitcoin-prehistory-findings/current-findings-and-conclusions.md) 全文比对；同时复核已有 Cambridge 轮次报告，避免把“报告已列出但主文件未整合”误当作新发现。

## 结论：严格目标主题无安全新增

Cambridge 1990–2008 目录中，前一轮已筛出的直接相关记录（安全、密码硬件、安全协议、访问控制、分布式信任、蠕虫防御等）均已在主文件正式表中出现。对 `cambridge-finished-phd-continuation.md` 的 73 条候选逐条以作者+题名核对后，仅有以下 2 条仍未在主文件发现；但它们只是系统/通信邻接项，题名不能直接支持安全、密码、访问控制、隐私或 P2P 判断，因此不升级为目标主题新增。

| submitted | author | official title | 判定 | 官方来源 |
|---|---|---|---|---|
| 2001-04-01 | Timothy L Harris | *Extensible virtual machines* | **边界/不纳入**：虚拟机系统软件；题名没有安全、访问控制、隐私、分布式或 P2P 专门指向。 | [Cambridge index#12](https://www.cl.cam.ac.uk/lists/phd/#12) |
| 1997-08-01 | Xiaobao Chen | *An end-to-end communication support architecture for multi-service applications* | **边界/不纳入**：端到端通信架构；可属网络/系统邻接，但题名不足以推出分布式、P2P 或安全主题。 | [Cambridge index#11](https://www.cl.cam.ac.uk/lists/phd/#11) |

## 去重与空白

- 上述 2 条均未在主文件找到规范化的同作者+同题名组合，因此是“未整合目录记录”；但按用户指定的窄主题，应保持为边界候选，不塞入安全/P2P 主表。
- 本轮没有找到可安全新增的 Cambridge 记录，能够仅凭官方 finished-PhD 目录字段直接证明 Bitcoin、P2P 实现归属或特定作者身份关联。
- 证据等级为 B（官方目录字段），只证明作者、题名和提交日期；不证明论文全文内容、密码学深度、实现经历或身份关系。

## 继续补漏复核（全文去重）

再次实时抓取 Cambridge 官方索引并按 `author/title/submitted` 三字段、1990–2008 窗口及安全/密码/信任/分布式/网络协议口径复核；与主文件全文和既有报告规范化去重后，**新增 0，空白**。新增检索到但不纳入窄主题主表的未整合边界项为：Atif Alvi（2008，*Controlling pervasive domains with ontologies and rules*，官方锚点 `#aa396`）和 Sofiane Naci（2008，*Controlling prevasive domains with ontologies and rules*，官方锚点 `#sn307`）。两者均为本体/规则控制题名，不能仅凭目录字段推出安全、密码、信任、分布式或网络协议专题。
