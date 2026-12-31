# 预言 NSA 曲线后门、写过 Windows 加密代码、网站在 bitcoin.org 注册十天后停更——为什么「窃密学之父」Dr. Adam L. Young 依然在五轮一手鉴证中被排除？

> **导读**：在按纯 `pre_score` 清扫 8,366 名密码学与分布式系统研究者的 `#501–#1500` 区间时，排在 **`#787`** 位的一位学者让整个排查流程骤然屏息——**Dr. Adam L. Young**。他是现代勒索软件理论与「窃密学（Kleptography）」的共同创始人，早在 1997 年就写出了 NSA 十年后在 `Dual_EC_DRBG` 中武器化的离散对数后门原型；他用 **Visual C++ 6.0 + MinGW `gcc` + `libeay32.dll`** 在 Windows 上写加密代码；他在 1996 年就预言勒索软件缺一块「匿名不可追踪电子现金」；甚至连他的新书主页都恰好停更于 **2008 年 8 月 28 日**（`bitcoin.org` 域名注册后第 10 天）。
>
> 如果只看纸面巧合，这几乎是一个足以写进畅销书的「完美嫌疑人」。然而，当我们用 Wayback Machine 挖出他本人尘封二十年的 **8,467 行一手源码**与 **66 KB 原始散文**，放进「三支柱画像 + 五轮对抗审查」的显微镜下，真相却发生了教科书级别的反转。

---

## 一、什么是「窃密学（Kleptography）」与 Eurocrypt 1997 的离散对数后门？

1996–1997 年，还在哥伦比亚大学攻读博士学位的 **Adam L. Young** 与密码学家 **Moti Yung** 共同创立了两个极其超前的分支：

1. **密码病毒学（Cryptovirology）**：1996 年在 IEEE S&P 发表 *Cryptovirology: Extortion-Based Security Threats and Countermeasures*，首次提出利用非对称加密挟持受害者数据的「密码病毒勒索」——也就是今天全球肆虐的现代勒索软件（Ransomware）的理论鼻祖。
2. **窃密学（Kleptography）**：核心研究的是一个令人不寒而栗的问题——**如何用密码学本身，设计出连全世界密码学家都无法检测的密码后门？**

在 EUROCRYPT 1997 论文 *Kleptography: Using Cryptography Against Cryptography*（以及 2004 年 Wiley 出版的专著 *Malicious Cryptography: Exposing Cryptovirology*）中，他们提出了著名的 **SETUP（Secretly Embedded Trapdoor with Universal Protection）** 攻击模型，并给出了基于离散对数（DLOG）的非对称后门原型：

- **传统后门为什么脆弱？** 如果在加密软件里埋一个硬编码万能钥匙或对称密钥后门，一旦有人逆向代码，全世界都能利用这个后门，植入者的独家优势瞬间归零。
- **SETUP 窃密后门的可怕之处**：植入者把自己的**公钥**藏进密码算法或随机数生成器的常数/黑盒里，把对应的**私钥**紧紧握在自己手里：
  1. 被植入后门的系统正常运行，表面上完全符合协议标准；
  2. 它会通过正常的公开输出（例如随机数、公钥、签名里的临时值），把受害者的私钥或内部状态用植入者的公钥加密后偷偷夹带出来；
  3. **不可检测性 + 独占性**：在没有植入者私钥的情况下，哪怕全世界顶尖密码学家把规范和代码逐行审查，算法输出在计算上都与真正的随机输出完全不可区分——**只有掌握秘密离散对数私钥的植入者本人能解开。**

---

## 二、十年后成真：NSA 的 `Dual_EC_DRBG` 如何复刻了这个原型？

2006 年，美国国家标准与技术研究院（NIST）在 SP 800-90 标准中纳入了一个基于椭圆曲线的伪随机数生成器 **`Dual_EC_DRBG`**（由 NSA 强力推动，甚至通过商业合作让 RSA BSAFE 等主流安全库将其设为默认）。

它的算法极其简洁，核心依赖椭圆曲线上硬编码的两个固定基点 $P$ 和 $Q$——但标准规范里**从未给出 $Q$ 的生成种子或来源解释**。每一轮根据内部状态 $s_i$ 做两次椭圆曲线点乘：

$$
s_{i+1} = x(s_i \cdot P), \qquad r_i = \operatorname{truncate}_{240}(x(s_i \cdot Q))
$$

Young & Yung（1997）的离散对数后门，在这里以近乎教科书的精度完美重演了：

