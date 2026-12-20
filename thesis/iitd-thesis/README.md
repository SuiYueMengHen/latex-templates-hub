# 印度理工学院德里分校 IIT Delhi 学位论文模板（无校徽版） — 使用与编译指南

> **English Title**: IIT Delhi Thesis & Synopsis Template (India / South Asia, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

库内首个南亚/印度高校模板（Saipraneet/iitdthesis，MIT 协议），适配印度理工学院德里分校（IIT Delhi）规范。通过文档类选项一站切换 PhD、MS、MTech、Dual、BTech、Other 及 synopsis 摘要模式，附带专属 iitd.bst 参考文献样式。本仓库已移除校徽 PNG 并替换为规整占位框，正文双图示例调用内置 mwe 占位图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `thesis.tex` |
| **核心类/样式** | `iitddiss.cls + iitd.bst` |
| **示例页数** | 16 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Saipraneet Reddy K · [Saipraneet/iitdthesis](https://github.com/Saipraneet/iitdthesis) (`fc490ac2`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/iitd-thesis
latexmk -norc -no-shell-escape -pdf thesis.tex
```

### 手动分步编译

```bash
cd thesis/iitd-thesis
pdflatex thesis.tex && bibtex thesis && pdflatex thesis.tex && pdflatex thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `PhD / MS / MTech / BTech / Dual` | 学位选项 | `Other` | 自动生成对应学位标题页与证书页 |
| `synopsis` | 文档形态 | `关闭` | 切换为 article 基类以生成论文摘要 |
| `iitd.bst` | 文献样式 | `-` | 按 IIT Delhi 格式排布 BibTeX 参考文献 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 Other 选项时务必通过 \program{...} 指定自定义学位名称。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Saipraneet/iitdthesis](https://github.com/Saipraneet/iitdthesis) (`fc490ac2`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；已为封面占位框增加 0.25in 间距避免紧贴院系名。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
