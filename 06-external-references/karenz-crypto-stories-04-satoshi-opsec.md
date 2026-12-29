# 加密故事会④｜中本聪，互联网反侦查大师？

- **作者**：KarenZ，Foresight News（X: `siri.eth | KarenZ` / `@KarenZh30739159`）
- **发布时间**：2026-12-28 20:27
- **原文链接**：https://x.com/KarenZh30739159/status/2137525764543467536
- **X Article 链接**：https://x.com/KarenZh30739159/article/2137525764543467536
- **归档日期**：2026-12-29

---

中本聪的反侦查能力，究竟有多强？

撰文：KarenZ，Foresight News

> **编者注**：加密世界的历史，藏在代码、邮件、链上记录，以及亲历者的讲述里。Foresight News 栏目「加密故事会」沿着这些线索，讲述人物与事件，也追问那些广为流传的说法，究竟有多少证据支撑。
>
> 第四期，我们聊聊中本聪的反侦察能力。从比特币白皮书 PDF 文件里隐藏的数字指纹，到一笔至今不知由谁支付的域名注册费，再到一个耐人寻味的生日，18 年来，人们几乎翻遍了中本聪留下的数字足迹。为什么我们对他知道得越来越多，却依然不知道他是谁？

为了找到中本聪，人们研究过他的作息时间、英语拼写、标点符号和编程习惯，甚至翻出了比特币早期开发者 Hal Finney 在 2009 年参加长跑比赛的照片，试图证明他并非中本聪。

如今，这场持续了十余年的互联网寻人游戏，又有了一项新进展。

人们终于知道，中本聪当年导出比特币白皮书时使用的临时文件夹：`D:\tmp`。

没有用户名，没有真实姓名，甚至连一个值得进一步调查的文件夹名称都没有。

12 月 26 日，Coinbase 高管 Conor Grogan 披露，其团队成功还原了三份早期比特币白皮书 PDF 文件的隐藏数字指纹。遗憾的是，这项数字取证研究，最终又排除了一条可能揭开中本聪身份的路径。

事实上，过去 18 年里，类似的故事已经上演过许多次。每当人们以为自己离中本聪的真实身份又近了一步，顺着线索追查下去，却往往发现前方又是一条死胡同。

那么，中本聪的反侦察能力究竟有多强？

## 一份白皮书，三个版本，一个临时目录

这场围绕比特币白皮书的调查，至少可以追溯至 2014 年。

当年 6 月 19 日，因研究中本聪早期挖矿行为而闻名的 Sergio Demian Lerner，在个人博客 Bitslog 上发表了一篇标题颇具黑色幽默意味的文章——《你为何无法揭露中本聪的真面目》（How you will not uncover Satoshi）。

Lerner 发现，比特币白皮书由 OpenOffice.org 2.4 Writer 制作。尽管 PDF 元数据中没有作者信息，却保留了文件创建时间、时区，以及一个通常不会显示在文档属性窗口中的隐藏标识符（Document ID）。

真正让他感兴趣的是，OpenOffice 在生成这一标识符时，会将文件路径等信息纳入计算。而在 Windows XP 的默认配置下，临时文件路径通常包含当前登录的用户名。

这意味着，即使中本聪没有在文档属性中留下真实姓名，他的电脑也可能在不经意间替他泄露了身份。

不过，Lerner 当时对此并不乐观。他认为，中本聪很可能早已考虑过软件泄露个人信息的风险，将文件放在了一个不包含个人信息的目录下。

12 年后，Conor Grogan 的研究给出了一个与这一猜测相符的结果。

此次研究涉及三份不同时间生成的比特币白皮书，导出时使用的临时文件路径为：

- 白皮书早期草稿（2008 年 10 月 3 日）: `file:///d:/tmp/svi9d.tmp/svial.tmp`
- COPA 诉讼证据 NB1（2008 年 11 月 11 日）: `file:///d:/tmp/svnpe.tmp/sv55.tmp`
- Bitcoin.org 现行版本（2009 年 3 月 24 日）: `file:///d:/tmp/sv32m.tmp/sv33g.tmp`

来源：Conor Grogan

三份文件横跨近半年，每份文件的 128 位隐藏标识符均得到完整匹配，临时文件路径全部指向同一个不包含用户名的目录，且三份文件的文档信息字典中均不存在作者字段。

更有意思的是，三份文件记录的时区偏移还各不相同，分别为 UTC-7、UTC-8 和 UTC-6。

当然，Grogan 也强调，使用 `D:\tmp` 可能只是开发者长期形成的工作习惯。现有证据无法确定中本聪使用这一目录的真实意图，甚至无法确认三份 PDF 文件是否由同一台电脑导出。

