# Moloch 现代极简 Beamer 主题 — 使用与编译指南

> **English Title**: Moloch Beamer Theme  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Johan Larsson 维护的 Metropolis 现代继承者，保留极简清爽的设计美学，同时重构并大幅增强了色彩主题切换、标题页变体、章节进度条、Block 样式与 Standout 高亮页。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 🎞️ 演示文稿（Beamer Slides） |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `examples/demo.tex` |
| **核心类/样式** | `source/beamerthememoloch.sty` |
| **示例页数** | 33 页 |
| **开源协议** | `CC-BY-SA-4.0` |
| **作者 / 来源** | Johan Larsson · [jolars/moloch](https://github.com/jolars/moloch) (`3927fdd5`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd slides/moloch/examples
TEXINPUTS="$(pwd)/../source//:" lualatex demo.tex
```

### 方式二：手动分步编译

```bash
cd slides/moloch/examples
export TEXINPUTS="$(pwd)/../source//:" && lualatex demo.tex && lualatex demo.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`lualatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\usetheme{moloch}` | 选项如 `progressbar=frametitle` | 默认 | 启用 Moloch 主题并控制进度条位置 |
| `sectionpage` | `progressbar` / `simple` / `none` | `progressbar` | 章节过渡页样式 |
| `aspectratio` | `169` / `43` | `43` | 推荐在 `\documentclass[aspectratio=169]{beamer}` 使用宽屏 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 本仓库示例需要把 `source//` 加入 `TEXINPUTS`（如 `export TEXINPUTS="$(pwd)/../source//:"`）。
- TeX Live 2025+ 若已全局安装 `moloch`，可直接 `\usetheme{moloch}` 而无需手动指定路径。
- 如需中文幻灯片，将引擎改为 LuaLaTeX/XeLaTeX 并加载 `ctex` 宏包即可。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `CC-BY-SA-4.0`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **提示找不到 `beamerthememoloch.sty`**：先执行 `export TEXINPUTS="$(pwd)/../source//:"`。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
