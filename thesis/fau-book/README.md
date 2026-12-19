# FAU-Book 德国埃尔朗根大学数学学位论文/讲义类 — 使用与编译指南

> **English Title**: FAU-Book Mathematics Thesis & Lecture Notes Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由德国埃尔朗根-纽伦堡大学（FAU）应用数学团队（FAU-AMMN）开源的学位论文与课程讲义文档类（fau-book.cls，MIT 协议）。结构清晰分离 frontmatter / mainmatter / backmatter / styles，内置清爽的薄荷绿细线章标题、参考文献（biblatex）、主题索引与德国高校声明页。已将示例正文脚注中的个人邮箱替换为占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `thesis.tex` |
| **核心类/样式** | `fau-book.cls` |
| **示例页数** | 15 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Tim Roith (FAU-AMMN) · [FAU-AMMN/fau-book](https://github.com/FAU-AMMN/fau-book) (`5d708da9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/fau-book
latexmk -norc -no-shell-escape -pdf thesis.tex
```

### 手动分步编译

```bash
cd thesis/fau-book
pdflatex thesis.tex && biber thesis && makeindex thesis && pdflatex thesis.tex && pdflatex thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `thesis.tex` | 主入口 | `-` | 组织前置页、正文章节与后置索引 |
| `styles/fau-colors.sty` | 配色定义 | `-` | 集中管理 FAU 主题配色变量 |
| `styles/fau-appearence.sty` | 版式外观 | `-` | 控制章标题、页眉页脚与定理样式 |
| `styles/fau-symbols.sty` | 数学宏 | `-` | 常用数学分析与泛函算子简写 |
| `backmatter/thesis-bibliography.bib` | 文献库 | `-` | biblatex 参考文献数据 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 入口文件为 thesis.tex，编译使用 pdfLaTeX + biber（可搭配 makeindex 生成主题索引）。
- 修改颜色与章节外观仅需编辑 styles/ 下对应 .sty 文件，无需改动 fau-book.cls。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [FAU-AMMN/fau-book](https://github.com/FAU-AMMN/fau-book) (`5d708da9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若日志提示 thesis.nls 缺失，属于未使用 nomencl 缩略语表时的正常提示，不影响 PDF 输出。
- 如需修改为英文标题页与声明，直接编辑 frontmatter/00_preamble.tex 与对应正文。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
