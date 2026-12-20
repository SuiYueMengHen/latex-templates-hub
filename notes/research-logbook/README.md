# 可复现科研实验日志模板（Research Diary） — 使用与编译指南

> **English Title**: Reproducible Research Logbook & Experiment Diary Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向机器学习与工程实验日常记录的 LaTeX 研究日志模板（JJGO/research-logbook，MIT 协议）。通过 \LISTINGStrue / \ALGORITHMStrue / \TiKZtrue 布尔开关按需加速编译；内置蓝框提示/警告环境、内置 TikZ 神经网络示意图、多图对比、混杂矩阵表格、文献引用与待办清单。本仓库已移除校徽与示例位图（替换为 mwe 占位图与轻量占位框），仅 5 个纯源码文件（30.7 KB）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `logbook.tex` |
| **核心类/样式** | `article + researchdiary_config.tex` |
| **示例页数** | 10 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Jose Javier Gonzalez · [JJGO/research-logbook](https://github.com/JJGO/research-logbook) (`c1244237`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/research-logbook
latexmk -norc -no-shell-escape -pdf logbook.tex
```

### 手动分步编译

```bash
cd notes/research-logbook
pdflatex logbook.tex && bibtex logbook && pdflatex logbook.tex && pdflatex logbook.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `researchdiary_config.tex` | 配置核心 | `-` | 定义页眉、tip 环境、颜色与编译开关 |
| `\LISTINGStrue / \TiKZtrue` | 加速开关 | `开启` | 日常记录可关闭不需要的重型模块 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 按周/按实验复制 section 即可持续累积成整学期可检索的实验记录 PDF。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [JJGO/research-logbook](https://github.com/JJGO/research-logbook) (`c1244237`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已修复首页 \userName 与后续单词粘连的微距问题，并将示例 PNG 替换为内置 example-image-a/b/c。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
