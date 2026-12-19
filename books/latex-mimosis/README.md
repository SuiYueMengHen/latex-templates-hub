# latex-mimosis 极简现代专著模板 — 使用与编译指南

> **English Title**: latex-mimosis  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

受 Robert Bringhurst《The Elements of Typographic Style》启发，留白舒适、线条克制，默认 LuaLaTeX + biblatex，适合英文专著、报告与博士论文。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `Thesis.tex` |
| **核心类/样式** | `mimosis.cls` |
| **示例页数** | 17 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Bastian Rieck · [Pseudomanifold/latex-mimosis](https://github.com/Pseudomanifold/latex-mimosis) (`54e43088`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/latex-mimosis
latexmk -lualatex Thesis.tex
```

### 手动分步编译

```bash
cd books/latex-mimosis
lualatex Thesis.tex && biber Thesis && lualatex Thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `fontspec` | OpenType 字体 | `默认` | 在 Thesis.tex 中按需取消注释切换字体 |
| `biblatex` | biber | `默认` | 维护 Thesis.bib 并运行 biber |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 LuaLaTeX 编译 Thesis.tex。
- 正文章节拆分在 Sources/ 目录，按需 \include 引入。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Pseudomanifold/latex-mimosis](https://github.com/Pseudomanifold/latex-mimosis) (`54e43088`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 字体警告：确认本机已安装取消注释的 OpenType 字体。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