1. 如果 $Q$ 不是真正随机生成的，而是 NSA 秘密挑了一个私钥 $e$，故意令 $P = e \cdot Q$（也就是说，NSA 掌握了 $P$ 和 $Q$ 之间的椭圆曲线离散对数关系）；
2. 只要 NSA 在网络上截获哪怕 **30 字节**的公开随机数输出 $r_i$（例如一次普通 TLS 握手的 `ServerHello` 随机数），他们只需枚举被截断的前 16 比特（最多 $2^{16} = 65{,}536$ 次尝试，毫秒级完成），就能还原出对应的曲线点 $R_i = s_i \cdot Q$；
3. 接着把秘密私钥 $e$ 乘上去：

$$
e \cdot R_i = e \cdot (s_i \cdot Q) = s_i \cdot (e \cdot Q) = s_i \cdot P
$$

**瞬间就推算出了下一轮的内部状态 $s_{i+1}$！** 此后该设备生成的所有会话密钥与加密流量对 NSA 完全透明。而由于椭圆曲线离散对数难题（ECDLP），外界就算怀疑 $P$ 和 $Q$ 之间有猫腻，也永远算不出那个秘密的 $e$。

2007 年 8 月（比特币白皮书发布前 14 个月），微软密码学家 Dan Shumow 与 Niels Ferguson 在 CRYPTO 2007 Rump Session 当场捅破了 `Dual_EC_DRBG` 的这个结构性后门；2013 年斯诺登泄密文件最终坐实这确为 NSA 植入的国家级后门。密码学界公认，它就是 Young & Yung 1997 论文的实战武器化版本。

---

## 三、为什么这会直接呼应中本聪绕开 NIST P-256、选用冷门 `secp256k1`？

2008 年中本聪编写 Bitcoin v0.1.0 时，全球 99% 的 ECDSA 应用都在使用 NIST 标准曲线 `secp256r1`（即 NIST P-256），但中本聪却挑了一条当时几乎无人问津的 Koblitz 曲线 **`secp256k1`**。这两条曲线最核心的心理分水岭，恰恰在于「常数有没有藏后门的可能」：

| 对比维度 | `secp256r1`（NIST P-256） | `secp256k1`（比特币所选） |
|---|---|---|
| **曲线方程** | $y^2 = x^3 - 3x + b$，其中 $b$ 是一个极其复杂的 256 位随机大数 | $y^2 = x^3 + 7$（即 $a = 0,\; b = 7$） |
| **常数来源透明度** | $b$ 由 NSA 密码学家提供的 160 位神秘种子 `c49d3608...` 经 SHA-1 哈希生成，从未解释该种子本身如何挑出 | 素数 $p = 2^{256} - 2^{32} - 977$ 与 $b = 7$ 均为满足安全性的最简极小常数（极致的 *Nothing-up-my-sleeve*） |
| **后门疑虑** | 若情报机构暗中掌握某类尚未公开的弱椭圆曲线结构，理论上可反复枚举种子挑出带隐秘弱点的「伪随机曲线」 | 参数完全刚性透明，没有给「挑种子埋后门」留下自由度 |

因此，这条推理链在第一眼看上去极具穿透力：
- 2007 年 8 月 `Dual_EC_DRBG` 丑闻刚把密码圈对 NIST/NSA 曲线常量的信任砸出裂缝；
- 如果一个人本身就是窃密学创始人，比世上几乎所有人都更早、更深地明白「国家级机构会通过不透明的曲线/离散对数常数植入不可检测后门」，他在 2008 年设计抗审查电子现金时本能地绕开 NIST 随机曲线、改用参数完全透明的 `secp256k1`，动机逻辑严丝合缝。

---

## 四、先给热情降温：三个必须说清的技术与逻辑纠偏

在进入一手对抗取证前，站在严谨审计的立场上，有三个关键纠偏必须提前摆在桌面上，避免被「单点巧合」带偏：

1. **技术事实区分：`Dual_EC_DRBG` 后门在 PRNG 的点对 $(P, Q)$ 上，不在 NIST P-256 曲线本身上**  
   至今没有任何数学证据表明 NIST P-256 曲线方程本身藏有后门；密码圈对它的戒心主要是「连带信任危机」——既然 NSA 敢在 SP 800-90 椭圆曲线标准里用不透明点对埋雷，就不该无条件相信它给 P-256 选的神秘种子。
