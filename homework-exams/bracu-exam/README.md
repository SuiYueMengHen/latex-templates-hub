# 孟加拉国 BRAC 大学标准考试试卷模板（南亚高校） — 使用与编译指南

> **English Title**: BRAC University Exam Paper Template (Bangladesh, South Asia, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Mahdi Moosa 为孟加拉国 BRAC 大学编写的轻量级标准试卷模板（mahdi-moosa/bracu_exam_template，MIT 协议，仅 5.8 KB）。基于 exam.cls，内置课程信息宏与学生姓名/学号卷头、Part A/B 分卷与连续题号继承、右栏括号分值、单行选择题、三列并行插图题，以及留白、横线、方框、虚线与短填词行五种答题区样式。已移除校徽 PDF 并替换为 LOGO 占位框与 mwe 示例图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `bracu_exam_template.tex` |
| **核心类/样式** | `exam.cls (TeX Live)` |
| **示例页数** | 2 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Mahdi Moosa · [mahdi-moosa/bracu_exam_template](https://github.com/mahdi-moosa/bracu_exam_template) (`e8e1b722`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/bracu-exam
latexmk -norc -no-shell-escape -pdf bracu_exam_template.tex
```

### 手动分步编译

```bash
cd homework-exams/bracu-exam
pdflatex bracu_exam_template.tex && pdflatex bracu_exam_template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\courseCode / \examMarks` | 卷头宏 | `-` | 集中管理课程号、学期、时长与总分 |
| `\printanswers` | 答案开关 | `可选` | 可快速切换学生卷与参考答案卷 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 将 \documentclass[12pt]{exam} 改为 [12pt,answers] 即可一键导出含标准答案的教师阅卷版。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [mahdi-moosa/bracu_exam_template](https://github.com/mahdi-moosa/bracu_exam_template) (`e8e1b722`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将原示例中的 5 处校徽图替换为卷头 LOGO 占位框与 mwe example-image-a/b/c。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
