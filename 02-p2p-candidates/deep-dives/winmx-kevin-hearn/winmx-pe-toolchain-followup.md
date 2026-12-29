# WinMX/Frontcode PE 工具链交叉核查

## PE 元数据

比较了 `winmx250.exe`、`winmx260.exe`、`serverless.exe` 和 `combine.exe`：

| 文件 | Linker | 直接运行库/依赖 | Subsystem | FileAlignment | 备注 |
|---|---:|---|---|---:|---|
| `winmx250.exe` | 5.10 | USER32/KERNEL32/GDI32 | Windows GUI | 0x200 | WinZip/InstallShield 自解压包，含 `AppName=WinMX` |
| `winmx260.exe` | 5.10 | USER32/KERNEL32/GDI32 | Windows GUI | 0x200 | WinZip/InstallShield 自解压包，含 `AppName=WinMX` |
| `serverless.exe` | 6.0 | MFC42/MSVCRT/KERNEL32/USER32/WSOCK32 | Windows GUI | 0x1000 | 独立 Serverless MFC 应用 |
| `combine.exe` | 5.10 | MFC42/MSVCRT/KERNEL32/USER32/SHELL32 | Windows GUI | 0x200 | Frontcode 非 P2P GUI 工具 |

所有文件 image base 都是 `0x00400000`，目标 subsystem 都是 Windows GUI，目标版本为 Windows 4.0。

## 解释边界

- `winmx250/260.exe` 的 PE 本体是 WinZip 自解压/InstallShield 包，不是已提取的 WinMX 主程序；它们的 5.10 linker、`_winzip_` section 和只有 USER32/KERNEL32/GDI32 的导入主要描述包装器，不能当作主客户端的编译器指纹。
- `serverless.exe` 是独立组件，6.0 linker、MFC42/MSVCRT/WSOCK32 和 0x1000 file alignment 说明它与包装器不是同一个 PE 层次；它可以作为 MFC/Winsock 网络组件证据，但不代表主 WinMX 客户端全部工具链。
- `combine.exe` 与主安装器共享 5.10 linker 和 0x200 alignment，同时直接导入 MFC42/MSVCRT；这支持 Frontcode 在 2000 年普遍使用 Visual C++/MFC 的公司级判断。
- 没有 PDB、源代码或编译命令行；不能从这些值推断 Kevin Hearn 个人编译习惯、作者身份或 Satoshi 的代码指纹。

## 结论

WinMX/Frontcode 实物显示出两个层次：Frontcode 的 InstallShield/WinZip 发行包装器，以及独立 MFC/Winsock 应用组件。公司级 Windows/MFC 工具链证据很强，个人级 provenance 仍然缺失。