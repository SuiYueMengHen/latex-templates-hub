# mathexam 简洁数学考试卷宏包 — 使用与编译指南

> **English Title**: mathexam Clean Math Examination Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

轻量经典的数学课程考试卷宏包（lahvak/mathexam，LPPL-1.3c 协议）。提供标准考场说明框、姓名栏、分值标注、大题/小题自动编号、等距作答留白与“Page X of Y”防漏页页眉，零外部依赖，适合快速编排打印清晰的黑白闭卷考试卷。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sample.tex` |
| **核心类/样式** | `mathexam.sty` |
| **示例页数** | 3 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Joe Hlavacek · [lahvak/mathexam](https://github.com/lahvak/mathexam) (`830b62eb`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/mathexam
latexmk -norc -no-shell-escape -pdf sample.tex
```

### 手动分步编译

```bash
cd homework-exams/mathexam
pdflatex sample.tex && pdflatex sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\ExamClass / \ExamName` | 课程与考试名 | `-` | 自动填充首页与后续页眉 |
| `\ExamInstrBox{...}` | 考场说明框 | `-` | 生成双线边框考试纪律与时长提示 |
| `\answerline / \addpoints` | 作答与分值 | `-` | 控制空白解答行与题目配分 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c 协议，请原样保留 mathexam.sty 与版权声明。
- 如需学生/教师双版答案开关，可配合条件宏或参见同类别 written-exam 模板。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [lahvak/mathexam](https://github.com/lahvak/mathexam) (`830b62eb`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 确保运行两次 pdfLaTeX 以正确计算总页数（lastpage）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
