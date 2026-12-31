# 寻找中本聪（二）：把比特币 v0.1 与 10 个同期开源项目逐行对比后，我们发现他的论文大概率正静静躺在学术档案里

在上一篇长文《寻找中本聪：一场现实世界的解密游戏》中（👉 https://x.com/danielng023/status/2138179770492047527 ），我们复盘了过去十几年“名人猜想”与“全网开源代码风格盲筛全线 0 命中”这两条死胡同，并转向了从全球 13 所顶级高校论文库做“供给侧跨学科筛选”。

今天，我们沿着一条**此前几乎没人系统做过的全新切口**往前迈出了一大步——不再只看缩进、大括号和命名风格，而是直接把 **Bitcoin v0.1.0（2009 年 1 月首发版）全部六大核心技术子系统**，与 **10 个 2000–2008 年同期经典开源 C/C++ 项目**的一手源码摆在同一张手术台上，做了一次逐行级「工程能力解剖」。

先放完整开源报告（全部一手源码行号、SHA-256 校验与前人文献均已开源）：
- **开源主仓库**：https://github.com/ph4310822/finding-satoshi
- **全栈六大子系统工程能力总报告**：https://github.com/ph4310822/finding-satoshi/blob/main/01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md
- **P2P 网络层源码对比专项报告**：https://github.com/ph4310822/finding-satoshi/blob/main/02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md

（声明：全部研究严格基于公开合规开源代码、历史档案与学术文献，不含任何私人隐私信息，绝不对任何真实个人作出中本聪身份指认。）

---

## 一、为什么“工程能力指纹”比代码风格更难伪装？

此前关于中本聪源码的公开讨论，其实有一个惊人的空白：

- **风格计量派**（如 Zigher Research 扫描 305 个 2009 前 C/C++ 代码库）看的是“写代码像谁”——结果发现，Bitcoin 像 Shareaza 或 eMule 只是共享了 1990s–2000s 的 Windows MFC 命名方言（整理见 https://github.com/ph4310822/finding-satoshi/blob/main/06-external-references/zigher-finding-satoshi-code-summary.md ）；
- **单一代码库点评派**（Dan Kaminsky 惊叹其安全直觉具有 *"alien quality"*、Gavin Andresen 打 B+、Jeff Garzik 称像物理学家/学者写的代码、Ray Dillinger 吐槽早期草稿曾用浮点记账）都是“就比特币论比特币”，缺少同期开源项目的横向工程基线；
- 唯一真正做过“跨项目源码实现 → 工程经验”对比的，是安全研究员 **Robert Graham** 的一段著名短评：他直接对比了 `Shareaza 2.0` 与 `Bitcoin 0.1` 的 Socket 代码，直言 Shareaza 的网络代码老练健壮，而中本聪的 Socket 代码像教科书写法、藏着典型隐患，“绝对不可能是同一个人写的”。

但 Robert Graham 当时只说了寥寥数语、只对照了 Shareaza 一家、只看了底层 Socket 一层。

我们意识到这里藏着一把威力远超风格计量的手术刀：**缩进、大括号、变量前缀可以刻意伪装，甚至会随框架改变；但一名工程师在某个领域长年真刀真枪踩坑留下的「生产级疤痕记忆」，几乎不可能伪装。** 很多关键边界写法，写对和写错的代码行数完全一样——只有在真实公网恶意环境里流过血的人，才会下意识写对。

于是我们拉齐了 **10 个 2000–2008 年同期 C/C++ 开源项目的一手源码**作为对照基线（Shareaza、aMule 2.1.3、DC++、libtorrent 0.14、Crypto++ 5.5.2、OpenSSL 0.9.8h、PuTTY 2006、Apache Subversion 1.5.0、Git 1.6.0、FileZilla 3.0.0-beta2 / BOINC 5.4.11），对 Bitcoin v0.1.0 的六大子系统做了一次全面体检。

---

## 二、最震撼的发现：六大子系统全线呈现同一种「极端双峰能力断层」

原本我们以为，中本聪可能只是在 P2P 底层偏弱、而在密码学或数据库等强项上达到职业专家水准。但把六个子系统全部拆开后，一个令人背脊发凉的一致性浮现了出来——**没有任何一个子系统是例外，全部六个子系统都同时呈现出“S 级第一性原理科学直觉 × 生产级低级错误”的剧烈反差：**

