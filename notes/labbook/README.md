# CTAN labbook 经典科研实验记录本官方文档类 — 使用与编译指南

> **English Title**: CTAN labbook Classic Laboratory Notebook Class (LPPL-1.3c)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

CTAN 经典科研实验记录本类 labbook（LaTeX-Package-Repositories/labbook，LPPL-1.3c 协议，由 Frank Küster 维护）。内置 \labday、\experiment 与 \subexperiment 三级实验结构，自动维护实验目录与主题索引，已安全解包 labbook.cls 并保留全部官方示例文件，另附现代化的光学光谱标定演示 labbook-demo.tex（含 booktabs 数据表、siunitx 不确定度与误差公式）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `labbook-demo.tex` |
| **核心类/样式** | `labbook.cls` |
| **示例页数** | 8 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Frank Küster · [LaTeX-Package-Repositories/labbook](https://github.com/LaTeX-Package-Repositories/labbook) (`440c0b3d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/labbook
latexmk -norc -no-shell-escape -pdf labbook-demo.tex
```

### 手动分步编译

```bash
cd notes/labbook
pdflatex labbook-demo.tex && pdflatex labbook-demo.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `idxtotoc` | 索引入目录 | `启用` | 自动将主题索引条目写入目录 |
| `\labday / \experiment` | 日志结构 | `-` | 三级实验记录与自动交叉索引 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 在 TeX Live 2025 下不建议混用 labbook 的 hyperref 选项与外置 \usepackage{hyperref}，以避免 \theHlabday 重复定义。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [LaTeX-Package-Repositories/labbook](https://github.com/LaTeX-Package-Repositories/labbook) (`440c0b3d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- labbook-demo.tex 已移除 hyperref 选项冲突，默认双遍 pdfLaTeX 零报错完成。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
