# WinMX 2.5/2.6 安装包元数据与许可证

## DATA.TAG

从官方域名 Wayback 取得的两个 InstallShield 包内部 `DATA.TAG`：

WinMX 2.5：

```text
Company=Frontcode Technologies
Application=WinMX
Version=2.5
Category=Internet Tool
```

WinMX 2.6：

```text
Company=Frontcode Technologies
Application=WinMX
Version=2.6
Category=Internet Tool
```

## 许可证中的网络架构描述

WinMX 2.6 内部 `license.txt` 写明：

- WinMX/Frontcode 不拥有或控制 file sharing servers；
- WinMX 是连接世界各地 file sharing servers 的客户端；
- peer cache servers 不索引文件列表；
- peer cache servers 不使 WinMX/Frontcode 能够控制或监控用户；
- peer cache 的唯一用途是向其他 WinMX 用户反映用户 IP 地址，以便 direct connection；
- 软件所有权和知识产权归 Frontcode Technologies；
- 许可证受加拿大 Ontario 省法律管辖。

## InstallShield CAB 提取尝试

本轮解开了 `winmx260.exe` 的外层 WinZip 包，得到 10 个 `data*.cab`、`_sys1.cab` 和 `_user1.cab`。这些不是标准 Microsoft Cabinet 格式，而是 InstallShield 6 风格的 `ISc(` 容器；系统只有 `bsdtar`，无法直接列出或解压。`data1.cab`/其他 CAB 里可搜索到 `WinMX.exe`、`Mfc42.dll`、`MSVCRT.DLL`、`MSVCIRT.DLL` 和 `<TARGETDIR>\WinMX.exe` 等安装脚本/文件名元数据，但未能可靠提取真实 `WinMX.exe` PE。

查到 [InstallShield CAB 格式说明](https://fileformats.archiveteam.org/wiki/InstallShield_CAB)：该格式是 InstallShield 5/6 的专有压缩容器，使用 zlib，不能当作 Microsoft CAB；推荐工具包括 `i6comp` 和 `unshield`。

本轮从 [unshield 源码](https://github.com/twogood/unshield)尝试在当前 macOS 环境手工编译，因为系统没有 cmake、cabextract、unshield 或 i6comp。编译未完成：需要生成 CMake 配置头、OpenSSL headers，且手工配置仍遇到 `SIZE_FORMAT` 等宏问题。没有声称提取成功，也没有修改工作区项目文件；只在 `/tmp` 进行工具尝试。

因此不能把安装包外层 `winmx250/260.exe` 的 5.10 linker 当作主客户端指纹。安装脚本对 MFC42/MSVCRT/MSVCIRT 的引用说明 WinMX 安装部署了 Microsoft C++ 运行库，但仍不是主程序 PE 的直接导入证据。

## 与 Bitcoin 画像

匹配：

- 2001 年；
- Windows 原生 Internet Tool；
- P2P direct connection、peer cache、IP 发现；
- Ontario 法律和公司所在地线索与 Hearn 的 Ontario 资料相容；
- InstallShield 脚本引用 MFC42/MSVCRT/MSVCIRT，和 Frontcode 的 Windows C++ 产品线相容。

限制：

- 许可证是法律/产品文案，不是 Hearn 个人写作样本；
- 不证明 Hearn 是许可证作者或实现 peer cache 的程序员；
- 不含主客户端源码、PDB 或个人代码风格；
- 当前尚未取得真实 `WinMX.exe`，不能从 CAB 文件名推断实现细节。

## 结论

WinMX 2.5/2.6 安装包的 `DATA.TAG`、许可证和 InstallShield 文件元数据把 Frontcode、版本、Ontario 法律、peer-cache/direct-connection 架构和 C++ runtime 部署固定在实物档案中。这增强了 Hearn/WinMX 项目级时间线和架构 provenance，但不能突破个人代码归属边界。