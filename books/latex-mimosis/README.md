# latex-mimosis 极简现代专著/论文模板 — 使用与编译指南

> **English Title**: latex-mimosis  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

受 Robert Bringhurst《The Elements of Typographic Style》启发打造的轻量现代模板，默认使用 LuaLaTeX + biblatex，留白舒适、线条克制，特别适合英文专著、技术报告与博士论文。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📘 书籍与教材（Books & Textbooks） |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `Thesis.tex` |
| **核心类/样式** | `mimosis.cls` |
| **示例页数** | 17 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | Bastian Rieck · [Pseudomanifold/latex-mimosis](https://github.com/Pseudomanifold/latex-mimosis) (`54e43088`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd books/latex-mimosis
latexmk -lualatex Thesis.tex
```

### 方式二：手动分步编译

```bash
cd books/latex-mimosis
lualatex Thesis.tex && biber Thesis && lualatex Thesis.tex && lualatex Thesis.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`lualatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `fontspec` | 系统字体 | 默认 | 在 `Thesis.tex` 中可取消注释自定义主/无衬线/等宽字体 |
| `biblatex` | `biber` | 默认 | 在 `Thesis.bib` 维护文献，运行 `biber Thesis` |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 推荐使用 **LuaLaTeX** 编译（`latexmk -lualatex Thesis.tex`）。
- 正文模块化放置在 `Sources/` 目录下（如 `Abstract.tex`、`Introduction.tex`、`Title.tex`）。
- 新增章节时在 `Thesis.tex` 中通过 `\include{Sources/...}` 或 `\input{...}` 引入。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **字体警告**：若取消注释示例字体，请确认本机已安装对应 OpenType 字体。
- **文献报错**：确认安装了 `biber` 并与当前 `biblatex` 版本匹配。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
