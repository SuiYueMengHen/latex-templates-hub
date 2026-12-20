# 巴西 abnTeX2 官方 Beamer 幻灯片示例模板 — 使用与编译指南

> **English Title**: abnTeX2 Official Brazilian Beamer Presentation Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

巴西学术排版事实标准 abnTeX2 官方套件中的 Beamer 演示文稿示例（abntex/abntex2，LPPL-1.3c 协议）。基于 TeX Live 2025 内置 abntex2 宏包，完整演示葡萄牙语结构化幻灯片与 ABNT NBR 10520/6023 规范参考文献引用，并将示例矢量图置于 figures/ 以适配 Git 追踪。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `pt` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `abntex2-modelo-slides.tex` |
| **核心类/样式** | `beamer + abntex2cite` |
| **示例页数** | 13 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | abnTeX2 Project · [abntex/abntex2](https://github.com/abntex/abntex2) (`0cb2fe32`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/abntex2-slides
latexmk -norc -no-shell-escape -pdf abntex2-modelo-slides.tex
```

### 手动分步编译

```bash
cd slides/abntex2-slides
pdflatex abntex2-modelo-slides.tex && bibtex abntex2-modelo-slides && pdflatex abntex2-modelo-slides
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `abntex2-modelo-slides.tex` | 主入口 | `默认` | 完整 13 页葡语 ABNT2 演示示范 |
| `abntex2-modelo-references.bib` | 文献示例 | `-` | 标准 ABNT 引用条目 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 示例封面保留上游原始占位文本 v<VERSION>，使用时直接替换为正式报告日期即可。
- 示例矢量图位于 figures/，已配置 \graphicspath{{figures/}}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [abntex/abntex2](https://github.com/abntex/abntex2) (`0cb2fe32`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在只读 TEXMFVAR 沙箱中若触发字体缓存提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
