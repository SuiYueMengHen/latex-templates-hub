# Awesome-CV 现代高颜值简历模板 — 使用与编译指南

> **English Title**: Awesome-CV  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 上最负盛名的 LaTeX 简历项目，涵盖简洁现代的求职简历（`resume.tex`）、多页学术 CV（`cv.tex`）与配套求职信（`coverletter.tex`），排版极具现代科技感与识别度。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 👤 简历（Resumes & CVs） |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `examples/resume.tex` |
| **核心类/样式** | `awesome-cv.cls` |
| **示例页数** | 3 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | Byungjin Park (posquit0) · [posquit0/Awesome-CV](https://github.com/posquit0/Awesome-CV) (`dfe86354`) |
| **本地编译状态** | ⚠️ 上游依赖 `fontawesome6`（详见下方环境说明；仓库附带上游预编译 PDF） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd resumes/awesome-cv
latexmk (需安装 fontawesome6 宏包)
```

### 方式二：手动分步编译

```bash
cd resumes/awesome-cv
tlmgr install fontawesome6 && latexmk
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`lualatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\colorlet{awesome}{...}` | `awesome-emerald`/`awesome-skyblue`/`awesome-red` 等 | `awesome-red` | 简历主题强调色 |
| `\photo[...]{...}` | 路径 | — | 可选圆形/方形证件照 |
| `a4paper` / `letterpaper` | — | `a4paper` | 纸张尺寸 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- **重要依赖说明**：上游最新版 `awesome-cv.cls` 第 85 行依赖 `fontawesome6.sty`（TeX Live 2025 默认可能仅预装了 `fontawesome5`）。本地若报缺包，请先执行 `tlmgr install fontawesome6`（或参考上游 Docker 镜像）后再在**仓库根目录**运行 `latexmk`。
- 务必在仓库根目录运行 `latexmk`（其 `latexmkrc` 默认使用 **LuaLaTeX** 并将输出写入 `build/`）。
- 如需中文简历，可优先选用本仓库同分类下的 `resumes/billryan-resume`。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **报错 `File fontawesome6.sty not found`**：运行 `sudo tlmgr update --self && sudo tlmgr install fontawesome6`；或使用 Overleaf / 上游 Dockerfile 编译。
- **切勿在 `examples/` 子目录直接跑**：需从 `awesome-cv/` 根目录执行以保证路径正确。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
