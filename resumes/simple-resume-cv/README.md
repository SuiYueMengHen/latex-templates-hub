# simple-resume-cv 公有领域极简简历/CV — 使用与编译指南

> **English Title**: Simple Resume / CV  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

采用 XeLaTeX 编译的完全公有领域简历与学术 CV 类（simpleresumecv.cls），自带详尽的排版说明页，非常适合需要多页展示发表论文与奖项的学者。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `CV.tex` |
| **核心类/样式** | `simpleresumecv.cls` |
| **示例页数** | 3 页 |
| **开源协议** | `Unlicense` |
| **作者 / 原始地址** | Zach Scrivena · [zachscrivena/simple-resume-cv](https://github.com/zachscrivena/simple-resume-cv) (`23fbc6a5`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/simple-resume-cv
latexmk -xelatex CV.tex
```

### 手动分步编译

```bash
cd resumes/simple-resume-cv
xelatex CV.tex && xelatex CV.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `LetterPaper / A4Paper` | 纸张选项 | `LetterPaper` | 切换纸张尺寸 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 编译 CV.tex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Unlicense`，原始来源为 [zachscrivena/simple-resume-cv](https://github.com/zachscrivena/simple-resume-cv) (`23fbc6a5`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 无明显依赖坑，1 秒左右即可完成编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
