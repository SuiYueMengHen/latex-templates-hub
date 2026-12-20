# tikz-dimline 工程制图尺寸标注宏包 — 使用与编译指南

> **English Title**: tikz-dimline Engineering CAD Dimension Line Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

轻量级 TikZ 工程尺寸标注宏包（renard/tikz-dimline，双授权 LPPL / WTFPL）。可快速绘制带延长线、双向箭头与居中白底数值标签的水平、竖直及斜向尺寸线。因上游说明文档依赖 minted，本仓库附带原创 L 型机械支架 CAD 示例 main.tex，直观展示孔径、中心线与分层彩色标注。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `standalone + tikz-dimline.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL / WTFPL` |
| **作者 / 原始地址** | Sebastien Gross · [renard/tikz-dimline](https://github.com/renard/tikz-dimline) (`1967d093`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-dimline
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-dimline
pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `color` | 标注颜色 | `black` | 支持区分总尺寸与局部尺寸层级 |
| `extension start length` | 起点延长线 | `0.2 cm` | 设置负值可控制向内/向外延伸方向 |
| `extension end length` | 终点延长线 | `0.2 cm` | 控制终点侧辅助延长线长度 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 注意 \dimline{...}{...}{label} 末尾不需要添加 TikZ 分号。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL / WTFPL`，原始来源为 [renard/tikz-dimline](https://github.com/renard/tikz-dimline) (`1967d093`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若使用 \varnothing 直径符号，请确保导言区加载 \usepackage{amssymb}。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
