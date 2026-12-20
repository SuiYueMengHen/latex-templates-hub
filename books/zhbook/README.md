# zhbook 简洁中文学术书籍模板 — 使用与编译指南

> **English Title**: zhbook Minimalist Chinese Academic Book Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向中文学术著作、教材讲义与长篇技术手册的简洁 LaTeX 书籍模板（andy123t/zhbook，MIT 协议）。使用 XeLaTeX 编译，结构完整包含封面、中英文摘要、符号表、前言、5 章示范正文、附录、参考文献（含 thuthesis 样式）与后记，演示定理/推论/证明/注/例与三线表排版。本仓库已排除 Windows 批处理脚本与预编译 PDF，并移除非 ASCII 文件名说明文本。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `zhbook.cls` |
| **示例页数** | 27 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | andy123t · [andy123t/zhbook](https://github.com/andy123t/zhbook) (`c2e0e552`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/zhbook
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd books/zhbook
xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `zhbook.cls` | 核心书类 | `-` | 管理字体、封面、章节标题与数学环境 |
| `part/chap01-05.tex` | 分章源文件 | `-` | 按章解耦正文内容便于协作撰写 |
| `thuthesis-*.bst` | 文献样式 | `-` | 支持数字与作者-年份两种引用风格 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 需在 XeLaTeX 环境下编译，如系统缺少特定英文字体可于 main.tex 切换为 TeX Gyre Termes 等开源字体。
- 如需生成书末索引，请在编译流程中执行 makeindex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [andy123t/zhbook](https://github.com/andy123t/zhbook) (`c2e0e552`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 不要运行上游附带的 .bat/.sh 脚本（本仓库已排除），直接使用 latexmk -norc -no-shell-escape -xelatex main.tex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
