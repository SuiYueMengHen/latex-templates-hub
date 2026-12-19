# ustcthesis 中国科学技术大学学位论文模板 — 使用与编译指南

> **English Title**: ustcthesis (USTC)  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由 USTC LUG 维护的本/硕/博学位论文模板，采用规范的 `ustcsetup.tex` 集中配置、清晰的 `chapters/` 分章结构与 `unicode-math` 现代数学字体方案，编译干净迅速。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 🎓 学位论文（Theses & Dissertations） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `ustcthesis.cls` |
| **示例页数** | 33 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | USTC LUG · [ustctug/ustcthesis](https://github.com/ustctug/ustcthesis) (`6e442dca`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd thesis/ustcthesis
latexmk -xelatex main.tex
```

### 方式二：手动分步编译

```bash
cd thesis/ustcthesis
xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `degree` | `bachelor`/`master`/`doctor` | `doctor` | 学位类型 |
| `degree-type` | `academic` / `professional` | `academic` | 学术或专业学位 |
| `language` | `chinese` / `english` | `chinese` | 论文语言 |
| `bib-backend` | `bibtex` / `biblatex` | `bibtex` | 文献后端 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 改论文标题、作者、导师、院系与分类号请统一编辑 `ustcsetup.tex`。
- 章节文件位于 `chapters/`（如 `1-introduction.tex`、`2-figures-tables.tex`、`3-math.tex`）。
- 使用 `unicode-math` 时请避免再手动加载 `amssymb`/`bm` 产生冲突。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **`ustcthesis-doc.pdf` 与 `main.pdf`**：日常写作只需编译 `main.tex`。
- **数学字体警告**：建议在 macOS/Linux 上确保安装了 TeX Gyre Termes Math 或 XITS Math。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
