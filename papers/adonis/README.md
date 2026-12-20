# Adonis 杂志级极简衬线学术文章类 — 使用与编译指南

> **English Title**: Adonis Editorial Serif Academic Article Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

马耳他开发者 Nicholas Mamo 设计的优雅学术文章文档类（NicholasMamo/adonis-template，MIT 协议）。以“简洁、可读、美观”为原则，搭配醒目衬线标题、优雅斜体摘要、小大写节标题与首页底端机构/通讯邮箱/版本元数据栏，提供 quickstart.tex 最小起步例与 6 页说明示例 docs.tex（已脱敏邮箱并排除screenshots/大文件）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `docs.tex` |
| **核心类/样式** | `adonis.cls` |
| **示例页数** | 6 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Nicholas Mamo · [NicholasMamo/adonis-template](https://github.com/NicholasMamo/adonis-template) (`133d2fd9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/adonis
latexmk -norc -no-shell-escape -pdf docs.tex
```

### 手动分步编译

```bash
cd papers/adonis
pdflatex docs.tex && pdflatex docs.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `adonis.cls` | 核心文档类 | `-` | 基于 article，集中定制字体、摘要与页脚 |
| `quickstart.tex` | 最小起步例 | `-` | 适合新文章快速套用 |
| `docs.tex` | 说明与演示 | `示例入口` | 6 页完整排印样例与用法说明 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 替换 docs.tex 中占位通讯邮箱 author@university.example 为真实联系邮箱。
- 如需中文长文排版，建议改用 XeLaTeX 并引入 ctex 宏包。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [NicholasMamo/adonis-template](https://github.com/NicholasMamo/adonis-template) (`133d2fd9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 示例仅产生 1 条无害 Overfull hbox 提示，正文阅读与打印清晰无碍。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
