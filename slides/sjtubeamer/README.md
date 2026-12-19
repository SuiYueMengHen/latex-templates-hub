# SJTUBeamer 上海交通大学 Beamer 主题 — 使用与编译指南

> **English Title**: SJTUBeamer (SJTU)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

上海交通大学 Linux 用户组（SJTUG）打造的学术幻灯片主题，内置交大红/蓝配色与 VI 规范、16:9 宽屏排版及丰富的公式与 TikZ 示例。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `beamerthemesjtubeamer.sty` |
| **示例页数** | 66 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | SJTUG · [sjtug/SJTUBeamer](https://github.com/sjtug/SJTUBeamer) (`525aa1df`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/sjtubeamer
latexmk -xelatex main.tex
```

### 手动分步编译

```bash
cd slides/sjtubeamer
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
| `style` | red/blue/light/dark | `默认` | 配色与明暗风格 |
| `aspectratio` | 169 / 43 | `169` | 画幅比例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正文模块化于 contents/ 目录；日常使用可直接精简保留所需章节。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [sjtug/SJTUBeamer](https://github.com/sjtug/SJTUBeamer) (`525aa1df`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 完整示例含 66 页编译约 40s；删减后只需数秒。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
