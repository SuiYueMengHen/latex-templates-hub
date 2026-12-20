# Quantum 量子科学开放获取期刊论文类 — 使用与编译指南

> **English Title**: Quantum Open-Access Journal Article Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

量子信息与物理顶刊 Quantum 官方 LaTeX 文档类（quantum-journal/quantum-journal v6.1，LPPL-1.3c+ 协议）。采用紫色系学术强调色、作者 ORCID 徽标、DOI 超链接规范与 arxiv 兼容开关，同时提供 quantumarticle.cls 研究论文类、quantumview.cls 观点综述类及 quantum.bst 参考文献样式。本仓库已排除 install.sh、install.ps1 与预编译 PDF，并将示例图 example-plot.pdf 置于 figures/ 以适配仓库追踪规则。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `quantum-template.tex` |
| **核心类/样式** | `quantumarticle.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | Quantum Journal · [quantum-journal/quantum-journal](https://github.com/quantum-journal/quantum-journal) (`30146606`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/quantum-journal
latexmk -norc -no-shell-escape -pdf quantum-template.tex
```

### 手动分步编译

```bash
cd papers/quantum-journal
pdflatex quantum-template.tex && bibtex quantum-template && pdflatex quantum-template && pdflatex quantum-template
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `twocolumn / onecolumn` | 双栏 / 单栏 | `twocolumn` | 切换论文栏数布局 |
| `unpublished` | 未发表预印本模式 | `false` | 隐藏 Quantum 专属页脚与品牌水印 |
| `accepted=YYYY-MM-DD` | 录用日期标注 | `-` | 在首页页脚生成录用与校验提示 |
| `noarxiv` | 关闭 arXiv 适配 | `false` | 向非 arXiv 平台投稿时可关闭 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c+ 协议，请原样保留 quantumarticle.cls、quantumview.cls 与 quantum.bst，勿改名修改后冒充官方类。
- 如需生成非 Quantum 投稿预印本，请在 \documentclass 选项中添加 unpublished。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [quantum-journal/quantum-journal](https://github.com/quantum-journal/quantum-journal) (`30146606`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在只读 TEXMFVAR 沙箱中若触发 bbm10 mktexpk 生成失败，请指定可写 TEXMFVAR 与 VARTEXFONTS 目录后复编。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
