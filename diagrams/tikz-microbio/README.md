# tikz-microbio 微生物与实验器具矢量图库 — 使用与编译指南

> **English Title**: tikz-microbio Microbiology & Labware Vector Icons  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向生命科学与医学研究的轻量纯 TikZ 矢量图标宏集（marccamb/tikz-microbio，CC0-1.0 公共领域）。提供细菌（含填充纹理版）、DNA 双螺旋、序列拼接、代谢网络、分子、禁用滴液、离心管、培养皿与试管等 12 个可调色/可缩放图形宏。本仓库已修正上游 example.tex 中 \nowater 图标下方误标为 \molecule 的小笔误。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `tikz_drawings.tex` |
| **示例页数** | 1 页 |
| **开源协议** | `CC0-1.0` |
| **作者 / 原始地址** | Marc Camb · [marccamb/tikz-microbio](https://github.com/marccamb/tikz-microbio) (`adae57a5`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-microbio
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-microbio
pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\bacteria{s}{c}{n}` | 菌群图标 | `-` | 参数依次为缩放、颜色与节点名 |
| `\bactpattern{s}{c}{n}{p}` | 纹理细菌 | `-` | 第 4 参数传入 TikZ patterns 名称 |
| `\eppendorf / \petri / \tube` | 实验器具 | `-` | 纯矢量离心管、培养皿与试管 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用前需加载 TikZ 扩展库：arrows、patterns、decoration.pathmorphing 与 calc。
- 日志中可能提示 nullfont 缺 ';' 符号，属宏内部多余分号，不影响 PDF 渲染视觉。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC0-1.0`，原始来源为 [marccamb/tikz-microbio](https://github.com/marccamb/tikz-microbio) (`adae57a5`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 通过 \input{tikz_drawings.tex} 即可在任意 TikZ 环境中复用，无需安装额外字体。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
