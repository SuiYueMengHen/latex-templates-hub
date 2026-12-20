# 极简现代学术专著与教材模板（Michaillat） — 使用与编译指南

> **English Title**: Minimalist Academic Monograph & Book Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

伦敦政经学院 Pascal Michaillat 发布的极简学术专著与教材模板（pmichaillat/latex-book，MIT 协议）。摒弃繁琐色块与装饰框，追求高可读性纸面与屏幕阅读体验，内含 9 章示范正文、3 个附录、命题/定理/证明环境、统一矢量图册 figures.pdf 与 book.bst 参考文献样式。本仓库已将 figures.pdf 置于 figures/ 目录并添加 \graphicspath{{figures/}} 以适配 Git 追踪。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `book.tex` |
| **核心类/样式** | `book.sty` |
| **示例页数** | 69 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Pascal Michaillat · [pmichaillat/latex-book](https://github.com/pmichaillat/latex-book) (`31838bf4`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/pmichaillat-latex-book
latexmk -norc -no-shell-escape -pdf book.tex
```

### 手动分步编译

```bash
cd books/pmichaillat-latex-book
pdflatex book.tex && bibtex book && makeindex book && pdflatex book.tex && pdflatex book.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `book.tex` | 主控文件 | `-` | 管理书名、作者、分部与章节引入顺序 |
| `book.sty / book.bst` | 版式与文献样式 | `-` | 集中维护字体、标题、边距与文献格式 |
| `figures/figures.pdf` | 矢量图册 | `-` | 按页码存放插图，通过 page=N 引用 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 替换插图时保持 figures/figures.pdf 每页一图，或在正文中改用普通 \includegraphics{figures/fig1.pdf}。
- 如需中文专著版，可将引擎切换为 XeLaTeX 并结合 ctex 宏包适配中文字体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [pmichaillat/latex-book](https://github.com/pmichaillat/latex-book) (`31838bf4`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在只读 TEXMFVAR 沙箱中若触发字体生成权限错误，请指定可写 TEXMFVAR 与 VARTEXFONTS。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
