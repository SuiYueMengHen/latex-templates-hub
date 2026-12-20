# Spectrum 光谱渐变现代 Beamer 主题（Sam Carter） — 使用与编译指南

> **English Title**: Spectrum Rainbow-Gradient Beamer Theme (Sam Carter, LPPL-1.3c)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由知名 Beamer 维护者 Sam Carter 编写的现代演示主题（samcarter/beamertheme-spectrum，LPPL-1.3c 协议）。标志性全光谱渐变标题封面搭配深靛蓝压条与白字投影，内页简洁克制，提供章节页与 Standout 强调帧，并同时提供面向新一代 ltx-talk 的 talkthemespectrum.sty。本仓库以 example/beamertheme-spectrum-example.tex 作为干净起步入口。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example/beamertheme-spectrum-example.tex` |
| **核心类/样式** | `beamer + beamerthemespectrum.sty` |
| **示例页数** | 4 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Sam Carter · [samcarter/beamertheme-spectrum](https://github.com/samcarter/beamertheme-spectrum) (`330c2d02`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/spectrum-beamer/example
TEXINPUTS=..: latexmk -norc -no-shell-escape -pdf beamertheme-spectrum-example.tex
```

### 手动分步编译

```bash
cd slides/spectrum-beamer/example
TEXINPUTS=..: pdflatex beamertheme-spectrum-example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `themecolor` | 主题主色 | `默认靛蓝` | 可切换 teal 等主色调 |
| `titlegraphic` | 封面底图 | `spectrum` | 内置全光谱渐变，也可替换为 tcolorbox 预设背景 |
| `talkthemespectrum.sty` | ltx-talk | `-` | 配套的新一代幻灯片类主题文件 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 在 example/ 目录编译时将 TEXINPUTS 设为 ..:（或将 .sty 文件移至主文档同目录）。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [samcarter/beamertheme-spectrum](https://github.com/samcarter/beamertheme-spectrum) (`330c2d02`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 示例入口零错误零缺字；上游文档源文件 beamertheme-spectrum-doc.tex 另依赖 tcbpagefootnote.sty，建议优先使用 example/ 起步。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
