# 深蓝极简学术答辩与论文汇报 Beamer（Transformer 示例） — 使用与编译指南

> **English Title**: Deep-Blue Academic Paper Defense Beamer (Transformer Demo)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

清爽克制的深蓝学术答辩与论文汇报 Beamer 主题（Faust-Donf/beamer-academic，MIT 协议）。完整内置 28 页经典论文 Attention Is All You Need 中文精读幻灯片，涵盖背景公式、双栏文字与纯 TikZ 多头注意力结构图。本仓库已将原 macOS 私有字体（Heiti SC）切换为便携开源 Fandol 字体，并修复空徽标判断逻辑。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `zh/en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `defense.tex` |
| **核心类/样式** | `beamerthemeAcademic.sty` |
| **示例页数** | 28 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Faust-Donf · [Faust-Donf/beamer-academic](https://github.com/Faust-Donf/beamer-academic) (`788e125b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/beamer-academic
latexmk -norc -no-shell-escape -xelatex defense.tex
```

### 手动分步编译

```bash
cd slides/beamer-academic
xelatex defense.tex && xelatex defense.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\useblue` | 主题配色 | `默认` | 深蓝极简科研汇报配色方案 |
| `\setlogo{file}` | 封面徽标 | `空` | 默认留空，填写授权图片路径即可显示 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如无需显示封面“指导教师/专业”空标签，可在 defense.tex 中清空对应 \setcoverlabels。
- 基于此骨架改写新论文组会稿时可直接复用其中的双栏+TikZ 结构图布局。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Faust-Donf/beamer-academic](https://github.com/Faust-Donf/beamer-academic) (`788e125b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 使用 [fontset=fandol] 确保跨平台编译无需依赖 macOS/Windows 商业中文字体。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
