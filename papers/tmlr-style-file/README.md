# TMLR 机器学习研究汇刊官方论文模板 — 使用与编译指南

> **English Title**: TMLR (Transactions on Machine Learning Research) Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

机器学习领域主流开放获取期刊 TMLR 官方 LaTeX 样式包（JmlrOrg/tmlr-style-file，Apache-2.0 协议）。包含 tmlr.sty、tmlr.bst 与完整机器学习数学符号表 math_commands.tex，一行宏包选项即可切换双盲审稿、arXiv 预印本与正式录用版本。本仓库已将示例 main.tex 中编辑部真实邮箱替换为占位符（editor*@university.example），并排除预编译 PDF。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `tmlr.sty` |
| **示例页数** | 7 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | TMLR / JMLR Org · [JmlrOrg/tmlr-style-file](https://github.com/JmlrOrg/tmlr-style-file) (`7bf90efe`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/tmlr-style-file
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd papers/tmlr-style-file
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\usepackage{tmlr}` | 双盲投稿模式 | `默认` | 隐藏作者信息并显示 Under review 页眉 |
| `\usepackage[preprint]{tmlr}` | 预印本模式 | `-` | 公开作者用于 arXiv 发布的清爽版 |
| `\usepackage[accepted]{tmlr}` | 录用终稿模式 | `-` | 需配合 \month 与 \year 标注发表年月 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 请原样保留 tmlr.sty 与 tmlr.bst，避免修改行距、字号与页边距以免触发期刊格式退稿。
- 示例 main.tex 中已脱敏邮箱，实际投稿前请按 OpenReview 要求填入正式作者与机构。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [JmlrOrg/tmlr-style-file](https://github.com/JmlrOrg/tmlr-style-file) (`7bf90efe`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 首次在只读 TEXMFVAR 环境编译时若触发字体缓存写入提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
