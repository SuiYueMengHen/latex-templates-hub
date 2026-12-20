# Sleek 现代模块化教材与报告套件（Libertine 风） — 使用与编译指南

> **English Title**: Sleek Modular Academic Book & Report Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

比利时列日学者 Francois Rozet 设计的极简模块化文档套件（francois-rozet/sleek-template，MIT 协议）。将排版拆分为 sleek.sty、sleek-title.sty、sleek-theorems.sty 与 sleek-listings.sty 四个清晰宏包，搭配 Linux Libertine 衬线字体、双线精致封面、彩色定理/问题框与语法高亮代码清单。本仓库已移除校徽并将封面占位图替换为 example-image。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `packages/sleek.sty` |
| **示例页数** | 15 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Francois Rozet · [francois-rozet/sleek-template](https://github.com/francois-rozet/sleek-template) (`97a26fc0`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/sleek-template
TEXINPUTS=.:./packages//: latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd books/sleek-template
TEXINPUTS=.:./packages//: pdflatex main.tex && biber main && TEXINPUTS=.:./packages//: pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `header / french` | sleek 选项 | `-` | 开启章节页眉或切换法语排版习惯 |
| `packages/sleek-theorems.sty` | 定理模块 | `-` | 独立提供定理、定义、引理与问题框 |
| `packages/sleek-listings.sty` | 代码模块 | `-` | 内置清爽配色与语言高亮样式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译时务必附加 TEXINPUTS=.:./packages//: 以找到 packages/ 下的宏包。
- 如需插入机构校徽，将授权图片放入项目后在 main.tex 中重新配置 \logo{}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [francois-rozet/sleek-template](https://github.com/francois-rozet/sleek-template) (`97a26fc0`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 日志中会出现 3 条 libertinust1-mathbb 字体回退提示，不影响正文公式与阅读。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
