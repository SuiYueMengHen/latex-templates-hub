# Year-at-a-Glance 年度日历与重要节点规划图 — 使用与编译指南

> **English Title**: Year-at-a-Glance Annual Calendar & Milestones Planner  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

极具实用价值的跨学科效率工具模板（lukehsiao/latex-year，BlueOak-1.0.0 协议）。单文件零外部图片即可生成高颜值单页 A4/Letter 全年日历总览，左侧按月排列全部星期与彩色圆点事件标记，右侧汇总重要截止日期与分类图例，适合课题组年度计划、课程安排与个人时间管理。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `year.tex` |
| **核心类/样式** | `article (single-file)` |
| **示例页数** | 1 页 |
| **开源协议** | `BlueOak-1.0.0` |
| **作者 / 原始地址** | Luke Hsiao · [lukehsiao/latex-year](https://github.com/lukehsiao/latex-year) (`5e654300`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/latex-year
latexmk -norc -no-shell-escape -pdf year.tex
```

### 手动分步编译

```bash
cd notes/latex-year
pdflatex year.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `year.tex` | 单文件配置 | `默认入口` | 直接修改年份、事件列表与分类色 |
| `www.example.com` | 页脚网址占位 | `-` | 替换为实验室或课程日历链接 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 修改顶部年份与事件列表时，确保日期与实际星期对齐即可一键导出印刷级日历。
- 如需中文月份与标题，请切换为 XeLaTeX 并引入 ctex 宏包。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `BlueOak-1.0.0`，原始来源为 [lukehsiao/latex-year](https://github.com/lukehsiao/latex-year) (`5e654300`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，适合打印张贴于工位或实验室公告栏。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
