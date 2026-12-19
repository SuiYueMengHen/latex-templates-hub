# SimpleDarkBlue-BeamerTheme 深蓝商务学术 Beamer — 使用与编译指南

> **English Title**: SimpleDarkBlue Beamer Theme  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

SimplePlus 的深蓝配色姊妹款，配色稳重专业，提供相同的简洁块、三线表、定理框与无干扰页面布局。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sample.tex` |
| **核心类/样式** | `beamerthemeSimpleDarkBlue.sty` |
| **示例页数** | 11 页 |
| **开源协议** | `Unlicense` |
| **作者 / 原始地址** | pm25 · [pm25/SimpleDarkBlue-BeamerTheme](https://github.com/pm25/SimpleDarkBlue-BeamerTheme) (`c87d1eda`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/simpledarkblue-beamer
latexmk -pdf sample.tex
```

### 手动分步编译

```bash
cd slides/simpledarkblue-beamer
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
| `beamerthemeSimpleDarkBlue.sty` | 主题文件 | `默认` | 深蓝主色配置 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需中文幻灯片，将编译命令切换为 xelatex 并引入 ctex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Unlicense`，原始来源为 [pm25/SimpleDarkBlue-BeamerTheme](https://github.com/pm25/SimpleDarkBlue-BeamerTheme) (`c87d1eda`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 保持所有 SimpleDarkBlue*.sty 文件在同级目录。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
