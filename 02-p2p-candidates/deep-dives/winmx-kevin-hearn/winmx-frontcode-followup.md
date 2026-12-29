# WinMX / Frontcode 档案考古补充

## 新增二进制证据

Wayback 多数 Frontcode 下载请求返回 429，但成功取得 `QuickClose.exe`（10,240 bytes）。它是可执行的 PE32 Intel 80386 Windows GUI 程序，PE 时间戳为 **2000-06-14 20:03:36 UTC**。

静态字符串和导入表包含：

- `MFC42.DLL`
- `MSVCRT.dll`
- `__CxxFrameHandler`
- `__dllonexit`

这证明至少有一件 Frontcode 旧工具使用 **Visual C++/MFC 4.2 时代的 Windows C++ 运行环境**，而不是 Delphi 或 Java。它不是 WinMX 主客户端，也没有内部作者名/版权字符串，因此不能直接当作 Kevin Hearn 的个人源码指纹；但它把 Frontcode 的实物技术栈从“Windows 原生高概率”推进为“至少一件 2000 年工具是 MSVC/MFC”。

Frontcode 的 Wayback CDX 还列出了 `products/mcrypt10b.html`、`products/cgrab10.html` 等产品页，但当前页面请求被 Wayback 429 拦截，尚未取得产品说明正文。

## WinMX 主程序镜像状态

OldVersion 的 WinMX 3.31 页面列出一套连续历史版本：3.54 Beta 4、3.53、3.30、3.22、3.20、3.10、3.0 beta、2.6 等，并显示 3.31 文件大小约 **752 KB**。页面存在 `/software/download/file/39659/` 下载入口，但当前镜像返回空响应/连接错误，未取得安装包。

Softking 的 WinMX 3.31 镜像页面记录：

- Windows 软件；
- 文件大小约 **0.65 MB**；
- 页面更新时间 **2003-10-22**；
- 官方网站标为 Frontcode Technologies。

其下载按钮编码出的 URL 当前返回 Softking 首页 HTML，而非 PE 文件，因此不能把该镜像当成已取得的主客户端。当前仍只有 `QuickClose.exe` 能做 PE 检查。

## 与 Bitcoin 画像的意义

- 年代：2000 年，符合前 Bitcoin 经验。
- 平台：Win32 GUI，符合 Windows 方向。
- 工具链：MSVC/MFC，和 Bitcoin 的 C++ 时代一致，但 MFC 不能证明 Hearn 使用了 Bitcoin 的 wxWidgets 风格。
- 代码风格：QuickClose 只有二进制，无法测量缩进、括号、命名和注释。
- 作者归属：未知，不能把该工具直接归 Kevin Hearn。

此前已确认的 WPNP/supernode/host-cache 证据仍有效；本文件现在同时记录协议档案和一个带时间戳的 Frontcode PE 样本。