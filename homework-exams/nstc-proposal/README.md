# 台湾国科会（NSTC）研究计画与报告模板 — 使用与编译指南

> **English Title**: Taiwan NSTC Grant Proposal & Report Classes  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

专为台湾地区国家科学及技术委员会（国科会 NSTC）专题研究计画设计的繁体中文文档类套件（L-TChen/nstc-proposal，LPPL-1.3c+ 协议）。通过 pdftex -no-shell-escape 从官方 .dtx/.ins 安全解包生成 nstc-cm03.cls（计画书）、nstc-cm302.cls 与 nstc-report.cls（成果报告），原生支持中英文撰写并准确呈现表 CM03 页脚与页数。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `zh-TW/en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `example/proposal.tex` |
| **核心类/样式** | `nstc-cm03.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | L-TChen · [L-TChen/nstc-proposal](https://github.com/L-TChen/nstc-proposal) (`50e9dd66`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/nstc-proposal/example
TEXINPUTS=.:..//: latexmk -norc -no-shell-escape -xelatex proposal.tex
```

### 手动分步编译

```bash
cd homework-exams/nstc-proposal/example
TEXINPUTS=.:..//: xelatex proposal.tex && TEXINPUTS=.:..//: xelatex proposal.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `nstc-cm03.cls` | 表 CM03 计画书 | `示例入口` | 研究背景、方法与预期成果结构 |
| `nstc-cm302.cls` | 表 CM302 类 | `-` | 配套申报附件表格格式 |
| `nstc-report.cls` | 成果报告类 | `-` | 配合 example/report.tex 使用 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 请先进入 example/ 子目录并设置 TEXINPUTS=.:..//: 让 XeLaTeX 找到上层 .cls 文件。
- 如缺少特定繁体中文字体，请在导言区切换为 Noto Serif CJK TC 或系统可用开源明体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [L-TChen/nstc-proposal](https://github.com/L-TChen/nstc-proposal) (`50e9dd66`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 遵守 LPPL-1.3c+ 协议，请原样保留各 .cls 文件名与版权说明。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
