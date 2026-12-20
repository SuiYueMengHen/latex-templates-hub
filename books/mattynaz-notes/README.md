# mattynaz/latex-notes 哈佛风格边注教材与讲义书类 — 使用与编译指南

> **English Title**: mattynaz/latex-notes Margin-Note Textbook & Lecture Notes Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

简洁典雅的教材与课程讲义书类（mattynaz/latex-notes，MIT 协议）。使用 newpx (Palatino) 衬线字体，在宽阔右侧边注栏中优雅呈现教授/助教/地点元数据、小型 TikZ 图示、定义名称索引与行内旁注，正文则配有柔和浅灰底色定理/定义框。本仓库已修复 TeX Live 2025 下 newpxmath 与 amssymb 的 \Bbbk 冲突。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/example.tex` |
| **核心类/样式** | `notes.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Matthew Nazari · [mattynaz/latex-notes](https://github.com/mattynaz/latex-notes) (`33d13907`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/mattynaz-notes/examples
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd books/mattynaz-notes/examples
pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `notes.cls` | 文档类 | `-` | 统一管理边距几何、边注与定理环境 |
| `examples/theorems.tex` | 定理速查 | `-` | 独立演示多种定理与证明框样式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译 examples/example.tex 时请确保 TEXINPUTS 包含仓库根目录以便找到 notes.cls。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [mattynaz/latex-notes](https://github.com/mattynaz/latex-notes) (`33d13907`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已在 notes.cls 中加载 amssymb 前添加 \let\Bbbk\relax 解决新版 TeX Live 兼容问题。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
