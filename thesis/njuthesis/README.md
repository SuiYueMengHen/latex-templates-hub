# NJUThesis 南京大学学位论文模板 — 使用与编译指南

> **English Title**: NJUThesis (Nanjing Univ.)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由南大 LUG 维护的本/硕/博学位论文模板，支持 win/mac/fandol 字体切换、盲审模式、国图封面与模块化 njuthesis-setup.def 配置。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `template/njuthesis-sample.tex` |
| **核心类/样式** | `njuthesis.cls (由 l3build unpack 生成)` |
| **示例页数** | 16 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | NJU-LUG · [nju-lug/NJUThesis](https://github.com/nju-lug/NJUThesis) (`d1403ec2`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/njuthesis/template
TEXINPUTS="$(pwd)/../build/local//:" latexmk -xelatex njuthesis-sample.tex
```

### 手动分步编译

```bash
cd thesis/njuthesis/template
l3build unpack && cd template && TEXINPUTS="../build/local//:../source//:" xelatex njuthesis-sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `type` | bachelor/master/doctor/postdoc | `bachelor` | 学位类型 |
| `fontset` | win / mac / fandol / none | `fandol` | 中文字体方案 |
| `anonymous` | 布尔值 | `false` | 盲审模式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 本仓库源码版需先在根目录执行 l3build unpack 生成 build/local/njuthesis.cls。
- 在 macOS/Linux 上请保持 fontset = fandol 或 mac，不要改回 win。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [nju-lug/NJUThesis](https://github.com/nju-lug/NJUThesis) (`d1403ec2`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 封面中文变成方框：检查 \documentclass 中是否误设 fontset = win。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
