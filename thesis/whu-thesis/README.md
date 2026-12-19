# whu-thesis 武汉大学学位论文模板 — 使用与编译指南

> **English Title**: whu-thesis (Wuhan Univ.)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 WHUTUG 维护的武汉大学学位论文模板，提供分类号/密级/UDC 封面、英文扉页、原创性声明、中英摘要及规范的正文数学与参考文献排版。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `demo.tex` |
| **核心类/样式** | `whu-thesis.cls` |
| **示例页数** | 31 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | WHUTUG · [whutug/whu-thesis](https://github.com/whutug/whu-thesis) (`4f116f00`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/whu-thesis
latexmk -xelatex demo.tex
```

### 手动分步编译

```bash
cd thesis/whu-thesis
xelatex demo.tex && bibtex demo && xelatex demo.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `type` | bachelor/master/doctor | `master` | 学位类型 |
| `degree` | academic/professional | `academic` | 学术或专业学位 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 示例入口为 demo.tex，请使用 XeLaTeX 编译。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [whutug/whu-thesis](https://github.com/whutug/whu-thesis) (`4f116f00`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 中文字体提示缺失时请指定系统对应 fontset 参数。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
