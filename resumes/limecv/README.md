# limecv 清新青绿侧边栏现代简历类（CTAN） — 使用与编译指南

> **English Title**: limecv Sage-Green Modern Sidebar CV Class (CTAN)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由比利时作者 Olivier Pieters 维护的现代 CTAN 简历文档类（opieters/limecv，LPPL-1.3c 协议）。由官方 src/limecv.dtx 安全解包生成 limecv.cls，拥有清新柔和的青绿侧边栏、个人简介、联系方式图标、语言熟练度进度条、圆点技能矩阵与项目徽标卡片。本仓库已将个人头像替换为 mwe 标准占位图并排除构建脚本。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/mwe-latex.tex` |
| **核心类/样式** | `limecv.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Olivier Pieters · [opieters/limecv](https://github.com/opieters/limecv) (`4aefad7d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/limecv/examples
latexmk -norc -no-shell-escape -pdf mwe-latex.tex
```

### 手动分步编译

```bash
cd resumes/limecv/examples
pdflatex mwe-latex.tex && pdflatex mwe-latex.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `examples/mwe-latex.tex` | pdfLaTeX 入口 | `-` | 直接编译的完整双页简历示例 |
| `examples/mwe-xelatex.tex` | XeLaTeX 入口 | `-` | 支持自定义系统字体的现代引擎示例 |
| `images/limecv-icon.pdf` | 项目图标 | `-` | 演示项目卡片缩略图标（已归入 images/） |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译 examples/mwe-latex.tex 时确保 TEXINPUTS 包含仓库根目录以便读取 limecv.cls。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [opieters/limecv](https://github.com/opieters/limecv) (`4aefad7d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将示例项目图标迁移至 images/limecv-icon.pdf 并更新路径，避免被 .gitignore 排斥。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
