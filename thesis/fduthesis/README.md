# fduthesis 复旦大学学位论文模板 — 使用与编译指南

> **English Title**: fduthesis (Fudan Univ.)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 stone-zeng 维护的复旦大学学位论文类，采用现代 LaTeX3 架构编写，附带完整的指导小组页、目录、插图/表格目录、符号表与独创性声明。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `test/test.tex` |
| **核心类/样式** | `source/fduthesis.cls (由 fduthesis.ins 生成)` |
| **示例页数** | 39 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | stone-zeng · [stone-zeng/fduthesis](https://github.com/stone-zeng/fduthesis) (`af18bb38`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/fduthesis/test
TEXINPUTS="$(pwd)/../source//:" latexmk -xelatex test.tex
```

### 手动分步编译

```bash
cd thesis/fduthesis/test
cd source && xetex fduthesis.ins && cd ../test && TEXINPUTS="../source//:" xelatex test.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `type` | bachelor/master/doctor | `bachelor` | 学位类型 |
| `bib-backend` | biblatex / bibtex | `biblatex` | 文献后端 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 源码版需先在 source/ 下运行 xetex fduthesis.ins 生成 .cls，编译 test/ 时加 TEXINPUTS="../source//:"。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [stone-zeng/fduthesis](https://github.com/stone-zeng/fduthesis) (`af18bb38`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 找不到 fduthesis.cls：先执行 xetex source/fduthesis.ins 或直接 tlmgr install fduthesis。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
