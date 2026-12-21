# 智利大学（U. de Chile）FCFM 官方西语学位论文文档类 — 使用与编译指南

> **English Title**: Universidad de Chile FCFM Spanish Thesis Class (umemoria.cls, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由智利大学物理与数学科学学院（FCFM, Universidad de Chile）开源维护的西班牙语学位论文与毕业设计文档类（dccuchile/memoria-tesis-latex，MIT 协议，仅 24 KB）。支持 Memoria de Título 与 Tesis de Magíster 双学位模式，涵盖西语封面、指导教师与答辩委员会、致谢、自动目录、分章正文、附录与参考文献。已剥离校徽与学院 PDF，改为 LOGO 安全占位框并调整间距消除文字接触。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `es` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `umemoria.cls` |
| **示例页数** | 20 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | ADI / FCFM, Universidad de Chile · [dccuchile/memoria-tesis-latex](https://github.com/dccuchile/memoria-tesis-latex) (`63d5aac7`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/dccuchile-tesis
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd thesis/dccuchile-tesis
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `umemoria.cls` | 论文类 | `MIT` | 支持 Memoria（本科）与 Tesis（硕士）选项 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译后运行 bibtex main 即可生成西班牙语规范参考文献表。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [dccuchile/memoria-tesis-latex](https://github.com/dccuchile/memoria-tesis-latex) (`63d5aac7`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已为 umemoria.cls 中的 imagenes/escudoU2014.pdf 添加 \IfFileExists 安全占位框（1.4cm + 0.35cm 间距）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
