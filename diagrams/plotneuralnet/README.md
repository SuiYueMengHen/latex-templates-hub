# PlotNeuralNet 神经网络结构矢量绘图库 — 使用与编译指南

> **English Title**: PlotNeuralNet TikZ Architecture Diagrams  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 25k+ 星标的科研绘图经典项目（HarisIqbal88/PlotNeuralNet），提供 Box、RightBandedBox、Ball 等 3D 透视神经网络层样式（layers/*.sty）与可选 Python 脚本接口（pycore/）。本收录副本精选 6 套完全不依赖外部位图的纯 TikZ 矢量示例（U-Net、U-Net U 型、VGG-16、HED、FCN-32s、SoftmaxLoss），已清理未标明来源的示例照片与 .pyc/.idea 文件。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/Unet/Unet.tex` |
| **核心类/样式** | `layers/init.tex` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Haris Iqbal (HarisIqbal88) · [HarisIqbal88/PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) (`e96bc852`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/plotneuralnet/examples/Unet
latexmk -norc -no-shell-escape -pdf Unet.tex
```

### 手动分步编译

```bash
cd diagrams/plotneuralnet/examples/Unet
pdflatex Unet.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `examples/Unet/Unet.tex` | U-Net 示例 | `-` | 编码器-解码器跳跃连接图（主入口） |
| `examples/Unet_Ushape/Unet_ushape.tex` | U 型 U-Net | `-` | 经典 U 型对称排布视图 |
| `examples/VGG16/vgg16.tex` | VGG-16 示例 | `-` | 多层卷积、池化与全连接向量 |
| `examples/HED/HED.tex` | HED 示例 | `-` | 多尺度侧输出边缘检测结构 |
| `examples/fcn32s/fcn32.tex` | FCN-32s 示例 | `-` | 全卷积语义分割结构 |
| `examples/SoftmaxLoss/SoftmaxLoss.tex` | SoftmaxLoss 块 | `-` | 含前后向梯度数学公式的算子示意图 |
| `layers/*.sty` | 核心层样式 | `-` | Box / RightBandedBox / Ball 3D 透视绘制宏 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须进入对应子目录（如 examples/Unet）编译，因为 .tex 使用相对路径 \subimport{../../layers/}{init}。
- 调整网络颜色直接修改文件头部的 \def\ConvColor 等颜色定义即可。
- 未收录的 AlexNet/LeNet/fcn8s 在上游包含缺失宏定义或来源不明照片，如需使用请参考上游仓库并自行替换输入图。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [HarisIqbal88/PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) (`e96bc852`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若提示 layers/init.tex 找不到，请确认当前工作目录是 examples/<网络名>/ 而非仓库根目录。
- 若在论文中嵌入生成结果，建议使用 standalone 文档类直接 \includegraphics{Unet.pdf} 以保持无损矢量清晰度。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
