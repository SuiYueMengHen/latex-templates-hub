# sb2nov/resume 极简工程师单页简历 — 使用与编译指南

> **English Title**: sb2nov Software Engineer Resume  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

大名鼎鼎的 Jake's Resume 鼻祖模板，仅一个 `.tex` 文件、纯黑白高密度排版、对 ATS（招聘系统自动解析）极其友好，pdfLaTeX 不到 1 秒出稿。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 👤 简历（Resumes & CVs） |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sourabh_bajaj_resume.tex` |
| **核心类/样式** | `单文件（基于 article）` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | Sourabh Bajaj (sb2nov) · [sb2nov/resume](https://github.com/sb2nov/resume) (`7b70fe14`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd resumes/sb2nov-resume
latexmk -pdf sourabh_bajaj_resume.tex
```

### 方式二：手动分步编译

```bash
cd resumes/sb2nov-resume
pdflatex sourabh_bajaj_resume.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`pdflatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\resumeSubheading` | 4 个参数 | — | 公司/学校、地点、职位/学位、时间 |
| `\resumeItem` | 标题 / 内容 | — | 精炼的 STAR 法则经历要点 |
| `\resumeSubItem` | 标题 / 内容 | — | 项目或技能子项 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 使用 **pdfLaTeX** 编译，保持所有内容严格控制在 **1 页** 内。
- 帮用户定制简历时，优先改写 `\resumeItem` 里的量化成果，不要随意破坏页边距参数。
- 如需输入特殊字符（如 `%`、`$`、`&`、`#`、`_`），务必进行 LaTeX 转义。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **意外变成 2 页**：略微缩短项目要点文案，或微调 `\addtolength{\textheight}{...}` 与 `\vspace`。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
