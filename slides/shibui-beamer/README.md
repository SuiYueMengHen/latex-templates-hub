# Shibui 涩寂极简学术 Beamer 主题（12 配色 + 7 幅 TikZ 科研图） — 使用与编译指南

> **English Title**: Shibui Minimalist Beamer Theme (12 Palettes + 7 TikZ Research Diagrams)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

以日本美学“渋い（Shibui）”命名的极简学术演讲 Beamer 主题（AmmarMian/Shibui-beamer，MIT 协议）。全库纯 TeX 源码、零位图依赖，内置 light/dark/solarized/nord/gruvbox/inei 等 12 套配色方案、三种进度条样式与多字体切换选项，并附带 7 幅涵盖雷达场景、ADMM 循环、Huber 损失函数与深度展开网络（LCRPCA）的 TikZ 矢量科研图。本仓库已为分栏 TikZ 图添加 \resizebox 自适应缩放、修复 lcrpca_arch.tex 分支箭头与反馈连线，并将致谢页个人邮箱脱敏为占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamerthemeShibui.sty + tikz/*.tex` |
| **示例页数** | 84 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Ammar Mian · [AmmarMian/Shibui-beamer](https://github.com/AmmarMian/Shibui-beamer) (`bda012a0`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/shibui-beamer
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd slides/shibui-beamer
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
| `dark / nord / inei` | 配色选项 | `light` | 共 12 套明暗主题可选 |
| `progressbar=segmented` | 进度条 | `default` | 支持 basic / segmented / none |
| `tikz/*.tex` | 矢量科研图 | `7 幅` | 可独立抽出并嵌入论文或海报 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需跳过 overlay 展开导出打印讲义，可在 \documentclass 添加 handout 选项。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [AmmarMian/Shibui-beamer](https://github.com/AmmarMian/Shibui-beamer) (`bda012a0`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已在 sec1–sec5 为多幅固定尺寸 TikZ 图补充 \resizebox 自适应缩放，避免窄栏文字重叠。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
