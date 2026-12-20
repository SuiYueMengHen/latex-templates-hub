# tikz-sankey 纯 TikZ 桑基图与冲积流量图宏包（2026） — 使用与编译指南

> **English Title**: tikz-sankey Native TikZ Sankey & Alluvial Flow Diagrams (LPPL-1.3c, 2026)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Florian Sihler 于 2026 年开发的原生 TikZ 桑基图与冲积图宏包（EagleoutIce/tikz-sankey，LPPL-1.3c 协议）。提供简洁的 \sankeyNodes 与 \sankeyFlows 声明式语法，原生支持 siunitx 单位、百分比自动归一化、列标题、填充纹理、渐变色带、节点回环及多级管线流图，无需任何外部脚本或 Python 依赖。本仓库仅收录纯 LPPL 宏包与无 minted 示例（tikz-sankey.sty、example.tex、readme-examples.tex）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `tikz-sankey.sty` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Florian Sihler · [EagleoutIce/tikz-sankey](https://github.com/EagleoutIce/tikz-sankey) (`08e702cf`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-sankey
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-sankey
pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `siunitx / value suffix` | 单位显示 | `可选` | 直接与 siunitx 数值格式集成 |
| `column sep=auto` | 列间距 | `自动` | 按节点标签宽度自适应排版 |
| `flow opacity / flow tint` | 色带样式 | `默认` | 支持透明度与渐变混色 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可查阅 readme-examples.tex 复用更多预算分配、能量转换与分类冲积图代码片段。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [EagleoutIce/tikz-sankey](https://github.com/EagleoutIce/tikz-sankey) (`08e702cf`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已省略需 minted 的开发文档源码 tikz-sankey-doc.tex，确保在 -no-shell-escape 下开箱即用。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
