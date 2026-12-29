# Ares Galaxy / Alberto Treves 复核

## 结论

Ares Galaxy 源码可获得，但它是 **Delphi/Pascal**，不是 Bitcoin v0.1 的 C++98/Win32/wxWidgets 路线。代码统计不支持候选匹配。

## 样本

使用公开 [CWBudde/AresGalaxy](https://github.com/CWBudde/AresGalaxy) 镜像：141 个 `.pas` 文件、约 157,684 行。该镜像为后续维护版本，不能把全部代码直接归给 2002 年早期作者，但足以确认语言与风格。

## 统计

- tab 开头行 901；4 空格开头 47,694。
- Pascal `if ... then`/`begin ... end` 结构，而不是 C++ 花括号；`begin` 13,792 次。
- `//` 注释 13,574，`{` 也大量承担注释/语法作用。
- 141 个文件中大量 `class`、`nil`、Pascal 类型/过程结构。

## 画像对照

P2P 经验强，但 Alberto Treves/意大利、Delphi/Kylix、欧洲时区全部与画像的 Windows C++/北美轴不符。Ares 保留为 P2P 史料，不进入代码匹配榜。
