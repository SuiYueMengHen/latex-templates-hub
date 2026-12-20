# 欧盟研究理事会 ERC 基金申请书模板（Part B1 + B2） — 使用与编译指南

> **English Title**: European Research Council (ERC) Grant Proposal Template (Part B1 & B2)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源自 Pierre Senellart 的欧盟研究理事会（ERC Consolidator）基金申请书模板（PierreSenellart/erc-latex-template，LPPL-1.3c 协议）。清晰拆分为 Part B1（扩展摘要、PI 履历、在研项目表与前期成果）和 Part B2（科学方案、自动求和 spreadtab 欧元预算表与 pgfgantt 甘特图），与库内 nsfc-application 形成中欧基金双壁互补。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `part-B1/erc-B1.tex` |
| **核心类/样式** | `erc.cls + erc-B1.cls / erc-B2.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Pierre Senellart · [PierreSenellart/erc-latex-template](https://github.com/PierreSenellart/erc-latex-template) (`b271b6ee`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/erc-grant/part-B1
latexmk -norc -no-shell-escape -pdf erc-B1.tex
```

### 手动分步编译

```bash
cd homework-exams/erc-grant/part-B1
pdflatex erc-B1.tex && biber erc-B1 && pdflatex erc-B1.tex && pdflatex erc-B1.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `part-B1/erc-B1.tex` | Part B1 入口 | `-` | 封面、扩展摘要、CV、在研项目与前期成果 |
| `part-B2/erc-B2.tex` | Part B2 入口 | `-` | 科学方案、spreadtab 预算表与 pgfgantt 甘特图 |
| `erc-common.tex` | 公共配置 | `-` | 集中维护 PI 姓名、缩写、标题与参考文献设置 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译 Part B1/B2 时请在各自子目录运行（或设置 TEXINPUTS/BIBINPUTS 指向根目录），并按最新年份资助指南核对页数与字号限制。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [PierreSenellart/erc-latex-template](https://github.com/PierreSenellart/erc-latex-template) (`b271b6ee`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已修复 part-B1/parts/cv.tex 中 orcid 相对路径，并注释 TL2025 已移除的 \FPmessagesfalse。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
