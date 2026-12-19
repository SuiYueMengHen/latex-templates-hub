# SCU-Beamer-Theme 四川大学 Beamer 主题 — 使用与编译指南

> **English Title**: SCU Beamer Theme (Sichuan Univ.)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由社区维护的川大主题 Beamer，配备 45 页完整示例与独立手册 manual.pdf，涵盖目录、公式推导、分段函数、附录与中英文 main.tex / main-en.tex。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamerthemescu.sty` |
| **示例页数** | 45 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | FvNCCR228 · [FvNCCR228/SCU-Beamer-Theme](https://github.com/FvNCCR228/SCU-Beamer-Theme) (`dfe9dd08`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/scu-beamer
latexmk -xelatex main.tex
```

### 手动分步编译

```bash
cd slides/scu-beamer
xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `aspectratio` | 169 / 43 | `169` | 幻灯片比例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 注意示例第 1 页部分旧字体选项在 TeX Live 2025 下会打印调试字样，使用时检查首页字体设置即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [FvNCCR228/SCU-Beamer-Theme](https://github.com/FvNCCR228/SCU-Beamer-Theme) (`dfe9dd08`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 引用缺失警告不影响 PDF 生成，可按需删减示例页。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
