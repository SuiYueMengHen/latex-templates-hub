# Annotate Equations TikZ 公式高亮标注宏包 — 使用与编译指南

> **English Title**: Annotate Equations TikZ Package & Examples  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 ST John 开发的流行 LaTeX 宏包（st--/annotate-equations，MIT 协议），基于 TikZ remember picture 提供 \eqnmarkbox、\eqnmark、\annotate 与 \annotatetwo 等简洁命令，可在学术论文和 Beamer 幻灯片中为方程变量添加彩色底纹与指向箭头标注。附带 7 页完整使用手册及文章/Beamer 示例代码。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `annotate-equations.tex` |
| **核心类/样式** | `annotate-equations.sty` |
| **示例页数** | 7 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | ST John (st--) · [st--/annotate-equations](https://github.com/st--/annotate-equations) (`ff0d770b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/annotate-equations
latexmk -norc -no-shell-escape -pdf annotate-equations.tex
```

### 手动分步编译

```bash
cd diagrams/annotate-equations
pdflatex annotate-equations.tex && pdflatex annotate-equations.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\eqnmarkbox[color]{id}{expr}` | 高亮框标记 | `-` | 给公式项添加半透明背景框并定义 TikZ 节点 |
| `\eqnmark[color]{id}{expr}` | 文字着色标记 | `-` | 仅着色文字并定义标注节点 |
| `\annotate[opts]{pos}{id}{text}` | 单点标注 | `-` | 从节点引出箭头与说明文字 |
| `\annotatetwo[opts]{pos}{id1}{id2}{text}` | 双点标注 | `-` | 同时指向公式中两个对应变量 |
| `\eqnhighlightshade` | 底纹浓度 | `17` | 0 为纯白，100 为纯色底纹 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 因依赖 TikZ remember picture，必须至少编译两次（推荐使用 latexmk -norc -no-shell-escape -pdf），否则箭头位置会偏移。
- 在方程前后预留 \vspace（例如 3em/1em）以防止上下标注箭头与正文重叠。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [st--/annotate-equations](https://github.com/st--/annotate-equations) (`ff0d770b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若箭头跑偏到页面左上角，通常是因为只编译了一遍；再运行一次 pdflatex 或改用 latexmk 即可对齐。
- 如需在 Beamer 中复用，请参考 examples/demo_manual_annotate_beamer.tex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
