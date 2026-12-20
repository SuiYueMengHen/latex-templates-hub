# 捷克查理大学数学物理学院学位论文模板（Public Domain） — 使用与编译指南

> **English Title**: Charles University MFF Thesis Template (Czechia, Public Domain)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

捷克布拉格查理大学数学与物理学院（MFF UK）开源优化版学位论文模板（mff-cuni-cz/better-thesis，Public Domain）。所有需替换的封面字段均以醒目红字标出，正文同时作为一份极其详尽的 32 页学术论文写作与排版规范手册。本仓库已排除校徽与院徽图片（替换为占位框），并剔除 Docker/CI 文件与构建临时产物。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en/cs` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `thesis.tex` |
| **核心类/样式** | `book (modular)` |
| **示例页数** | 32 页 |
| **开源协议** | `Public-Domain` |
| **作者 / 原始地址** | MFF CUNI Community · [mff-cuni-cz/better-thesis](https://github.com/mff-cuni-cz/better-thesis) (`96622f94`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/cuni-better-thesis
latexmk -norc -no-shell-escape -pdf thesis.tex
```

### 手动分步编译

```bash
cd thesis/cuni-better-thesis
pdflatex thesis.tex && biber thesis && pdflatex thesis.tex && pdflatex thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `thesis.tex` | 主控文件 | `-` | 统一管理封面、声明、摘要与各章引入 |
| `ch1-3.tex` | 章节正文 | `-` | 含详尽学术写作与图表规范建议 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 封面校徽已替换为占位框，如需正式提交请从学校官网获取授权徽标。
- 务必将全部红色占位字段替换为真实信息。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Public-Domain`，原始来源为 [mff-cuni-cz/better-thesis](https://github.com/mff-cuni-cz/better-thesis) (`96622f94`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零未解引用；若仅生成空白偶数页属双面书类正常分页。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
