# 巴西巴伊亚联邦大学（UFBA）PGCOMP 计算机学位论文类 — 使用与编译指南

> **English Title**: UFBA PGCOMP Computer Science Thesis Suite (Brazil, ABNT2, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由巴西巴伊亚联邦大学计算机科学研究生项目（PGCOMP-UFBA）开源的学位论文套件（MIT 协议，基于 abnTeX2）。一次提供本科、硕士、博士、开题与资格考核共 5 套完整入口（template-{bsc,msc,phd,prop,qual}.tex），独具印刷级环绕式封皮与书脊（ufbacover.sty，含裁切线）。本仓库已移除 5.0 MB 校徽 EPS 与 81 KB 已签署审批表 PDF，替换为纯矢量 LOGO 占位框及 mwe 示例图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `pt` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `template-phd.tex` |
| **核心类/样式** | `ufbathesis.cls + ufbacover.sty` |
| **示例页数** | 44 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | PGCOMP-UFBA · [PGCOMP-UFBA/pgcomp-ufba-latex](https://github.com/PGCOMP-UFBA/pgcomp-ufba-latex) (`37195a4d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/pgcomp-ufba
latexmk -norc -no-shell-escape -pdf template-phd.tex
```

### 手动分步编译

```bash
cd thesis/pgcomp-ufba
pdflatex template-phd.tex && bibtex template-phd && pdflatex template-phd.tex && pdflatex template-phd.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `template-{bsc,msc,phd}.tex` | 学位入口 | `phd` | 覆盖本/硕/博三阶段论文 |
| `template-{prop,qual}.tex` | 过程文档 | `-` | 开题报告与博士资格考核模板 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译后需运行一次 bibtex template-phd 解析 ABNT2 参考文献。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [PGCOMP-UFBA/pgcomp-ufba-latex](https://github.com/PGCOMP-UFBA/pgcomp-ufba-latex) (`37195a4d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已为 ufbacover.sty 和 ufbathesis.cls 中的校徽调用增加 \IfFileExists 安全占位框，并替换示例图。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
