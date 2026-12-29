# Frontcode 二进制交叉核查

## 新取得：`combine.exe`

Wayback 快照：`http://www.frontcode.com/download/combine.exe`，2001-08-07。

- PE32 Intel 80386 GUI；
- 14,848 bytes；
- 4 个 section；
- PE timestamp：2000-04-15 10:03:04 UTC；
- SHA-256：`d5f63463d8e70749d5951414be9d8a81536b75034af23b0f48e3450a77c2b134`；
- 直接导入：`MFC42.DLL`、`MSVCRT.dll`、`KERNEL32.dll`、`USER32.dll`、`SHELL32.dll`；
- 资源字符串：`Combine Version 0.8`；
- `CompanyName=Frontcode Technologies`；
- `FileDescription=Combine Application`；
- `InternalName=Combine`；
- `OriginalFilename=Combine.EXE`；
- `ProductName=Combine Application`；
- `ProductVersion=1, 0, 0, 1`；
- `Copyright (C) 2000 Frontcode Technologies`。

功能文字称它从每行一个单词的 plain-text 文件生成两词或两/三词组合，是一个小型 Windows GUI/MFC 工具，不是 P2P 客户端。

## 与 Serverless 的交叉意义

`combine.exe` 和 `serverless.exe` 都具备：

- PE32 Intel 80386 GUI；
- MFC42/MSVCRT 直接依赖；
- Frontcode Technologies 公司版权/版本资源；
- `ProductVersion=1, 0, 0, 1`；
- 2000–2001 年产品时间线。

这说明 MFC/MSVCRT 是 Frontcode 多个 Windows GUI 产品的公司级共性，而不是可以直接当作 Hearn 个人风格的证据。`serverless.exe` 额外使用 WSOCK32 并有 host cache/connection/port 字符串，证明其网络组件属性；`combine.exe` 则证明同一公司也用相似 MFC 产品模板发布非网络小工具。

## 与 Bitcoin 画像

支持：Windows x86、MFC-era C++ 产品环境、2000 年代早期。

冲突/未知：

- 这些文件属于公司产品，均无 Hearn 署名；
- 代码源码不可得；
- 不能统计个人缩进、括号、命名或类前缀；
- 公司共同资源模板不应回填为 Hearn 个人指纹；
- Combine 不是 P2P 程序，不能把其功能经验算作协议经验。

## 结论

`combine.exe` 提供了 Frontcode 公司级 MFC/Visual C++ 时代产品模板的独立交叉样本，增强了“Frontcode 技术栈”判断，却同时削弱了把 MFC 直接归为 Hearn 个人风格的可能性。