# 俄勒冈大学森绿三栏 tikzposter 学术海报（无徽标版） — 使用与编译指南

> **English Title**: University of Oregon Forest-Green tikzposter Template (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 tikzposter 构建的俄勒冈大学科学计算学术海报模板（ZaydH/uo_poster_template，MIT 协议）。采用沉稳清新的森绿标题栏与圆角卡片布局，适合计算机科学、物理与工程领域国际会议展示。本仓库已移除 img/uo_logo.pdf 校徽与预览图，示例插图直接复用 TeX Live 内置 example-image。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `uo_poster_template.tex` |
| **核心类/样式** | `tikzposter + uo-theme.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Zayd Hammoudeh · [ZaydH/uo_poster_template](https://github.com/ZaydH/uo_poster_template) (`5a49a77f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/uo-poster
latexmk -norc -no-shell-escape -pdf uo_poster_template.tex
```

### 手动分步编译

```bash
cd posters/uo-poster
pdflatex uo_poster_template.tex && bibtex uo_poster_template && pdflatex uo_poster_template && pdflatex uo_poster_template
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `uo-theme.sty` | 主题样式 | `-` | 集中定义森绿配色、标题栏与圆角卡片样式 |
| `refs.bib` | 参考文献 | `-` | 标准 BibTeX 引用示例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可按会议尺寸要求在 \documentclass 中调整 a0paper / portrait / landscape 参数。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [ZaydH/uo_poster_template](https://github.com/ZaydH/uo_poster_template) (`5a49a77f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；如需放置校徽可在 uo-theme.sty 顶部恢复 \includegraphics。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
