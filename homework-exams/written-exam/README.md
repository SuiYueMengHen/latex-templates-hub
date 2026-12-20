# written-exam 学生/教师双版书面试卷宏包 — 使用与编译指南

> **English Title**: written-exam Dual Student/Solution Exam Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

丹麦哥本哈根大学计算机系 Michael Kirkedal Thomsen 开发的实用书面考试宏包（kirkedal/written-exam，MIT 协议）。支持行内作答留白、判断题表（tfquestion）、选择题（mcquestion）、大题耗时/权重标题，并通过 \usepackage[solution]{written-exam} 一键生成教师参考答案版（彩色高亮答案）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example/master.tex` |
| **核心类/样式** | `written-exam.sty` |
| **示例页数** | 11 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Michael Kirkedal Thomsen · [kirkedal/written-exam](https://github.com/kirkedal/written-exam) (`5146d5c8`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/written-exam/example
latexmk -norc -no-shell-escape -pdf master.tex
```

### 手动分步编译

```bash
cd homework-exams/written-exam/example
pdflatex master.tex && pdflatex master.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `solution` | 答案显示开关 | `关闭(学生卷)` | 启用后自动以彩色输出全部参考答案 |
| `\questionhead{名}{权重}` | 大题标题 | `-` | 显示题名及建议用时/分数权重 |
| `tfquestion / mcquestion` | 客观题环境 | `-` | 快速生成判断表格与选择题选项 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 工作目录为 example/，主文件通过 ../written-exam.sty 引用根目录宏包。
- 实际使用时请将 example/formalia.tex 中的课程名与日期替换为当前学期信息。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kirkedal/written-exam](https://github.com/kirkedal/written-exam) (`5146d5c8`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若直接在上层目录编译 master.tex 会提示找不到 ../written-exam.sty，请先 cd example。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
