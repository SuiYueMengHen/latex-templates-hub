# 德国物理系经典实验批改封面与报告模板（Praktikumsprotokoll） — 使用与编译指南

> **English Title**: German Physics Praktikumsprotokoll Grading Cover & Report  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源于卡尔斯鲁厄理工学院物理系学生会开源项目（fsphys/praktikum-protokollvorlage-latex，MIT 协议）。其极具特色的评分封面（deckblatt / titlepage）包含实验组员、初交与二次提交日期、返工理由框、误差计算勾选与助教签字栏，高度还原德国大学物理基础实验规范。本仓库已移除校徽 PDF 并匿名化联系邮箱。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `de` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `include/protokollclass.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Fachschaft Physik am KIT · [fsphys/praktikum-protokollvorlage-latex](https://github.com/fsphys/praktikum-protokollvorlage-latex) (`dcef7074`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/fsphys-protokoll
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd notes/fsphys-protokoll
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
| `\praktikum` | 实验课程 | `P2` | 填写实验阶段编号（如 P1 / P2） |
| `\gruppennr` | 组号 | `21` | 实验小组两位编号 |
| `deckblatt.tex` | 独立封面 | `-` | 仅打印单页实验评分封面 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正文章节拆分在 chap/ 下，可通过 \input 灵活扩充数据分析与误差传递内容。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [fsphys/praktikum-protokollvorlage-latex](https://github.com/fsphys/praktikum-protokollvorlage-latex) (`dcef7074`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如需去除封面底部默认学校文字，可按需修改 include/titlepage.tex 末行。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
