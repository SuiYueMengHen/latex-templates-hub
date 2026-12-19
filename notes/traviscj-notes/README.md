# traviscj 极简英文课程笔记模板 — 使用与编译指南

> **English Title**: Travis C. Johnson Notes Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

零冗余、极速编译的英文课堂/技术笔记模板，适合日常速记与公式整理。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `latex_notes_template.tex` |
| **核心类/样式** | `单文件 (article)` |
| **示例页数** | 1 页 |
| **开源协议** | `Unlicense` |
| **作者 / 原始地址** | Travis C. Johnson · [traviscj/latex-notes-template](https://github.com/traviscj/latex-notes-template) (`6a2d80b3`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/traviscj-notes
latexmk -pdf latex_notes_template.tex
```

### 手动分步编译

```bash
cd notes/traviscj-notes
pdflatex latex_notes_template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `geometry` | 页边距 | `默认` | 紧凑单页笔记布局 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 pdfLaTeX 编译即可，非常适合 AI 直接生成单篇笔记。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Unlicense`，原始来源为 [traviscj/latex-notes-template](https://github.com/traviscj/latex-notes-template) (`6a2d80b3`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如需中文请改用 ctexart + XeLaTeX。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
