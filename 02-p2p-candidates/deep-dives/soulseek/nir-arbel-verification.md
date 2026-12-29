# Nir Arbel / Soulseek 复核

## 原始采访

取得 [Slyck SoulSeek Interview 存档](https://web.archive.org/web/20170512132307/http://www.slyck.com/story356_SoulSeek_Interview)。页面直接称 Nir Arbel 为 SoulSeek 的 **lead programmer**，并记录其回答。

采访的技术内容：

- Soulseek 实际上比早期更中心化；
- 只有 search request distribution 保持去中心化；
- private messages、user info 和其他系统功能依赖中心服务器；
- 不计划变成 fully decentralized network；
- 2003 年约一百万注册用户名，高峰约 10 万同时在线；
- 主要工程工作是修复 server memory leaks、切换到 Linux 2.6 的 `sys_epoll`、优化 server 和 client；
- 他明确拒绝 encryption、IP forwarding、multi-source downloading 等 Freenet 风格方向；
- “SoulSeek Isle” 是扩展服务器的测试项目。

这份采访直接确认了 Arbel 的技术职责和架构取向，而不是仅凭社区昵称推断其为开发者。

## 代码与平台

现代 Soulseek 资料把客户端标为 C++/Qt、Windows/macOS/Linux，但这不能自动代表 Arbel 在 2001–2003 年的个人工具链。原始 Soulseek client/server 源码仍未取得；可取得的 Nicotine、Museek、slskd 等第三方客户端不能归给 Arbel。

采访中明确出现 Linux 2.6 `sys_epoll`、server memory leak 和 server/client 调优，说明其实际工作以 Unix/Linux 服务端为中心；这与 Bitcoin v0.1 的 Windows 桌面 wxWidgets 客户端方向存在明显差异。

## 画像对照

- P2P：强，Soulseek lead programmer；
- 年代：2001 起；
- 生年/地点/时区：仍未可靠核实；
- 语言：现代资料称 C++/Qt，但同期个人语言未独立证实；
- 平台：采访明确偏 Linux server；
- 架构：中心化服务器 + 分布式搜索，不是纯 P2P；
- 低曝光：技术社区联系紧密，但个人背景低公开；
- 文字：有直接采访，风格偏短、明确、工程现实主义；但不能与 Satoshi 做统计匹配；
- 源码：缺失。

## 结论

Nir Arbel 是真实的 Soulseek lead programmer，拥有服务器扩展、内存泄漏、epoll、搜索分发和大规模用户管理经验。其 P2P 经验强，但架构、Linux server 重点和代码缺失使其不符合当前 Windows/wxWidgets 个人代码画像。