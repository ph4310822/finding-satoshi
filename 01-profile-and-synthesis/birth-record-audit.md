# 生年来源审计：一处同名撞人 + 系统性"维基单源"问题

短名单 v2 的生年列有多处标 **[V]**，但那些 [V] 实际只表示"本轮打开了某个页面"，不等于"有一手出生记录"。本轮把短名单里用到的 Wikimedia 实体逐个回查，发现**一处必须更正的硬伤**，以及一批**只能算维基单源**的出生年。

## 1. 必须更正：Kevin Hearn 的 1969-07-03 / Grimsby 是**另一个同名的人**

短名单 Tier A 第 2 行写：

> **1969-07-03（二手，待独立核实）** … 加拿大安大略（Grimsby/温莎，UTC-5）[V]

本轮证据链：

1. `kevin-hearn-verification.md` 引用的 [Wikidata Q3492567](https://www.wikidata.org/wiki/Q3492567) 实体的 `P569`（出生日期）= **1969-07-03**，`P19`（出生地）= **Q424901**。
2. `Q424901` 的英文标签是 **Grimsby**，描述 **"town in Niagara Region, Ontario, Canada"** —— 这正是短名单里 "Grimsby" 的来源。
3. 但该实体的其余字段明确指向一位**音乐人**：`P106` = 歌手（Q177220）+ 吉他手（Q753110）、`P463` = **Barenaked Ladies 成员**（Q6396476）、`P345` = IMDb `nm0372498`、`P1953` = Discogs 艺人 778047、`P434` = MusicBrainz 艺人 ID、`P18` = `KevinHearn2.jpg`、`P69` = 两所音乐学院。
4. 对应英文维基条目 `Kevin Hearn` 的短描述直接写 **"Canadian musician (born 1969)"**，`birth_date = {{birth date and age|1969|7|3}}`。
5. 该 `P569` 的唯一参考是 `P143`（**imported from English Wikipedia**，Q328）—— 即维基百科自述，没有独立出生记录。

**结论：WinMX/Frontcode/Tixati 的 Kevin Hearn 没有任何维基条目。短名单里的 1969-07-03 和 Grimsby 来自 Barenaked Ladies 的吉他手 Kevin Hearn，属同名撞人，必须从 Hearn 的档案里撤掉。**

连带影响：

- **Hearn 的"世代"硬门槛（生于约 1965–1978）从"✓（二手）"降为完全未核**；
- 短名单 §0 硬门槛 4 对 Hearn 的判定、Tier A 第 2 行的生年/出生地两列都要改；
- 他的"加拿大安大略"归属**仍然成立，但依据不是 Wikidata**，而是别的证据：英文维基 `WinMX` 条目写 2000 年由 Kevin Hearn（Frontcode Technologies 总裁）在 **Windsor, Ontario** 编写；WinMX 2.6 `license.txt` 规定适用 **Ontario** 省法律；加拿大联邦公司登记显示 Tixati Software Inc.（2009-06-28 成立，注册地 Toronto）董事与 >75% 控股人为 Kevin Hearn。→ **UTC-5 保底成立**，这一条不受影响。

## 2. 系统性：多处出生年只能算"维基单源"

逐条回查英文维基条目正文的 `birth_date` 与其首段引用：

| 候选 | 短名单口径 | 维基实际写法 | 首段引用数 | 审计结论 |
|---|---|---:|---:|---|
| **Kevin Hearn** | 1969-07-03 [V] | 1969-07-03 | 1 | **撞人，作废**（见上） |
| **Tom Pepper** | 1975-08-24 [V] | `born August 24, 1975, in Des Moines, Iowa` | 条目 **References 段为空** | 维基单源、无脚注 → 不可作硬门槛判据（与上一轮 `p2p-code-audit-round1.md` 的"C 级"判断一致） |
| **Ludvig Strigeus** | 1981-01-15 [V] | 1981-01-15 | **0** | 维基单源、首段无引用 → 只能当线索（所幸他是被排除项，不改变结论） |
| **Justin Frankel** | 1978 [V] | `{{Birth year and age\|1978}}` | 1 | 仅年份，维基单源 |
| **Zooko Wilcox-O'Hearn** | 1974-05-13 [V] | 1974-05-13 | 1 | 维基单源 |
| **Ian Clarke** | 1977-02-16 [V] | 1977-02-16 | 1 | 维基单源 |
| **Gene Kan** | 1976-09-06 | 1976-09-06（卒 2002-06-29） | 5 | 首段引用较多，是这批里相对最好的 |
| **Jason Rohrer** | 1977-11-14 [V] | 1977-11-14 | **11** | 本批引用最充分；且他是**唯一**同时命中 wxWidgets 的候选，生年可维持较好置信度 |
| **Hal Finney** | 1956 [V] | 条目无 `birth_date` 字段 | 0 | 生年不在该条目正文，来源需另记 |

**这不是说上表都错** —— 是要把证据等级说准：除 Rohrer（引用较足）和 Gene Kan（多引用）外，这批生年基本是**维基单源**，属上一轮自定的 **C 级**，不能算 [V]（一手核实）。

## 3. 对 Tier A 排序的实际影响

1. **Rohrer 地位不变**：生年溯源相对最好，wxWidgets 逐字对上。
2. **Hearn 从"四项硬门槛全中"降为"三项 + 生年未知"**：他的画像优势从此只剩"Ontario UTC-5 + 极低曝光 + WinMX/WPNP 完整 P2P 网络 + Frontcode 公司级 MSVC/MFC 实物"，**世代一项空缺**。WinMX 2000 年发布、Tixati 2009 年本人创办，只能说明他是成年自学者，不能定出生年。
3. **Falco 反超 Hearn 的"生年"这一格**：本轮 `falco-resume-timeline.md` 用三条一手时间线把他的生年收敛到 **≈1970–1971**（自己简历的学历/职业年份 + 本人"35 年编程经验"），虽是推断，但依据是**本人自述文件**而不是维基。
4. **Tom Pepper 的 UTC-6 与 1975 生年都变成维基单源**，他本来就是"源码未发布"的弱候选，排序不宜再靠这两项撑。

## 4. 建议的口径修正（供下一个轮次直接采用）

```text
生年证据分级（新增）：
  甲：政府/机构/图书馆/公司登记等一手记录，或本人 CV/自述文件
  乙：同期媒体报道本人年龄，或本人同期自述
  丙：维基百科/百科单源、无脚注
  丁：同名撞人或来源不明 → 作废

本轮落位：
  Jason Rohrer 1977-11-14   乙（维基引用较足，仍需一手源）
  Vincent Falco ≈1970–1971  乙（本人 2017 简历时间线推断）
  Tom Pepper 1975-08-24     丙（维基无脚注）
  Ludvig Strigeus 1981      丙（维基无脚注）
  Zooko 1974-05-13          丙
  Ian Clarke 1977-02-16     丙
  Justin Frankel 1978       丙（仅年份）
  Kevin Hearn               丁（同名撞人）→ 未核
```

## 5. 引用

- <https://www.wikidata.org/wiki/Q3492567>（**音乐人** Kevin Hearn 实体；P569/P19 来源）
- <https://www.wikidata.org/wiki/Q424901>（Grimsby, Niagara Region, Ontario）
- <https://en.wikipedia.org/wiki/Kevin_Hearn>（短描述 "Canadian musician (born 1969)"）
- <https://en.wikipedia.org/wiki/Tom_Pepper>（Nullsoft 程序员；References 段为空）
- <https://en.wikipedia.org/wiki/WinMX>（2000 年 Windsor, Ontario 编写）
- <https://www.wikidata.org/wiki/Q2322796>（Tom Pepper 实体；P569 参考只有 P143）
- 本地：`kevin-hearn-verification.md`、`p2p-code-audit-round1.md`、`falco-resume-timeline.md`
