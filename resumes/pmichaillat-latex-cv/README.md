# Pascal Michaillat 极简学术简历模板（多页 + 单页双版） — 使用与编译指南

> **English Title**: Minimalist Academic CV Template by Pascal Michaillat (Full + One-Page)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

与库内 books/pmichaillat-latex-book 同源的高水准极简学术简历模板（pmichaillat/latex-cv，MIT 协议）。遵循严苛的传统西文排版美学，不靠花哨色块取胜，以匀称留白、细横线分节与 \sep 圆点分隔呈现履历、访问、教育、编号论文、专著、基金与荣誉。同时附带 cv.tex（3 页完整版）与 onepage.tex（1 页精简版），示例使用虚构学者 Moritz-Maria von Igelfeld，零真实隐私。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `cv.tex` |
| **核心类/样式** | `article + cv.sty / onepage.sty` |
| **示例页数** | 3 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Pascal Michaillat · [pmichaillat/latex-cv](https://github.com/pmichaillat/latex-cv) (`cdcc71e0`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/pmichaillat-latex-cv
latexmk -norc -no-shell-escape -pdf cv.tex
```

### 手动分步编译

```bash
cd resumes/pmichaillat-latex-cv
pdflatex cv.tex && pdflatex cv.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `cv.tex / cv.sty` | 多页版 | `3 页` | 含逆序编号论文列表、专著、基金与服务 |
| `onepage.tex / onepage.sty` | 单页版 | `1 页` | 浓缩核心履历与代表性成果 |
| `\cvfoot` | 页脚信息 | `L/C/R` | 设置左下网址、居中邮箱与右下日期 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 \sep 分隔机构、职位与年份，使每条履历自动保持整齐节奏。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [pmichaillat/latex-cv](https://github.com/pmichaillat/latex-cv) (`cdcc71e0`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 零错误零警告；更换个人邮箱与主页网址只需修改导言区 \cvfoot。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
