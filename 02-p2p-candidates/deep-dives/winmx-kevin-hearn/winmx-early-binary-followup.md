# WinMX 早期二进制实物复核

## 取得的文件

通过 Wayback `id_` 二进制快照取得三个 Frontcode/WinMX 文件：

1. `winmx250.exe`，原始 URL 为 `http://www.winmx.com/download/cnetonly/winmx250.exe`，快照时间 2001-05-17：
   - 1,672,192 bytes；
   - SHA-256：`5eb1fb5840866f093d2e92c825d507bbd81da409d5b1491547adea5e09d9206e`；
   - PE32 Intel 80386 GUI；
   - 5 个 section；
   - PE timestamp：2001-01-09 14:09:05 UTC；
   - 字符串含 `AppName=WinMX`；
   - 直接导入 `USER32.dll`、`KERNEL32.dll`、`GDI32.dll`；本文件没有显示 MFC42/MSVCRT 直接导入，不能据此断言其不是 MFC，需考虑它可能是安装器/包装器或静态/间接依赖。

2. `winmx260.exe`，原始 URL 为 `http://www.winmx.com/download/cnetonly/winmx260.exe`，快照时间 2001-10-25：
   - 1,681,408 bytes；
   - SHA-256：`8938544ae718c9a4e9eb49a18e34bb9b5913d301ab9b9e9d667b23ca71846078`；
   - PE32 Intel 80386 GUI；
   - 5 个 section；
   - PE timestamp：2001-01-09 14:09:05 UTC；
   - 直接导入同样只有 `USER32.dll`、`KERNEL32.dll`、`GDI32.dll`；
   - 字符串含 `AppName=WinMX`。

`winmx250.exe` 与 `winmx260.exe` 的构建 timestamp 相同，但文件大小和内容不同；这说明同一构建时代的版本资源/代码仍有变化，timestamp 不能当作发布日期或作者时间。

3. `serverless.exe`，原始 URL 为 `http://www.winmx.com/download/serverless.exe`，快照时间 2001-04-16：
   - 69,632 bytes；
   - SHA-256：`4cd1c66ac68fa680e382b4ad81eec4dc2fbd4b080524c473b8838e962b76b8ea`；
   - PE32 Intel 80386 GUI；
   - 4 个 section；
   - PE timestamp：2001-04-04 19:53:52 UTC；
   - 直接导入 `MFC42.DLL`、`MSVCRT.dll`、`KERNEL32.dll`、`USER32.dll`、`WSOCK32.dll`；
   - 字符串含 `WINSOCK.DLL version out of range`、`Could not bind port for incoming connection from WinMX client.`；
   - 另含 remote/client connection、host cache、listen port、IP filtering 等网络配置字符串；
   - VERSIONINFO/资源字符串写出 `Serverless Version 1.0`、`Serverless v0.12`、`Serverless MFC Application`、`InternalName=Serverless`、`OriginalFilename=Serverless.EXE`、`ProductName=Serverless Application`、`ProductVersion=1, 0, 0, 1`；
   - 版权资源直接写 `This program is copyright 2001 Frontcode Technologies. All rights reserved.`

## Serverless 网络层字符串分析

`serverless.exe` 的字符串显示它不仅是 GUI 壳，而是包含多类网络状态/配置入口：

- UDP：创建、绑定、设置 UDP socket mode、接收并忽略特定 IP 的 UDP messages；
- transfer request：`trans req connections`；
- command connection：监听 command connection 端口并按 IP 拒绝；
- client connection：按用户、密码、IP 和总数限制 incoming client connections；
- remote connection：手动添加、拒绝 IP、按连接数阈值拒绝、主动建立 remote connections；
- peer cache：以 `IP:Port` 形式显示/保存 peer cache；
- shared file list：向 server 发送 shared file list。

这些字符串支持“WinMX/Serverless 是多连接角色、host/peer cache 和入站/出站连接管理组件”的架构判断。但它们是二进制中的 UI/错误/配置文本，不等于协议源代码，也不能单独证明每一项功能在发布版本中全部启用。

## 对 Kevin Hearn 的边界

这些文件来自 Frontcode/WinMX 官方域名，并与 Hearn 作为 Frontcode President、WinMX 重写负责人相容，但没有 Hearn 姓名、签名或源码 provenance。因此：

- 可作为 Frontcode/WinMX 产品级 Windows x86/网络组件证据；
- `serverless.exe` 可作为 MFC/Winsock、UDP、peer-cache、连接管理组件证据；
- 不可作为 Hearn 个人代码指纹；
- 不可把 `serverless.exe` 的具体风格、时间或网络实现直接归 Hearn；
- 不能用 2001 PE timestamp 直接推断 Hearn 与 Satoshi 的时区重合。

## 与 Bitcoin v0.1 对照

支持的共同点：Windows x86、原生 GUI、2000 年代初 C++ 产品背景、网络连接。

未能验证的项目：4 空格、`if (x)`、K&R、`//`、`NULL`、C-prefixed classes、`bool fFoo`、wxWidgets。

因此这些实物提高了 Hearn/WinMX 的**项目级技术真实性**，但没有跨过“个人源码指纹”这一关键门槛。