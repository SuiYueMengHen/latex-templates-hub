# SimplePlus-BeamerTheme 极简清新 Beamer — 使用与编译指南

> **English Title**: SimplePlus Beamer Theme  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

备受好评的极简清爽 Beamer 主题（完全公有领域 Unlicense），重点突出三线表、高亮内容块、定理框与简洁标题页，非常适合日常学术汇报。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sample.tex` |
| **核心类/样式** | `beamerthemeSimplePlus.sty` |
| **示例页数** | 11 页 |
| **开源协议** | `Unlicense` |
| **作者 / 原始地址** | pm25 · [pm25/SimplePlus-BeamerTheme](https://github.com/pm25/SimplePlus-BeamerTheme) (`d4134a76`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/simpleplus-beamer
latexmk -pdf sample.tex
```

### 手动分步编译

```bash
cd slides/simpleplus-beamer
pdflatex sample.tex && pdflatex sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamerthemeSimplePlus.sty` | 主题文件 | `默认` | 搭配 colortheme 定制色调 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可直接改用 XeLaTeX + ctex 即可排中文 16:9 幻灯片。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Unlicense`，原始来源为 [pm25/SimplePlus-BeamerTheme](https://github.com/pm25/SimplePlus-BeamerTheme) (`d4134a76`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 确认同目录下包含四个 beamer*SimplePlus.sty 文件。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
