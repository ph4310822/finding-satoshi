# Oxford ORA：Roscoe/Kleiner《Modelling unbounded parallel sessions》严格核验

## 判定

**不属于可纳入的 PhD/DPhil 记录。** 该条目确实是 2006 年、主题高度相关的 Oxford 官方记录，但 ORA 官方对象页将其类型明确显示为 **`Record`**，而不是 `PhD thesis`、`DPhil thesis` 或任何博士学位记录；页面也没有 `Type of award: DPhil`、`Level of award: Doctoral` 等学位字段。因此，在“严格官方字段”口径下只能保留为排除项，不能升级为 Oxford 博士/DPhil 候选。

## ORA 对象页官方字段

- **对象页**：[ORA UUID 2e65756e-9d4f-4945-9bc5-c9c654ad440e](https://ora.ox.ac.uk/objects/uuid:2e65756e-9d4f-4945-9bc5-c9c654ad440e)
- `citation_title`: `Modelling unbounded parallel sessions of security protocols in CSP`
- `citation_author`: `Roscoe, A`; `Kleiner, E`
- `citation_date`: `2006`
- 页面 header 的 **Type of work**: `Record`
- `Bibliographic Details` 中仅出现 `Publication date: 2006-01-01`
- `Item Description`: UUID `uuid:2e65756e-9d4f-4945-9bc5-c9c654ad440e`；local pid `cs:907`
- 未出现：`PhD thesis`、`DPhil`、`Type of award`、`Level of award`、`Doctoral`、学位授予字段。

这与真正可纳入的 ORA 博士记录所需的官方字段组合不同，不能以作者、年份或主题推断学位类型。

## 官方交叉核验

Oxford Computer Science 的官方 publication 页面将该项目列为 Department publication，作者显示为 `A. W. Roscoe and E. Kleiner`，年份为 `2006`，并提供论文 PDF；页面不是博士论文目录，也没有博士学位字段：[Oxford CS publication 907](http://www.cs.ox.ac.uk/publications/publication907-abstract.html)。作者个人 publication PDF 入口也对应同一论文：[Roscoe publication PDF](https://www.cs.ox.ac.uk/people/bill.roscoe/publications/114.pdf)。这些页面支持“论文/出版物存在”，但不能支持“PhD/DPhil”。

## 时间窗口与严格去重

- **窗口**：2006 在 1990–2008（含端点）内；但时间合格不等于学位类型合格。
- **去重键**：作者规范化为 `Roscoe, A + Kleiner, E`，题名规范化为 `Modelling unbounded parallel sessions of security protocols in CSP`，年份 `2006`，ORA UUID `2e65756e-9d4f-4945-9bc5-c9c654ad440e`。
- 已检索当前主汇总 `bitcoin-prehistory-findings/current-findings-and-conclusions.md`：未发现该题名、该 UUID、`Kleiner` 或该 Roscoe 组合，因此它不是主文件中的重复博士条目；但应记录在“核验过、严格排除”清单，而不是作为新博士记录计入。
- 既有工作文件 `oxford-ora-new-round.md` 第 36 行已经把此条标为“方向高度相关、ORA 未直接显示 DPhil/PhD 学位字段、按严格口径暂不升级”；本报告补充了对象页的精确字段核验并确认该结论。

## 最终归类

| 条目 | 窗口 | 官方类型/学位字段 | 严格结论 | 去重状态 |
|---|---:|---|---|---|
| Roscoe, A; Kleiner, E (2006), *Modelling unbounded parallel sessions of security protocols in CSP* | 是 | ORA `Record`；无 PhD/DPhil/Doctoral award 字段 | **排除，不计入 PhD/DPhil** | 不是主文件重复；保留为已核验排除项 |
