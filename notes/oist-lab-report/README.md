# 日本冲绳科学技术大学院大学 OIST 轮转实验报告模板（无徽标版） — 使用与编译指南

> **English Title**: OIST Laboratory Rotation Report Template (Japan, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源自日本冲绳科学技术大学院大学（OIST）研究生院官方仓库的实验室轮转报告模板（oist/LaTeX-template-lab-rotation-report，MIT 协议）。基于 scrartcl 排版，清晰划分研究目标（Aims）、背景（Background）、方法（Methods）、结果（Results）与文献（References）结构。本仓库已移除校徽水印并修复示例链接下划线转义。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `lab_rotation_report.tex` |
| **核心类/样式** | `scrartcl (KOMA-Script)` |
| **示例页数** | 2 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | OIST Graduate School · [oist/LaTeX-template-lab-rotation-report](https://github.com/oist/LaTeX-template-lab-rotation-report) (`9fbf267f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/oist-lab-report
latexmk -norc -no-shell-escape -pdf lab_rotation_report.tex
```

### 手动分步编译

```bash
cd notes/oist-lab-report
pdflatex lab_rotation_report.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `lab_rotation_report.tex` | 单文件入口 | `-` | 含元信息区、报告须知与各核心章节 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 需要引用文献时取消导言区 natbib 注释并附加 .bib 文件。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [oist/LaTeX-template-lab-rotation-report](https://github.com/oist/LaTeX-template-lab-rotation-report) (`9fbf267f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已修复原第 67 行 URL 中的未转义下划线，并清理 UPSTREAM_README.md 中的联系邮箱。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
