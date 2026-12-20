# 日本冰壶科学研讨会双栏予稿论文类（LuaLaTeX） — 使用与编译指南

> **English Title**: Curling Science Symposium Japanese 2-Column Paper Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

日本冰壶科学研讨会（CSS 2027）开源双栏日文予稿论文模板（being24/css-latex-template，CC0-1.0 公共领域）。基于现代 LuaLaTeX 与 biblatex，排版清爽紧凑，涵盖双栏标题、作者机构角标、数学公式、矢量插图占位、三线表与日文参考文献样式，适合作为各类日文学会双栏论文起点。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `ja` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `css2027.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `CC0-1.0` |
| **作者 / 原始地址** | being24 · [being24/css-latex-template](https://github.com/being24/css-latex-template) (`96776c1a`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/curling-symposium-jp
latexmk -norc -no-shell-escape -lualatex main.tex
```

### 手动分步编译

```bash
cd papers/curling-symposium-jp
lualatex main.tex && biber main && lualatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `css2027.cls` | 核心会议类 | `-` | 定义双栏版芯、字号与页眉研讨会标题 |
| `bibliography.bbx` | 文献样式 | `-` | 适配日文文献列表排印 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 示例页眉包含原研讨会名称，用于其他会议时请在 css2027.cls 中替换。
- 只读缓存沙箱运行 LuaLaTeX 时请指定可写 TEXMFVAR / TEXMFCACHE。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC0-1.0`，原始来源为 [being24/css-latex-template](https://github.com/being24/css-latex-template) (`96776c1a`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已排除上游 .latexmkrc 与 Makefile，直接以 LuaLaTeX 安全编译即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
