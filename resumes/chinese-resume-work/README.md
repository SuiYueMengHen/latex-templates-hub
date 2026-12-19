# 中文求职简历 LaTeX 模板 — 使用与编译指南

> **English Title**: Chinese Work Resume Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

MIT 协议单页中文求职简历（work-resume.tex），结构清晰紧凑，包含头像位、求职意向、教育背景、工作经历与项目亮点。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `work-resume.tex` |
| **核心类/样式** | `单文件 (article + ctex)` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | kody1126 · [kody1126/Chinese-resume-template-work](https://github.com/kody1126/Chinese-resume-template-work) (`be6468cb`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/chinese-resume-work
latexmk -xelatex work-resume.tex
```

### 手动分步编译

```bash
cd resumes/chinese-resume-work
xelatex work-resume.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `work-resume.tex` | 主文件 | `默认` | 单文件直接修改内容 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 务必保持严格一页；使用 XeLaTeX 编译。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kody1126/Chinese-resume-template-work](https://github.com/kody1126/Chinese-resume-template-work) (`be6468cb`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 注意替换个人证件照文件并保持合适纵横比。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
