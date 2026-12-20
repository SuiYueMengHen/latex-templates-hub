# 丹麦奥尔堡大学深蓝 A0 学术海报（无徽标版） — 使用与编译指南

> **English Title**: Aalborg University Deep-Blue A0 Poster (Denmark, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

提取自丹麦奥尔堡大学开源模板集（jkjaer/aauLatexTemplates 中 aauPoster 子目录，BSD-3-Clause 协议）。基于 xebaposter 构建清爽的三栏深蓝学术海报，完整演示多级列表、高斯分布公式、booktabs 三线表与参考文献。本仓库已移除校徽文件并保留占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `aauposter.tex` |
| **核心类/样式** | `xebaposter.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `BSD-3-Clause` |
| **作者 / 原始地址** | Jesper Kjaer Nielsen · [jkjaer/aauLatexTemplates](https://github.com/jkjaer/aauLatexTemplates) (`74323cda`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/aau-poster
latexmk -norc -no-shell-escape -pdf aauposter.tex
```

### 手动分步编译

```bash
cd posters/aau-poster
pdflatex aauposter.tex && pdflatex aauposter.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `boxColorOne` | 卡片底色 | `white` | 可自定义内容块背景色调 |
| `headerbox` | 内容块 | `-` | 通过 column/span/below 控制三栏网格排版 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 建议在 xebaposter 中使用 \captionof 而非浮动体环境添加图表题注。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `BSD-3-Clause`，原始来源为 [jkjaer/aauLatexTemplates](https://github.com/jkjaer/aauLatexTemplates) (`74323cda`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将示例中的 matrix 环境说明原样保留；如使用 MiKTeX 请确认已安装 xebaposter 与 sfmath。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
