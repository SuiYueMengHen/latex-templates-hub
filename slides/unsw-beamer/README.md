# 澳大利亚新南威尔士大学 UNSW Beamer 主题（16:9，无校徽版） — 使用与编译指南

> **English Title**: UNSW Sydney Beamer Presentation Theme (Australia, 16:9, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

库内首批大洋洲高校模板之一，源自澳大利亚新南威尔士大学开源幻灯片主题（lsy3/beamer-unsw-theme，MIT 协议）。采用 16:9 现代宽屏、极具标志性的明黄底块与底部黄条，搭配深灰/海军蓝/绯红三色块清晰区分普通、示例与警示信息。本仓库已移除 images/ 与 6.5 MB advance/ 目录，并为空徽标槽添加居中占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `slides.tex` |
| **核心类/样式** | `beamer + beamerthemeunsw.sty` |
| **示例页数** | 6 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Luke Wicent Sy (lsy3) · [lsy3/beamer-unsw-theme](https://github.com/lsy3/beamer-unsw-theme) (`4b333f91`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/unsw-beamer
latexmk -norc -no-shell-escape -pdf slides.tex
```

### 手动分步编译

```bash
cd slides/unsw-beamer
pdflatex slides.tex && pdflatex slides.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `logo` | 封面徽标 | `空` | 留空时自动居中显示占位框 |
| `sidelogo` | 页眉小徽标 | `空` | 留空时自动隐藏无报错 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 适合工程、生物医学与计算机方向的组会及会议宽屏汇报。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [lsy3/beamer-unsw-theme](https://github.com/lsy3/beamer-unsw-theme) (`4b333f91`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