2. **`secp256k1` 并非只有「防 NSA 后门」一种解释**  
   中本聪在 2008–2010 年留下的 500 多篇邮件与论坛帖子里，从未主动提及 `Dual_EC_DRBG` 或「躲避 NSA 后门」；Hal Finney 等早期开发者也曾指出，`secp256k1` 当时在 OpenSSL 中已有现成支持、参数极简，且配合 Koblitz 曲线自同态优化时运算速度可比随机曲线快约 20–30%。「防后门」是非常合理的动机假说之一，但并非唯一解释。
3. **放到「三支柱 + 生产伤疤」标尺下，这其实是一把双刃剑**  
   正面看，它极强地解释了反后门直觉与曲线选型动机；但反面看——就像我们在 Wave-1 至 Wave-3 淘汰 John Malone-Lee（ECDSA 签名延展性发现者）与 David Soldera（漏洞猎手）的同一逻辑——**一位创立密码病毒学与《恶意密码学》、一生专攻密码实现漏洞与私钥防窃取的顶级专家，会在 Bitcoin v0.1.0 里放任 `wallet.dat` 明文落盘、漏掉基础 64 位整数溢出检查、黑盒调用 OpenSSL 放任 DER/高-S 延展性吗？**

带着这个尖锐的问题，我们对 **Dr. Adam L. Young** 启动了完整的五轮一手对抗审查。

---

## 五、纸面上的惊人巧合：为什么他一开始得分高达 `+64`？

在进入反证之前，必须承认 Dr. Adam L. Young 的初筛画像确实极具迷惑性——很多维度甚至像为中本聪量身定制：

1. **学术谱系、年龄层与时区全中**：
   - 耶鲁大学 B.S. EE（1990–1994）→ 哥伦比亚大学 M.S. CS（1994–1996）→ 哥伦比亚大学 Ph.D. CS with Distinction（1997–2002，导师 Moti Yung / Zvi Galil），推算生于 ~1972 年（2008 年约 36 岁）。
   - 全程位于**美国东海岸（UTC-5）**：纽黑文 → 纽约 → 弗吉尼亚 Herndon（Cigital Labs）→ MITRE。
   - **非 BFT 圈内人**：33 篇 Crossref 论文中零 PBFT/Paxos/Lamport 拜占庭共识谱系；同时担任过 **Financial Cryptography（`FC '05`）** 程序委员，并早在 1996/2004 就多次指出勒索软件迟迟未爆发是因为缺少「匿名不可追踪电子现金」。
2. **令人毛骨悚然的 Windows 工具链重合**：
   - 我们从 Wayback Machine 原始模式挖出了他挂在 `cryptovirology.com` 上的 6 份源码与构建脚本（见 `fencrypt.cpp` 与 `Makefile`）。
   - 全部 8,467 行代码均为 **100% Windows `CRLF` 换行**；`fencrypt.cpp` 明确用 **Microsoft Visual C++ 6.0** 开发；而他的密码学新书源码 `Makefile` 赫然写着：
     ```makefile
     CC=gcc
     gf2mklepto: gf2mklepto.o symklepto.o
     	$(CC) -o gf2mklepto symklepto.o gf2mklepto.o libeay32.dll
     clean:
     	del  *.o
     ```
   - **Windows + MinGW `gcc` + 直接链接 `libeay32.dll` + MSVC 6.0**——这几乎就是 Bitcoin v0.1.0 开发环境的镜像！
3. **2008 年 8 月 28 日的「骤停窗口」与 `e-mail` 拼写**：
   - Crossref 完整统计显示，他在 1996–2007 年发表了 **27 篇**论文（年均 2–3 篇），却在进入比特币周期后骤然断崖：**`2008: 0`**、**`2009: 0`**、**`2010: 1`**（SCN 2010）、**`2011–2015: 0`**（连续 5 年归零）。
   - Wayback 历史快照显示，他的网站主页 `main.html` 自 2006 年 10 月冻结至 2013 年 8 月，而新书页面 `newbook.html` **最后一次更新恰好是 2008 年 8 月 28 日**（`bitcoin.org` 域名注册后第 10 天），此后整整冻结至 2022 年。
   - 他的勘误页（`errata.html`）中所有电子邮件均拼写为带连字符的 **`e-mail`**（`3:0`，与中本聪一致）。

---

## 六、反转时刻：四重一手证据彻底证伪（`-41`，零缺失扣分）

如果我们停留在「搜网页看简介」，Adam L. Young 极易被吹捧成新的头号热门。但当我们真正打开下载到本地的 **8,467 行源码**和 **66 KB 原始 HTML 文本**，四条无从狡辩的一手反证直接将其干净排除：

### 致命反证 #1：他不是 OpenSSL「黑盒菜鸟」，而是能直接改写 OpenSSL 内部私有源码的专家（`-14`）

