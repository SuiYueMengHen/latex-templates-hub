# Tufte-LaTeX 经典边注书籍与讲义类 — 使用与编译指南

> **English Title**: Tufte-LaTeX Book & Handout Classes  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

经典 Tufte-LaTeX 文档类官方仓库（Tufte-LaTeX/tufte-latex，Apache-2.0 协议；附带 tufte.bst 为 LPPL-1.0+ 协议）。受 Edward R. Tufte 著作版式启发，同时提供 tufte-book 与 tufte-handout 两大文档类，主打宽边栏注释（\sidenote）、边栏引用（\cite）、全宽图表（figure*）与清爽 booktabs 三线表。本仓库保留完整矢量示例图（目录名由 graphics/ 调整为 images/ 以适配仓库追踪规则），已剔除未被引用的第三方 PNG 图片。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sample-book.tex` |
| **核心类/样式** | `tufte-book.cls` |
| **示例页数** | 42 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | Kevin Godby, Bil Kleb, Bill Wood · [Tufte-LaTeX/tufte-latex](https://github.com/Tufte-LaTeX/tufte-latex) (`efb8c8e8`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/tufte-latex
latexmk -norc -no-shell-escape -pdf sample-book.tex
```

### 手动分步编译

```bash
cd books/tufte-latex
pdflatex sample-book.tex && bibtex sample-book && pdflatex sample-book && pdflatex sample-book
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `twoside / oneside` | 双面 / 单面 | `oneside` | 控制书籍奇偶页边注方向 |
| `justified` | 两端对齐 | `raggedright` | 默认左对齐减少窄栏词距拉伸 |
| `notoc` | 关闭定制目录 | `false` | 恢复 LaTeX 默认目录样式 |
| `\sidenote[num][off]{text}` | 边注命令 | `-` | 自动编号并在右侧宽栏排印注释 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 需编译讲义版时将入口改为 sample-handout.tex，主类替换为 tufte-handout。
- 附带 tufte.bst 采用 LPPL-1.0+ 协议，请勿随意改动其原始文件名或版权声明。
- 浮动物体过多触发 Too many unprocessed floats 时，在文档中调用 \morefloats。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [Tufte-LaTeX/tufte-latex](https://github.com/Tufte-LaTeX/tufte-latex) (`efb8c8e8`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 样本中部分窄栏标题或超长网址会产生少量 Overfull hbox 提示，属正常排版现象，可配合 \sloppy 或 microtype 微调。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
