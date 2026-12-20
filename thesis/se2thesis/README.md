# 德国帕绍大学 SE2 学位论文类（含 AI 声明表） — 使用与编译指南

> **English Title**: University of Passau SE2 Thesis Class (w/ AI Tools Table)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

德国帕绍大学软件工程实验室（SE2）维护的现代学位论文文档类（se2p/se2thesis，LPPL-1.3c 协议）。除标准德英双语摘要、学术诚信声明与参考文献外，独具特色地内置了“Use of AI-Based Tools”声明表，契合当下高校毕业论文规范。本仓库已通过 pdftex -no-shell-escape 安全解包全部 .cls/.sty，默认关闭 minted（免 shell-escape）并留空校徽。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en/de` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `se2thesis-master-thesis-example.tex` |
| **核心类/样式** | `se2thesis.cls` |
| **示例页数** | 17 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Stephan Lukasczyk (SE2 Passau) · [se2p/se2thesis](https://github.com/se2p/se2thesis) (`4b2cd6e2`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/se2thesis
latexmk -norc -no-shell-escape -pdf se2thesis-master-thesis-example.tex
```

### 手动分步编译

```bash
cd thesis/se2thesis
pdflatex se2thesis-master-thesis-example.tex && biber se2thesis-master-thesis-example && pdflatex se2thesis-master-thesis-example
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `minted=false` | 代码高亮开关 | `false` | 保持关闭以兼容 -no-shell-escape |
| `logofile={}` | 封面徽标 | `空` | 默认留空，按需填入本地授权徽标 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c 协议，请原样保留四个 .cls/.sty 文件名与版权声明。
- 实际论文写作时建议保留并如实填写第 15 页的 AI 辅助工具使用声明表。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [se2p/se2thesis](https://github.com/se2p/se2thesis) (`4b2cd6e2`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 不要运行上游 build.lua，直接使用 latexmk -norc -no-shell-escape -pdf 即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
