# ElegantBook 优雅书籍模板 — 使用与编译指南

> **English Title**: ElegantBook  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由 ElegantLaTeX 团队维护的经典书籍模板，内置多套配色主题（green/cyan/blue/gray/black）、fancy/simple 两种定理框模式、代码高亮、封面定制及中英文双模式切换。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📘 书籍与教材（Books & Textbooks） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `elegantbook-cn.tex` |
| **核心类/样式** | `elegantbook.cls` |
| **示例页数** | 29 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | ElegantLaTeX · [ElegantLaTeX/ElegantBook](https://github.com/ElegantLaTeX/ElegantBook) (`8b90c11e`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd books/elegantbook
latexmk -xelatex elegantbook-cn.tex
```

### 方式二：手动分步编译

```bash
cd books/elegantbook
xelatex elegantbook-cn.tex && biber elegantbook-cn && xelatex elegantbook-cn.tex && xelatex elegantbook-cn.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `lang` | `cn` / `en` | `en` | 切换中英文引导词与标点规范 |
| `color` | `green`/`cyan`/`blue`/`gray`/`black` | `green` | 全局主色调主题 |
| `mode` | `fancy` / `simple` | `fancy` | 彩框定理模式或简洁排版模式 |
| `device` | `normal` / `pad` | `normal` | 普通印刷纸张或平板阅读比例 |
| `chinesefont` | `ctexfont` / `founder` / `nofont` | `ctexfont` | 中文字体方案 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 中文版入口为 `elegantbook-cn.tex`，务必使用 **XeLaTeX** 编译，英文版 `elegantbook-en.tex` 亦可用 pdfLaTeX。
- 定理类环境默认采用 `\begin{theorem}{标题}{标签}` 语法（注意标签参数不是 `\label{}`）。
- 引用参考文献需配合 `biber`（如无参考文献变更可直接用 `latexmk -xelatex`）。
- 本模板使用 LPPL-1.3c 协议，若大幅修改 `elegantbook.cls` 后再分发请按协议重命名。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **中文字体缺失**：尝试设置 `chinesefont=ctexfont` 或检查系统字体。
- **引用显示 `[?]`**：确认已运行 `biber elegantbook-cn` 后再次运行 XeLaTeX。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
