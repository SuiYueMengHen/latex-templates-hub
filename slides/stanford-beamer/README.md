# 斯坦福大学深红经典 Beamer 幻灯片主题（原作者规范版，无校徽） — 使用与编译指南

> **English Title**: Stanford Cardinal Beamer Theme (Canonical Upstream, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

众多高校 Beamer 主题（如此前排除的换色 fork zjjdes/UoM_beamer）的规范原作者仓库（sanhacheong/stanford-beamer-presentation，MIT 协议）。采用极具辨识度的斯坦福深红标题栏、柔和灰绿页脚与 \examplebox / \empy / \empr 强调宏。本仓库已剥离全部校徽与 15 MB 演示 PDF，并匿名化示例作者与邮箱。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example_slides.tex` |
| **核心类/样式** | `beamer + beamerthemeStanford.sty` |
| **示例页数** | 4 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Sanha Cheong · [sanhacheong/stanford-beamer-presentation](https://github.com/sanhacheong/stanford-beamer-presentation) (`bf86b2e4`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/stanford-beamer
latexmk -norc -no-shell-escape -pdf example_slides.tex
```

### 手动分步编译

```bash
cd slides/stanford-beamer
pdflatex example_slides.tex && pdflatex example_slides.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamercolorthemestanford.sty` | 配色 | `-` | 定义斯坦福深红与辅色 |
| `beamerouterthemesimplefooter.sty` | 页脚 | `-` | 三栏简洁低饱和页脚条 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式汇报前可自行在 \logo{} 中填入获授权的机构徽标。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [sanhacheong/stanford-beamer-presentation](https://github.com/sanhacheong/stanford-beamer-presentation) (`bf86b2e4`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
