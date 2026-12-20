# Springer Nature 期刊投稿官方文档类（sn-jnl + 7 套文献样式） — 使用与编译指南

> **English Title**: Springer Nature Official Journal Submission Class (sn-jnl, 7 .bst Styles)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 Springer Nature 官方 sn-jnl.cls 的期刊投稿与预印本模板（RasmussenLab/paper_template，仓库 MIT，sn-jnl.cls 为 LPPL-1.3c）。一次性附带 sn-nature、sn-mathphys、sn-chicago、sn-vancouver、sn-apacite、sn-aps 与 sn-basic 共 7 套期刊参考文献样式，涵盖作者单位脚注、摘要、定理、算法伪代码、三线表与交叉引用示例。本仓库已将示例中的真实作者与邮箱全部脱敏为通用占位符，并修复重复 \bibliographystyle 报错。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sn-article.tex` |
| **核心类/样式** | `sn-jnl.cls + 7 .bst styles` |
| **示例页数** | 18 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Springer Nature / Rasmussen Lab · [RasmussenLab/paper_template](https://github.com/RasmussenLab/paper_template) (`888a6525`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/springer-nature
BSTINPUTS=.:./bst: latexmk -norc -no-shell-escape -pdf sn-article.tex
```

### 手动分步编译

```bash
cd papers/springer-nature
pdflatex sn-article.tex && bibtex sn-article && pdflatex sn-article && pdflatex sn-article
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `sn-jnl.cls` | 文档类 | `LPPL-1.3c` | 支持 sn-nature / sn-mathphys / sn-basic 等类选项 |
| `bst/*.bst` | 文献样式 | `7 套` | 覆盖自然、数理、医学、化学与社科主流引用规范 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用独立 outdir 编译时请加上 BSTINPUTS=.:./bst: 以便 BibTeX 定位 bst/ 目录样式文件。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [RasmussenLab/paper_template](https://github.com/RasmussenLab/paper_template) (`888a6525`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已注释 sn-article.tex 中与 sn-jnl.cls 冲突的重复 \bibliographystyle{sn-nature}，所有 13 条引用正常解析。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
