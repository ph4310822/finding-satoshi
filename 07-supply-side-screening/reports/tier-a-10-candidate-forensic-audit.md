# Tier A 10 名净新增候选人一手取证深审报告（Stage 4 + Phase 2 扩展审计）

> **语言 / Language**：中文 | [English](../../en/07-supply-side-screening/reports/tier-a-10-candidate-forensic-audit.md)  
> **审计日期**：2026-12-29  
> **审计对象**：Stage 4 保留的 3 名 Tier A 净新增候选人（Michael J. Wiener、Jeffrey Robert Burstein、Dr. Stuart G. Stubblebine）+ Phase 2 盲区扩容保留的 7 名 Tier A 净新增候选人（Tim Deegan、Robert P. Gallant、Robert J. Lambert、Mike Bond、Joe Hurd、Jason Waddle、Kai Wei），共计 **10 人**  
> **一手存证清单**：[`provenance_manifest_tier_a.json`](../raw/provenance_manifest_tier_a.json) · [`provenance_manifest_tier_a_supp.json`](../raw/provenance_manifest_tier_a_supp.json) · [`tier_a_deep_audit.csv`](../data/tier_a_deep_audit.csv)  
> **抓取脚本**：[`tier_a_forensic_fetch.py`](../scripts/tier_a_forensic_fetch.py) · [`tier_a_supplement_fetch.py`](../scripts/tier_a_supplement_fetch.py)  
> **证据声明**：本报告仅基于公开、合规可核查的学术/论文原件 PDF、公开博客归档、Cypherpunks 归档与开源元数据构建，**绝不构成且绝不暗示对中本聪身份的任何指认**。

---

## 一、核心重大发现（两项颠覆性一手取证突破）

对原 10 名 Tier A 候选人执行与 Tier S 同等规格的一手原件与文风取证后，意外挖出 **2 名具备显著升级价值的极高信号样本**，同时将 6 名样本客观降权/分流：

1. **突破 1 — Jeffrey Robert Burstein（精确生于 `1975` 年，MIT 1998 硕士论文原件 46 页一手实证）**：
   - 下载并精读其 1998 年 5 月 22 日在 **Ronald L. Rivest** 指导下完成的 46 页 MIT EECS M.Eng. 论文原件 [`burstein_41436316_MIT.pdf`](../raw/provenance_manifest_tier_a_supp.json)（*An Implementation of MicroMint*）；
   - **一手硬发现**：他并非停留在理论，而是**在 1998 年亲手用 Windows 95 / Windows NT 原生 32 位 DLL（`NPMM32.DLL`，读写 Windows Registry）实现了完整的哈希碰撞铸币引擎（`CoinMint`）、本地硬盘钱包（`MicroMint wallet` + `printwallet`）及协议收付客户端**，甚至在论文第 21 页直接讨论用类似 `distributed.net` 的分布式互联网算力网络来迭代哈希铸币！此后 **1998 年至今（28 年）从公开学术、开源与社媒网络彻底消失**。
2. **突破 2 — Michael J. Wiener（渥太华 UTC-5，2009–2010 金融博客 98 篇正文实测）**：
   - 直接抓取其加拿大定量个人金融博客 `michaeljamesonmoney.com` **2009 年（37 篇）与 2010 年（61 篇）**全部归档正文；
   - **一手文风震撼发现**：仅统计 `<article>` 正文散文，其**句末双空格率在 2009 年为 `232 / 270`（85.9%），2010 年高达 `359 / 368`（97.6%！）**，且自然呈现**英联邦加拿大混合拼写**（**`behaviour`、`defence`、`honour`、`favour`、`cheque`** 混用 `program`、`check`）——与中本聪的 93%+ 句末双空格 + 英美混拼指纹高度重合！叠加其 Entrust PKI 奠基架构师、Irdeto/Cloakware 白盒 C/C++ 防篡改、哈希/椭圆曲线并行碰撞搜索经典论文、1993–1997 Cypherpunks 归档 30+ 次高频引用及 2007 年创立定量金融博客（却刻意几乎不谈比特币）的背景，极具独立建档价值（同时客观记录其 ~1963–1964 出生上缘与 2009–2010 高频写博/全职 Irdeto 张力）。

