# billryan/resume 中英文优雅 XeLaTeX 简历 — 使用与编译指南

> **English Title**: Bill Ryan Resume (CN/EN)  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Bill Ryan 创建的高星经典简历模板，原生支持中文/英文（XeLaTeX + FontAwesome 图标），自带无照片版 `resume.tex` 与带照片+技能进度条版 `resume_photo.tex`，单页紧凑干练。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 👤 简历（Resumes & CVs） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `resume_photo.tex` |
| **核心类/样式** | `resume.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | Bill Ryan · [billryan/resume](https://github.com/billryan/resume) (`eadc3955`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd resumes/billryan-resume
latexmk -xelatex resume_photo.tex
```

### 方式二：手动分步编译

```bash
cd resumes/billryan-resume
xelatex resume_photo.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\name{...}` | 文本 | — | 顶部姓名 |
| `\email{...}` / `\phone{...}` / `\github{...}` | 文本 | — | 带图标的联系方式 |
| `\datedsubsection{...}{...}` | 标题 / 时间 | — | 左对齐经历标题 + 右对齐时间 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 必须使用 **XeLaTeX** 编译，保持 `fonts/` 目录与 `.tex` 同级。
- 使用 `\datedsubsection` 与 `itemize` 控制严格一页纸长度（如溢出到第 2 页请微调行距或精简描述）。
- 中文内容请引入 `ctex` 或仓库自带 `zh_CN-Adobefonts_*.sty` 并配置本机中文字体。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **照片未显示或报错**：替换同目录下的 `avatar.jpg`，或改用无照片版 `resume.tex`。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
