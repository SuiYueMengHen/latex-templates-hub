# TwentySecondsCV 侧边栏现代简历 — 使用与编译指南

> **English Title**: Twenty Seconds Curriculum Vitae  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

MIT 协议视觉系简历模板（twentysecondcv.cls），左侧集中展示头像、联系方式、简介与可视化技能条，右侧用彩色强调标题呈现时间线经历。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `Twenty-Seconds_cv.tex` |
| **核心类/样式** | `twentysecondcv.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Carmine Spagnuolo · [spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex](https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex) (`f7815bd4`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/twenty-seconds-cv
latexmk -pdf Twenty-Seconds_cv.tex
```

### 手动分步编译

```bash
cd resumes/twenty-seconds-cv
pdflatex Twenty-Seconds_cv.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\skills{...}` | 名称/分值(0-6) | `-` | 生成左侧可视化技能条 |
| `\profilepic` | 图片路径 | `-` | 圆形头像文件 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 pdfLaTeX 编译；控制经历条数在 1 页内避免右侧溢出。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex](https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex) (`f7815bd4`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 头像比例失真：建议使用正方形裁剪图片。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