### 1. P2P 网络层（对照 Shareaza / 同框架 wxWidgets 的 aMule 2.1.3 / 同用 `select()` 的 DC++ / libtorrent 0.14）
- **S 级科学直觉**：在 2008 年还没有任何真实攻击者时，就在 `net.cpp` 里设计了按 Class-C（`/24`）随机分桶抗地址洪泛与 Sybil 选节点；设计了 2 分钟错峰优先队列 `AskFor` 实现拉取去重与自动容灾；甚至在 `net.cpp:253-257` 的注释里，随手用生日悖论推导出 10 万节点网络中广播/订阅 1,000 个随机节点的送达率 1 - 0.99¹⁰⁰⁰ = 99.995%。
- **生产级低级错误**：同样是用原生 `select()`，DC++ 精准监听 `wfd + efd` 并查 `SO_ERROR`，而中本聪在 `net.cpp:540-548` `select()` 报错后竟写出 `for (int i = 0; i <= hSocketMax; i++) FD_SET(i, ...)`——把 Unix 连续小整数 fd 的教科书套进了默认容量仅 `FD_SETSIZE = 64` 且句柄不连续的 WinSock，64 之后的真实句柄全被静默丢弃！此外还有：阻塞 `connect()` 直到成功后才设非阻塞；`irc.cpp:63-90` 逐字节 `recv(..., 1)` 且留着数学上永远无法执行的死代码 `else`；3 处 `gethostbyname()` 裸解引用不判空；入站 `accept()` 不设上限却和出站共享 `vNodes.size() >= 15`——攻击者只需连入 15 条连接就能把节点彻底日食冻结。

### 2. 密码学与安全工程（对照 Crypto++ 5.5.2 / OpenSSL 0.9.8h / PuTTY 2006）
- **A+ / S 级应用密码直觉**：`key.h:6-28` 严谨权衡四条椭圆曲线并引用 `www.keylength.com`，将 `secp256k1` 72 字节签名精准对齐脚本 75 字节单字节压栈上限；亲自耗时 277 秒裁剪编译 OpenSSL 0.9.8h（剔除 AES/RSA/SSL 等）；正确注册 OpenSSL 多线程锁回调；避开 `ECDSA_verify` 的 `-1` 三态坑；写出严格无模偏拒绝采样的 `GetRand()`；直接借用 Wei Dai Crypto++ 5.5.2 的 `sha.cpp`；首创防视觉钓鱼 `0OIl` 且兼顾双击选中的 `Base58Check`；甚至在 WinXP 无 ASLR 时代手写栈随机化宏 `IMPLEMENT_RANDOMIZE_STACK`。
- **生产级低级错误**：把全网共识直接绑死在 OpenSSL 宽松 ASN.1 BER/DER 解析上（埋下跨平台分叉隐患，逼得 Pieter Wuille 五年后发起 BIP 66 并重写 `libsecp256k1`）；一手核对 OpenSSL 0.9.8h `rand_win.c` 发现 OpenSSL 早就内置了 `CryptGenRandom` 和动态堆扩容的 `HKEY_PERFORMANCE_DATA`，并已将 `RAND_screen()` 标为弃用——中本聪却在 `util.cpp` 里既调用了 `RAND_screen()`，又在栈上开了个惊人的 **250 KB 数组**（`unsigned char pdata[250000]`）手动重复抓性能计数器；内存清零也只用易被编译器 `-O2` 优化掉的普通 `memset`。

### 3. 存储与持久化引擎（对照 Apache Subversion 1.5.0 BDB 后端 / Git 1.6.0）
- **A 级架构直觉**：独立悟出与 Git 1.6.0 异曲同工的“不可变顺序平文件 `blk*.dat` + 独立索引”设计，用 BDB 事务实现原子链重组 `Reorganize()`，甚至用到了冷门的 `dbenv.lsn_reset()` 让 `wallet.dat` 可跨机拷贝。
- **生产级低级错误**：对比生产级 BDB 大户 Subversion 1.5.0（生成外部可调 `DB_CONFIG` + 开启 `set_lk_detect` 死锁检测 + 监控 `DB_PANIC_ENVIRONMENT`），中本聪在 `db.cpp:68-69` 直接把 `set_lk_max_locks(10000)` 写死进代码且不设死锁检测器——四年后在区块 `225,430`，这行硬编码直接引爆了比特币历史上最著名的意外硬分叉 **BIP 50**。

