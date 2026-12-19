# ElegantPaper 工作论文模板 — 使用与编译指南

> **English Title**: ElegantPaper  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

ElegantLaTeX 家族的论文成员，主打清爽的版面比例、开箱即用的中英文切换、美观的回归/学术三线表与简洁定理环境，非常适合课程论文、研究草稿与工作论文。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📄 学术论文与预印本（Papers & Preprints） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `elegantpaper-cn.tex` |
| **核心类/样式** | `elegantpaper.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | ElegantLaTeX · [ElegantLaTeX/ElegantPaper](https://github.com/ElegantLaTeX/ElegantPaper) (`40275032`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd papers/elegantpaper
latexmk -xelatex elegantpaper-cn.tex
```

### 方式二：手动分步编译

```bash
cd papers/elegantpaper
xelatex elegantpaper-cn.tex && bibtex elegantpaper-cn && xelatex elegantpaper-cn.tex && xelatex elegantpaper-cn.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `lang` | `cn` / `en` | `en` | 中英文语言模式 |
| `chinesefont` | `ctexfont` / `founder` / `nofont` | `ctexfont` | 中文字体方案 |
| `bibstyle` | `numeric` / `authoryear` 等 | 默认 | 文献引用风格 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 写中文论文请从 `elegantpaper-cn.tex` 起步并用 **XeLaTeX** 编译；英文可从 `elegantpaper-en.tex` 起步。
- 表格默认采用 `booktabs` 规范，避免使用多余竖线。
- 引用使用 `reference.bib`，改完文献记得重新运行 `bibtex`。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **中文字体报错**：如遇字体缺失，在 `\documentclass` 中显式指定 `chinesefont=ctexfont` 或检查系统 CJK 字体。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
