# THU-Beamer-Theme 清华大学 Beamer 主题 — 使用与编译指南

> **English Title**: THU Beamer Theme (Tsinghua)  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

非常经典的单样式文件（`Tsinghua.sty`）高校演示文稿模板，顶部自带章节进度导航栏、清华紫学术配色、目录自动高亮、数学公式与代码展示环境，轻量易上手。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 🎞️ 演示文稿（Beamer Slides） |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `slide.tex` |
| **核心类/样式** | `Tsinghua.sty` |
| **示例页数** | 29 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | Trinkle23897 / TUNA · [tuna/THU-Beamer-Theme](https://github.com/tuna/THU-Beamer-Theme) (`061f088d`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd slides/thu-beamer-theme
latexmk -xelatex slide.tex
```

### 方式二：手动分步编译

```bash
cd slides/thu-beamer-theme
xelatex slide.tex && xelatex slide.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\usepackage{Tsinghua}` | — | 默认 | 加载清华紫主题样式与校徽页眉 |
| `aspectratio` | `43` / `169` | `43` | 可在 documentclass 添加 `aspectratio=169` 改为宽屏 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 必须使用 **XeLaTeX** 编译以支持中文。
- 切换章节时在 `\section{...}` 中保持标题简短（2~4 字），避免顶部导航栏换行拥挤。
- 若希望使用 16:9 现代投影比例，给 `\documentclass` 增加 `aspectratio=169`。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **顶部导航栏缺失章节圆点**：连跑两遍 `xelatex slide.tex` 即可刷新 aux 目录信息。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
