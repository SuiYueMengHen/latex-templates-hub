# 英国 EPSRC 科研基金申报书模板 — 使用与编译指南

> **English Title**: UK EPSRC Research Grant Proposal Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向英国工程与自然科学研究委员会（EPSRC）基金申报的简洁 LaTeX 文档类（DilhanM/epsrc_latex，MIT 协议）。支持高亮批注（\hl）、橙色侧边待办（\todo）、自动待办清单（listoftodos）及双独立参考文献分组（\citeA 与 \citeB）。本仓库已将 placeholder_image.pdf 移入 figures/ 以适配 Git 追踪，零改动 .gitignore。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `epsrc.tex` |
| **核心类/样式** | `epsrc.cls` |
| **示例页数** | 6 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | DilhanM · [DilhanM/epsrc_latex](https://github.com/DilhanM/epsrc_latex) (`1031cae3`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/epsrc-grant
latexmk -norc -no-shell-escape -pdf epsrc.tex
```

### 手动分步编译

```bash
cd homework-exams/epsrc-grant
pdflatex epsrc.tex && bibtex epsrc && pdflatex epsrc.tex && pdflatex epsrc.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\citeA / \citeB` | 双文献引用 | `-` | 分别归入首页与文末两份参考文献表 |
| `\hl / \todo` | 审校辅助宏 | `-` | 高亮正文并生成橙色侧边待办清单 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 定稿提交前请移除全部 \todo / \hl 批注并对照最新 EPSRC / UKRI 篇幅指南。
- 如需插入申报图表，将文件放入 figures/ 目录并用 \includegraphics 引用。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [DilhanM/epsrc_latex](https://github.com/DilhanM/epsrc_latex) (`1031cae3`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，多遍运行 pdfLaTeX 与 bibtex 后双文献表自动就位。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
