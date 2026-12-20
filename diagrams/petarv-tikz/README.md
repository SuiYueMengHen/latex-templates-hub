# PetarV-/TikZ 图神经网络与算法纯矢量图集 — 使用与编译指南

> **English Title**: PetarV-/TikZ ML, GNN & CS Figure Collection  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由图神经网络先驱 Petar Veličković 开源的 65 套纯 PGF/TikZ 独立矢量插图合集（PetarV-/TikZ，MIT 协议，1,429 星）。覆盖 Deep Graph Infomax、GAT、MPNN、CycleGAN、BiLSTM、二维卷积、卷积自编码器、A3C、DNA、最大流、最短路与系统架构等经典计算机与机器学习主题，全部纯文本 .tex 源码，无任何外部位图依赖。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `Deep Graph Infomax/deep_graph_infomax.tex` |
| **核心类/样式** | `Deep Graph Infomax/deep_graph_infomax.tex` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Petar Veličković (PetarV-) · [PetarV-/TikZ](https://github.com/PetarV-/TikZ) (`86aee049`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/petarv-tikz/Deep Graph Infomax
latexmk -norc -no-shell-escape -pdf deep_graph_infomax.tex
```

### 手动分步编译

```bash
cd diagrams/petarv-tikz/Deep Graph Infomax
pdflatex deep_graph_infomax.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `Deep Graph Infomax/deep_graph_infomax.tex` | DGI 图神经网络 | `-` | 正负样本图对比表示学习结构图 |
| `CycleGAN/cyclegan.tex` | CycleGAN 结构 | `-` | 双向循环一致生成对抗网络 |
| `Bidirectional long short-term memory/` | BiLSTM | `-` | 双向长短期记忆时序结构 |
| `2D Convolution/2d_convolution.tex` | 二维卷积 | `-` | 卷积核滑窗计算示意图 |
| `Convolutional autoencoder/` | 卷积自编码器 | `-` | 对称编解码特征压缩图 |
| `A3C neural network/` | A3C 强化学习 | `-` | 异步优势 Actor-Critic 架构 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 每张图均为独立目录中的 standalone .tex 文件，进入对应子目录用 pdflatex 或 latexmk -pdf 编译即可。
- 文件夹名称含空格（如 Deep Graph Infomax），终端命令中请务必用引号包裹路径。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [PetarV-/TikZ](https://github.com/PetarV-/TikZ) (`86aee049`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若在论文中嵌入，建议先单独编译生成裁切紧致的矢量 PDF，再用 \includegraphics 引入以加快主论文编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
