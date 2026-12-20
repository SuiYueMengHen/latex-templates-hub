# cs-techrep 计算机科学 IMRaD 技术报告类 — 使用与编译指南

> **English Title**: cs-techrep Computer Science Technical Report Class (CTAN)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

收录于 CTAN 的德国安贝格-魏登应用技术大学计算机学院技术报告文档类（cyberlytics/cs-techrep，LPPL-1.3c 协议）。沿袭清爽 IEEE 双栏技术排版，内置摘要/关键词/结论写作指引图标与底部 CC-BY-4.0 版权署名栏，支持 IMRaD、双盲审稿与实验室设计文档等多种场景。本仓库精选收录 pdftex-bibtex IMRaD 干净示例。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `cs-techrep-example-imrad-pdftex-bibtex.tex` |
| **核心类/样式** | `cs-techrep.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Christoph P. Neumann · [cyberlytics/cs-techrep](https://github.com/cyberlytics/cs-techrep) (`33ef5cd9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/cs-techrep
latexmk -norc -no-shell-escape -pdf cs-techrep-example-imrad-pdftex-bibtex.tex
```

### 手动分步编译

```bash
cd papers/cs-techrep
pdflatex cs-techrep-example-imrad-pdftex-bibtex.tex && bibtex cs-techrep-example-imrad-pdftex-bibtex && pdflatex cs-techrep-example-imrad-pdftex-bibtex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `cs-techrep.cls` | 核心报告类 | `-` | 基于 IEEEtran 定制技术报告编号与页脚 |
| `cpn_*.bib / embedded.bib` | 示例文献库 | `-` | 配合 bibtex 完整演示引用格式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c 协议，请原样保留 cs-techrep.cls 文件名与版权说明。
- 示例内联系邮箱已为中性占位符 anonymous@example.com。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [cyberlytics/cs-techrep](https://github.com/cyberlytics/cs-techrep) (`33ef5cd9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，适合院系或课题组快速发布带编号的技术报告。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