但无论是有意为之，还是职业习惯使然，中本聪都躲过了一场来自十几年后的数字取证。

## 比特币诞生之前，谁为 bitcoin.org 买了单？

2008 年 8 月 18 日，距离比特币白皮书公开发布还有 74 天，bitcoin.org 正式注册。

当时，比特币网络尚未启动。那么，购买这个域名的钱从何而来？又是通过什么方式支付的？

据 Bitcoin.org 官网介绍，该域名最初由比特币最早的两位开发者中本聪和 Martti Malmi 注册并拥有。Malmi 本人在 2014 年接受 Business Insider 采访时则表示，「Bitcoin.org 最初由中本聪创建」。

不过，两者均未披露首笔域名注册费用由谁支付。

早在 2011 年 4 月 16 日，就已经有人在 BitcoinTalk 论坛上试图通过域名注册信息寻找中本聪。「究竟是谁购买了 bitcoin.org？」

根据当时一名用户贴出的 WHOIS 查询结果，bitcoin.org 的域名注册商为 eNom，登记机构为 Anonymousspeech LLC，地址位于日本东京都中野区。

从域名注册人到管理联系人，再到技术联系人，三个栏目填写的都是同一个名字——`ANONYMOUSSPEECH ANONYMOUSSPEECH`。整份公开注册资料中，甚至没有出现 Satoshi Nakamoto 这个名字。

来源：https://bitcointalk.org/index.php?topic=5951.msg87599

AnonymousSpeech 是一家提供匿名邮件及域名注册等服务的公司。Martti Malmi 在 2014 年接受 Business Insider 采访时透露，AnonymousSpeech 是当时少数不要求客户提供个人详细资料的域名服务商之一，用户只需创建账户，甚至可以直接邮寄现金付款。

时至今日，通过 Archive，我们依然可以找到这家公司在 2008 年 6 月 24 日的付款页面，距离 bitcoin.org 注册仅有 55 天。

来源：https://web.archive.org/web/20080624033758/http://www.anonymousspeech.com/anonymous_payment.aspx

彼时，AnonymousSpeech 支持向瑞士邮寄现金、银行转账，以及通过以黄金为基础的电子支付系统 E-Gold 付款。

甚至连邮寄现金的细节都写得清清楚楚。该公司接受美元、日元、欧元及瑞士法郎纸币，建议用户通过挂号信寄送。如果费用无法用纸币支付，则向上凑整。比如，需要支付 41.23 美元，就直接邮寄 45 美元。

至于 bitcoin.org 当年究竟采用了哪种付款方式，至今仍是一个谜。

多年来自称中本聪的 Craig Wright 曾声称，域名注册费用来自自己的信用卡。他还曾出示一笔向 Anonymous Speech 支付 687 澳元的银行记录，试图佐证自己购买了中本聪使用的 Vistomail 邮箱。不过，这份记录最终被英国高等法院认定为伪造。

有意思的是，顺着域名和邮箱两条线索继续调查，最终会指向同一个人——Michael Weber。

2014 年，Business Insider 调查发现，AnonymousSpeech 的部分收款信息，以及中本聪首次公开发布比特币白皮书时使用的邮箱服务商 Vistomail 的域名注册资料，均与这名自称居住在日本的瑞士软件开发者有关。两家服务商甚至使用了相同的东京地址。

然而，记者尝试通过日本和墨西哥的电话号码，以及多个电子邮箱联系 Weber，均未获得回复。Malmi 则证实，Weber 是 AnonymousSpeech 域名注册业务的联系人，除此之外，与比特币没有其他关系。

这条调查线索也就此中断。

## 中本聪的生日与时区之谜

除了尽可能减少个人信息泄露，中本聪是否还曾主动留下误导性信息？

最令人津津乐道的例子，莫过于他的生日。

事实上，中本聪在 P2P Foundation 的个人主页上仅公开展示了年龄、性别及所在地等信息，并未直接展示出生日期。

*(原图注：2011 年 5 月 28 日在 Archive 上的存档)*

但有人想到了一个笨办法——盯着他的年龄看。

2014 年 4 月 2 日、3 日、4 日，中本聪个人主页显示的年龄均为 38 岁。直到 4 月 5 日，这个数字变成了 39。

当天，研究者 Gwern 在 Reddit 发帖，宣布自己由此推算出了中本聪账户登记的出生日期——1975 年 4 月 5 日。

起初，Gwern 并未发现这个日期有何特别之处，甚至认为这很可能就是中本聪的真实生日。

直到有网友将其与美国货币史上的两件大事联系起来。

