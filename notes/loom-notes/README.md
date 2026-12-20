# Loom 织纹主动回忆学习笔记模板（Overleaf Libertinus 版） — 使用与编译指南

> **English Title**: Loom Woven Active-Recall Study Notes  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向深度学习与自我检测的开源笔记文档类（Polaris-Aeterna/loom-notes，MIT 协议，184 星）。采用靛蓝、茜红与木犀草黄三色织纹矢量封面与仿铁胆墨水暖色正文，提供挖空练习（主动回忆）、边注提问（\loose）、交叉线索（\warp）与掌握度进度条。本收录副本选用跨平台兼容的 Overleaf Libertinus 版本（loom.cls + main.tex），无需 macOS 专属字体。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `loom.cls` |
| **示例页数** | 4 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Polaris (北极甜虾) · [Polaris-Aeterna/loom-notes](https://github.com/Polaris-Aeterna/loom-notes) (`290fa404`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/loom-notes
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd notes/loom-notes
xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `loom.cls` | 核心文档类 | `-` | 定义织纹封面、配色、主动回忆框与边注宏 |
| `main.tex` | 示例笔记入口 | `-` | 展示封面、目录、挖空、问题边注与掌握度条 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须使用 XeLaTeX 编译（支持 ctex/fontspec 与 Libertinus 字体）。
- MIT 许可覆盖文档类与原始结构；编写个人笔记时保留 LICENSE 中的声明。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Polaris-Aeterna/loom-notes](https://github.com/Polaris-Aeterna/loom-notes) (`290fa404`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 上游示例第 3 页右侧边注中 \warp{key lemma} 与 \loose{is this tight enough?} 距离较近，实际写作时建议错开段落放置。
- macOS 上可能提示 PingFang SC 斜体回退警告，无缺字或排版错误。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
