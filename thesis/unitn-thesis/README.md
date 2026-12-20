# 意大利特伦托大学信息工程学位论文模板（无校徽版） — 使用与编译指南

> **English Title**: University of Trento DISI Thesis Template (Italy, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

意大利特伦托大学（University of Trento）信息工程与计算机科学系学生社区维护的学位论文模板（unitn-drive/thesis，MIT 协议）。结构清爽简洁，含标准双栏导师/学生封面、摘要、目录、示例章节与参考文献。本仓库已移除校徽目录 images/logo/ 并替换为占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `book (modular)` |
| **示例页数** | 9 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | unitn-drive · [unitn-drive/thesis](https://github.com/unitn-drive/thesis) (`24b1d793`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/unitn-thesis
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd thesis/unitn-thesis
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
| `main.tex` | 主控文件 | `-` | 配置论文标题、学院、导师与章节引入 |
| `etc/abstract.tex` | 摘要文件 | `-` | 独立撰写中/英/意摘要 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式提交前请自行获取学校授权徽标替换封面占位框。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [unitn-drive/thesis](https://github.com/unitn-drive/thesis) (`24b1d793`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零未解引用。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
