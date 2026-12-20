# 日本冲绳科学技术大学院大学 OIST 四栏横版 baposter 海报（无徽标版） — 使用与编译指南

> **English Title**: OIST 4-Column Landscape baposter Template (Japan, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源自日本冲绳科学技术大学院大学（OIST）官方海报仓库的 Baposter 2 四栏横版模板（oist/LaTeX-template-OIST-posters，MIT 协议）。采用白底绯红圆角渐变标题栏与 Palatino 衬线字体，网格跨栏（span）与底端对齐（bottomaligned）简洁清晰。本仓库仅收录纯源码 5 个文件（53.4 KB），移除 28 MB 示例位图与校徽并替换为轻量占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `Poster_Template.tex` |
| **核心类/样式** | `baposter.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Jeremie Gillet (OIST) · [oist/LaTeX-template-OIST-posters](https://github.com/oist/LaTeX-template-OIST-posters) (`201bed79`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/oist-poster
latexmk -norc -no-shell-escape -pdf Poster_Template.tex
```

### 手动分步编译

```bash
cd posters/oist-poster
pdflatex Poster_Template.tex && bibtex Poster_Template && pdflatex Poster_Template && pdflatex Poster_Template
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `columns` | 网格列数 | `4` | baposter 最多支持 6 列 |
| `OIST` | 主题色 | `#C80019` | 可在 Poster_Template.tex 顶部自由替换色值 |
| `baposter.cls` | 海报文档类 | `-` | 内置网格定位、圆角边框与渐变标题栏 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需切换竖版 A0，修改 \documentclass 中的 landscape 为 portrait 并调整列数。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [oist/LaTeX-template-OIST-posters](https://github.com/oist/LaTeX-template-OIST-posters) (`201bed79`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；已清理 UPSTREAM_README.md 中的个人邮箱。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
