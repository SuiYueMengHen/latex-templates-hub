# 瑞士洛桑联邦理工 EPFL 现代极简 Beamer 主题（2026 MIT，无校徽版） — 使用与编译指南

> **English Title**: EPFL Modern Asymmetric Beamer Theme (Switzerland, 2026 MIT, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

遵循瑞士洛桑联邦理工学院（EPFL）2019 视觉规范的 2026 新版 Beamer 主题（jupall/EPFLtemplate，MIT 协议）。采用极具瑞士现代主义美感的非对称 EPFL 红主块 + 深炭灰副标题块封面、极简同行标题栏、极细页脚与清晰三线表样式。本仓库已移除校徽图片、个人照片与 README 截图（改用轻量 LOGO 占位框与 mwe 占位图），并修复了样式内 EPFLRed 色值大小写一致性。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamer + beamerthemeEPFL.sty` |
| **示例页数** | 30 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Julien Pallage · [jupall/EPFLtemplate](https://github.com/jupall/EPFLtemplate) (`058f4877`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/epfl-beamer
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd slides/epfl-beamer
xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamercolorthemeEPFL.sty` | 配色 | `-` | 定义 EPFLRed / EPFLDarkGray / EPFLTeal 等标准色 |
| `beamerinnerthemeEPFL.sty` | 封面与区块 | `-` | 已将校徽替换为空白 LOGO 占位框 |
| `beamerouterthemeEPFL.sty` | 页眉页脚 | `-` | 极简同行标题栏、页码与进度点 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式汇报如需使用背景图封面（Style B），请在 main.tex 传入获授权图片路径。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [jupall/EPFLtemplate](https://github.com/jupall/EPFLtemplate) (`058f4877`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将 inner/outer 样式中的 epflred 修正为与配色表一致的 EPFLRed，example-image 去除冗余后缀。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
