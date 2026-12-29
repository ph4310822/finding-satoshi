# Bryan Mayland / Gnutella clone 复核

## 作者和源码

CapnBry 旧站保留了 [Gnutella protocol reference](http://capnbry.net/gnutella/protocol.php)、[My clone](http://capnbry.net/gnutella/my_client.php) 和 `src.zip`。`gnutellatrans.pas` 版权头直接写：

```text
Copyright (C) 2000, Bryan Mayland
Created 2000.
CapnBry gnutella transport algorithm
```

源码是 Delphi 5/Pascal、WinSock/VCL，不是 C++。这一点仍是与 Bitcoin v0.1 的硬冲突。

## Clone provenance 边界

Mayland 的协议页明确写：他开始编写的是“utilizes the gnutella protocol (as of version 0.48)”的程序；描述了 `GNUTELLA CONNECT/0.4`、`GNUTELLA OK`、TTL/hop count、GUID、0x80 query、0x81 response、HTTP `/get/` 和 0x40 push。页面把它称作自己的 clone/transport component，而不是原始 Nullsoft 源码。

页面还以第一人称解释：

- “for the C guys” 的 `--`；
- C 风格 TTL 示例 `if (--hdr.TTL)`；
- “my source code”。

这能证明 Mayland 是协议逆向和 clone 的实际作者，但不能把其 Pascal 实现归给 Frankel/Pepper，也不能用 Mayland 的代码风格代表原始 Nullsoft 客户端。

## 与 Satoshi 画像对照

- Tampa、Windows 网络开发和早期 P2P：匹配；
- 2000 年代、低曝光、独立 clone：匹配；
- Delphi/Pascal：硬冲突；
- 代码里有 C 网络概念和协议理解，但不是 C++ 实现；
- 原始 Gnutella 的作者归属仍应保留为 Frankel/Pepper，而 Mayland 是第一批重构/clone 作者。

## 结论

Mayland 的来源边界已进一步明确：他是 2000 年 Gnutella v0.48 的 Delphi clone/transport 作者，而不是原始 Nullsoft 代码作者。其协议文档对 Gnutella 早期行为很有价值，但不能作为 Tom Pepper、Justin Frankel 或 Satoshi 的个人代码代理。