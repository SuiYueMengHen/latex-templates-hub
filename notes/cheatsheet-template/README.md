# 三栏横向数学与课程速查表模板 — 使用与编译指南

> **English Title**: 3-Column Landscape Math & Exam Cheatsheet  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

简洁高密度的横向三栏课程速查表模板（HuberNicolas/cheatsheet-template，MIT 协议）。使用蓝色圆角/条形节标题与紧凑行距，单页 A4 高效容纳希腊字母、集合逻辑、分式、微积分、矩阵与级数公式，适合考前 A4 抄录纸或课程参考卡。已排除上游 .latexmkrc 与 GitHub 工作流文件。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `de/en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `cheatsheet.tex` |
| **核心类/样式** | `cheatsheet.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Nicolas Huber · [HuberNicolas/cheatsheet-template](https://github.com/HuberNicolas/cheatsheet-template) (`0b2dcd42`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/cheatsheet-template
latexmk -norc -no-shell-escape -pdf cheatsheet.tex
```

### 手动分步编译

```bash
cd notes/cheatsheet-template
pdflatex cheatsheet.tex && pdflatex cheatsheet.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `cheatsheet.sty` | 版式与配色 | `-` | 集中配置三栏宽度、字号与蓝白节标题 |
| `\section / \subsection` | 分级条形标题 | `-` | 自动生成蓝色色块或下划线分隔标题 |
| `cheatsheet.tex` | 公式内容示例 | `-` | 替换为目标课程知识点即可一页导出 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译时不要依赖上游 .latexmkrc，直接使用 latexmk -norc -no-shell-escape -pdf cheatsheet.tex。
- 示例文案为德语数学术语，可直接替换为英文或（配合 XeLaTeX/ctex）中文课程笔记。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [HuberNicolas/cheatsheet-template](https://github.com/HuberNicolas/cheatsheet-template) (`0b2dcd42`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 单页内容超出时可适度微调 cheatsheet.sty 中的字号或页边距参数。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
