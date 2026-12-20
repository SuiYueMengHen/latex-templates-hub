# Concrete 数学家命名 7 套几何 Beamer 主题集 — 使用与编译指南

> **English Title**: Concrete Collection of 7 Geometric Beamer Themes  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由知名 LaTeX 宏包 tabularray 作者 Jianrui Lyu（lvjr）打造的 Concrete Beamer 主题合集（lvjr/concrete，LPPL-1.3c 协议）。包含 7 套风格迥异、以数学家命名的纯 TikZ 主题：cBernoulli、cDirichlet、cFermat、cGauss、cLagrange、cMobius 与 cRiemann，每套均附 45 页完整功能演示源文件，零图片零校徽。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `cbernoulli/demo-cbernoulli.tex` |
| **核心类/样式** | `cbernoulli/beamerthemecbernoulli.sty` |
| **示例页数** | 45 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Jianrui Lyu · [lvjr/concrete](https://github.com/lvjr/concrete) (`db0ae3a0`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/concrete-beamer/cbernoulli
latexmk -norc -no-shell-escape -pdf demo-cbernoulli.tex
```

### 手动分步编译

```bash
cd slides/concrete-beamer/cbernoulli
pdflatex demo-cbernoulli.tex && pdflatex demo-cbernoulli.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `cbernoulli/` | 青绿几何景深风 | `示例入口` | 零警告 45 页完整演示 |
| `criemann/` | 蓝紫六边形风 | `-` | 醒目会议主题排版 |
| `cdirichlet/ .. cmobius/` | 其余 5 套子主题 | `-` | 进入对应子目录即可独立编译 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 进入任意子目录（如 cbernoulli/ 或 criemann/）即可独立编译对应演示稿。
- 遵守 LPPL-1.3c 协议，请原样保留各 .sty 文件名与原作者版权声明。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [lvjr/concrete](https://github.com/lvjr/concrete) (`db0ae3a0`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- cRiemann 子主题示例页含若干无害 Overfull hbox 提示，不影响幻灯片投影视觉。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
