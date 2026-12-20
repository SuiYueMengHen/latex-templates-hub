# 博士学位研究计划书极简模板（phd_proposal.cls） — 使用与编译指南

> **English Title**: Minimalist PhD Research Proposal Class (phd_proposal.cls, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Noga H. Rotman 编写的极简博士研究计划书文档类（r02b/Latex-PhD_Proposal_Template，MIT 协议，仅 8.9 KB）。封装导师、学院、可选徽标、摘要与正文章节结构，并提供 widemargins、newpage 及 removefigures/draft 等实用选项，便于应对高校限页数且不含插图的提交规定。已移除示例校徽图片并注释可选 \logo 行。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `phd_proposal_example.tex` |
| **核心类/样式** | `phd_proposal.cls + phd_proposal.sty` |
| **示例页数** | 2 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Noga H. Rotman · [r02b/Latex-PhD_Proposal_Template](https://github.com/r02b/Latex-PhD_Proposal_Template) (`e2331838`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/phd-proposal
latexmk -norc -no-shell-escape -pdf phd_proposal_example.tex
```

### 手动分步编译

```bash
cd papers/phd-proposal
pdflatex phd_proposal_example.tex && pdflatex phd_proposal_example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `widemargins` | 页边距 | `示例` | 启用更宽的审阅边距 |
| `newpage` | 摘要分页 | `示例` | 标题摘要页后自动换页 |
| `draft / removefigures` | 去图模式 | `可选` | 方便统计不含插图的正文页数 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需学校徽标，可将图片放入 figures/logo.png 并取消注释 \logo{png}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [r02b/Latex-PhD_Proposal_Template](https://github.com/r02b/Latex-PhD_Proposal_Template) (`e2331838`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已注释示例中的 \logo{png}，确保无本地徽标文件时也能零报错直接编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
