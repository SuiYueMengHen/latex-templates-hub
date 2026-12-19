# SJTUBeamer 上海交通大学 Beamer 主题 — 使用与编译指南

> **English Title**: SJTUBeamer (SJTU)  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由上海交通大学 Linux 用户组（SJTUG）打造的学术幻灯片主题，内置交大红/蓝配色与 VI 规范、优雅的 16:9 宽屏排版、丰富的数学/TikZ 示例及多种封面与过渡页。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 🎞️ 演示文稿（Beamer Slides） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamerthemesjtubeamer.sty` |
| **示例页数** | 66 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 来源** | SJTUG (Alexara Wu et al.) · [sjtug/SJTUBeamer](https://github.com/sjtug/SJTUBeamer) (`525aa1df`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd slides/sjtubeamer
latexmk -xelatex main.tex
```

### 方式二：手动分步编译

```bash
cd slides/sjtubeamer
xelatex main.tex && xelatex main.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\usetheme[style=...]{sjtubeamer}` | `red`/`blue`/`light`/`dark` | 默认 | 配色与明暗风格 |
| `aspectratio` | `169` / `43` | `169` | 幻灯片画幅比例 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 示例文档已模块化拆分到 `contents/` 目录，修改内容时优先编辑 `contents/*.tex`。
- 虽然上游 Makefile 带 `-shell-escape`（用于 minted），普通编译直接用 `latexmk -xelatex main.tex` 即可成功。
- 使用 `sjtubeamer` 做日常答辩时，可参考 `contents/thesis.tex` 精简保留自己需要的章节。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `Apache-2.0`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **编译耗时较长**：示例包含 66 页与大量矢量图，删减至个人幻灯片后通常只需数秒。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
