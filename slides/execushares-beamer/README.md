# Execushares 现代暗红极简 Beamer 主题 — 使用与编译指南

> **English Title**: Execushares Beamer Theme  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

深受工程与数据团队喜爱的 MIT 协议 Beamer 主题，标志性暗红/米白撞色封面、章节过渡大字页与克制的底部进度条；本仓库已为其添加系统字体自动回退。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `sample.tex` |
| **核心类/样式** | `beamerthemeExecushares.sty` |
| **示例页数** | 12 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Kenton Hamaluik · [hamaluik/Beamer-Theme-Execushares](https://github.com/hamaluik/Beamer-Theme-Execushares) (`7e1ca2f3`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/execushares-beamer
xelatex sample.tex && xelatex sample.tex
```

### 手动分步编译

```bash
cd slides/execushares-beamer
xelatex sample.tex && xelatex sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamerthemeExecushares.sty` | 主题文件 | `默认` | 内置配色与字体自动回退 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 编译；如希望还原原作者字体请安装 Source Serif/Sans/Code Pro。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [hamaluik/Beamer-Theme-Execushares](https://github.com/hamaluik/Beamer-Theme-Execushares) (`7e1ca2f3`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 首次编译后须再跑一遍 xelatex 以刷新页码与进度条。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
