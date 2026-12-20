# DND-5e-LaTeX-Template 羊皮纸双栏手册与书类模板 — 使用与编译指南

> **English Title**: DND-5e-LaTeX-Template Parchment Two-Column Book & Manual Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 上极富创意的书籍/手册类 LaTeX 模板（rpgtex/DND-5e-LaTeX-Template，MIT 协议）。与学术教材完全不同，完整实现了复古羊皮纸底纹、古典首字下沉、金色卷轴页脚、双栏分节及特色信息框。本仓库已移除 1.5 MB 高清纸纹与构建脚本，改用轻量 56.9 KB 纸纹并规范迁移至 images/ 目录。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `dndbook.cls / dnd.sty` |
| **示例页数** | 8 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Evan Bergeron & rpgTeX Team · [rpgtex/DND-5e-LaTeX-Template](https://github.com/rpgtex/DND-5e-LaTeX-Template) (`2dc5f9db`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/dnd-5e-book
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd books/dnd-5e-book
pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `bg-full` | 纸纹开关 | `开` | 可选关闭背景纹理以适配黑白打印 |
| `dndbook.cls` | 书类文件 | `-` | 完整双栏手册文档类与章节样式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编写桌上游戏规则书、社团设定集或趣味纪念手册时极具质感。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [rpgtex/DND-5e-LaTeX-Template](https://github.com/rpgtex/DND-5e-LaTeX-Template) (`2dc5f9db`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若需纯白底省墨打印，可在文档类选项中加入 bg-none。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
