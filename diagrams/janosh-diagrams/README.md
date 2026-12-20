# janosh/diagrams 物理、化学与机器学习矢量图库（72 幅源码） — 使用与编译指南

> **English Title**: janosh/diagrams Physics, Chemistry & ML TikZ Collection (72 Sources)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

收录自高知名度开源科研图库 janosh/diagrams（MIT 协议）。本仓库仅保留 72 幅纯矢量 .tex 源文件与许可文件（总计 125.6 KB，完全剥离上游 264 MB 预渲染图片），涵盖二维卷积、CycleGAN、Dropout、玻色-爱因斯坦分布 3D 曲面、Kohn-Sham 循环、费曼单圈图、欧拉角与材料信息学等跨学科科研插图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `assets/2d-convolution/2d-convolution.tex` |
| **核心类/样式** | `standalone + tikz/pgfplots` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Janosh Riebesell · [janosh/diagrams](https://github.com/janosh/diagrams) (`df46c8b7`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/janosh-diagrams/assets/2d-convolution
latexmk -norc -no-shell-escape -pdf 2d-convolution.tex
```

### 手动分步编译

```bash
cd diagrams/janosh-diagrams/assets/2d-convolution
pdflatex 2d-convolution.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `assets/2d-convolution/` | 深度学习 | `-` | 2D 卷积核滑动与输出特征图计算示意 |
| `assets/bose-einstein-distribution-3d/` | 统计物理 | `-` | pgfplots 3D 复平面分布曲面 |
| `assets/feynman-diagram-loop/` | 量子场论 | `-` | 费曼单圈图与 RG 方程 |
| `assets/kohn-sham-cycle/` | 计算材料 | `-` | DFT 自洽场迭代流程图 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 进入任意子目录单独执行 pdflatex 或 latexmk 即可输出紧密裁剪的矢量 PDF。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [janosh/diagrams](https://github.com/janosh/diagrams) (`df46c8b7`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 3D pgfplots 网格曲面图首次编译耗时约 10-15 秒属正常现象。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
