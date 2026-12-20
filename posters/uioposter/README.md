# 奥斯陆大学（UiO）极简学术海报文档类（竖/横双版） — 使用与编译指南

> **English Title**: University of Oslo Minimalist Academic Poster Class (uioposter, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由奥斯陆大学数学系 Martin Helsø 维护的北欧极简学术海报文档类（uio-latex/uioposter，MIT 协议）。独立于 gemini/baposter/tikzposter 体系，以炭黑标题栏、猩红大标题与高对比度灰/黑/红卡片呈现极强现代感，同时内置竖版 portrait.tex 与横版 landscape.tex。本仓库已移除校徽与阿波罗装饰矢量图，改为 LOGO 占位框，并修复示例图大小与页脚文字位置使其留白匀称。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `portrait.tex` |
| **核心类/样式** | `uioposter.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Martin Helsø (UiO) · [uio-latex/uioposter](https://github.com/uio-latex/uioposter) (`0dda7276`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/uioposter
latexmk -norc -no-shell-escape -pdf portrait.tex
```

### 手动分步编译

```bash
cd posters/uioposter
pdflatex portrait.tex && pdflatex portrait.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `portrait.tex / landscape.tex` | 版式示例 | `portrait` | 支持横竖双方向 A0 海报 |
| `block / exampleblock / alertblock` | 卡片配色 | `灰/黑/红` | 三级视觉强调对比清晰 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需插入机构徽标，可编辑 uioposter.cls 中 headline 模板里的 LOGO 占位框。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [uio-latex/uioposter](https://github.com/uio-latex/uioposter) (`0dda7276`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将原示例 \missingfigure 替换为居中的 example-image-a（0.58\linewidth），并将底部 textblock 下移至 0.962。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
