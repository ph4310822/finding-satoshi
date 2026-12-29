# OpenNap / “Drscholl” 代码指纹复核

## 结论

OpenNap 是本轮代码上**最接近 Bitcoin v0.1 若干括号/花括号习惯、但整体仍不匹配**的样本。它是 2000 年左右的 C/Win32 网络服务端，作者标识为 `drscholl@users.sourceforge.net`；但代码使用大量 C 风格块注释、tab、`Type *p` 指针写法，没有 C++ 类、匈牙利命名或 `f` 布尔前缀。

## 样本

公开仓库：[JnrnZEDb/opennap](https://github.com/JnrnZEDb/opennap)。Git 历史首个可见提交为 **2000-08-13**，提交信息为 “updated win32 build files”。源码文件 65 个、约 14,863 行；`main.c` 文件头写有 `Copyright (C) 2000 drscholl@users.sourceforge.net`。

## 统计

| 特征 | Bitcoin v0.1 | OpenNap | 判断 |
|---|---:|---:|---|
| 缩进 | 4 空格，tab 0 | tab **52.2%** | ✗ |
| `if (x)` | 约 100% | **93.1%** | ✓ |
| `if ( x )` | 少量 | 0 | ✓ |
| Allman 花括号 | 约 55% | **52.2%** | ✓ |
| 注释 | `//` 4,145，`/*` 25 | `//` 3，`/*` **1,346** | ✗ 强冲突 |
| `BOOL bFoo` / `fFoo` | 139 个 f 风格 | 0 | ✗ |
| 匈牙利前缀 | n/str/psz 明显存在 | 全部接近 0 | ✗ |
| C 前缀类名 | 76 | 0（C 项目） | 不适用/✗ |
| 指针 `Type* p` | 约 91% | **0.7%**，几乎全是 `Type *p` | ✗ |
| `NULL` | 大量 | 31；同时大量使用 `= 0` | 部分 |

## 画像对照

- **P2P/网络协议经验**：强；OpenNap 是 Napster 协议的开源重实现，且存在 Win32 构建文件。
- **Windows**：有明确 `#ifdef WIN32` / Winsock 代码，但项目主体是跨平台 C 服务端，不是 Windows 桌面 C++ 客户端。
- **时区与身份**：`drscholl` 是化名/用户名，没有可靠生年、地点或真实姓名。
- **代码风格**：`if (x)` 和 Allman 比例与 Satoshi 接近，但其余差异很大：tab、纯 C、块注释、指针星号贴变量、无 C++ 命名体系。

## 评级

**P2P：强；协议/网络：强；代码局部括号：接近；Windows C++：弱；代码总指纹：不匹配；身份/时区：不可核。**

OpenNap 的价值主要在于：它证明“`if (x)` + 行首花括号”并不专属于 Satoshi；真正有区分力的是 4 空格无 tab、纯 `//`、C++ C 前缀类、匈牙利变量和 `f` 布尔前缀的组合。
