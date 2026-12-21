# Full-Width 满宽学术与工业通用简历模板（Palatino，2026） — 使用与编译指南

> **English Title**: Full-Width Academic & Industry CV Template (Palatino, MIT, 2026)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Ali Habibi 于 2026 年发布的满宽学术与工业双用简历模板（tahahb79/Full-Width-Academic-Industry-CV-Resume-Template，MIT 协议，仅 10.7 KB）。采用经典 Palatino 衬线排版与青蓝细分割线，去除冗余侧边栏以最大化信息密度，内置教育、论文发表、科研项目、工作经历、技能与推荐人区块，且全部个人字段均为干净占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `cv-template.tex` |
| **核心类/样式** | `resume.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Ali Habibi · [tahahb79/Full-Width-Academic-Industry-CV-Resume-Template](https://github.com/tahahb79/Full-Width-Academic-Industry-CV-Resume-Template) (`c985ee6e`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/full-width-cv
latexmk -norc -no-shell-escape -pdf cv-template.tex
```

### 手动分步编译

```bash
cd resumes/full-width-cv
pdflatex cv-template.tex && pdflatex cv-template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `resume.cls` | 文档类 | `-` | 封装顶部居中联系方式、区块标题与条目宏 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需压缩为一页单页简历，可将页边距与 \vspace 略微收紧并精简推荐人区。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [tahahb79/Full-Width-Academic-Industry-CV-Resume-Template](https://github.com/tahahb79/Full-Width-Academic-Industry-CV-Resume-Template) (`c985ee6e`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 全套零外部字体与图片依赖，在标准 TeX Live 下秒速编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
