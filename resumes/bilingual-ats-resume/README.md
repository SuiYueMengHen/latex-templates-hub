# 中英双语 ATS 友好极简简历模板（含 AI 协作指引） — 使用与编译指南

> **English Title**: Bilingual CN/EN ATS-Friendly Resume Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

专为中英双语求职与 AI Agent 协同改写设计的极简 ATS 友好简历模板（Errno722/latex-resume-template-cn-en，MIT 协议）。清晰拆分 profile / education / projects 等模块并同时提供中文 main.tex 与英文 main-en.tex 双入口，随附 notes/ 目录下的事实卡与岗位适配指引。零真实个人信息、零照片、零警告。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `zh/en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `preamble.tex` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Errno722 · [Errno722/latex-resume-template-cn-en](https://github.com/Errno722/latex-resume-template-cn-en) (`cf674427`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/bilingual-ats-resume
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd resumes/bilingual-ats-resume
xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `main.tex / main-en.tex` | 中英入口 | `main.tex` | 分别编译中文与英文单页版本 |
| `profile*.tex / projects/` | 模块化内容 | `-` | 按教育、经历与项目拆分便于版本管理 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编辑前先阅读 notes/ 下的事实卡说明，避免编造未经证实的 KPI 数字。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Errno722/latex-resume-template-cn-en](https://github.com/Errno722/latex-resume-template-cn-en) (`cf674427`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已排除上游 Makefile，直接运行 latexmk -norc -no-shell-escape -xelatex main.tex 即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