### 4. Script 脚本虚拟机（反差最惨烈的一层）
- **S 级协议构想**：为了保证去信任网络里的停机安全，刻意砍掉循环做成非图灵完备的 Forth 式栈机；Day-1 就设计出可组合 `SIGHASH_ALL/NONE/SINGLE/ANYONECANPAY`；注释里甚至敏锐预见到 `0x01 == 0x0001` 的非规范编码绕过而禁用 `OP_NOTEQUAL`。
- **生产级低级错误**：几乎踩遍了“人生第一次手写对抗性字节码解释器”的全部坑——`OP_2DROP`（`script.cpp:181-187`）直接漏写 `if (stack.size() < 2)` 栈下溢检查，1 字节就能崩节点；把攻击者完全控制的 `scriptSig` 和 `scriptPubKey` 直接拼接成一条指令流，加上 `OP_RETURN` 设 `pc = pend` 早退，**2 字节 `OP_1 OP_RETURN` 就能偷光全网任何地址的币（CVE-2010-5141）**；没有任何栈深度、元素长度和操作码数量上限，`OP_DUP OP_CAT` 60 字节就能炸出 1 GB 内存；`OP_CHECKMULTISIG` 写错 1-based 计数多弹 1 个栈元素永久固化进共识；甚至把 `CBigNum(VERSION) >= ...` 写进 `OP_VERIF`，只要软件一升级就会确定性硬分叉。

### 5. 共识、数据结构与算术安全
- **S 级数据结构巧思**：我们一手核查 `serialize.h:680-835` 还纠偏了一个常见误判——中本聪并没有傻傻地拿 `std::vector` 做 O(N) 前向搬移，而是手写了带 `nReadPos` 滑动指针的 **O(1) 零拷贝双端流 `CDataStream`**，还写出了联合体兼容的定宽整数 `base_uint<BITS>` 与三时钟中位数抗操纵校时。
- **生产级低级错误**：极具戏剧性的是，中本聪在 GUI 金额输入 `ParseMoney()` 里专门写了 `if (nValue / 100 != nWhole)` 防 64 位整数溢出，却在最核心的共识校验 `CheckTransaction()` 里漏掉了——2010 年 8 月直接酿成凭空印出 **1844 亿 BTC** 的惊天漏洞（CVE-2010-5139）；Merkle 树奇数末尾哈希重复拼接埋下 CVE-2012-2459；难度重调往回跳 `nInterval - 1` 少算 1 个区块间隔（2,015 vs 2,016）；减半右移 `nSubsidy >>= (nBestHeight / 210000)` 在第 64 次减半触发 x86 移位回卷 UB；`strprintf()` 里还把 `delete[] p` 错写成了 `delete p`。

### 6. 桌面 GUI、模块架构与构建/测试（对照同框架 wxWidgets 的 FileZilla 3 / aMule / BOINC）
- 同样是单人主导、同样用 C++/wxWidgets，2006 年的 FileZilla 3 从第一天就把 `src/engine/` 和 `src/interface/` 拆得干干净净；而 Bitcoin v0.1.0 把 **3,228 行**塞进 `ui.cpp`，界面代码直接 **17 次**跨层抓取核心共识锁 `cs_main` 与数据库；全项目 0 个 `namespace`，全部 14 个自有头文件一股脑塞进单个 `headers.h`；`makefile.vc` 里甚至写着 `-kill /f bitcoin.exe & sleep 1`（编译前强杀本机正在跑的程序）；带着没删干净的 264 行 `market.cpp` 和 7 个扑克/市场对话框直接上线；**0 自动化单元测试**，却在网络收发里埋了 `nDropMessagesTest` 随机丢包混沌测试钩子。

---

## 三、这把手术刀，同时排除了谁？

把六大子系统拼在一起看，一个极其冷峻的排他结论出现了。以下五类人，在“六大子系统全线缺失专职生产疤痕 + 极度私密的单机工作站习惯”面前，先验概率都被大幅压低：

- **大型公网文件共享 P2P 客户端主程**（Shareaza / eMule / DC++ / WinMX / libtorrent 路径）
- **底层密码库职业作者**（Wei Dai / OpenSSL / Pieter Wuille 路径）
- **大规模嵌入式数据库运维或金融核心清算系统工程师**（绝不可能在核心账本漏 64 位金额溢出，更不会早期草稿用浮点记账）
- **语言虚拟机 / 编译器工程师**（绝不可能在 `script.cpp` 踩遍所有 VM 入门雷）
- **大厂规范化架构师 / 多人开源老兵 / 国家情报机构多专家团队**（如果是情报机构或大厂各派一名 P2P、密码、DB、VM、C++ 专家联合攻关，绝不可能在六个领域里同时呈现出**同一只手、同一种单兵风格、同一种全线缺乏细分生产疤痕**的特征）

