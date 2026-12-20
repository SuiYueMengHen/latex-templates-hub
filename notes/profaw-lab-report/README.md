# 德国 HAW Hamburg 德语工科实验报告模板（Laborbericht-Vorlage） — 使用与编译指南

> **English Title**: German Engineering Lab Report Template with Grading Form (MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向德国应用技术大学（HAW Hamburg）工科实验课程的德语实验报告模板（profAW/LaTeX-Laboratory-Report-Template，MIT 协议）。首页提供规范化实验信息与教师评阅/日期备注表格，正文涵盖引言、公式推导、代码清单（ListingSt.tex）、反思、文献、附录与基于教师反馈的修订记录章节。本仓库已移除校徽、构建垃圾文件与 .vsdx 源文件，示例图改用 mwe 占位。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `de` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `laborbericht.tex` |
| **核心类/样式** | `article + ListingSt.tex` |
| **示例页数** | 8 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | profAW · [profAW/LaTeX-Laboratory-Report-Template](https://github.com/profAW/LaTeX-Laboratory-Report-Template) (`9c82cd9d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/profaw-lab-report
latexmk -norc -no-shell-escape -pdf laborbericht.tex
```

### 手动分步编译

```bash
cd notes/profaw-lab-report
pdflatex laborbericht.tex && biber laborbericht && pdflatex laborbericht && pdflatex laborbericht
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `laborbericht.tex` | 主文件入口 | `-` | 涵盖评阅表封面、正文、反思与修订章 |
| `ListingSt.tex` | 代码样式 | `-` | 为 IEC 61131-3 结构化文本（ST）定义高亮配色 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 直接替换首页 tabular 中的课程/分组信息与 mwe 占位图即可投入实验课使用。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [profAW/LaTeX-Laboratory-Report-Template](https://github.com/profAW/LaTeX-Laboratory-Report-Template) (`9c82cd9d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
