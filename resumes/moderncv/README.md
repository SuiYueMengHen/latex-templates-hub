# moderncv 经典权威个人简历与求职信文档类 — 使用与编译指南

> **English Title**: moderncv Classic Curriculum Vitae & Cover Letter Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

LaTeX 生态最经典的简历与求职信文档类（moderncv/moderncv，LPPL-1.3c 协议），内置 classic / casual / banking / oldstyle / fancy 等多套成熟版式与丰富主题色。本仓库已剔除发布脚本、个人照片与签名图，精简了模板中冗余的 30 余条社交示例行，并将 FontAwesome 图标适配至 TeX Live 2025 内置 fontawesome5。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `template.tex` |
| **核心类/样式** | `moderncv.cls` |
| **示例页数** | 3 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Xavier Danaux & moderncv maintainers · [moderncv/moderncv](https://github.com/moderncv/moderncv) (`10c5a416`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/moderncv
latexmk -norc -no-shell-escape -pdf template.tex
```

### 手动分步编译

```bash
cd resumes/moderncv
pdflatex template.tex && pdflatex template.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\moderncvstyle` | 版式风格 | `classic` | 支持 classic / casual / banking / oldstyle / fancy |
| `\moderncvcolor` | 主题颜色 | `blue` | 支持 blue / black / burgundy / green / grey / orange / purple / red |
| `\social` | 社交图标 | `4 项示例` | 已保留 GitHub / LinkedIn / ORCID / Google Scholar |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 若本机尚未安装 fontawesome7，建议保持 classic 样式及当前 fontawesome5 兼容映射。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [moderncv/moderncv](https://github.com/moderncv/moderncv) (`10c5a416`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将 moderncviconsawesome.sty 中的新版本图标名回退映射至 fontawesome5 兼容名称。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
