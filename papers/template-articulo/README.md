# Template-Articulo 拉美西语双栏学术论文模板 — 使用与编译指南

> **English Title**: Template-Articulo Spanish Two-Column Article Template (LATAM)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由拉丁美洲智利开发者维护的西班牙语学术论文模板（Template-Latex/Template-Articulo，MIT 协议）。采用清爽的 letter 纸双栏排版，提供模块化配置、多作者/机构/ORCID 宏、环绕插图、多行公式、三线表与附录支持。本仓库已移除来源不明的示例插图并替换为 mwe 标准占位图，同时将作者邮箱与 ORCID 匿名化为示例占位值。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `es` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `article (modular)` |
| **示例页数** | 5 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Pablo Pizarro R. · [Template-Latex/Template-Articulo](https://github.com/Template-Latex/Template-Articulo) (`930a12e9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/template-articulo
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd papers/template-articulo
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `spanish` | babel 语言 | `spanish` | 支持切换 spanish / english 等语言选项 |
| `template_config.tex` | 全局配置 | `-` | 集中控制页边距、图片目录、颜色与超链接 |
| `\addauthor` | 作者元数据 | `-` | 支持可选 ORCID 编号与单位脚注 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 切换到英文论文时只需修改 \documentclass 中的语言选项并更新标题字段。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Template-Latex/Template-Articulo](https://github.com/Template-Latex/Template-Articulo) (`930a12e9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 替换自己的图片时只需将图片放入新建的 img/ 目录并在 template_config.tex 设置 \defaultimagefolder。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
