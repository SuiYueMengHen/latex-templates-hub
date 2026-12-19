# Moloch 现代极简 Beamer 主题 — 使用与编译指南

> **English Title**: Moloch Beamer Theme  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Johan Larsson 维护的 Metropolis 现代继承者，保留极简美学并强化了色彩切换、多种标题页变体、章节进度条与 standout 强调页。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `examples/demo.tex` |
| **核心类/样式** | `source/beamerthememoloch.sty` |
| **示例页数** | 33 页 |
| **开源协议** | `CC-BY-SA-4.0` |
| **作者 / 原始地址** | Johan Larsson · [jolars/moloch](https://github.com/jolars/moloch) (`3927fdd5`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/moloch/examples
TEXINPUTS="$(pwd)/../source//:" lualatex demo.tex
```

### 手动分步编译

```bash
cd slides/moloch/examples
export TEXINPUTS="$(pwd)/../source//:" && lualatex demo.tex && lualatex demo.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `progressbar` | frametitle / head / foot / none | `none` | 进度条位置 |
| `sectionpage` | progressbar / simple / none | `progressbar` | 章节过渡页 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译本仓库示例时需设置 TEXINPUTS="$(pwd)/../source//:"。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC-BY-SA-4.0`，原始来源为 [jolars/moloch](https://github.com/jolars/moloch) (`3927fdd5`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 找不到 beamerthememoloch.sty：导出 TEXINPUTS 包含 source// 目录。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