---

## 四、按全栈工程指纹给典型人物画像打概率：~88% 指向「广义博士/科研训练谱系」

看到这里，几乎所有懂工程的人都会冒出同一个直觉：**“这太像学校里的教授或科学家写的代码了——极其扎实严谨的科学素养，配上生产级的低级错误。”**

但为了保持严谨，我们必须诚实面对“纯高校 CS 教授”假说的**四项强摩擦信号**：
1. 2000–2008 年欧美高校 CS/密码系教授压倒性生活在 **Linux / POSIX / GCC** 生态里，而中本聪是彻头彻尾的 **Windows XP + MSVC 6.0 + 浓厚 MFC 命名方言**；
2. Zigher 与 WizSec/COPA 取证已经实锤，三版原始白皮书 PDF 全由 Windows XP 上的 **OpenOffice.org 2.4 Writer** 导出——而标准欧美 CS/数学教授写公式论文几乎清一色用 **LaTeX**；
3. 传统学者写概念原型多是命令行（CLI），很少热衷于用 wxFormBuilder 拖出 16 个 Windows 经典灰对话框，还顺手画了 7 个去中心化市场与在线扑克大厅界面；
4. 2008–2010 年全天候高强度单兵发版、答疑 539 帖，却未在同期学术圈留下明显的学生合作者或论文发表轨迹。

综合全部正反证据，我们将广义学术/科研谱系按平台与职业轨迹拆分为 6 个互斥典型画像，给出基于全栈源码证据的**主观贝叶斯后验概率分布（合计 100%）**：

- **画像 1（~28%，区间 20%–35%）：具早期 Windows 工业界经历 / 非纯 Linux 路线的「非典型高校教授或院系资深研究员」**
  应用数学、物理、电子工程（EE）、信息安全或计算机系中，早年写过 Windows 商业/工具 C++ 或偏桌面仿真的教职人员——既保住了教授级科学素养与原型特征，又自然消解了 Windows/MSVC/MFC 摩擦。
- **画像 2（~26%，区间 20%–33%）：「工业界 / 国家科研院所研究院科学家（Research Lab Scientist）」**
  如微软研究院（MSR）、密码/信息安全研发实验室、大型企业研究院或国家实验室的 PhD 研究员。这一画像同时高分命中看似矛盾的两端：纯正博士级科学训练 + 企业内网天然以 **Windows XP / MSVC / Office（OpenOffice）** 为标准环境 + 常年只写概念验证原型、从不运维公网百万级服务。甚至中本聪极致的 Tor + 无用户名 `d:\tmp` 反侦查纪律，也与规避雇主 IP/合规审查高度呼应。
- **画像 3（~22%，区间 15%–28%）：「受过硕博科研训练的独立/退隐型系统研究者」**
  1990s 硕博科研训练 → 曾做过单机/中小规模 Windows C++ 桌面/安全/共享软件 → 财务自由后独立闭门研究。这是对 OpenOffice、wxFormBuilder 市场/扑克产品思维、`makefile.vc` 单机工作站与 2008–2010 全天候自由时间“零明显硬冲突”的解。
- **画像 4（~12%，区间 7%–18%）：「传统欧美高校 CS / 密码 / 分布式终身教职教授（纯象牙塔型）」**
  科学素养与原型错误近乎满分，但因上述四项 Windows/OpenOffice/桌面 UI 强摩擦而被贝叶斯下调。
- **画像 5（~8%，区间 4%–14%）：「量化金融 / 金融工程研究型程序员（Quant PhD）」**
  极度契合 Windows C++、Feller 概率论、货币/博弈直觉与财务独立不动币，甚至能极自然地解释 Ray Dillinger 发现的“早期草稿竟用 `double` 浮点记账”，但在密码朋克深层安全偏执上拟合略弱。
- **画像 6（~4%，区间 1%–7%）：「非科研型纯工业/开源老兵或多人/情报机构团队」**
  被六大子系统一致的单兵指纹与无专职疤痕强力压低。

