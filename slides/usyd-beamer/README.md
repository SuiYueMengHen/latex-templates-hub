# 澳大利亚悉尼大学 USYD 赭红/炭灰分割 Beamer 主题（无校徽版） — 使用与编译指南

> **English Title**: University of Sydney Split-Panel Beamer Theme (Australia, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

库内第二套大洋洲高校模板，源自澳大利亚悉尼大学非官方 Beamer 主题（malramsay64/usyd-beamer-theme，MIT 协议）。保留完整内/外/配色/字体四模块（含默认、logobar 与 split 多种外主题切换）。本仓库已移除校徽与重型示例图，将封面右半区改造为建筑感炭灰几何分割块并附带原创 16:9 示例 main.tex。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamer + beamerthemeusyd.sty` |
| **示例页数** | 4 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Malcolm Ramsay · [malramsay64/usyd-beamer-theme](https://github.com/malramsay64/usyd-beamer-theme) (`da8ab997`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/usyd-beamer
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd slides/usyd-beamer
pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\logo` | 机构徽标 | `空` | 留空时渲染简约边框占位框 |
| `\titlegraphic` | 封面右图 | `空` | 留空时自动填充炭灰纯色几何半栏 |
| `beamerouterthemeusyd-split.sty` | 分割外主题 | `-` | 可选多种页眉页脚组合风格 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可使用 \titlegraphic{your-photo.jpg} 随时将右侧炭灰半栏替换为获授权的校园或科研图片。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [malramsay64/usyd-beamer-theme](https://github.com/malramsay64/usyd-beamer-theme) (`da8ab997`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已修复原主题在无图片情况下的空徽标报错，开箱即编。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
