# Vincent “Vinnie” Falco / BearShare 复核

## BearShare 历史档案

[BearShare 2.2.2 档案页](http://apajalista.net/id?id=21137)记录了一个与原始产品相符的历史安装包：

- 文件名：`BEAR222.EXE`；
- 日期：**2001-04-16**；
- 大小：约 **1.2 MB**；
- 平台：Windows 95/98/NT/2000；
- 发布者：Free Peers, Inc.；
- 产品说明明确写明“Built on Gnutella technology”。

[OldVersion BearShare 资料页](https://www.oldversion.com/software/bearshare/)进一步记录 BearShare 由 Free Peers 开发、2000 年推出、早期使用 Gnutella 网络。OldVersion 当前还保留 BearShare 5.2.2 的下载记录（3.3 MB，MD5 `9930b9bf7345b6ddd951477559afc449`），但实际下载接口返回对象存储路由错误，未取得 PE 文件。`BEAR222.EXE` 页面本身也只提供历史文件索引，没有可验证的直接文件 URL。

本轮再次检查 [Apaja BEAR222.EXE 记录](http://apajalista.net/id?id=21137)及常见下载路径。页面确认 2001-04-16、约 1.2 MB、Windows 95/98/NT/2000 和 Gnutella 说明，但没有有效下载链接；`/download?id=21137`、`/get?id=21137` 和按文件名猜测的路径均返回 404。仍未取得 PE 本体。

因此本轮取得的是**带日期、产品名、平台、公司和协议说明的历史档案记录**，不是源码或二进制本体。

补充的 [Myce 2001-04-30 安全报道](https://myce.wiki/news/Security-vulnerability-in-BearShare-2_2_2____-1707/)记录 BearShare 2.2.2/更早版本在 Windows 95/98/ME 的 Web Site feature 漏洞，以及 4 月 1 日产品新闻中旧 servent 被丢弃、应升级的说明。它从运行行为侧面确认了 BearShare 的 Windows/Web Site/servent 产品时间线，但没有 Falco 署名、源码或 PE。详见 `bearshare-early-report-followup.md`。

## 作者归属

[C++ Alliance 的 Vinnie Falco 介绍](https://cppalliance.org/people/vinnie)明确写道：Falco 在 2001 年编写 BearShare，并有长期 C++ 经验。

[2006 年 Slyck 法律报道](https://web.archive.org/web/20120121172308/http://www.slyck.com/news.php?story=1176)转述 Free Peers 诉讼文件，列出 Vincent Falco（CEO and developer）和 Louis Tatta（developer）。这确认 Falco 是 BearShare/Free Peers 的开发者，但没有把 `BEAR222.EXE` 内的具体代码文件归给他。

## 个人现代代码代理

Boost.Beast 与 NuDB 仍只能作为个人现代 C++ 代理，不能替代 BearShare：

- Boost.Beast：4 空格 100%、`if(x)` 67.5%、Allman 58.8%、类型侧指针 46.5%、C 前缀类 0、`nullptr` 多于 `NULL`；
- NuDB：4 空格 100%、`if(x)` 87%、Allman 59%、类型侧指针 95.1%、C 前缀类 0、`nullptr` 38、`NULL` 0。

这些样本支持 4 空格/Allman/类型侧指针的局部相似性，但 `if(x)`、无 C 前缀和现代 `nullptr` 与 Bitcoin v0.1 冲突。2001 BearShare 代码不能由现代项目自动推断。

## 画像对照

- P2P 经验：强，2001 BearShare 作者/Free Peers developer；
- 年代：2000–2001 明确；
- 平台：BearShare 2.2.2 是 Windows 95/98/NT/2000 Gnutella 客户端；
- 语言：Falco 长期 C++ 身份明确，但 `BEAR222.EXE` 未取得，不能从 PE 独立确认编译器；
- 时区：未可靠核实；
- 生年：未可靠核实；
- 代码：原始 BearShare 源码和 PE 本体仍缺失；
- 主要冲突：现代个人代理的 `if(x)`/`nullptr`/无 C 前缀与 Bitcoin 风格不同。

## 结论

本轮补强了 BearShare 的历史产品 provenance：2001-04-16 的 Windows Gnutella 产品确实属于 Free Peers。Falco 的作者归属仍有直接材料，但由于未取得安装包本体或原始源码，不能完成个人代码指纹验证。Falco 仍是“作者身份强、源码缺失”的高优先级候选。