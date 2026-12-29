# Oxford ORA 2008 ad hoc authentication 与历史安全记录：续核结果

## 严格口径

仅纳入 1990–2008（含）且同一 Oxford ORA 对象页同时能够核对：作者、完整题名、年份，以及 `PhD thesis` / `Type of award: DPhil` / `Level of award: Doctoral`。随后与主文件 `bitcoin-prehistory-findings/current-findings-and-conclusions.md` 及工作区报告按作者+完整题名+年份/ORA UUID 去重。期刊文章、会议项、缺博士字段、超出年份窗口均不升级。

## 直接核验：ad hoc authentication

- [Authenticating ad hoc networks by comparison of short digests](https://ora.ox.ac.uk/objects/uuid:3e19d041-77a8-42de-a2d0-f464a6166b75)
- ORA 页面字段：`citation_author=Nguyen, L`、`citation_author=Roscoe, A`；`citation_title=Authenticating ad hoc networks by comparison of short digests`；`citation_date=2008`。
- 同页的 `Type of work` 是 **Journal article**，并列出 *Information and Computation* 期刊、volume 206、issue 2–4；不是 thesis，页面没有可用于本口径的 `PhD thesis` / `Type of award: DPhil` / `Level of award: Doctoral` 组合。
- 结论：方向高度相关（人机短摘要比较、无 PKI/共享秘密/可信第三方的认证协议），但这是 2008 期刊文章，不是可纳入的 Oxford DPhil/Doctoral 记录；不新增、不写入主表。
- Oxford Computer Science 的[对应出版物页](https://www.cs.ox.ac.uk/publications/publication581-abstract.html)与 ORA 对象页一致，不能替代博士学位证据。

## 其他历史安全命中

- [Practical security solutions for serial data bus networks](https://ora.ox.ac.uk/objects/uuid:c9144c13-7680-4f3d-ad01-fe7352e4ce28)：同页确有 `PhD thesis`、`DPhil`、`Doctoral`，但 `citation_date=2022`，超出 1990–2008 窗口，排除。
- [Securing web services for deployment in health grids](https://ora.ox.ac.uk/objects/uuid:a3512de2-be6d-4afb-95d1-06416afb678f)：2006，但同页 `Type of work=Journal article`，不是博士记录，排除。
- [Towards secure Grid-enabled healthcare](https://ora.ox.ac.uk/objects/uuid:4303f5a5-851b-4d0a-88a5-ac870e0d5518)：2005，同页为文章型记录，未闭合博士字段，排除。
- [Research directions for trust and security in human-centric computing](https://ora.ox.ac.uk/objects/uuid:386440f1-d98c-4758-a0bf-079723816a58)：2004，同页为研究方向/文章型记录，未闭合博士字段，排除。

## 去重结论

本轮针对“Oxford ORA 2008 ad hoc authentication 及其他历史安全记录”严格新增 **0 条**。`Authenticating ad hoc networks by comparison of short digests` 是高相关但非博士对象；其余历史安全命中要么是文章、要么超出窗口，或缺少同页 DPhil/Doctoral 字段。主文件不修改；返回结果为 **空白（严格新增 0）**，但这不是 Oxford 1990–2008 全库穷尽证明。
