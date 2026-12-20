# Inria Chile 彩虹渐变纯矢量学术海报模板（无 minted 版） — 使用与编译指南

> **English Title**: Inria Chile Gradient Pure-TikZ Academic Poster  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

智利 Inria 研究中心（Inria Chile）设计的极高颜值学术海报模板（Inria-Chile/inria-latex-poster，MIT 协议）。使用鲜明的渐变色条块（inriablock / takeaway / callout / inform / findingblock）与 5 幅精美的纯 TikZ 矢量示例图（柱面网格、韦恩图、玫瑰图、循环流程图）。本仓库已移除 minted 依赖（免 shell-escape）、校徽文件及专有字体设定，改用 TeX Live 内置 Latin Modern 与 fontawesome5，61.2 KB 零警告编译通过。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `inria-poster.tex` |
| **核心类/样式** | `beamerthemeInriaPoster.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Inria Chile · [Inria-Chile/inria-latex-poster](https://github.com/Inria-Chile/inria-latex-poster) (`135d3fad`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/inria-poster
latexmk -norc -no-shell-escape -xelatex inria-poster.tex
```

### 手动分步编译

```bash
cd posters/inria-poster
xelatex inria-poster.tex && bibtex inria-poster && xelatex inria-poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamercolorthemeinria.sty` | 配色方案 | `-` | 含多组渐变与纯色官方灵感配比 |
| `findingblock / takeaway` | 特色强调框 | `-` | 突出核心结论、提示与警示要点 |
| `sample-figs/*.tex` | 矢量插图 | `-` | 5 幅可直接改写的纯 TikZ 科研图 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需代码高亮，请在 verbatim 中排版或使用无需 shell-escape 的 listings。
- 如需加入机构徽标，确认授权后置于 theme/ 并取消 \IfFileExists 注释。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Inria-Chile/inria-latex-poster](https://github.com/Inria-Chile/inria-latex-poster) (`135d3fad`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 本仓库已将 fontawesome7 调整为 TeX Live 2025 自带的 fontawesome5，避免缺包报错。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