---

## 二、10 名 Tier A 候选人一手取证总矩阵

| # | 候选人 | 实证/推算生年 | 2008–2010 时区 | 一手原件与核心取证结果 | 审后分层与建议 |
|---:|---|---|---|---|---|
| **A1** | **Jeffrey Robert Burstein** | **1975**（MIT LC 权威，2008 年 33 岁） | 美东 MIT（1998 后行踪空白） | **46 页 MIT 论文原件实证**：1998 年在 Ron Rivest 指导下亲手实现 **Windows 95/NT 32 位 DLL 哈希碰撞铸币引擎 `CoinMint` + 本地钱包 `NPMM32.DLL`**（读写 Windows Registry），毕业后从公开网络彻底蒸发 28 年；ePrint 0 篇 | **升级为 Tier S-Candidate / Group 1B（优先独立建档）** |
| **A2** | **Michael J. Wiener** | ~1963–1964（Waterloo 1986，偏早 1–2 年） | 加拿大渥太华 **UTC-5** | **2009–2010 金融博客 98 篇正文一手实测**：句末双空格 **85.9% → 97.6%** + 加拿大英美混拼（`behaviour/defence/honour/favour/cheque`）；Entrust PKI + Irdeto 白盒 C/C++ + 哈希/ECC 并行碰撞搜索；Cypherpunks 1993–97 引用 30+ 次；张力：偏早出生边际 + 2009–10 写博 98 篇与 Irdeto 全职 | **升级为 Tier S-Candidate / Group 1B（优先独立建档）** |
| **A3** | **Kai Wei** | ~1976–1981（UC Berkeley EECS 2005） | 美西加州 **UTC-8** | **15 页 UC Berkeley 技术报告 `CSD-05-1386.pdf` 一手精读**：2005 年提出 ***WhoPay***（用公钥代表电子币、签名流转 + DHT 实时双花检测 + 批判信用卡 15–35 美分手续费门槛），2006 ICDCS 后学术消失；软张力：仍依赖中心 Broker/Judge 群签名且为纯美式英语（`anonymize`/`synchronize`/`can not`） | **保留 Tier A / Group 2（高契合 P2P 电子币消失节点）** |
| **A4** | **Dr. Stuart G. Stubblebine** | ~1964–1966（UMD PhD 1992，偏早边际） | 美东 NJ/NY **UTC-5** | **2001–2015 独立运营 Stubblebine Research Labs**；本仓库 `cyp-1996.txt:857295` 命中其与 Mike Reiter 联合发布 PGP `PathServer` 的 Cypherpunks 原始邮件（Cypherpunks 1994–98 命中 20+ 条）；CertCo VP/密码学家 + 2009 比特承诺论文；软张力：2008–2010 高度活跃于商业专利专家证人（USPTO/诉讼） | **保留 Tier A / Group 2（独立实验室观察节点）** |
| **A5** | **Robert P. Gallant** | ~1968–1974（Waterloo / Certicom） | 加拿大安大略 **UTC-5** | **GLV 自同态加速算法（直接用于 `secp256k1`）发明人**；但 ePrint 命中 `2010/370`（离散对数），全程隶属 Certicom 纯 ECC 代数/专利体系，缺电子现金/P2P/Windows 客户端工程记录 | **Group 2（次级观察，同 Profile #05 谱系）** |
| **A6** | **Robert J. Lambert** | ~1966–1973（Waterloo / Certicom） | 加拿大安大略 **UTC-5** | **GLV 算法合著发明人**（Certicom/BlackBerry 核心 ECC 工程师）；ePrint 2008–2011 为 0 篇（注：Crossref 中 2008–2012 伦敦警务论文系英国同名学者 `Robert Lambert`，已清洗）；但同样缺电子现金/P2P/Windows 桌面客户端实证 | **Group 2（次级观察，同 Profile #05 谱系）** |
| **A7** | **Dr. Mike Bond** | ~1976–1978（Cambridge PhD 2004） | 英国剑桥 **UTC+0** | Ross Anderson 门下银行 HSM 安全专家 → Cryptomathic 技术总监；但 2008–2010 持续活跃于剑桥 EMV「Chip and PIN」漏洞发表（2009 *Phish and Chips* 等）并高频接受《卫报》等英国媒体采访，缺 P2P/电子现金独立系统记录 | **Group 2 / 3 边界（高媒体曝光与银行 HSM 专向）** |
| **A8** | **Jason Waddle** | ~1978–1981（UC Berkeley M.S. 2004） | 美西加州 **UTC-8** | David Wagner 门下非 PhD 硕士（CHES 2004 硬件功耗侧信道分析）→ Google / Humane 安全工程师；ePrint 0 篇；但研究聚焦硬件侧信道而非电子现金/P2P/货币经济 | **Group 2 / 3 边界（硬件侧信道偏离）** |
| **A9** | **Dr. Tim Deegan** | ~1978–1980（Cambridge PhD 2006） | 英国剑桥 **UTC+0** | 2006–2015 全职任 **XenSource / Citrix 剑桥核心 Xen 虚拟化内核（x86 影子页表）主维护者**（高强度开源 C 内核审稿与开发），后入微软研究院剑桥；几乎零密码学/电子现金研究背景 | **Group 3（已降权：纯内核虚拟化栈与全职维护负荷）** |
| **A10** | **Dr. Joe Leslie-Hurd** | ~1974–1976（Cambridge PhD 2001） | 美西俄勒冈 **UTC-8**（Galois Inc.） | `gilith.com` 一手核实：2008–2011 全职在波特兰 Galois Inc. 从事**纯形式化方法与自动定理证明**（`Metis`、`OpenTheory`、ML/Haskell/象棋残局形式化验证），2009–2011 连发 3 篇定理证明论文；无 C++/Win32/电子现金记录 | **Group 3（已降权：纯形式化定理证明栈）** |

