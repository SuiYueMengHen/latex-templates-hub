# algorithmlite 轻量无障碍算法浮动体宏包（CTAN） — 使用与编译指南

> **English Title**: algorithmlite Lightweight Tagged-PDF Algorithm Float (CTAN)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

日本开发者 Munehiro Yamamoto 发布的现代轻量算法浮动体宏包（munepi/algorithmlite v1.1，LPPL-1.3c+ 协议）。避免传统 float 宏包全局重定义 \caption 的兼容性问题，原生支持 [H] 放置、pdfLaTeX/XeLaTeX/LuaLaTeX/upLaTeX 以及新一代无障碍 Tagged PDF，零外部图片。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `algorithmlite.tex` |
| **核心类/样式** | `algorithmlite.sty` |
| **示例页数** | 3 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | Munehiro Yamamoto · [munepi/algorithmlite](https://github.com/munepi/algorithmlite) (`b885ed3e`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/algorithmlite
latexmk -norc -no-shell-escape -pdf algorithmlite.tex
```

### 手动分步编译

```bash
cd papers/algorithmlite
pdflatex algorithmlite.tex && pdflatex algorithmlite.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `algorithm / algorithm*` | 浮动体环境 | `-` | 支持单栏、双栏与 [H] 原位放置 |
| `\listofalgorithms` | 算法清单 | `-` | 自动生成与图表清单样式一致的索引 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c+ 协议，请原样保留 algorithmlite.sty 文件名与版权声明。
- 搭配 algorithmic 或 algpseudocode 使用即可轻松排出无冲突算法框。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [munepi/algorithmlite](https://github.com/munepi/algorithmlite) (`b885ed3e`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零未解引用，直接引入 algorithmlite.sty 即可使用。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
