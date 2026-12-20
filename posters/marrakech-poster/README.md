# Marrakech Poster 多配色 A0 科研海报主题 — 使用与编译指南

> **English Title**: Marrakech A0 Beamerposter (11 City Palettes)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

设计水准极高的开源学术海报主题（asadikine/marrakech-poster，MIT 协议）。内置 11 套可一键切换的城市配色方案（默认暖陶土 Marrakech），所有 TikZ 方法图、双任务编解码结构图、booktabs 消融实验表、二维码与页脚徽标占位条全部与主题色联动。内置通用几何占位徽标（YOUR LAB 等），零真实大学商标。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamerthememarrakech.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Amine Sadikine · [asadikine/marrakech-poster](https://github.com/asadikine/marrakech-poster) (`aee990ae`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/marrakech-poster
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd posters/marrakech-poster
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamerthememarrakech.sty` | 主题与配色 | `-` | 集中管理 11 套城市配色、卡片与字体样式 |
| `figures/*.tex` | 矢量框图 | `-` | 随主题色自动同步的图文摘要与网络结构图 |
| `tables/ablation.tex` | 实验表格 | `-` | booktabs 三线表消融对比结果 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译时确保 figures/ 和 tables/ 与 main.tex 位于同级目录。
- 将 figures/logos.pdf 替换为你所在机构或课题组的授权横排徽标即可直接打印出图。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [asadikine/marrakech-poster](https://github.com/asadikine/marrakech-poster) (`aee990ae`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 日志中会出现若干无害的 hyperref PDF-string 提示，不影响海报打印与高清矢量输出。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