---

## 三、阶段性结论：Tier S + Tier A（总计 19 人）深审后的新排位

结合本轮对 **Profile #02（Bennet Yee 393 条 NaCl 提交）**、**Profile #03（Todd Parnell 61 页 MIT 论文原件）** 以及本报告 **10 名 Tier A 候选人** 的全部一手取证后，全库 4,960 人供给侧大池中目前最值得持续追踪的 **前四名未排除高信号核心档案** 为：

1. **Dr. Michael Gregory Szydlo**（[Profile #01](../profiles/01-michael-szydlo-profile.md)）—— 仍为唯一无明显作息/代码栈反证的 **Group 1 #1 核心样本**（Windows XP `PCTeX` + C/C++ NTL + 量化金融/零知识风险证明 + Merkle 树 + 2007 离 RSA 转 Akamai + 零社媒）；
2. **Jeffrey Robert Burstein**（**本轮新升级 Group 1B**）—— 1975 年精确生年 + MIT Rivest 组 1998 亲手编写 **Windows 95/NT 32 位 DLL 哈希碰撞铸币与本地钱包（`CoinMint` / `NPMM32.DLL`）** + 毕业后彻底消失 28 年；
3. **Michael J. Wiener**（**本轮新升级 Group 1B**）—— 渥太华 UTC-5 + 哈希/ECC 并行碰撞搜索 + Entrust PKI + Irdeto 白盒 C/C++ + **2009–2010 金融博客实测 85.9%–97.6% 句末双空格与英联邦加拿大混合拼写**（存在 ~1963–64 出生边际与 98 篇博客负荷张力）；
4. **Dr. Bennet S. Yee（余仕斌）**（[Profile #02](../profiles/02-bennet-yee-profile.md)，**Group 1B / 2 边界**）—— 微软不可追踪电子现金专利 + 1997 Haber & Stornetta 直连 + 95% 句末双空格，但 393 条 NaCl 提交证实 `10:00–14:59 UTC = 0/393` 的硅谷作息相位偏移与 212 条 2009–2011 全职代码负荷。
