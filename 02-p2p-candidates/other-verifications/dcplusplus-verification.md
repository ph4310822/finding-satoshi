# DC++（Jacek Sieka）代码指纹复核

## 结论

DC++ 是重要的早期 Windows C++ P2P 项目，但代码风格只有部分接近 Bitcoin v0.1，且作者在波兰，时区不符合 Satoshi 的活动时间拟合。它不进入强候选。

## 样本

使用公开的历史 DC++ 代码镜像 [BackupTheBerlios/ldcpp-svn](https://github.com/BackupTheBerlios/ldcpp-svn)，390 个 C/C++ 文件、125,512 行代码。另以较新的 StrongDC 镜像作交叉参考，但主统计使用较老的 ldcpp 样本。

## 统计

| 特征 | Bitcoin v0.1 | DC++ 历史样本 | 判断 |
|---|---:|---:|---|
| 缩进 | 4 空格，tab 0 | tab **73.2%** | ✗ |
| `if (x)` | 约 100% | 36.1% | ✗ |
| `if(x)` | 0 | 62.5% | ✗ |
| Allman 花括号 | 约 55% | 40.1% | 部分接近 |
| 注释 | `//` 主导 | `//` 17,683，`/*` 6,551 | ✓ 方向一致 |
| `BOOL bFoo` | 0 | **365** | ✗ |
| 匈牙利前缀 | n/str/psz 较多 | n=33.2、str=0.7、psz=1.2/千行 | 部分接近 |
| `m_` | 95.5/千行 | 68.8/千行 | 接近 |
| C 前缀类名 | 76 | **161** | ✓ |
| 指针 `Type* p` | 约 91% | 77.5% | 接近 |
| `NULL`/`nullptr` | 446/0 | 3,239/0 | ✓ |

## 画像对照

- **P2P 经验**：强，DC++ 自 2001 年起是 Direct Connect 客户端。
- **Windows C++**：强。
- **代码风格**：比 Rohrer 明显更接近；`m_`、C 前缀类名、类型侧指针、`NULL`、`//` 注释均吻合。但 tab 缩进、`if(x)`、`BOOL bFoo` 是明显冲突。
- **平台框架**：DC++ 使用 Windows/WTL/ATL 体系，不是 Bitcoin 的 wxWidgets；不过比 MFC 项目更接近“轻量 Win32 C++”路线。
- **地点**：Jacek Sieka 为波兰开发者，欧洲时区与 Satoshi 的 UTC-5/UTC-8 偏好冲突。
- **生年**：未核实。

## 评级

**P2P：强；Windows C++：强；代码局部风格：中等；时区：冲突；生年：未知。**

DC++ 说明：单看核心 C++ 习惯，欧洲 Windows 开发者也可能与 Bitcoin v0.1 共享 C 前缀、`m_`、类型侧指针和 `NULL` 的传统；但 Satoshi 的 4 空格和 `if (x)` 组合仍然更特殊。
