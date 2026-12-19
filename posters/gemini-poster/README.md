# gemini 现代极简学术海报模板 — 使用与编译指南

> **English Title**: Gemini Academic Poster  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Anish Athalye 打造的极简学术海报模板，抛弃传统圆角框堆砌，采用清爽的顶栏标题 + 三栏网格 + 留白分割线 + 柔和提示框，并内置 MIT、KIT、Rochester、Bristol 等十余套配色主题。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 🖼️ 学术海报（Academic Posters） |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `beamerthemegemini.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 来源** | Anish Athalye · [anishathalye/gemini](https://github.com/anishathalye/gemini) (`8a8d4d40`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd posters/gemini-poster
latexmk -lualatex poster.tex
```

### 方式二：手动分步编译

```bash
cd posters/gemini-poster
lualatex poster.tex && lualatex poster.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`lualatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\usecolortheme{...}` | `gemini`/`mit`/`kit`/`rochester` 等 | `gemini` | 切换配色方案 |
| `size` | `a0` / `a1` / `customwidth=...` | `a0` | 在 `beamerposter` 选项中调整物理尺寸 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 必须使用 **LuaLaTeX** 编译（`latexmk -lualatex poster.tex`）。
- 使用三栏 `columns` 布局时，确保栏宽比例之和留出适当 `\sepwidth` 间隙，避免左右贴边。
- 如需竖版海报，将 `beamerposter` 的 `orientation=landscape` 改为 `orientation=portrait` 并改为双栏。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `MIT`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **海报字体偏小**：通过 `scale=1.2`（`beamerposter` 选项）整体等比缩放字号。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
