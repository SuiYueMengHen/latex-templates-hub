# UniPi Beamer 学术演示主题（非官方） — 使用与编译指南

> **English Title**: UniPi-Inspired Academic Beamer Theme  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Angelo Nardone 编写的非官方个人 Beamer 主题（MIT 协议），并非比萨大学官方模板。主题采用深海军蓝与暖金色系，提供定理/证明/开放问题/伪代码等多种卡片样式、深色代码页、双栏对比、biblatex 脚注引用与附录无页码模式。本收录副本已移除上游校徽文件 `assets/cherubino.pdf` 并将默认徽标置空，同时将示例邮箱替换为占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `theme/beamerthemeunipi.sty` |
| **示例页数** | 61 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Angelo Nardone · [Angelido/beamer-template](https://github.com/Angelido/beamer-template) (`c9b73d65`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/unipi-beamer
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd slides/unipi-beamer
pdflatex main.tex && biber main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\blockstyle{...}` | 卡片样式 | `default` | 支持 soft / soft2 / bar / card 等多种块样式 |
| `\footerstyle{...}` | 页脚样式 | `full` | 支持 full / page / empty 三档页脚 |
| `\titlestyle{...}` | 标题页样式 | `classic` | 配合 \titleaccent（left / top / none）与 \titlealign |
| `\titlelogo{...}` | 主徽标路径 | `空（已移除默认校徽）` | 可按需传入自有合规徽标 PDF/PNG |
| `\showsectionoverview{true|false}` | 自动目录页 | `true` | 控制每个 \section 前是否插入章节导航页 |
| `theme/beamercolorthemeunipi.sty` | 配色文件 | `-` | 集中定义 UniPi* 主辅色，改一处即可换主题 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 入口文件为 main.tex（位于当前目录），theme/ 位于同级，编译需使用 pdfLaTeX + biber（勿用 XeLaTeX，上游仅针对 pdfLaTeX 加载 Fira）。
- 本仓库副本默认不加载校徽且已删除 assets/cherubino.pdf，改写时保持 \titlelogo{} 为空或指向用户自有授权徽标。
- 代码演示页使用 unipicodeframe（基于 listings，无需 shell-escape）；修改后请检查 main.log 是否仍有 0 个未定义引用。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Angelido/beamer-template](https://github.com/Angelido/beamer-template) (`c9b73d65`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若参考文献显示为 [knuth] 等键名或为空，请确保已运行 biber main 后再二次编译 pdflatex。
- 部分轻量 PDF 阅读器可能渲染深色 listings 代码块背景不一致，建议使用 Chrome / Acrobat / Preview 核验。
- 若提示缺少 Fira 字体，请在 TeX Live 中安装 fira 宏包（TeX Live 2025 完整版已内置）。
- 上游示例中存在 2 处轻微 Overfull hbox（6pt 与 68pt，见示例源码第 209/390 行），无缺字或严重裁剪，可按实际文本微调。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
