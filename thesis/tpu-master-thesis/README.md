# 东京工艺大学日文修士论文模板（非官方） — 使用与编译指南

> **English Title**: Tokyo Polytechnic University Master's Thesis (Japanese, LuaLaTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

来自日本东京工艺大学 Kang 研究室的日文修士论文开源模板（tpu-kanglabs/template-master-thesis，MIT 协议）。基于日本印刷标准 jlreq 文档类与 luatexja-fontspec，调用 TeX Live 内置 HaranoAji 开源日文字体实现高水准日英混排，分离 meta.tex、latex/ 样式与 chapters/ 章节，附带双语摘要与 biblatex 参考文献。本仓库已排除 .claude/、.devcontainer/、scripts/ 与 npm/uv 工具链文件，并将校徽图片替换为占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `ja` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `thesis.tex` |
| **核心类/样式** | `latex/tpu-thesis.cls` |
| **示例页数** | 8 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | tpu-kanglabs · [tpu-kanglabs/template-master-thesis](https://github.com/tpu-kanglabs/template-master-thesis) (`f1858df9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/tpu-master-thesis
TEXINPUTS=.:./latex//: latexmk -norc -no-shell-escape -lualatex thesis.tex
```

### 手动分步编译

```bash
cd thesis/tpu-master-thesis
TEXINPUTS=.:./latex//: lualatex thesis.tex && biber thesis && TEXINPUTS=.:./latex//: lualatex thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `meta.tex` | 论文元数据 | `-` | 统一配置日英标题、学籍号、导师与提交年月 |
| `latex/tpu-thesis.cls` | 主论文文档类 | `-` | 修士论文完整封面、摘要与正文版式 |
| `latex/tpu-abstract.cls` | 概要独立文档类 | `-` | 配合 abstract.tex 单独输出论文概要 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须设置 TEXINPUTS=.:./latex//: 以让 LuaLaTeX 找到 latex/ 子目录中的 .cls/.sty 文件。
- 如需插入校徽请自行确认学校授权后置于 figures/ 并修改 chapters/01_introduction.tex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [tpu-kanglabs/template-master-thesis](https://github.com/tpu-kanglabs/template-master-thesis) (`f1858df9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在只读缓存沙箱下运行 LuaLaTeX 时，需通过 TEXMFVAR、TEXMFCACHE 与 XDG_CACHE_HOME 指向可写目录。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
