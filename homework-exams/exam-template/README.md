# 简洁高校课程考试卷文档类（含诚信声明、公式表与作答框） — 使用与编译指南

> **English Title**: Clean University Exam Paper Class with Honor Code & Boxed Questions  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

专为高校期中/期末笔试试卷设计的轻量自定义文档类（lowrank/exam-template，MIT 协议）。仅 5 个纯源码文件（12.3 KB），开箱提供标准化封面（课程名、课号、日期时间、姓名栏、学术诚信声明与考场规则）、可拆卸公式参考页（formula.tex）、带分值标签与大面积留白作答框的题目环境（\boxquestion）以及草稿页。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `exam.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Yimin Zhong · [lowrank/exam-template](https://github.com/lowrank/exam-template) (`26547c3f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/exam-template
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd homework-exams/exam-template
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
| `exam.cls` | 试卷文档类 | `-` | 定义 \cover、\honorcode、examinfo 与 \boxquestion |
| `formula.tex` | 公式附录 | `-` | 可选附页，在 main.tex 注释即可移除 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 复制 \boxquestion{题号}{分值}{内容} 即可快速编排整套闭卷/半开卷试卷。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [lowrank/exam-template](https://github.com/lowrank/exam-template) (`26547c3f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
