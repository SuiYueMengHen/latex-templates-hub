# arxiv-style 经典预印本论文模板 — 使用与编译指南

> **English Title**: arXiv Style Preprint  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 上最受欢迎的轻量 arXiv 预印本样式（仅单文件 `arxiv.sty`），顶部横线标题区、多作者机构排版、居中摘要框、三线表与标准 BibTeX 引用，几乎零依赖、秒级编译。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📄 学术论文与预印本（Papers & Preprints） |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `template.tex` |
| **核心类/样式** | `arxiv.sty (配合 article)` |
| **示例页数** | 3 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | George Kour · [kourgeorge/arxiv-style](https://github.com/kourgeorge/arxiv-style) (`92051469`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd papers/arxiv-style
latexmk -pdf template.tex
```

### 方式二：手动分步编译

```bash
cd papers/arxiv-style
pdflatex template.tex && bibtex template && pdflatex template.tex && pdflatex template.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`pdflatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\headeright{...}` | 文本 | `A Preprint` | 首页右上角标记 |
| `\undertitle{...}` | 文本 | `A Preprint` | 标题下方副标 |
| `\shorttitle{...}` | 文本 | — | 页眉短标题 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 默认使用 **pdfLaTeX** 编译，保持包精简以确保直接打包上传 arXiv 零报错。
- 表格建议用 `booktabs` 三线表，图片使用 PDF/PNG 矢量/高清图并保留 `\label`。
- 如果需要中文支持，可切换至 `ctex` + XeLaTeX 或使用同目录下的 `elegantpaper`。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **`orcid.pdf` 缺失**：确保 `orcid.pdf` 与 `template.tex` 在同一目录。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
