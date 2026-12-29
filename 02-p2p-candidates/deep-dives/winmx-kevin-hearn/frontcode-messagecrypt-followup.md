# Frontcode MessageCrypt 实物档案

## 取得的文件

Wayback 成功取得 `mcrypt10b.exe` / `mcrypt10bexp.exe`，即 Frontcode MessageCrypt v1.0 beta 的 WinZip 自解压安装包：

- 文件大小：1,001,472 bytes；
- PE32 Intel 80386 Windows 自解压程序；
- 外层自解压程序 PE 时间戳：1997-07-16（这是 WinZip 自解压器的旧构建时间，不能当作 MessageCrypt 发布时间）；
- 压缩包内部文件时间集中在 **2000-06-14**；
- `DATA.TAG` 明确写 `Company=Frontcode Technologies`、`Application=MessageCrypt`；
- 内含 `MessageCrypt.exe`、`QuickScram.exe`、安装帮助、授权和配置文件。

本轮再次从另一条 2000-08-21 快照取得同一包，确认文件稳定存在；`mcrypt10b.exe` 和 `mcrypt10bexp.exe` 在当前档案中是同一 1,001,472-byte 安装包。`Blowfish.exe`、`QuickScram.exe` 独立下载路径未取得，分别返回 404/429。

## 直接文字证据

内部 `readme.txt` 写明：

```text
MessageCrypt version 1.0 beta
Copyright (C) 2000 Frontcode Technologies
```

它还明确写出：

- 目标系统为 Windows 95/OSR2、Windows 98/98SE，NT 未测试；
- 需要 `mfc42.dll` 和 `msvcrt.dll`；
- 使用 proprietary QuickScram 算法；
- 美国/加拿大用户可下载 Blowfish plugin；
- 计划通过 `mcalgos.html` 提供算法插件；
- bugreport/support 地址使用 `@frontcode.com`；
- 默认安装目录是 `C:\Program Files\MessageCrypt\`。

前面取得的产品页还说明 MessageCrypt 使用 Blowfish，并将文本从 base-94 转成 base-256、加密后再转 base-91 传输；计划中的 one-time-pad plugin 被描述为正确实现时“virtually unbreakable”。

## 对 Kevin Hearn 的意义

这不是 WinMX 主客户端，也没有个人署名，因此不能把 MessageCrypt 代码直接归给 Hearn。但它是带 Frontcode 公司 provenance、2000 年内部文件时间、MSVC/MFC 依赖和加密产品技术说明的实物：

- Frontcode 确实在 2000 年开发 Windows 原生加密软件；
- 公司技术栈明确包含 MFC42/MSVCRT；
- 团队有 Blowfish、插件化算法、字符编码和 keyset 的实际产品经验；
- 与 Hearn 作为 Frontcode President、WinMX 架构负责人相容，但仍不足以证明 Hearn 亲自编写 MessageCrypt。

## 与 Bitcoin 画像

- 年代：2000，匹配；
- 平台：Windows 95/98/NT，匹配；
- 语言/工具链：MFC42/MSVCRT，强烈暗示 Visual C++，但 `MessageCrypt.exe` 尚未从 InstallShield CAB 中单独提取；
- 密码学：Blowfish、QuickScram、keyset、插件化算法，团队能力匹配；
- 个人代码：不可归属，不能测量缩进、括号或命名；
- 冲突：产品使用 MFC，不是 Bitcoin 的 wxWidgets。

这条证据将 Frontcode 的加密和 C++/Windows 技术栈从网页描述推进到带时间和公司元数据的安装包实物，但作者归属仍必须保持谨慎。