1933 年 4 月 5 日，美国总统罗斯福签署第 6102 号行政命令，要求美国境内的个人及机构在规定期限内交出大部分持有的金币、金条及黄金凭证。

1974 年 12 月 31 日，美国对私人购买、持有及出售黄金的相关限制正式解除。1975 年由此成为解除相关限制后的第一个完整自然年。

于是，一种广为流传的猜测是，中本聪将美国限制黄金持有的月日，与恢复黄金持有自由后的年份拼接起来，组成了自己的虚拟生日。

对于一名后来被认为创造了「数字黄金」的人而言，这样的巧合确实耐人寻味。

除了生日，中本聪留下的时间信息同样令人困惑。

2020 年 11 月，CoinDesk 一项研究发现，2009 年 1 月，中本聪发给 Hal Finney（第一笔比特币交易的接收者）的两封邮件中，邮件头显示的时区为 UTC+8，与日本使用的 UTC+9 并不一致。

更诡异的是，按照邮件头记录的时间顺序，Finney 的邮件服务器竟然在中本聪的邮件服务器收到邮件之前，就已经收到了这两封邮件。

虽然时钟或时区配置错误可能导致这种现象，但中本聪此前发送至密码学邮件列表的多封邮件，又没有出现同样的时间矛盾。

为了确定中本聪究竟住在哪里，2020 年，The Chain Bulletin 专门整理了他的 539 篇 Bitcointalk 论坛帖子、169 次代码提交及 34 封公开邮件，合计 742 个活动时间点，试图还原其作息规律。

然而，即便掌握了 742 个时间点，研究者仍无法将中本聪的活动范围锁定在单一时区。格林尼治时间、美国东部时间和美国太平洋时间均能较好地解释其作息规律。结合创世区块中引用的英国《泰晤士报》头版标题等线索，研究者最终倾向于伦敦。

至于这些相互交错的线索中，究竟有多少是中本聪刻意留下的障眼法，至今仍无定论。

## 连 BitcoinTalk 论坛管理员都不担心中本聪暴露身份

2013 年 4 月 17 日，BitcoinTalk 管理员 theymos 曾在论坛中表示，他可能会在八年之后公布中本聪的私人消息及后台记录的 IP 地址，因为这些内容具有极大的历史研究价值。

随后，他在括号里补充了一句：「不过，据我所能判断，他一直在使用 Tor。」

五年后，theymos 改变了主意。2018 年 12 月 9 日，他在另一篇帖子中明确表示，经过重新考虑，他不会在 2021 年公布中本聪的私人消息。

有意思的是，让他改变主意的原因，竟然是担心那些与中本聪通信的人暴露身份。

「我确信，无论披露什么信息，都不会有人查明中本聪的身份。」theymos 真正担心的是那些与中本聪通信的人。即使在公开私信前剔除明显的敏感信息，外界仍有可能通过写作风格、知识背景等细节，推断出部分通信者的真实身份。

至于未来是否会公开这些私信，他半开玩笑地表示，或许等到 50 年后，比特币统治了世界，历史学家们迫切希望了解这段往事时，可以再考虑一下。

theymos 对中本聪匿名能力的信心并非毫无依据。

Bitcoin Institute 在 2026 年 12 月 22 日更新的一篇研究文章中指出，2009 年 2 月 11 日至 13 日，中本聪向 P2P Foundation 研究邮件列表发送了五封邮件。研究者将邮件头中的四个来源 IP 与 Tor 历史节点记录进行比对，发现它们全部对应当时的 Tor 出口节点。

而从中本聪与其他开发者的私人通信来看，他对隐私的重视远远超出了使用匿名工具的范畴。

## 一个匿名者对匿名性的警惕

2024 年，Malmi 因参与 COPA 与 Craig Wright 相关诉讼，公开了自己保存的部分中本聪私人邮件，让外界得以一窥这位比特币创造者的隐私意识。

2010 年 6 月，中本聪告诉 Malmi，有人愿意向比特币项目捐赠 2000 美元，希望 Malmi 能够担任项目财务负责人，并通过邮寄现金的方式接收这笔捐款。

在索要邮寄地址时，中本聪还特意嘱咐，捐款人希望保持匿名，因此请对信封的寄出地保密。

即便没有银行转账记录，即便信封中装的是现金，中本聪依然考虑到了信封本身可能泄露的地理信息。

十余天后，这位极为重视匿名性的比特币创造者，却主动从比特币官网删掉了「匿名」（anonymous）一词。

2010 年 7 月 6 日，中本聪在一封主题为《匿名性与主页修改》的邮件中告诉 Malmi，应该弱化对比特币匿名性的宣传，以免用户误以为只要使用比特币，就能自动隐藏自己的身份。他担心，如果事先没有向用户讲清楚匿名的局限性，日后一旦有人通过追溯交易历史，挖出用户原以为已经隐藏的信息，比特币将面临更为强烈的质疑。

