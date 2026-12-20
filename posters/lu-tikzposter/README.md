# LU-tikzposter 隆德大学 TikZ 学术海报 — 使用与编译指南

> **English Title**: Lund University TikZ Poster  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

MIT 协议 tikzposter 会议海报主题，同时附带横版与竖版示例 PDF（example_landscape.pdf / example_portrait.pdf），色块层次分明。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `luposter.tex` |
| **核心类/样式** | `lutheme.sty + tikzposter.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | David Gillsjo · [DavidGillsjo/LU-tikzposter](https://github.com/DavidGillsjo/LU-tikzposter) (`673e89c7`) |
| **本地编译状态** | 上游依赖 `fontawesome6`（详见排查说明，仓库附上游预编译 PDF） |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/lu-tikzposter
pdflatex luposter.tex
```

### 手动分步编译

```bash
cd posters/lu-tikzposter
pdflatex luposter.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `landscape / portrait` | 方向 | `landscape` | 切换横竖版 A0 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译前请检查 luposter.tex 中示例图片路径并替换为个人图表；仓库内含 example_landscape.pdf 供预览。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [DavidGillsjo/LU-tikzposter](https://github.com/DavidGillsjo/LU-tikzposter) (`673e89c7`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将 lutheme.sty 中未附带的商业字体 AGaramondPro/FrutigerLTStd 切换为可移植字体回退，使用 XeLaTeX 干净编译（rc=0，1 页，856.3 KB）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
