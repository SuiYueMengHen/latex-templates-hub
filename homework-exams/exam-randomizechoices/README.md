# exam-randomizechoices 随机选项选择题试卷宏包 — 使用与编译指南

> **English Title**: exam-randomizechoices Randomized MCQ Exam Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于经典 exam 文档类的 CTAN 宏包与 10 页完整演示（jesseopdenbrouw/exam-randomizechoices，LPPL-1.3+ 协议）。可自动随机打乱竖排、行内与复选框选择题的选项顺序，并用红斜体标出正确答案、导出 .keylist 文件及三栏答案对照表。本仓库已为示例末尾的超长密钥行添加 seqsplit 自动换行以消除 Overfull hbox。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `exam-randomizechoices.tex` |
| **核心类/样式** | `exam + exam-randomizechoices.sty` |
| **示例页数** | 10 页 |
| **开源协议** | `LPPL-1.3+` |
| **作者 / 原始地址** | Jesse E. J. op den Brouw · [jesseopdenbrouw/exam-randomizechoices](https://github.com/jesseopdenbrouw/exam-randomizechoices) (`77f44b8f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/exam-randomizechoices
latexmk -norc -no-shell-escape -pdf exam-randomizechoices.tex
```

### 手动分步编译

```bash
cd homework-exams/exam-randomizechoices
pdflatex exam-randomizechoices.tex && pdflatex exam-randomizechoices.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `keeplast` | 选项固定 | `关` | 保留“以上皆非”等末位选项位置 |
| `\printkeytable` | 答案表 | `-` | 按题号范围输出三栏答案对照表 |
| `\writekeylist` | 导出密钥 | `-` | 将随机化答案顺序写入本地 .keylist 文件 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 通过修改随机种子即可一次生成多套防作弊 A/B/C 卷及对应教师答案表。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3+`，原始来源为 [jesseopdenbrouw/exam-randomizechoices](https://github.com/jesseopdenbrouw/exam-randomizechoices) (`77f44b8f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 使用复选框题型时默认答案表可能显示 ??，建议正式制卷前核对 \printkeytable 输出。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
