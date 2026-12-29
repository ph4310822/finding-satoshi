# Justin Frankel / WASTE 复核

## 当前结论

WASTE 的公开项目资料确认它是一个高相关的早期 P2P/暗网项目，但本轮无法取得 1.4 source zip 的文件本体，因此没有虚构代码统计。WASTE 项目在 SourceForge 的历史文件中明确存在 `OldFiles/1.4-source.zip`；当前 SourceForge 与其下载镜像在本环境返回 403，Wayback 只返回下载重定向页。

## 已核实

- [WASTE SourceForge 历史文件页](https://sourceforge.net/projects/waste/files/OldFiles/#1)列出 `1.4-source.zip`。
- WASTE 是 Justin Frankel 设计的加密/私密 P2P 网络；其项目历史与 Windows/Linux/macOS 客户端有关。
- 代码样本受限：不能把网络上同名的 `waste` 仓库或后来的第三方 fork 当作 Frankel 原始代码。

## 画像判断

| 轴 | 判断 |
|---|---|
| P2P 经验 | 强：Gnutella(2000)、WASTE(2003) |
| Windows C++ | 高概率，但本轮未取得原始源码统计 |
| 密码学 | 强：WASTE 包含身份/密钥与私密网络设计 |
| 时区 | 美国，画像方向可接受 |
| 生年 | 1978，窗口上沿 |
| 公开曝光 | 很高；与低曝光画像不符 |
| 代码指纹 | **待源码，不判定** |

下一位优先处理有完整公开源码的 eMule/其他 Windows C++ 项目；eMule 已完成初步统计并写入 `emule-verification.md`。