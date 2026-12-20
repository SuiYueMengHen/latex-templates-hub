# MSP 多主题无校徽学术海报宏包 — 使用与编译指南

> **English Title**: MSP Multi-Theme Academic Poster Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

简洁易用的 LaTeX 学术海报宏包（m2ci-msp/msp-poster-package，LPPL-1.3c 协议）。内置 themes/ 目录下 10 套独立配色主题文件，支持灵活定宽/填充卡片网格（\posterblockWFill）、多机构作者排版与底部通用徽标占位栏（LOGO 1-4），零真实校徽依赖，pdfLaTeX 极速编译零警告。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `mspposter.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Alexander Hewer · [m2ci-msp/msp-poster-package](https://github.com/m2ci-msp/msp-poster-package) (`77dac9c0`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/msp-poster
latexmk -norc -no-shell-escape -pdf poster.tex
```

### 手动分步编译

```bash
cd posters/msp-poster
pdflatex poster.tex && pdflatex poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `themes/*.tex` | 10 套配色 | `default` | 覆盖暖橙、青蓝、深红、灰白等多场景 |
| `\posterblockWFill` | 自适应卡片 | `-` | 自动填充当前行剩余宽度并换行 |
| `poster.tex` | 内容入口 | `-` | 可快速替换标题、作者、图表与致谢 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c 协议，请原样保留 mspposter.sty 文件名与原作者版权声明。
- 未随库保留上游大体积预览 jpg，渲染截图均来自本地干净编译 PDF。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [m2ci-msp/msp-poster-package](https://github.com/m2ci-msp/msp-poster-package) (`77dac9c0`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 编译零警告，如需使用中文内容可切换为 XeLaTeX 并引入 ctex 宏包。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
