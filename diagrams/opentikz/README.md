# OpenTikZ 大模型与系统架构矢量图模板集（无品牌徽标版） — 使用与编译指南

> **English Title**: OpenTikZ AI/ML & Systems Vector Diagrams (Brand-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

收录自 OpenTikZ 社区（代码 MIT，内容 CC0-1.0）。本仓库精选并剥离全部第三方品牌图标目录 icons/brands/ 与引用它们的两个模板，保留 10 幅纯矢量 AI/ML 与系统架构图源码（69.3 KB），包含 FlashAttention 显存层级与性能对比、LoRA 低秩微调、GAN、ResNet 残差块、Encoder-Decoder、流程图与分布式训练框图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/flash-attention/figure.tex` |
| **核心类/样式** | `standalone + tikz` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT / CC0-1.0` |
| **作者 / 原始地址** | OpenTikZ contributors · [opentikz/opentikz](https://github.com/opentikz/opentikz) (`359befbf`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/opentikz/examples/flash-attention
latexmk -norc -no-shell-escape -pdf figure.tex
```

### 手动分步编译

```bash
cd diagrams/opentikz/examples/flash-attention
pdflatex figure.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `examples/flash-attention/` | LLM 架构 | `-` | 显存金字塔、分块循环与 GPT-2 耗时对比 |
| `examples/lora/` | 参数高效微调 | `-` | 训练态旁路矩阵与合并态权重对比 |
| `examples/gan/` | 生成模型 | `-` | 生成器 G 与判别器 D 对抗流程 |
| `templates/resnet-block/` | 基础模块 | `-` | 残差跳跃连接标准块 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 请务必在目标图所在子目录内独立编译，避免不同 figure.tex 或 template.tex 重名覆盖。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT / CC0-1.0`，原始来源为 [opentikz/opentikz](https://github.com/opentikz/opentikz) (`359befbf`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 不要将 opentikz// 整体加入 TEXINPUTS，否则同名文件会被错误检索。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
