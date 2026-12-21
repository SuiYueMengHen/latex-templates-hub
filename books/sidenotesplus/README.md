# sidenotesplus 双面对称宽边注书籍/报告宏包 — 使用与编译指南

> **English Title**: sidenotesplus Twoside Margin Notes & Wide-Figure Package (LPPL-1.3c)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Anton Vrba 维护的宽边注排版宏包 sidenotesplus（anton-vrba/sidenotesplus，LPPL-1.3c 协议）。兼容标准 article/book 等文档类并保留双面对称布局，提供浮动/固定边注、边栏图表与边栏表格、侧边题注（sidecaption）、红色修订批注（\sidealert）、biblatex 边引文及跨越边栏的通栏大图。仅收录纯净源码与示例，已剔除预编译 PDF。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `tests-sidenoteplus.tex` |
| **核心类/样式** | `sidenotesplus.sty` |
| **示例页数** | 4 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Anton Vrba · [anton-vrba/sidenotesplus](https://github.com/anton-vrba/sidenotesplus) (`9dacce2d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/sidenotesplus
latexmk -norc -no-shell-escape -pdf tests-sidenoteplus.tex
```

### 手动分步编译

```bash
cd books/sidenotesplus
pdflatex tests-sidenoteplus.tex && pdflatex tests-sidenoteplus.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `alerton` | 批注开关 | `启用` | 关闭后自动隐藏所有 \sidealert 修订提示 |
| `tests-sidenoteplusRagged.tex` | 左对齐示例 | `-` | 附带非两端对齐边注演示 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 配合 geometry 的 marginparwidth=55mm 和 marginparsep=10mm 可获得最佳教材阅读比例。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [anton-vrba/sidenotesplus](https://github.com/anton-vrba/sidenotesplus) (`9dacce2d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 示例已直接使用 TeX Live 自带 mwe 占位图，默认双遍 pdfLaTeX 零报错。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
