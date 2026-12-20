# 日本研究室简约双线实验与技术报告模板（LuaLaTeX） — 使用与编译指南

> **English Title**: Japanese Lab Minimalist Report Template (LuaLaTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

日本松川研究室（matsukawa-group）开源的日文技术/实验报告模板（matsukawa-group/report_template_LaTeX，MIT 协议）。使用 LuaLaTeX 编译，采用端庄双线蓝色封面、中性占位邮箱与完整 7 页示范正文（含插图、交叉引用与参考文献）。本仓库已将 figure/tiger.pdf 迁至 figures/tiger.pdf 以适配 Git 追踪，并排除 latexmkrc 与冗余手册 PDF。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `ja` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `settings.sty` |
| **示例页数** | 7 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Matsukawa Group · [matsukawa-group/report_template_LaTeX](https://github.com/matsukawa-group/report_template_LaTeX) (`339c1b1b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/matsukawa-report
latexmk -norc -no-shell-escape -lualatex main.tex
```

### 手动分步编译

```bash
cd notes/matsukawa-report
lualatex main.tex && bibtex main && lualatex main.tex && lualatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `settings.sty` | 样式配置文件 | `-` | 集中维护字体、页边距、标题与参考文献风格 |
| `figures/tiger.pdf` | 示例矢量图 | `-` | 经典开源测试矢量插图（已迁至 figures/） |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 只读缓存沙箱运行 LuaLaTeX 时，请将 TEXMFVAR、TEXMFCACHE 与 XDG_CACHE_HOME 指向可写目录。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [matsukawa-group/report_template_LaTeX](https://github.com/matsukawa-group/report_template_LaTeX) (`339c1b1b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已排除上游 latexmkrc，直接使用 latexmk -norc -no-shell-escape -lualatex main.tex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
