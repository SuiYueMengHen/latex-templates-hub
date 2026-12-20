# 土耳其比尔肯特大学 Bilkent Beamer 幻灯片主题（无校徽版） — 使用与编译指南

> **English Title**: Bilkent University Beamer Theme (Turkey / Middle East, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

库内首个土耳其/中东高校 Beamer 主题（abuyukcakir/bilkent-beamer-template，MIT 协议）。采用极具辨识度的深绯红顶/底横带与比尔肯特蓝标题层级，内置渐进演示（pause）、列表、公式与参考文献示例。本仓库已移除 logo-uni.png 与预览图目录，保持纯源码轻量分发。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamer + beamerthemeBilkent.sty` |
| **示例页数** | 10 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Alican Buyukcakir · [abuyukcakir/bilkent-beamer-template](https://github.com/abuyukcakir/bilkent-beamer-template) (`937cf76c`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/bilkent-beamer
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd slides/bilkent-beamer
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
| `beamercolorthemeBilkent.sty` | 配色 | `-` | 集中定义绯红与比尔肯特蓝 |
| `beamerthemeBilkent.sty` | 布局 | `-` | 配置页眉横条、页脚与可选右上徽标位 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式使用时可在 beamerthemeBilkent.sty 第 48 行取消注释并填入获授权徽标。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [abuyukcakir/bilkent-beamer-template](https://github.com/abuyukcakir/bilkent-beamer-template) (`937cf76c`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；BibTeX 参考文献开箱即用。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
