# reledmac / reledpar 古籍校勘与双语对勘示例 — 使用与编译指南

> **English Title**: reledmac / reledpar Critical Edition and Parallel Text Examples  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

收录自上游 maieul/ledmac（CTAN reledmac/reledpar，LPPL-1.3+ 协议）的最小可复现官方示例集：1-criticalnotes.tex 展示四层脚注校勘记（A 段落、B 双栏、C 三栏、D 行内）与边注行号；3-reledpar_mwe.tex 展示双栏及对页平行文本对勘。直接复用 TeX Live 内置宏包，体积极致轻量。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `1-criticalnotes.tex` |
| **核心类/样式** | `article + reledmac/reledpar` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3+` |
| **作者 / 原始地址** | Maieul Rouquette, Peter R. Wilson · [maieul/ledmac](https://github.com/maieul/ledmac) (`c1979672`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/reledmac-critical-edition
latexmk -norc -no-shell-escape -pdf 1-criticalnotes.tex
```

### 手动分步编译

```bash
cd books/reledmac-critical-edition
pdflatex 1-criticalnotes.tex && pdflatex 1-criticalnotes.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `1-criticalnotes.tex` | 校勘记主示例 | `-` | 四层脚注与行号引用 |
| `3-reledpar_mwe.tex` | 平行文本示例 | `-` | 左右栏与跨页对勘排版 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编写古籍、法典或双语对照书籍时，可在 reledpar 中同步编号两端段落。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3+`，原始来源为 [maieul/ledmac](https://github.com/maieul/ledmac) (`c1979672`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 需至少编译两遍以稳定行号与脚注锚点，使用 latexmk 可自动完成。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
