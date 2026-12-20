# SciPaper 现代双栏科研期刊论文类 — 使用与编译指南

> **English Title**: SciPaper Modern Two-Column Journal Article Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向物理、化学与材料等实验学科的现代双栏期刊论文类（pauliacomi/scipaper-latex-class，MIT 协议）。提供 COMMUNICATION 类型胶囊标签、共一脚注、ORCID 徽标、双侧页边审稿行号、跨双栏高清图表与统一 DOI 页脚，内置 example-image 零外部图片依赖。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `pi-article.cls` |
| **示例页数** | 3 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Paul Iacomi · [pauliacomi/scipaper-latex-class](https://github.com/pauliacomi/scipaper-latex-class) (`f890acfc`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/scipaper
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd papers/scipaper
pdflatex example.tex && bibtex example && pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `pi-article.cls` | 主期刊类 | `-` | 定义双栏、页眉页脚、行号与摘要样式 |
| `pi-bib.bst` | 参考文献样式 | `-` | 配合 natbib 输出紧凑上标数字引用 |
| `pi-preamble.tex` | 宏包配置 | `-` | 集中管理常用物理化学符号与扩展包 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 将示例 example.tex 中的占位邮箱 mail@someinstitute.com 替换为正式通讯作者邮箱。
- 如需插入自定义图文摘要，替换 figs/tocfig.pdf 并按需取消注释即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [pauliacomi/scipaper-latex-class](https://github.com/pauliacomi/scipaper-latex-class) (`f890acfc`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 日志中出现 3 条无害缺字提示（来自示例符号占位字体回退），不影响正文可读性与排版。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