为此，中本聪在官网底部加入了 Tor 使用说明，并提醒用户，避免披露任何能够将比特币地址与真实身份联系起来的信息，每次收款时都应使用新的比特币地址。

早在比特币白皮书第十节《隐私》中，中本聪就讨论过类似问题。一旦某个公钥的所有者身份被揭露，与之存在关联的其他交易也可能随之暴露。

这种风险同样适用于中本聪本人。

一个邮箱、一个 IP 地址、一个文件夹，单独来看或许都无关紧要。一旦其中某个环节与现实身份产生联系，过去积累的公开信息就可能成为相互印证的证据。

谁也没有想到，几个月后，中本聪便迎来了他在 BitcoinTalk 上的最后一次公开发言。

2010 年 12 月 12 日，中本聪发布了最后一篇 BitcoinTalk 论坛帖子。内容依然是日常的技术更新，没有告别，也没有任何即将离开的暗示。

2011 年 4 月 23 日，当开发者 Mike Hearn 询问他是否计划重新加入社区时，中本聪回复称，自己已经转去做其他事情，比特币交给 Gavin（比特币早期核心开发者）和其他人，他很放心。

三天后，他又在写给 Gavin Andresen 的邮件中提出了一个特别的要求，希望 Gavin 在对外谈论比特币时，少把中本聪描绘成一个神秘的幕后人物，多谈谈开源项目本身，多肯定其他开发者的贡献。

此后的十几年里，调查者能够使用的技术越来越先进，人们对中本聪留下的蛛丝马迹的研究，也细致到了他当年导出一份 PDF 文件时产生的临时文件名。

如今，距离比特币白皮书问世已经过去了 18 年。关于中本聪，我们知道得越来越多。唯独他是谁，依然没有答案。

---

## 参考资料汇总

1. https://x.com/jconorgrogan/status/2136853014677733380 → [本地归档](references/01-conor-grogan-whitepaper-pdf-id.md)
2. https://bitslog.com/2014/06/19/how-you-will-not-uncover-satoshi/ → [本地归档](references/02-bitslog-how-you-will-not-uncover-satoshi.md)
3. https://bitcointalk.org/index.php?topic=5951.msg87599 → [本地归档](references/03-bitcointalk-5951-whois-bitcoin-org.md)
4. https://web.archive.org/web/20080624033758/http://www.anonymousspeech.com/anonymous_payment.aspx → [本地归档](references/04-anonymousspeech-payment-2008-archive.md)
5. https://web.archive.org/web/20250307185016/https://www.businessinsider.com/swiss-software-developer-bitcoin-2014-4 → [本地归档](references/05-business-insider-swiss-developer-michael-weber-2014.md)
6. https://www.judiciary.uk/wp-content/uploads/2024/05/COPAv-Wright-Judgment-Appendix.pdf → [说明](references/11-unfetched-references.md)
7. https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle → [说明](references/11-unfetched-references.md)
8. https://chainbulletin.com/satoshi-nakamoto-lived-in-london-while-working-on-bitcoin-heres-how-we-know → [本地归档](references/06-chainbulletin-satoshi-lived-in-london-2020.md)
9. https://bitcoin-institute.org/entries/analysis/2009-01-10-satoshi-ip-address-traces → [本地归档](references/07-bitcoin-institute-satoshi-ip-address-traces-2026.md)
10. https://mmalmi.github.io/satoshi/ → [本地归档（关键引用摘录）](references/08-mmalmi-satoshi-sirius-emails-2009-2011-excerpts.md)
11. https://bitcointalk.org/index.php?topic=2228.msg29491 → [本地归档](references/09-bitcointalk-2228-satoshi-last-post-0.3.19.md)
12. https://www.guvnir.com/collections/satoshi/documents/ba07769ef96d15dd8630b320d62bb7c1/ → [本地归档](references/10-guvnir-satoshi-gavin-alert-key-2011-04-26.md)

## 系列文章推荐阅读

- 《加密故事会①｜一张拼错姓名的死亡证明，牵出加拿大最大加密交易所骗局》（https://foresightnews.pro/article/detail/100568）
- 《加密故事会②｜揭秘朝鲜黑客帝国：链上每被盗 100 美元，85 美元流向平壤》（https://foresightnews.pro/article/detail/101405）
- 《加密故事会③｜中本聪的钱包之谜：百万枚比特币，真是他的？》（https://foresightnews.pro/article/detail/102241）→ [本地归档](karenz-crypto-stories-03-satoshi-wallet-mystery.md)
