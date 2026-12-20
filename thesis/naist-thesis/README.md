# 日本奈良先端科学技术大学院大学 NAIST 英文学位论文模板 — 使用与编译指南

> **English Title**: NAIST Graduate School of Information Science Thesis Template (Japan)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向日本奈良先端科学技术大学院大学（NAIST）情报科学研究科博士/硕士论文的英文模板（kmiya/naist-thesis-tmpl-en，MIT 协议）。完全基于标准 KOMA-Script（scrreprt）与模块化 .tex 文件构建，不依赖定制 .sty 宏包，易于阅读与按学校规范快速魔改。内置封面、委员会页、英文摘要、目录、图表清单、分章与论文列表。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `thesis.tex` |
| **核心类/样式** | `scrreprt (KOMA-Script)` |
| **示例页数** | 14 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Kazuki Miyahara · [kmiya/naist-thesis-tmpl-en](https://github.com/kmiya/naist-thesis-tmpl-en) (`46b1b538`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/naist-thesis
latexmk -norc -no-shell-escape -pdf thesis.tex
```

### 手动分步编译

```bash
cd thesis/naist-thesis
pdflatex thesis.tex && pdflatex thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `tex/personal_setting.tex` | 个人信息 | `-` | 集中填写论文类型、学位、专业、标题、作者与摘要 |
| `tex/setting.tex` | 版式与宏 | `-` | 配置 KOMA-Script 边距、hyperref 与交叉引用短宏 |
| `tex/cmembers.tex` | 答辩委员会 | `-` | 配置导师与审查委员表格 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需目录页包含目录自身，按上游 FAQ 将 tocbibind 的 nottoc 选项移除。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kmiya/naist-thesis-tmpl-en](https://github.com/kmiya/naist-thesis-tmpl-en) (`46b1b538`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
