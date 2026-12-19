# 经典力学（高显）风格教材模板 — 使用与编译指南

> **English Title**: Gaoxian Classical Mechanics Textbook  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 ctexbook 原创制作的中文科技教材模板（gaoxian-cm.cls），复刻科学出版社《经典力学》的版面几何、字体体系、页眉页码、章节层次、浅灰徽章跨页例题框、框选核心公式、按页带圈脚注与章末习题排版。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📘 书籍与教材（Books & Textbooks） |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `gaoxian-cm.cls` |
| **示例页数** | 18 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | SuiYueMengHen (Original Local Template) · 本仓库原创模板（用户本地收集） |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd books/gaoxian-classical-mechanics
latexmk
```

### 方式二：手动分步编译

```bash
cd books/gaoxian-classical-mechanics
xelatex main.tex && xelatex main.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `fontset` | `auto` / `mac` / `fandol` | `auto` | 自动选择 macOS 原生宋黑体或 TeX Live Fandol 字体 |
| `period` | `dot` / `circle` | `dot` | 科技书实心圆点句号或标准空心句号 |
| `openany` / `openright` | — | `openany` | 章可起于奇/偶页，或仅起于奇数页 |
| `colorlinks` | `false` / `true` | `false` | 纯黑印刷风（保留超链接）或彩色超链接 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 必须使用 **XeLaTeX** 编译，切勿切换到 pdfLaTeX。
- 保留 `gaoxian-cm.cls` 中的物理宏，正文中微分算子用 `\dd`、自然底数用 `\ee`、虚数单位用 `\ii`、矢量用 `\vv{F}`。
- 扉页、版权页、前言、绪论、附录分别使用 `\maketitlepage`、`bookinfopage`、`preface`、`\introchapter`、`\startappendix`。
- 三线表表头统一用 `\gxth{列名}`，表身建议开启 `\gxtablefont`（10pt 宋体）。
- 在 Linux / CI 环境若无 macOS 字体，请传 `\documentclass[fontset=fandol]{gaoxian-cm}`。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **字体报错**：非 macOS 系统改为 `\documentclass[fontset=fandol]{gaoxian-cm}`。
- **目录或公式编号未更新**：运行两遍 `xelatex main.tex` 或直接使用 `latexmk`。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
