# kaobook 旁注风格学术书籍模板 — 使用与编译指南

> **English Title**: kaobook  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 KOMA-Script 打造的高级英文书籍与报告模板，主打宽边栏旁注（marginnote）、旁注图表（marginfigure/margintable）、侧边引用（sidecite）、章节目录与精美的 Part 扉页。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📘 书籍与教材（Books & Textbooks） |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/documentation/main.tex` |
| **核心类/样式** | `kaobook.cls` |
| **示例页数** | 42 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | Federico Marotta · [fmarotta/kaobook](https://github.com/fmarotta/kaobook) (`22225a17`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd books/kaobook/examples/documentation
TEXINPUTS="$(pwd)/../..//:" latexmk -pdf main.tex
```

### 方式二：手动分步编译

```bash
cd books/kaobook/examples/documentation
export TEXINPUTS="$(pwd)/../..//:" && pdflatex main.tex && biber main && makeindex main && pdflatex main.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`pdflatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `open` | `any` / `right` / `left` | `right` | 章节起始页奇偶规则 |
| `secnumdepth` | 整数 | `1` | 章节编号深度 |
| `bibliography` | `biber` | `biber` | 默认使用 biblatex + biber |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- **关键路径提示**：编译 `examples/*/` 下的示例时必须将仓库根目录加入 `TEXINPUTS`（如 `TEXINPUTS="../../:"`），否则会报 `kaobook.cls not found`！且使用 `&&` 连接多条命令时务必 `export TEXINPUTS=...`。
- 新建个人项目时，建议直接把 `kao.sty`、`kaobook.cls`、`kao*.sty` 复制到你的项目根目录。
- 旁注使用 `\sidenote{...}` 或 `\marginnote{...}`，侧边图片使用 `\begin{marginfigure}`。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **报 `kaobook.cls not found`**：在示例目录执行 `export TEXINPUTS="$(pwd)/../..//:"` 后再运行 `latexmk -pdf main.tex`。
- **交叉引用或参考文献未生成**：按顺序跑 `pdflatex -> biber -> makeindex -> pdflatex`。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
