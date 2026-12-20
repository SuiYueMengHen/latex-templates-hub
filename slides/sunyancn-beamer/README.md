# SunYanCN 中文学术 Beamer 模板 — 使用与编译指南

> **English Title**: SunYanCN Chinese Academic Beamer  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

GitHub 近 300 星的实用中文学术汇报 Beamer 模板，涵盖目录、研究方法、实验数据、算法代码与 Future Work 完整框架。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `slides.tex` |
| **核心类/样式** | `beamercolorthemesustech.sty` |
| **示例页数** | 25 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | SunYanCN · [SunYanCN/Latex-Beamer-Template](https://github.com/SunYanCN/Latex-Beamer-Template) (`24161392`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/sunyancn-beamer
latexmk -xelatex slides.tex
```

### 手动分步编译

```bash
cd slides/sunyancn-beamer
xelatex slides.tex && xelatex slides.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `aspectratio` | 43 / 169 | `43` | 按需切换宽屏比例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 编译 slides.tex；部分字体警告不影响 PDF 输出。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [SunYanCN/Latex-Beamer-Template](https://github.com/SunYanCN/Latex-Beamer-Template) (`24161392`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将 Windows 专有字体 SimHei/Microsoft YaHei 替换为跨平台 ctex Fandol 字体，XeLaTeX 干净编译（rc=0，25 页，844 KB）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
