# 现代双栏胶囊技能标签单页简历（2026 MIT，ATS 友好） — 使用与编译指南

> **English Title**: Modern 2-Column Pill-Badge ATS Resume (2026 MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

2026 年新版极简工程师单页简历模板（azhar-sayyad/resume-template，MIT 协议）。基于 paracol 实现清爽双栏比例布局，配合青灰配色与圆角胶囊技能标签（tcolorbox/TikZ 风格徽章），兼顾视觉层次与 ATS 文本解析友好度。仅 3 个纯源码文件（9.2 KB），全部联系信息均为 example.com 占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `article + paracol` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Azhar Sayyad · [azhar-sayyad/resume-template](https://github.com/azhar-sayyad/resume-template) (`fdcf9ed1`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/azhar-resume
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd resumes/azhar-resume
pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `main.tex` | 单文件入口 | `-` | 集中维护个人信息、配色、双栏内容与胶囊标签 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 \skilltag{...} 宏即可快速增删或重排技术栈胶囊徽章。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [azhar-sayyad/resume-template](https://github.com/azhar-sayyad/resume-template) (`fdcf9ed1`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已清理 UPSTREAM_README.md 中的 Emoji，默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
