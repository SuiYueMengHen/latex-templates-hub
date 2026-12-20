# optikz 光学实验光路 TikZ 绘图宏包 — 使用与编译指南

> **English Title**: optikz Optical Setup TikZ Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Martin Beyer 持续维护的光学实验光路绘制宏包（Tatze99/optikz v1.3.0，LPPL-1.3c 协议）。内置反射镜、透镜、波片、普克尔盒、光栅、延迟线与激光放大器等光学元件命令，附带 24 页详尽中文/英文科研用户友好手册及 20 个可直接运行的光路源码（如蝶形多程放大器、再生放大器、CPA 系统）。零位图、零校徽、无 shell-escape 依赖。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `optikz_doc.tex` |
| **核心类/样式** | `optikz.sty` |
| **示例页数** | 24 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Martin Beyer (Tatze99) · [Tatze99/optikz](https://github.com/Tatze99/optikz) (`6226858d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/optikz
latexmk -norc -no-shell-escape -pdf optikz_doc.tex
```

### 手动分步编译

```bash
cd diagrams/optikz
pdflatex optikz_doc.tex && pdflatex optikz_doc.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `optikz.sty` | 核心宏包 | `-` | 原样保留以遵循 LPPL-1.3c |
| `optikz_doc.tex` | 完整手册入口 | `-` | 编译生成 24 页光路图谱与 API 文档 |
| `optikz_doc_code/` | 示例片段 | `-` | 20 个可直接复制的光路代码片段 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 保持 optikz.sty 原样不变（LPPL-1.3c）；在新论文中引用时放置于同级目录并 \usepackage{optikz}。
- 如需快速复用某个复杂光路，直接从 optikz_doc_code/ 选取对应 .tex 片段调整坐标与角度。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [Tatze99/optikz](https://github.com/Tatze99/optikz) (`6226858d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 完整手册含 20 幅复杂矢量图与 listings 代码高亮，首次编译约需 60–90 秒属正常现象。
- 手册代码行有 3 处轻微 Overfull hbox（18–26pt），无缺字或绘图裁剪。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
