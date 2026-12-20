# Palatino 数学与计算机课程作业模板 — 使用与编译指南

> **English Title**: Palatino Math & CS Homework Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

广受欢迎的高校数学与计算机课程作业模板（jstrieb/homework-template，MIT 协议）。使用经典 Palatino 衬线字体与小大写（small-caps）题号标题，内置姓名/学号/课程/作业号键值对类选项与 hw-shortcuts.sty 高频概率论与集合论宏命令。本仓库已将示例中的个人姓名、学号与邮箱域名脱敏为通用占位符（Alex Student / student@university.example），并排除 Makefile 与预编译 PDF/PNG。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `homework.cls` |
| **示例页数** | 4 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Jacob Strieb · [jstrieb/homework-template](https://github.com/jstrieb/homework-template) (`1661bbaa`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/palatino-homework
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd homework-exams/palatino-homework
pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `name / course / num` | 作业元数据 | `必填` | 通过 \documentclass 键值传入页眉 |
| `andrewid / emaildomain` | 学号与邮箱域 | `university.example` | 组合生成页眉联系邮箱 |
| `type / probword` | 标题前缀 | `Homework / Problem` | 可切换为 Lab、Quiz 或中文标签 |
| `\todo` | 待办占位标记 | `-` | 草稿阶段标记尚未完成的证明步骤 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 复用时请将 example.tex 顶部的 name、andrewid、emaildomain、course 与 num 替换为自己的课程信息。
- homework.cls 中已加载 hyperref，若需额外宏包选项请使用 \PassOptionsToPackage。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [jstrieb/homework-template](https://github.com/jstrieb/homework-template) (`1661bbaa`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若使用 XeLaTeX/LuaLaTeX 编译，需移除 homework.cls 中 hyperref 的 pdftex 驱动选项。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
