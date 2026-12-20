# 数学课程习题解答册单文件模板 — 使用与编译指南

> **English Title**: Math Course Solution Manual Single-File Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

专为高校数学课程助教、自学整理与习题册编写设计的单文件模板（NISCHALPI/math_solution_manual_template，MIT 协议）。使用清新的蓝白 tcolorbox 卡片构建封面信息栏、关键观察框、技巧提示框与分步证明环境，零外部依赖文件，pdfLaTeX 一键编译零警告。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `Solution_Manual_Template.tex` |
| **核心类/样式** | `report (single-file)` |
| **示例页数** | 13 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | NISCHALPI · [NISCHALPI/math_solution_manual_template](https://github.com/NISCHALPI/math_solution_manual_template) (`9897426f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/math-solution-manual
latexmk -norc -no-shell-escape -pdf Solution_Manual_Template.tex
```

### 手动分步编译

```bash
cd homework-exams/math-solution-manual
pdflatex Solution_Manual_Template.tex && pdflatex Solution_Manual_Template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `tcolorbox 环境` | 彩色卡片 | `-` | 统一包裹题目、解答、观察与提示 |
| `your.email@example.com` | 作者占位 | `-` | 示例内已为中性占位符，直接替换 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 单文件模板非常适合由 AI Agent 批量填入习题与分步推导过程。
- 如需编译中文解答册，建议切换为 XeLaTeX 并加载 ctex 宏包。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [NISCHALPI/math_solution_manual_template](https://github.com/NISCHALPI/math_solution_manual_template) (`9897426f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，如页数增多请运行两次 pdflatex 以刷新目录页码。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
