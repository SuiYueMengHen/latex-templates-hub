# CTA 切伦科夫望远镜阵列 A0 学术海报（天文观测台主题） — 使用与编译指南

> **English Title**: Cherenkov Telescope Array Observatory A0 Poster (MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由切伦科夫望远镜阵列天文台（CTA Observatory）开源的 A0 学术会议海报主题（cta-observatory/cta-latex-poster，MIT 协议）。采用 beamerposter + tcolorbox 等高分组卡片与深海蓝圆角摘要栏，支持 southnight、southday、northday 三套配色及 portrait/landscape 横竖版切换。本仓库已移除大体积望远镜照片与台标，改用纯色 TikZ 横幅与 LOGO 占位框，并为缺失的 Fira 字体添加开源 TeX Gyre Heros / Latin Modern Mono 自动回退。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `beamerthemectaposter.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | CTA Observatory · [cta-observatory/cta-latex-poster](https://github.com/cta-observatory/cta-latex-poster) (`29d81b80`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/cta-poster
latexmk -norc -no-shell-escape -xelatex example.tex
```

### 手动分步编译

```bash
cd posters/cta-poster
xelatex example.tex && xelatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `southnight / southday / northday` | 主题模式 | `southnight` | 三套天文台日夜配色 |
| `landscape` | 版式方向 | `portrait` | 传给主题即可切换横版海报 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需生成文献区，在 XeLaTeX 后补跑一次 biber example 即可填充 References 卡片。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [cta-observatory/cta-latex-poster](https://github.com/cta-observatory/cta-latex-poster) (`29d81b80`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将缺失的 Fira Sans/Mono 包裹 \IfFontExistsTF 回退，并把未定义的 ctanavy 映射为 maincolor。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