把聚类合并起来，结果震撼人心：
- **在职高校教职（画像 1 + 画像 4）**：合计约 **40%**；
- **广义「博士 / 科研训练谱系」（画像 1 + 2 + 3 + 4）**：合计高达 **~88%**！

---

## 五、重大突破的意义：中本聪写过的论文，大概率正静静躺在网络中等待发掘

上一轮调查结束后，面对“全球 20,798 名作者 + 1,007 个开源 C/C++ 代码库全线 0 命中”，很多人曾产生过悲观情绪：如果中本聪从未用实名发布过开源代码、从未混过公开社交媒体，我们是不是永远不可能在公开互联网上碰到他的影子？

**但今天这份全栈工程指纹彻底扭转了预期。**

开源代码可以全程闭源，社交账号可以一个不注册，上网可以 100% 挂 Tor——**但一个有 ~88% 概率出身于「博士 / 科研训练谱系」（高校教授、研究院科学家或受过完整硕博科研训练的独立研究者）的人，几乎不可能在 1990 年代至 2000 年代初的求学与科研生涯里，一篇文章都不写、一篇学位论文都不交、一份技术报告或专利都不留。**

换句话说：中本聪或许把 2008 年之后的自己藏得滴水不漏，但**他早年在学术界或科研院所写下的论文、技术报告与专利，极大概率至今仍静静地躺在高校论文库、CiteSeer、IACR、Wayback Machine 或专利数据库的某个角落里，等待着被真正读懂他思维指纹的人发掘。**

这不仅为我们在 GitHub 上正在推进的“13 所顶级高校论文库 + 5,669 人供给侧跨学科重筛”提供了来自底层源码的最硬核背书，也把下一个阶段的搜索靶心缩得前所未有地清晰：**重点不是去开源社区翻找网红程序员，而是去学术论文库、研究院技术报告（尤其是 Windows 工程背景的科研院所与交叉学科）以及早年退出学界的沉默 PhD 档案里，继续把拼图一块块对上。**

我们离找到中本聪，又往前迈出了一大步。

---

## References & 开源资料直链

- **本系列前作（X Article）**：https://x.com/danielng023/status/2138179770492047527
- **本研究开源主仓库**：https://github.com/ph4310822/finding-satoshi
- **本仓库｜中本聪全栈工程能力源码级解剖报告（六大子系统 × 10 个同期开源项目，中文）**：https://github.com/ph4310822/finding-satoshi/blob/main/01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md
- **本仓库｜Satoshi Full-Stack Engineering Capability Audit (English Mirror)**：https://github.com/ph4310822/finding-satoshi/blob/main/en/01-profile-and-synthesis/satoshi-full-stack-engineering-capability-audit.md
- **本仓库｜比特币 v0.1.0 与同期 P2P 开源项目网络层代码对比专项报告**：https://github.com/ph4310822/finding-satoshi/blob/main/02-p2p-candidates/bitcoin-vs-p2p-engineering-capability-audit.md
- **本仓库｜Zigher Research Edition 20 代码与构建取证总结**：https://github.com/ph4310822/finding-satoshi/blob/main/06-external-references/zigher-finding-satoshi-code-summary.md
- **本仓库｜供给侧跨学科筛选总复盘（5,669 人 × 13 校 × 19 份档案）**：https://github.com/ph4310822/finding-satoshi/blob/main/07-supply-side-screening/reports/grand-synthesis-supply-side-screening.md
- **Bitcoin v0.1.0 原始源码镜像（trottier/original-bitcoin）**：https://github.com/trottier/original-bitcoin
- **Robert Graham 对 Shareaza 2.0 与 Bitcoin 0.1 Socket 代码的对比引述（whowrotebitcoin.com）**：https://whowrotebitcoin.com/
- **BIP 50（2013 年 3 月 Berkeley DB 锁上限硬分叉事后复盘）**：https://github.com/bitcoin/bips/blob/master/bip-0050.mediawiki
- **BIP 66（Pieter Wuille — OpenSSL 宽松 DER 签名与严格 DER 软分叉）**：https://github.com/bitcoin/bips/blob/master/bip-0066.mediawiki
- **BitMEX Research — A Complete History of Bitcoin's Consensus Forks**：https://blog.bitmex.com/bitcoins-consensus-forks/
- **Ray Dillinger 2008 预发布审阅十年回顾**：https://www.dillingers.com/blog/2018/10/31/ten-years-of-bitcoin/
