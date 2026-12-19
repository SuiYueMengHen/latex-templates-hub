# awesome-latex-drawing 科研绘图与 TikZ 合集 — 使用与编译指南

> **English Title**: Awesome LaTeX Drawing (TikZ)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 xinychen 整理的顶会级科研绘图源码库，按 BayesNet、TensorFactorization、Framework、matrix、norms、data-visualization、pgfplots-function 分类，均附源码与成品 PDF。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `BayesNet/BATF.tex` |
| **核心类/样式** | `standalone + tikz / pgfplots` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Xinyu Chen (xinychen) · [xinychen/awesome-latex-drawing](https://github.com/xinychen/awesome-latex-drawing) (`a11dbbb3`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/awesome-latex-drawing/BayesNet
pdflatex BATF.tex
```

### 手动分步编译

```bash
cd diagrams/awesome-latex-drawing/BayesNet
pdflatex BATF.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `BayesNet/ TensorFactorization/ Framework/ ...` | 图类子目录 | `-` | 独立编译任意 .tex |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 写论文插图时优先参考对应子目录 .tex 文件，通过 standalone 导出 PDF 后在主论文 \includegraphics 引入。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [xinychen/awesome-latex-drawing](https://github.com/xinychen/awesome-latex-drawing) (`a11dbbb3`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 确保 TeX Live 已安装 tikz 与 pgfplots 宏包。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
