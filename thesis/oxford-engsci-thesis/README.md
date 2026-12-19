# Oxford EngSci 牛津大学工程科学系论文模板 — 使用与编译指南

> **English Title**: Oxford Engineering Science Thesis  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

涵盖牛津大学工程科学系 DPhil 主论文、Transfer 报告与 Confirmation 报告三种入口（OxReport.cls），排版古典端庄，XeLaTeX 编译稳定。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `ThesisMain.tex` |
| **核心类/样式** | `OxReport.cls` |
| **示例页数** | 29 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Tinyblack · [Tinyblack/Oxford-EngSci-Thesis-Template](https://github.com/Tinyblack/Oxford-EngSci-Thesis-Template) (`f5229a02`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/oxford-engsci-thesis
latexmk -xelatex ThesisMain.tex
```

### 手动分步编译

```bash
cd thesis/oxford-engsci-thesis
xelatex ThesisMain.tex && bibtex ThesisMain && xelatex ThesisMain.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `ThesisMain.tex / ThesisTransfer.tex / ThesisConfirmation.tex` | 入口 | `ThesisMain.tex` | 按阶段选择文档入口 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 请务必使用 XeLaTeX（不要用 pdfLaTeX）编译 ThesisMain.tex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Tinyblack/Oxford-EngSci-Thesis-Template](https://github.com/Tinyblack/Oxford-EngSci-Thesis-Template) (`f5229a02`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- pdfLaTeX 下会因 fontspec 报错，切换到 xelatex 即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
