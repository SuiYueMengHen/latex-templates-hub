# tikzorbital 原子与分子轨道矢量绘图包 — 使用与编译指南

> **English Title**: tikzorbital Atomic & Molecular Orbital Diagrams  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

法国波城大学 Germain Vallverdu 编写的经典 TikZ 化学与量子物理绘图宏包（gVallverdu/tikzorbital，LPPL-1.3+ 协议）。内置 s、p、d、lobe 等轨道阴影绘制命令，支持电子自旋箭头数量、相位配色、旋转缩放与多层叠加，并附 18 页完整使用手册与 AH2 分子轨道 Walsh 相关图示例。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `tikzorbital.tex` |
| **核心类/样式** | `tikzorbital.sty` |
| **示例页数** | 18 页 |
| **开源协议** | `LPPL-1.3+` |
| **作者 / 原始地址** | Germain Vallverdu · [gVallverdu/tikzorbital](https://github.com/gVallverdu/tikzorbital) (`4a9c7858`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikzorbital
latexmk -norc -no-shell-escape -pdf tikzorbital.tex
```

### 手动分步编译

```bash
cd diagrams/tikzorbital
pdflatex tikzorbital.tex && pdflatex tikzorbital.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `nelec` | 0 / 1 / 2 | `0` | 在轨道内自动绘制自旋向上/向下电子箭头 |
| `pcolor / ncolor` | xcolor 颜色 | `blue / black!30` | 分别控制正负相位波瓣颜色 |
| `scale / opacity` | 浮点数 | `1 / 1` | 调整轨道尺寸与透明度便于叠加 |
| `\setpcolor / \setncolor` | 全局配色宏 | `-` | 统一切换整张分子轨道图配色方案 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL 协议，请原样保留 tikzorbital.sty 文件名与原作者版权声明。
- 在独立论文中复用时，将 tikzorbital.sty 置于主 .tex 同级目录并 \usepackage{tikzorbital} 即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3+`，原始来源为 [gVallverdu/tikzorbital](https://github.com/gVallverdu/tikzorbital) (`4a9c7858`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 手册源码清单页有少量无害 Overfull hbox 提示，不影响生成的轨道矢量图形精度。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