此前我们对 Bitcoin v0.1.0 代码的底层审计（§6.5）已经证明：中本聪把 OpenSSL 当成一个不透明黑盒来调用，对 `ECDSA_verify` 的宽松 BER/DER 解析、高-S 延展性以及 OpenSSL 内部结构缺乏生产级安全疤痕。

但翻开 Adam L. Young 写于 2005–2006 年的 `gf2mklepto.c`（3,386 行）与 `yypks.c`（1,129 行），我们看到了**完全相反的另一类人**：

- 他在源码包里直接塞进了 OpenSSL 的内部私有头文件 **`bn_lcl.h`、`ec_lcl.h`、`bn_prime.h`**，并在文件头亲笔写下注释：
  > `/* This function is taken DIRECTLY from ec_lib.c in OpenSSL. We need visibility into it so we replicate it here. */`
- 他直接把 OpenSSL 内部未导出的核心椭圆曲线函数（`compute_wNAF`、`EC_EX_DATA_set_data`、`ec_pre_comp_new`）整段摘抄改造，全套源码累计多达 **2,040+ 处底层 `BN_` / `EC_` / `RSA_` / `SHA` 调用**；
- 在 `yypks.c` 中，他娴熟地编写了完整 X.509 / PKCS#12 证书加载函数（`LoadRSAPrivKeyFromP12`、`LoadRSAPubKeyFromCert`）以及专门的内存泄漏检测模块 `EnableLeakChecking`；
- 再加上他本人在 `bio.html` 写明的 **CISSP（2004）+ ISSAP（2005）** 商业安全架构师认证，以及在 **Cigital Labs**（Gary McGraw 创办的顶级代码审计与软件安全公司）担任研究科学家的经历——**这正是我们在第四节预判的「双刃剑」被一手实锤击穿。**

### 致命反证 #2：66 KB 一手散文为 `41:0` 纯美式英语，且句号后双空格比例仅 0.37%（`-10`）

对 `faq_v1.html`、`bio.html`、`newbook.html`、`errata.html` 等 66 KB 原始 HTML 文本进行不经压缩的字符级计量：

- **句号后双空格**：仅 **`1` 次双空格 vs `267` 次单空格（0.37%）**，`&nbsp;` 双空格为 `0`（而中本聪与现榜首 `#235 Jeff Gilchrist` 均接近 100% 稳定双空格）。
- **英美拼写光谱**：**`41 : 0` 绝对纯美式英语**——`color` (4:0)、`center` (2:0)、`analyze` (5:0)、`defense` (3:0)、`program` (9:0)、`organize` (2:0)、`minimize` (2:0)、`utilize` (3:0)、`cipher` (15:0)、`modeling` (1:0)，**零英式/加式拼写**，与中本聪极具辨识度的英联邦用词群（`colour`/`grey`/`favour`/`behaviour`/`analyse`/`centre`/`cheque`）完全背离。
- **缩写习惯**：`cannot`（4 次）与 `can't`（4 次）各占一半，同时自然混用 `isn't`（4 次）、`don't`（2 次）、`that's`（1 次），连代码注释里也写 `"CryptGenKey isn't thread safe"`——而中本聪几乎一贯使用 `cannot`，极少写 `can't`。

### 致命反证 #3：8,467 行源码全为纯过程式 ANSI C，微观编码指纹格格不入（`-9`）

细读其全部 6 份源码可以发现，哪怕扩展名是 `.cpp` 的 `fencrypt.cpp`，本质上也是 **100% 过程式 C 代码**（零 `class`、零 STL `vector`/`map`/`string`、零模板、零 wxWidgets/MFC 图形界面；之所以叫 `.cpp`，仅仅因为 MSVC 6.0 Win32 Console 向导默认生成 `.cpp`，随后在书稿中他就改回 `fencrypt.c` 并全程用 `gcc -Wall -W -ansi -O3` 按纯 ANSI C 编译）。

更重要的是，他拥有极其顽固、一眼就能认出的**个人微观编码指纹**：

```c
void RandInZnStar(BIGNUM *r,const BIGNUM *n)
{
BIGNUM *g;
BN_CTX *ctx;

g = BN_new();
ctx = BN_CTX_new();
for (;;)
	{
	BN_rand_range(r,(BIGNUM *) n);
	if (BN_is_zero(r))
		continue;
	BN_gcd(g,r,n,ctx);
	if (BN_cmp(g,BN_value_one()) == 0)
		break;
	}
}
```

