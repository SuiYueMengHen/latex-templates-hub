# ITAM 墨西哥自治理工学院西语学位论文模板（非官方） — 使用与编译指南

> **English Title**: ITAM Spanish Thesis Template (Unofficial)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

墨西哥自治理工学院（ITAM）非官方本科/硕士学位论文与 Tesina 模板（vrmpx/templateTesisITAM）。完整涵盖西班牙语封面、版权与法律声明页（derechos.tex）、西语摘要（Resumen）、英文摘要（Abstract）、目录/表目录/图目录及章节正文。本收录副本已移除上游校徽 LOGO_ITAM.jpg 并替换为简洁矢量占位框。（注：仓库根 LICENSE 为 MIT，示例摘要正文另注明 CC BY-SA 3.0，再分发时请同时遵守两处声明。）

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `tesisITAM.cls` |
| **示例页数** | 12 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Victor R. Martínez (vrmpx) · [vrmpx/templateTesisITAM](https://github.com/vrmpx/templateTesisITAM) (`b91372a4`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/itam-thesis
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd thesis/itam-thesis
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `main.tex` | 主入口 | `-` | 组织前置页、摘要、目录与各章节 |
| `tesisITAM.cls` | 核心类文件 | `-` | 页边距、页眉与标题样式 |
| `portada.tex` | 封面信息 | `-` | 填写校名、论文标题、学位、作者与导师 |
| `derechos.tex` | 版权声明页 | `-` | 墨西哥学位论文法定授权页 |
| `macros.sty` | 常用宏定义 | `-` | 数学与排版简写宏 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 pdfLaTeX 编译 main.tex；如需插入机构徽标，请替换 portada.tex 中的占位框为自有授权图片。
- 示例 Resumen 正文中提及 CC BY-SA 3.0，仓库根 LICENSE 为 MIT；对外分发修改版时请保留原作者署名与双说明。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [vrmpx/templateTesisITAM](https://github.com/vrmpx/templateTesisITAM) (`b91372a4`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若西班牙语重音或断词异常，请确认 TeX Live 已安装 collection-langspanish（babel spanish）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
