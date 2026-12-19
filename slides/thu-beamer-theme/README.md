# THU-Beamer-Theme 清华大学 Beamer 主题 — 使用与编译指南

> **English Title**: THU Beamer Theme (TUNA)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

经典的单样式文件（Tsinghua.sty）演示模板，顶部带章节导航栏、目录自动高亮、公式与代码展示环境，轻量易上手。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `slide.tex` |
| **核心类/样式** | `Tsinghua.sty` |
| **示例页数** | 29 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Trinkle23897 / TUNA · [tuna/THU-Beamer-Theme](https://github.com/tuna/THU-Beamer-Theme) (`061f088d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/thu-beamer-theme
latexmk -xelatex slide.tex
```

### 手动分步编译

```bash
cd slides/thu-beamer-theme
xelatex slide.tex && xelatex slide.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `aspectratio` | 43 / 169 | `43` | 可在 documentclass 改为 169 宽屏 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 编译，保持 \section 标题简短以避免导航栏拥挤。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [tuna/THU-Beamer-Theme](https://github.com/tuna/THU-Beamer-Theme) (`061f088d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 导航圆点缺失：连跑两遍 xelatex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
