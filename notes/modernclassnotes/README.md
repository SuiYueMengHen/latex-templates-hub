# Modern Class Notes 现代课程讲义与工作纸框架（多语言） — 使用与编译指南

> **English Title**: Modern Class Notes Multilingual Lecture & Worksheet Framework  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

2026 年发布于 CTAN 的现代课程讲义与作业文档类（aurghya-0/Modern-Class-Notes-Latex，LPPL-1.3c 与 MIT 双授权）。支持 notes/handout/worksheet 三种模式与多套优雅配色，内置 [DEF]/[THM]/[EX]/[KEY]/Pro Tip/Warning 教学卡片、代码高亮、习题与解答切换，并提供英、德、法、中等多语言示例。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/01-complete-course-notes.tex` |
| **核心类/样式** | `modernclassnotes.cls` |
| **示例页数** | 3 页 |
| **开源协议** | `LPPL-1.3c / MIT` |
| **作者 / 原始地址** | Modern Class Notes Project · [aurghya-0/Modern-Class-Notes-Latex](https://github.com/aurghya-0/Modern-Class-Notes-Latex) (`466695ca`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/modernclassnotes/examples
latexmk -norc -no-shell-escape -pdf 01-complete-course-notes.tex
```

### 手动分步编译

```bash
cd notes/modernclassnotes/examples
pdflatex 01-complete-course-notes.tex && pdflatex 01-complete-course-notes.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `mode` | 文档模式 | `notes` | 可选 notes / handout / worksheet |
| `palette` | 配色主题 | `ocean` | 支持 ocean / amethyst 等预设配色 |
| `showsolutions` | 显示解答 | `true` | 作业纸模式一键切换学生版/教师版 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 在根目录或确保 TEXINPUTS 包含仓库根目录（包含 modernclassnotes.cls）下编译 examples/ 中的示例。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c / MIT`，原始来源为 [aurghya-0/Modern-Class-Notes-Latex](https://github.com/aurghya-0/Modern-Class-Notes-Latex) (`466695ca`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 中文示例 07-chinese-worksheet-homework.tex 需在 XeLaTeX 下配置本机已安装的中文字体名；03-homework-worksheet.tex 存在上游换行小缺陷，主示例已验证无误。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
