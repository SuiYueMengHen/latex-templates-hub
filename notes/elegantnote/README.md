# ElegantNote 优雅笔记与讲义模板 — 使用与编译指南

> **English Title**: ElegantNote  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

ElegantLaTeX 系列中专为笔记、讲义、阅读摘录设计的模板，支持 `pad` / `kindle` / `screen` 等设备比例以及护眼绿豆沙（`mode=geye`）、朦胧淡蓝（`mode=hazy`）纸张底色。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📝 笔记与讲义（Notes & Handouts） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `elegantnote-cn.tex` |
| **核心类/样式** | `elegantnote.cls` |
| **示例页数** | 12 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | ElegantLaTeX · [ElegantLaTeX/ElegantNote](https://github.com/ElegantLaTeX/ElegantNote) (`e45cde75`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd notes/elegantnote
latexmk -xelatex elegantnote-cn.tex
```

### 方式二：手动分步编译

```bash
cd notes/elegantnote
xelatex elegantnote-cn.tex && xelatex elegantnote-cn.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `device` | `pad` / `kindle` / `normal` / `screen` | `pad` | 输出纸张/设备比例 |
| `mode` | `normal` / `geye` / `hazy` | `normal` | 纸张背景护眼色调 |
| `lang` | `cn` / `en` | `en` | 语言模式 |
| `chinesefont` | `ctexfont` / `founder` / `nofont` | `ctexfont` | 中文字体配置 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 中文笔记使用 `elegantnote-cn.tex` + **XeLaTeX**。
- 如需打印请改用 `device=normal` 并关闭有色护眼背景（`mode=normal`）。
- 特别适合作为 AI 课程笔记导出模板：结构简洁、宏包冲突少。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **文字在 PDF 阅读器里偏大/偏小**：这是 `device=pad` 默认针对平板屏幕缩放的结果，切换 `device=normal` 即可回归 A4。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
