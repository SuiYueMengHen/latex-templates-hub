# 南非斯泰伦博斯大学电子工程学位论文模板（无校徽版） — 使用与编译指南

> **English Title**: Stellenbosch University EE Thesis Template (South Africa, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

库内首个非洲高校学位论文模板，源自南非斯泰伦博斯大学电子与电气工程系开源模板（kamperh/stellenbosch_ee_report_template，MIT 协议）。结构完整规范，包含简约框线封面、独特的南非语（Afrikaans）/英语双语学术诚信声明表、符号缩略语表、矢量神经网络图及贡献框。本仓库已移除校徽、手写签名图与虚构演示人名。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `stellenbosch_ee_report.tex` |
| **核心类/样式** | `report (modular)` |
| **示例页数** | 14 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Herman Kamper · [kamperh/stellenbosch_ee_report_template](https://github.com/kamperh/stellenbosch_ee_report_template) (`e9e516a1`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/stellenbosch-ee-report
latexmk -norc -no-shell-escape -pdf stellenbosch_ee_report.tex
```

### 手动分步编译

```bash
cd thesis/stellenbosch-ee-report
pdflatex stellenbosch_ee_report.tex && bibtex stellenbosch_ee_report && pdflatex stellenbosch_ee_report.tex && pdflatex stellenbosch_ee_report.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `frontmatter/title_page.tex` | 封面 | `-` | 注释切换本科/硕士/博士四种学位声明 |
| `frontmatter/declaration.tex` | 诚信声明 | `-` | 双语南非语/英语学术声明与占位徽标 |
| `figures/` | 插图目录 | `-` | 存放论文矢量图表（含示例 cae_siamese.pdf） |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 已将示例图迁移至 figures/cae_siamese.pdf，替换真实图时保持在 figures/ 下即可避免被忽略。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kamperh/stellenbosch_ee_report_template](https://github.com/kamperh/stellenbosch_ee_report_template) (`e9e516a1`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零未解引用；BibTeX 参考文献开箱即用。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
