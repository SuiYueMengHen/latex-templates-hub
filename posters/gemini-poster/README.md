# gemini 现代极简学术海报模板 — 使用与编译指南

> **English Title**: Gemini Academic Poster  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

Anish Athalye 打造的极简学术海报，清爽顶栏 + 三栏网格 + 留白分割线 + 柔和提示框，内置 MIT、KIT、Rochester、Bristol 等十余套主题色。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `beamerthemegemini.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Anish Athalye · [anishathalye/gemini](https://github.com/anishathalye/gemini) (`8a8d4d40`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/gemini-poster
latexmk -lualatex poster.tex
```

### 手动分步编译

```bash
cd posters/gemini-poster
lualatex poster.tex && lualatex poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\usecolortheme` | gemini/mit/kit/rochester 等 | `gemini` | 配色主题 |
| `size` | a0 / a1 | `a0` | 物理尺寸 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须使用 LuaLaTeX 编译；三栏宽度之和预留适当 \sepwidth。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [anishathalye/gemini](https://github.com/anishathalye/gemini) (`8a8d4d40`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 整体字号偏小：在 beamerposter 选项调整 scale。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
