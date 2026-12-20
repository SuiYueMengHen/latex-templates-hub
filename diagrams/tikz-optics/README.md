# tikz-optics 物理光学实验光路矢量绘图库与手册 — 使用与编译指南

> **English Title**: tikz-optics Physics Optical Bench Vector Library & Manual  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Michel Fruchart 编写的物理光学实验光路 TikZ 库与英文示例手册（fruchart/tikz-optics，代码与文档均采用 LPPL-1.3 / GPL-2 或 GFDL 双许可，本仓库选用 LPPL-1.3）。涵盖 HeNe 激光分光/迈克耳孙干涉光路、棱镜/透镜色散、偏振片、狭缝、各类反射镜/球面镜与探测器锚点定位，图例与完整源码左右对照。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `doc/tikz-optics.en.tex` |
| **核心类/样式** | `tikzlibraryoptics.code.tex` |
| **示例页数** | 34 页 |
| **开源协议** | `LPPL-1.3` |
| **作者 / 原始地址** | Michel Fruchart · [fruchart/tikz-optics](https://github.com/fruchart/tikz-optics) (`6f54dbdc`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-optics/doc
latexmk -norc -no-shell-escape -pdf tikz-optics.en.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-optics/doc
pdflatex tikz-optics.en.tex && pdflatex tikz-optics.en.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `tikzlibraryoptics.code.tex` | 核心库 | `-` | 提供 \usetikzlibrary{optics} 全部光学元件形状 |
| `doc/tikz-optics.en.tex` | 英文手册 | `-` | 34 页光路示例与完整参数参考 |
| `examples/minimal.tex` | 最小示例 | `-` | 两行代码快速上手透镜与反射镜 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 在独立项目中使用时将 tikzlibraryoptics.code.tex 放入项目根目录或 TEXINPUTS 即可直接 \usetikzlibrary{optics}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3`，原始来源为 [fruchart/tikz-optics](https://github.com/fruchart/tikz-optics) (`6f54dbdc`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 按 LPPL 记录本地修改：doc/tikz-optics.en.tex 中将与 TL2025 fourier-orns 递归冲突的 \warning / \danger 做了重定义与文本替换。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
