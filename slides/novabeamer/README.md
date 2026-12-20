# NovaBeamer 深红阴影横幅极简学术幻灯片主题 — 使用与编译指南

> **English Title**: NovaBeamer Crimson Card Minimalist Presentation Theme (LPPL-1.3c+)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Riccardo Martelli 维护的单文件极简学术 Beamer 主题（Riccardo-Martelli/NovaBeamer-Theme，LPPL-1.3c+ 协议）。以柔和投影的深红圆角横幅作为封面、章节页与内容页标题栏，配合细灰线页脚呈现极高屏读舒适度。仓库仅 15.7 KB，已移除演示 PDF 与无关媒体图，将示例图片替换为 mwe 占位图并将示例作者名脱敏为占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `novabeamer-example.tex` |
| **核心类/样式** | `beamerthemenovabeamer.sty` |
| **示例页数** | 16 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Riccardo Martelli · [Riccardo-Martelli/NovaBeamer-Theme](https://github.com/Riccardo-Martelli/NovaBeamer-Theme) (`4ff5acba`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/novabeamer
latexmk -norc -no-shell-escape -pdf novabeamer-example.tex
```

### 手动分步编译

```bash
cd slides/novabeamer
pdflatex novabeamer-example.tex && bibtex novabeamer-example && pdflatex novabeamer-example.tex && pdflatex novabeamer-example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `aspectratio=169` | 屏幕比例 | `16:9` | 默认宽屏学术汇报比例 |
| `beamerthemenovabeamer.sty` | 主题文件 | `单文件` | 修改主色宏即可整体换肤 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 直接修改 beamerthemenovabeamer.sty 中的主色定义即可快速适配任意课题组配色。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [Riccardo-Martelli/NovaBeamer-Theme](https://github.com/Riccardo-Martelli/NovaBeamer-Theme) (`4ff5acba`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将示例图路径替换为 example-image-a 并修正扁平目录后的 novabeamer-ref 引用路径。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
