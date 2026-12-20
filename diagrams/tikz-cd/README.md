# tikz-cd 数学交换图权威示例与源码手册 — 使用与编译指南

> **English Title**: tikz-cd Commutative Diagrams Canonical Source & Examples  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Augusto Stoffel 维护的 tikz-cd 官方源码与完整示例手册（astoff/tikz-cd，LPPL-1.3+ 协议）。覆盖代数拓扑、范畴论与微分几何高频交换图：拉回/推出、Seifert-van Kampen 图、各类钩箭/双箭/虚箭、交叉线自动留白（crossing over）与三维纤维丛立方体，源码与渲染图左右对照，适合作为科研绘图直接抄改范例库。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `tikz-cd-doc.tex` |
| **核心类/样式** | `ltxdoc + tikz-cd.sty` |
| **示例页数** | 18 页 |
| **开源协议** | `LPPL-1.3+` |
| **作者 / 原始地址** | Augusto Stoffel · [astoff/tikz-cd](https://github.com/astoff/tikz-cd) (`ca0b856c`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-cd
latexmk -norc -no-shell-escape -pdf tikz-cd-doc.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-cd
pdflatex tikz-cd-doc.tex && pdflatex tikz-cd-doc.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `tikz-cd.sty` | 宏包入口 | `v1.0` | 加载 TikZ 与 commutative diagrams 库 |
| `tikz-cd-doc.tex` | 示例手册 | `-` | 含拉回、推出、三维立方体与自定义样式完整源码 |
| `tests/` | 测试集 | `-` | 覆盖 LaTeX / Plain TeX / ConTeXt 三种用法 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 在 Beamer frame 内使用 tikzcd 时记得添加 [fragile] 选项或启用 ampersand replacement。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3+`，原始来源为 [astoff/tikz-cd](https://github.com/astoff/tikz-cd) (`ca0b856c`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
