# UC Berkeley 嵌入式教材风格 LaTeX 书籍模板（含教师解答开关） — 使用与编译指南

> **English Title**: UC Berkeley Style Textbook Template with Toggleable Solutions (CC-BY-4.0)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源自 UC Berkeley Jeff C. Jensen / Sanjit A. Seshia / Edward A. Lee 的教材开源模板（elgeeko1/latex-textbook，CC-BY-4.0 协议）。采用醒目灰底大号数字章标题，支持通过 \SOLUTIONS 布尔开关一键生成学生习题版与教师解析版（浅红圆角解答框）。本仓库已移除第三方数据手册 PDF 与封面 PDF，正文插图替换 Built-in mwe 占位图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `book.tex` |
| **核心类/样式** | `book + book-preamble.tex` |
| **示例页数** | 16 页 |
| **开源协议** | `CC-BY-4.0` |
| **作者 / 原始地址** | Jeff C. Jensen, Sanjit A. Seshia, Edward A. Lee · [elgeeko1/latex-textbook](https://github.com/elgeeko1/latex-textbook) (`f98e6d5f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/latex-textbook
latexmk -norc -no-shell-escape -pdf book.tex
```

### 手动分步编译

```bash
cd books/latex-textbook
pdflatex book.tex && bibtex book && pdflatex book.tex && pdflatex book.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `book-preamble.tex` | 样式核心 | `-` | 配置灰带章标题、习题列表与解答框样式 |
| `\SOLUTIONS` | 双版开关 | `true` | 切换是否在教材中渲染粉色 Solution 解答框 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需接入自定义封面 PDF，在 book.tex 第 92 行取消 \includepdf 注释并放入封面文件。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC-BY-4.0`，原始来源为 [elgeeko1/latex-textbook](https://github.com/elgeeko1/latex-textbook) (`f98e6d5f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已移除 documents/ 数据手册检查中的 \errmessage 报错并替换为 \relax，编译零错误。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
