# Justin Frankel / Gnutella 复核

## 身份与年代

[Justin Frankel 资料](https://en.m.wikipedia.org/wiki/Justin_Frankel)记录其 1978 年出生于美国亚利桑那 Sedona，是 Winamp、Gnutella、SHOUTcast 和 REAPER 的作者。资料还记载：2000-03-14，他与 Nullsoft 同事 Tom Pepper 发布 Gnutella；两人使用 Nullsoft 公司 Web 服务器发布，未获得 AOL 事先授权。

这确认 Frankel 是 Gnutella 的主要作者，而不只是 Pepper 的共同项目成员。其早期 Winamp/SHOUTcast 经验也说明他在 2000 年前已经有 Windows 桌面/网络软件开发经历。

## 代码证据

Gnutella/Winamp 2000 年原始源码本轮仍未取得。柏林洪堡大学历史页面 [Gnutella Einleitung](https://openwgt.informatik.hu-berlin.de/Gnutella_Einleitung) 的旧文档明确记载：Frankel 原本计划开源，但 AOL 将 Gnutella 页面撤下，因此源代码未公开；早期协议细节主要依靠 reverse engineering 和 IRC 中匿名用户的说明。该页面还谨慎写道，匿名 IRC 用户“被认为可能是 Frankel”，不能当作已证身份。当前可归属的公开 C++ 仓库是 Frankel 后来的 NINJAM/WDL 生态代理样本：496 个 C/C++ 文件、270,380 行。

统计结果：

- 4 空格：96.2%；tab：3.8%
- `if (x)`：97.4%
- Allman：51.4%
- `BOOL bFoo`：15；`bool fFoo`：64
- `NULL`：9,876；`nullptr`：0
- 指针类型侧：14.7%；变量侧：85.3%
- C 前缀类名：14
- `m_`：60/千行

这与 Bitcoin v0.1 在 4 空格、`if (x)`、Allman、NULL、`f` 布尔方向上局部接近，但指针绑定和类命名不匹配。样本是后期共同项目，**不能直接作为 2000 年 Frankel 个人代码指纹**。

## 画像对照

| 维度 | 结果 | 判断 |
|---|---|---|
| P2P 经验 | Gnutella 主要作者，2000 年 | 强匹配 |
| Windows 软件 | Winamp/SHOUTcast，后续 REAPER | 强匹配 |
| C++ | 后期 NINJAM/WDL 为 C++；2000 年工具链未直接核实 | 部分匹配 |
| 生年 | 1978 | 画像上沿，部分匹配 |
| 地点 | 美国亚利桑那；后期旧金山/美国活动 | 美洲匹配，但 UTC-5 不确定 |
| 低曝光 | 早期技术圈知名，后期公开度较高 | 弱匹配 |
| 代码指纹 | 原始 Gnutella 未取得，后期代理局部接近 | 不足 |
| 文字指纹 | 没有合适的 2000 年个人长文本 corpus | 无法比较 |

## 结论

Frankel 是比 Tom Pepper 更明确的 Gnutella 核心作者，并且 Windows 软件背景很强；但是 1978 年、Arizona/西海岸方向、较高公开度和缺少原始源码，使他不能成为 Bitcoin 代码指纹的强候选。其 NINJAM/WDL 样本只能作为局部风格参考。