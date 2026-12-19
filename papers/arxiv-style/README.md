# arxiv-style 经典预印本论文模板 — 使用与编译指南

> **English Title**: arXiv Style Preprint  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

最受欢迎的轻量 arXiv 预印本单文件样式（arxiv.sty），横线标题区、多作者排版、居中摘要、ORCID 徽标与三线表，秒级编译。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `template.tex` |
| **核心类/样式** | `arxiv.sty` |
| **示例页数** | 3 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | George Kour · [kourgeorge/arxiv-style](https://github.com/kourgeorge/arxiv-style) (`92051469`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/arxiv-style
latexmk -pdf template.tex
```

### 手动分步编译

```bash
cd papers/arxiv-style
pdflatex template.tex && bibtex template && pdflatex template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\headeright` | 文本 | `A Preprint` | 右上角标记 |
| `\shorttitle` | 文本 | `-` | 页眉短标题 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 保持 pdfLaTeX 编译与精简宏包依赖，确保 arXiv 打包上传零错误。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kourgeorge/arxiv-style](https://github.com/kourgeorge/arxiv-style) (`92051469`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 缺少 orcid.pdf：确保其与 template.tex 位于同一目录。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
