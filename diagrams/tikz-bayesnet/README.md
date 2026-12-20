# TikZ BayesNet 贝叶斯网络与概率图模型库 — 使用与编译指南

> **English Title**: TikZ BayesNet & Graphical Models Library  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Laura Dietz 与 Jaakko Luttinen 维护的经典概率图模型 TikZ 库（jluttine/tikz-bayesnet，MIT 协议，864 星）。内置潜变量（latent）、观测变量（obs）、确定节点（det）、常量（const）、因子节点（factor）、盘记号（plate）与因子边（\factoredge），附 5 页完整速查表与 LDA/PCA/引用网络示例。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `tikzlibrarybayesnet.code.tex` |
| **示例页数** | 5 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Laura Dietz & Jaakko Luttinen · [jluttine/tikz-bayesnet](https://github.com/jluttine/tikz-bayesnet) (`6c6d1176`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-bayesnet
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-bayesnet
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
| `\node[latent|obs|det|const|factor]` | 节点类型 | `-` | 自动区分空心圆、灰底观测圆、菱形、常数与因子方框 |
| `\plate{name}{nodes}{caption}` | 盘记号 | `-` | 绘制重复变量板框（如 N 篇文档、K 个主题） |
| `\edge[opts]{in}{out}` | 有向/无向边 | `-` | 一键连接多对多节点 |
| `\factoredge[opts]{in}{via}{out}` | 因子图边 | `-` | 通过因子节点连接变量 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 仅 example.tex 为独立可编译入口；model_lda.tex / model_pca.tex 等为被 \input 引用的片段文件，不要单独编译。
- 在其他论文项目中使用时，仅需将 tikzlibrarybayesnet.code.tex 置于同目录并声明 \usetikzlibrary{bayesnet}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [jluttine/tikz-bayesnet](https://github.com/jluttine/tikz-bayesnet) (`6c6d1176`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 直接编译 model_lda.tex 会因缺少 \documentclass 报错，请编译 example.tex 或将其嵌入 standalone 文档。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
