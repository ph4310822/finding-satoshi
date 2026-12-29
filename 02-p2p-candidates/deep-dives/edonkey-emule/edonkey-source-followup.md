# eDonkey2000 原始代码/二进制搜索补充

本轮搜索了 eDonkey2000 旧版本列表、MetaMachine/edonkey2000 关键词和历史下载路径。

## 新取得的文件

Macintosh Garden 镜像提供 `ed2k_1.1.2.jar`，文件内时间戳为 2002-06-05，清单中是 `com/mm/gui/...` Java class，Manifest 写明 `Created-By: 1.3.0 (Sun Microsystems Inc.)`。这不是 MetaMachine 原始 Windows C++ 客户端，而是 Java/Mac 方向的独立发行物，不能用于 McCaleb 的个人代码指纹。

## 原始 Windows 版本

- OldVersion 的 eDonkey2000 1.4 页面仍存在，但明确显示“this version doesn't currently have a file available for download”。
- eDonkey 网络资料明确把 MetaMachine 原始客户端/服务器描述为闭源、专有 C++；这一点确认了语言，但没有产生个人源码。
- 找到的 GitHub 和 eMule 资料都是后续重实现或生态项目，未发现带 MetaMachine provenance 的 C++ 快照。

因此 McCaleb 的代码轴仍是：**C++/Windows 已由项目资料确认，个人指纹无法统计，原始源码/Windows 二进制调试元数据未取得。**