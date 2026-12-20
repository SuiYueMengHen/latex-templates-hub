# arXiv-Template 现代资源栏论文模板 — 使用与编译指南

> **English Title**: arXiv Template (with Resource Links)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

针对机器学习/计算机视觉/AI 研究者优化的现代预印本模板，标题下方直接呈现代码仓库、HuggingFace 模型与项目主页图标链接。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `paper.tex` |
| **核心类/样式** | `onethree.cls` |
| **示例页数** | 11 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | choucisan · [choucisan/arXiv-Template](https://github.com/choucisan/arXiv-Template) (`60c79dff`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/arxiv-template-pro
latexmk -pdf paper.tex
```

### 手动分步编译

```bash
cd papers/arxiv-template-pro
pdflatex paper.tex && bibtex paper && pdflatex paper.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `sections/` | 目录 | `-` | 分章节维护正文内容 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 已清理上游演示用 21MB 冗余 pngs/ 目录；编译使用 pdfLaTeX，确保 assets/ 图标完整。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [choucisan/arXiv-Template](https://github.com/choucisan/arXiv-Template) (`60c79dff`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将缺失的 pngs/image*.png 示例引用替换为 TeX Live 内置 mwe 占位图（example-image-a/b/c），pdfLaTeX 干净编译（rc=0，11 页，629.6 KB）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
