# 阿尔及利亚 UMMTO 法语硕士论文模板（Memoire de Master，无校徽版） — 使用与编译指南

> **English Title**: UMMTO Algeria French Master's Thesis Template (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

库内第二个非洲国家（阿尔及利亚/北非）及首个法语硕士毕业论文（Memoire de Master）模板（samysadi/ummto-latex，上游 README 明确声明 MIT 协议），面向提济乌祖莫鲁德·马梅里大学（UMMTO）计算机系。采用 XeLaTeX + polyglossia（法英双语），涵盖委员会封面、致谢、法英双语摘要、分部/分章、附录、缩略语表与本地化法语 IEEEtranS-fr.bst 参考文献样式。本仓库已移除校徽与本地重复字体文件、修复封面 tcolorbox 缺逗号与参考文献路径，并以 mwe 占位图替换示例 EPS。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `fr` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `book + preamble/preamble.tex` |
| **示例页数** | 47 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Samy Sadi · [samysadi/ummto-latex](https://github.com/samysadi/ummto-latex) (`cb2f6606`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/ummto-thesis
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd thesis/ummto-thesis
xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `frontmatter/definitions.tex` | 论文元数据 | `-` | 集中定义法英标题、关键词、作者、导师与答辩日期 |
| `frontmatter/title-page.tex` | 答辩封面 | `-` | 已将 univ-logo.png 替换为规整占位框 |
| `preamble/IEEEtranS-fr.bst` | 法语文献样式 | `-` | 本地化法语排序型 IEEE 参考文献样式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式使用独立 outdir 构建时，建议设置 BSTINPUTS 与 BIBINPUTS 指向模板根目录以便 BibTeX 读取 preamble/IEEEtranS-fr.bst。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [samysadi/ummto-latex](https://github.com/samysadi/ummto-latex) (`cb2f6606`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已修复上游 title-page.tex 的 outer arc=4pt 缺少逗号问题，并为 Latin Modern / EB Garamond 增加 \IfFontExistsTF 回退。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
