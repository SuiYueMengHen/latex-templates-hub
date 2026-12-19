# latex-homework 经典课程作业模板 — 使用与编译指南

> **English Title**: LaTeX Homework Template  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 上广受欢迎的轻量课程作业模板（MIT 协议），自带大气的封面标题页、自动页眉页脚、结构化的 `homeworkProblem` 与解答环境，支持插图与多步公式推导。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📐 作业与试卷（Homework & Exams） |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `homework.tex` |
| **核心类/样式** | `单文件（基于 article）` |
| **示例页数** | 7 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | Josh Davis (jdavis) · [jdavis/latex-homework-template](https://github.com/jdavis/latex-homework-template) (`e13596d5`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd homework-exams/latex-homework
latexmk -pdf homework.tex
```

### 方式二：手动分步编译

```bash
cd homework-exams/latex-homework
pdflatex homework.tex && pdflatex homework.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`pdflatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\hmwkTitle` | 文本 | `Homework\ #2` | 作业标题 |
| `\hmwkClass` | 文本 | `Calculus` | 课程名称 |
| `\hmwkDueDate` | 文本 | 日期 | 截止时间 |
| `\hmwkAuthorName` | 文本 | 姓名 | 学生姓名 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 使用 **pdfLaTeX** 编译；如需写中文作业，将 `\documentclass{article}` 替换为 `ctexart` 并改用 XeLaTeX。
- 用 `\begin{homeworkProblem}[Problem N]` 可以手动指定任意题号。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **缺少 `images/` 示例图**：删掉示例中的图片引用或替换为自己的图片路径即可。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
