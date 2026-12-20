# 日本理工科实验报告极简模板（LuaLaTeX） — 使用与编译指南

> **English Title**: Japanese STEM Lab Report Template (LuaLaTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向日本大学理工科本科与研究生实验课程的极简 LuaLaTeX 模板（satotomoya63m-alt/jp-lab-report-latex-template，MIT 协议）。使用标准 ltjsarticle 与独立 preamble.tex，并配套 equations/figures/tables/si-units 四个即插即用代码片段及 VSCode/Overleaf 中文/英文指南。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `ja` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `template/main.tex` |
| **核心类/样式** | `ltjsarticle` |
| **示例页数** | 2 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | satotomoya63m-alt · [satotomoya63m-alt/jp-lab-report-latex-template](https://github.com/satotomoya63m-alt/jp-lab-report-latex-template) (`84f3907a`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/jp-lab-report/template
latexmk -norc -no-shell-escape -lualatex main.tex
```

### 手动分步编译

```bash
cd notes/jp-lab-report/template
lualatex main.tex && lualatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `template/main.tex` | 主模板 | `-` | 完整实验报告骨架 |
| `examples/minimal/main.tex` | 最小示例 | `-` | 极简起步文件 |
| `snippets/` | 片段库 | `-` | 公式、图片、表格与 siunitx 速查代码 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 直接进入 template/ 目录执行 lualatex main.tex 即可快速出稿。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [satotomoya63m-alt/jp-lab-report-latex-template](https://github.com/satotomoya63m-alt/jp-lab-report-latex-template) (`84f3907a`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在受限环境下编译 LuaLaTeX 时需确保 TEXMFVAR / TEXMFCACHE 目录可写。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
