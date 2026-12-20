# 模块化 subfiles 课程讲义模板（含 3D pgfplots 曲面图） — 使用与编译指南

> **English Title**: Modular subfiles Lecture Notes Template with 3D pgfplots Surface  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 scrartcl 与 subfiles 的轻量模块化课程讲义模板（kurabirko/latex-lecture-note-template，MIT 协议，源于土耳其 METU 物理系）。将封面、目录、各节及图表 assets 彻底拆分，支持多人协同与单节独立编译；内置分离式三维坐标轴（range3frame）pgfplots 曲面图示例。本仓库修复了主入口缺少封面宏定义导致的编译报错。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `lecturenote.cls (scrartcl)` |
| **示例页数** | 4 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Utku Birkan · [kurabirko/latex-lecture-note-template](https://github.com/kurabirko/latex-lecture-note-template) (`8876fb38`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/lecture-note-subfiles
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd notes/lecture-note-subfiles
pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `lecturenote.cls` | 主文档类 | `-` | 基于 scrartcl，集成 mathtools/tikz/pgfplots/subfiles |
| `lecturenotePrint.cls` | 打印样式 | `-` | 可选打印精简文档类变体 |
| `tex/section01/sub03/assets/plot1.tex` | 3D 绘图 | `-` | 可复用的分离坐标轴曲面图示例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 新增章节时参照 tex/section01 复制目录并在 main.tex 中添加 \subfile{}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kurabirko/latex-lecture-note-template](https://github.com/kurabirko/latex-lecture-note-template) (`8876fb38`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已在 main.tex 补全 \courseName 等宏并将 tex/cover.tex 改为 \providecommand，主文件与单节均可编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
