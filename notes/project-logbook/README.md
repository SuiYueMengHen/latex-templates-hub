# Project Logbook 科研实验与会议日志类 — 使用与编译指南

> **English Title**: Project Logbook Research & Meeting Diary Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

荷兰 eScience Center 发布的科研项目日志文档类（apalha/project-logbook，Apache-2.0 协议，NOTICE 中完整保留原 JJGO/research-logbook MIT 版权声明）。支持主维护者与多协作者身份标识、按日期归档的会议纪要框（MeetingMinutes）、高低优先级待办框、高亮备注、算法伪代码及 booktabs 实验表格。本仓库已将上游软链接改为实体副本，移除机构徽标与来源不明的 LSTM.png 并替换为占位框，并修正了示例中的一处悬空交叉引用（sub:preprocessing -> sec:topic_A）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `logbook.tex` |
| **核心类/样式** | `project-logbook.cls` |
| **示例页数** | 16 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | Artur Palha (Netherlands eScience Center) · [apalha/project-logbook](https://github.com/apalha/project-logbook) (`bbe20a17`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/project-logbook
latexmk -norc -no-shell-escape -pdf logbook.tex
```

### 手动分步编译

```bash
cd notes/project-logbook
pdflatex logbook.tex && biber logbook && pdflatex logbook.tex && pdflatex logbook.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\SetMaintainer{name}{id}{affil}` | 设置主维护者 | `-` | 封面显示并自动注册为协作者 |
| `\CreateContributor{k}{n}{id}{a}` | 添加协作者 | `-` | 供纪要与待办框通过 key 引用 |
| `\SetInstitutionLogo{path}` | 封面机构徽标 | `空(占位)` | 留空自动回退至通用占位图 |
| `HighlightedNote` | 高亮备注环境 | `-` | 可选标题，用于突出阶段性结论 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 保留根目录 NOTICE 文件以满足 Apache-2.0 与上游 JJGO/research-logbook MIT 署名义务。
- 如需恢复封面徽标，将授权 logo 置于 figures/ 后传入 \SetInstitutionLogo{figures/your-logo.pdf}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [apalha/project-logbook](https://github.com/apalha/project-logbook) (`bbe20a17`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 参考文献使用 biber 处理，手动编译时切勿误用 bibtex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