1. **函数体顶格零缩进**（`BIGNUM *g;` 与函数花括号齐平）；
2. **100% Whitesmiths 缩进花括号**（`if` / `for` 下的 `{` 与 `}` 缩进一级，全套 8,467 行 K&R 花括号为 `0`）；
3. **所有参数逗号后一律不加空格**（`BN_gcd(g,r,n,ctx)`、`PrintBig(const char *s,const BIGNUM *x)`）；
4. 使用 `g`-前缀全局变量（`gOpenFlCnt`、`gW`、`gBlocksize`），完全没有中本聪标志性的 C++98 匈牙利前缀（`vch`/`nHeight`/`fClient`/`mapTransactions`/`CBlock`）。

这种深入肌肉记忆的 C 编码习惯，与 Bitcoin v0.1.0（非缩进 Allman、4 空格函数体、逗号后标准空格、重度 STL 与宏封装）分属两个截然不同的程序员。

### 主动反证 #4：2008–2011 持续活跃于主流 IACR 审稿与标准模型理论圈（`-8`）

对比 2008 与 2011 两个 Wayback 快照版的 `bio.html`，他在比特币开发与早期运营最繁忙的 2008–2011 年间，依然持续担任密码学顶会程序委员——**`SAC '08`、`SAC '09`、`SAC '11` PC Member**，并于 2010 年发表标准模型安全归约论文（SCN 2010 *Kleptography from Standard Assumptions and Applications*），同时保持在 MITRE 的全职研究履历，并于 2017 年在 *Communications of the ACM* 以外部学者视角回望比特币如何催生了勒索软件大爆发。

---

## 七、最终裁决与方法论启示

按统一口径（正向 `+64` − 经一手核实的主动反证 `-41`，全程零缺失扣分），**Dr. Adam L. Young 最终净分 `+23`**，在当前五轮深挖总榜中排在第 5 位并被干净证伪：

| 排名 | 候选人 | 正向 | 主动反证 | **净分** | 定级 | 一句话结论 |
|---:|---|---:|---:|---:|---|---|
| **#1** | **`#235` Dr. Jeff Gilchrist** | `+72` | `-22` | **`+50`** | `TIER_A_TOP` | 加拿大 UTC-5、14/14 句号双空格、加式英美混拼、`e-mail` 3:0、4,664 行独立 C++98 + 多款 Windows GUI、零商业密码库疤痕 |
| **#2** | **`#1` Dr. Michael J. Wiener** | `+70` | `-21` | **`+49`** | `TIER_A_TOP` | 加拿大 UTC-5、椭圆曲线与密码学实作深厚，暂缺一手独立工程源码样本 |
| **#3** | **`#217` Dr. Paul C. Leyland** | `+51` | `-19` | **`+32`** | `TIER_B_BORDERLINE` | 牛津/MSR 剑桥、Cypherpunks，但 Emacs/Unix 铁杆 + 英式幽默散文 + 2008–10 活跃 |
| **#4** | **`#45` Dr. Philip D. MacKenzie** | `+48` | `-20` | **`+28`** | `TIER_B / ELIMINATED` | Google 硅谷全职 SSL/TLS 研究员 + CRYPTO/UC 形式化学派 |
| **#5** | **`#787` Dr. Adam L. Young** | `+64` | `-41` | **`+23`** | `TIER_B / ELIMINATED` | 反后门动机与 Windows 工具链极度迷人，但被**一手 OpenSSL 内部源码黑客特征 + 纯 ANSI C 微观编码指纹 + `1:267` 单空格纯美式散文**彻底证伪 |

### 留给整个搜寻计划的最深一课

Dr. Adam L. Young 是迄今为止**最具有教学价值的「高仿真假阳性样本」**：
- 他向我们证明了，为什么像 `secp256k1` 避开 NIST 曲线、甚至 MinGW `gcc` 链接 `libeay32.dll`、甚至 2008 年 8 月末停更网站这样令人血脉偾张的「单点巧合」，**永远不能作为加冕依据**；
- 真正能一锤定音的，永远不是二手维基百科简介，而是**把候选人当年亲手敲下的原始代码和原始文本拉到桌面上**——行距里的空格、逗号后的空白、花括号的缩进、对 OpenSSL 内部源码究竟是敬而远之还是信手拈来，这些潜意识里的工程与语言指纹，比任何宏大叙事都诚实得多。

*(免责声明：本文全部数据均来自公开学术记录、Wayback Machine 存档与公开代码仓库，仅用于方法论验证与学术特征排除，不构成对任何真实个人的身份指认。)*
