# SNU ECE 韩国首尔大学学士学位论文模板（非官方） — 使用与编译指南

> **English Title**: SNU ECE Bachelor's Thesis Template (Unofficial)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

首尔大学电气·信息工学部的非官方学士学位论文模板（Unlicense 公共领域许可）。完整覆盖韩语封面、导师与委员会签署页、韩语摘要、目录/表目录/图目录、韩英双语图注与三线表（物理常数示例）、BibTeX 文献与英文摘要。本收录副本已移除上游校徽文件 logo1.pdf / logo2.pdf 并替换为简洁的矢量占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `main.tex` |
| **示例页数** | 12 页 |
| **开源协议** | `Unlicense` |
| **作者 / 原始地址** | ylemkimon · [ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template](https://github.com/ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template) (`e84b04b3`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/snu-ece-thesis
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd thesis/snu-ece-thesis
xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `main.tex` | 主文件与样式 | `-` | 含韩文/英文封面、字体配置、章节与示例 |
| `bib.bib` | 参考文献 | `-` | BibTeX 引用数据库 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须使用 XeLaTeX 编译（支持韩文字体与 kotex），不要使用 pdfLaTeX。
- 如需插入学校或实验图，请替换第 2.1 节的占位框为自有授权图片。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Unlicense`，原始来源为 [ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template](https://github.com/ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template) (`e84b04b3`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若韩文字体未安装，请在 TeX Live 中安装 collection-langkorean（包含 UnDotum/UnBatang 等开源韩文字体）。
- 修改参考文献后需执行 bibtex main 再二次编译 xelatex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
