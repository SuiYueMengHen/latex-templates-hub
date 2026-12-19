# Awesome-CV 现代高颜值简历套装 — 使用与编译指南

> **English Title**: Awesome-CV  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 最高星 LaTeX 简历项目，同一套 .cls 覆盖单页求职简历、多页学术 CV 与配套求职信。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `examples/resume.tex` |
| **核心类/样式** | `awesome-cv.cls` |
| **示例页数** | 3 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Byungjin Park (posquit0) · [posquit0/Awesome-CV](https://github.com/posquit0/Awesome-CV) (`dfe86354`) |
| **本地编译状态** | 上游依赖 `fontawesome6`（详见排查说明，仓库附上游预编译 PDF） |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/awesome-cv
tlmgr install fontawesome6 && latexmk
```

### 手动分步编译

```bash
cd resumes/awesome-cv
tlmgr install fontawesome6 && latexmk
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\colorlet{awesome}` | awesome-red/emerald/skyblue 等 | `awesome-red` | 主题强调色 |
| `a4paper / letterpaper` | - | `a4paper` | 纸张尺寸 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 最新版 awesome-cv.cls 依赖 fontawesome6.sty，编译前请先运行 tlmgr install fontawesome6 并在根目录执行 latexmk。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [posquit0/Awesome-CV](https://github.com/posquit0/Awesome-CV) (`dfe86354`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- File fontawesome6.sty not found：运行 sudo tlmgr install fontawesome6，或使用上游 Dockerfile。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
