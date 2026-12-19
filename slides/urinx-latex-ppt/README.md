# Urinx/LaTeX-PPT-Template 七色学术 PPT 合集 — 使用与编译指南

> **English Title**: Urinx 7-Theme LaTeX PPT Collection  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

Apache-2.0 协议多主题幻灯片集合，内含 amethyst_purple、blood_red、emperor_gold、jet_black、mutou_ran_blue、northeast_silver、sky_gray 共 7 套开箱即用的配色方案。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `blood_red.tex` |
| **核心类/样式** | `7 套独立 .tex 主题` |
| **示例页数** | 2 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | Urinx · [Urinx/LaTeX-PPT-Template](https://github.com/Urinx/LaTeX-PPT-Template) (`3d93a0b9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/urinx-latex-ppt
xelatex blood_red.tex
```

### 手动分步编译

```bash
cd slides/urinx-latex-ppt
xelatex blood_red.tex && xelatex blood_red.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `blood_red.tex 等 7 个文件` | 主题入口 | `blood_red.tex` | 按配色选择编译 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 编译任意一套配色 .tex 文件即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [Urinx/LaTeX-PPT-Template](https://github.com/Urinx/LaTeX-PPT-Template) (`3d93a0b9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 演示效果位于 demo/ 目录供对比选择。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
