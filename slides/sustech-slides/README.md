# 南科大风格双语组会与论文汇报 Beamer（无校徽版） — 使用与编译指南

> **English Title**: SUSTech-Style Bilingual Research Group Beamer (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

高颜值的中文双语科研组会与论文分享 Beamer 模板（yhbcode000/sustech-slides-template，Apache-2.0 协议）。采用沉稳石板蓝圆角标题卡与暖橙色强调条，内置完整的 25 页结构化演示（研究背景、动机、方法、实验、消融、结论与致谢）。本仓库已移除 sustech_logo.png、image.png、预编译 PDF 与 latexmkrc，并在主题内将 \setlogo 改为默认留空且带 \IfFileExists 保护。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `zh/en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main_template.tex` |
| **核心类/样式** | `sustech-theme/beamerthemesustech.sty` |
| **示例页数** | 25 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | yhbcode000 · [yhbcode000/sustech-slides-template](https://github.com/yhbcode000/sustech-slides-template) (`55147b3b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/sustech-slides
TEXINPUTS=.:./sustech-theme//: latexmk -norc -no-shell-escape -xelatex main_template.tex
```

### 手动分步编译

```bash
cd slides/sustech-slides
TEXINPUTS=.:./sustech-theme//: xelatex main_template.tex && TEXINPUTS=.:./sustech-theme//: xelatex main_template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\setlogo{file}` | 封面徽标 | `空` | 默认留空；填入本地授权图自动显示 |
| `\fitfigure{file}` | 自适应插图 | `-` | 自动按画幅限制缩放插入实验图 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译时务必附加 TEXINPUTS=.:./sustech-theme//: 以加载子目录中的主题样式。
- 将 main_template.tex 中尖括号占位符替换为实际论文标题、作者、会议与图表即可出稿。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [yhbcode000/sustech-slides-template](https://github.com/yhbcode000/sustech-slides-template) (`55147b3b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 本仓库未随附上游 latexmkrc 与 sustech_logo.png，请勿依赖上游构建脚本。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
